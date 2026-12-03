"""Trilha instrumental própria para os Reels da Ecoplan, gerada por código
(sem música de terceiros, sem direito autoral de ninguém).

Uso:
  python3 trilha.py <trilha> <duracao_em_segundos> <saida.wav>
  python3 trilha.py --embutir <trilha> <video.mp4> <saida.mp4>   # o vídeo não é recodificado

Trilhas: veja TRILHAS. Uma trilha diferente por Reel (regra de não repetir).
"""
import subprocess
import sys

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 44100
SEMITOM = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'Ab': 8, 'A': 9, 'Bb': 10, 'B': 11}


def hz(nota):
    """'F#4' -> frequência em Hz (A4 = 440)."""
    return 440.0 * 2 ** ((SEMITOM[nota[:-1]] + 12 * (int(nota[-1]) + 1) - 69) / 12)


# Cada acorde: (baixo, notas do fundo, desenho do dedilhado em 8 colcheias)
TRILHAS = {
    # Ré maior, esperançosa: I – vi – IV – V
    'campo-aberto': dict(bpm=91, tom=0, sino=False, ciclo=[
        ('D2', ['D3', 'A3', 'D4', 'F#4'], ['D4', 'A4', 'F#4', 'A4', 'D5', 'A4', 'F#4', 'A4']),
        ('B1', ['B2', 'F#3', 'A3', 'D4'], ['B3', 'F#4', 'D4', 'F#4', 'A4', 'F#4', 'D4', 'F#4']),
        ('G2', ['G3', 'B3', 'D4', 'G4'], ['B3', 'D4', 'G4', 'D4', 'B4', 'G4', 'D4', 'G4']),
        ('A2', ['E3', 'A3', 'C#4', 'E4'], ['A3', 'E4', 'C#4', 'E4', 'A4', 'E4', 'C#4', 'E4']),
    ]),
    # Fá maior, calma: I – V/3 – vi – IV
    'beira-rio': dict(bpm=84, tom=1, sino=False, ciclo=[
        ('F2', ['F3', 'A3', 'C4', 'F4'], ['F4', 'C5', 'A4', 'C5', 'F4', 'A4', 'C5', 'A4']),
        ('E2', ['E3', 'G3', 'C4', 'E4'], ['E4', 'C5', 'G4', 'C5', 'E4', 'G4', 'C5', 'G4']),
        ('D2', ['D3', 'F3', 'A3', 'C4'], ['D4', 'A4', 'F4', 'A4', 'C5', 'A4', 'F4', 'A4']),
        ('Bb1', ['Bb2', 'F3', 'Bb3', 'D4'], ['Bb3', 'F4', 'D4', 'F4', 'Bb4', 'F4', 'D4', 'F4']),
    ], fim=[('Bb1', ['Bb2', 'F3', 'Bb3', 'D4'], ['Bb3', 'F4', 'D4', 'F4', 'Bb4', 'F4', 'D4', 'F4']),
            ('C2', ['C3', 'G3', 'C4', 'E4'], ['C4', 'G4', 'E4', 'G4', 'C5', 'G4', 'E4', 'G4'])]),
    # Sol maior, mais viva, com um sino suave no início de cada compasso: I – vi – IV – V
    'porteira': dict(bpm=97, tom=2, sino=True, ciclo=[
        ('G2', ['G3', 'B3', 'D4', 'G4'], ['G4', 'B4', 'D5', 'G5', 'D5', 'B4', 'D5', 'B4']),
        ('E2', ['E3', 'G3', 'B3', 'D4'], ['E4', 'G4', 'B4', 'D5', 'B4', 'G4', 'B4', 'G4']),
        ('C2', ['C3', 'G3', 'C4', 'E4'], ['C4', 'E4', 'G4', 'C5', 'G4', 'E4', 'G4', 'E4']),
        ('D2', ['D3', 'A3', 'D4', 'F#4'], ['D4', 'F#4', 'A4', 'D5', 'A4', 'F#4', 'A4', 'F#4']),
    ]),
}


def envelope(n, ataque, queda):
    e = np.ones(n)
    a = min(int(ataque * SR), n // 2); q = min(int(queda * SR), n - a)
    if a:
        e[:a] = 0.5 - 0.5 * np.cos(np.pi * np.arange(a) / a)
    if q:
        e[-q:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(q) / q)
    return e


def tecla(f, dur, forca=1.0):
    """Nota de piano elétrico suave: fundamental e harmônicos que somem depressa."""
    t = np.arange(int(dur * SR)) / SR
    tau = 0.55 * (330.0 / f) ** 0.35
    s = np.sin(2 * np.pi * f * t) * np.exp(-t / tau)
    s += 0.42 * forca * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / (tau * 0.50))
    s += 0.22 * forca * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t / (tau * 0.28))
    s += 0.10 * forca * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / (tau * 0.16))
    s += 0.05 * forca * np.sin(2 * np.pi * 6 * f * t) * np.exp(-t / (tau * 0.08))
    return s * envelope(len(t), 0.006, 0.08) * forca


def fundo(notas, dur):
    """Acorde sustentado: uma voz no centro e duas levemente desafinadas, uma em cada canal
    (com a voz do centro, o som não some quando o celular soma os dois canais)."""
    t = np.arange(int(dur * SR)) / SR
    esq = np.zeros(len(t)); dir_ = np.zeros(len(t))
    for i, n in enumerate(notas):
        f = hz(n); g = 1.0 / (1 + 0.25 * i)
        centro = 0.6 * np.sin(2 * np.pi * f * t) + 0.12 * np.sin(2 * np.pi * 2 * f * t)
        esq += g * (centro + 0.4 * np.sin(2 * np.pi * f * 1.0012 * t + 0.5))
        dir_ += g * (centro + 0.4 * np.sin(2 * np.pi * f * 0.9988 * t + 1.1))
    e = envelope(len(t), 0.7, 0.9)
    return np.stack([esq * e, dir_ * e])


def baixo(nota, dur):
    t = np.arange(int(dur * SR)) / SR; f = hz(nota)
    s = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t) + 0.22 * np.sin(2 * np.pi * 3 * f * t)
    return s * envelope(len(t), 0.04, 0.35)


def somar(mix, sinal, inicio, ganho=1.0, pan=0.0):
    i = int(inicio * SR)
    if sinal.ndim == 1:
        sinal = np.stack([sinal * np.sqrt(0.5 * (1 - pan)) * 1.414, sinal * np.sqrt(0.5 * (1 + pan)) * 1.414])
    n = min(sinal.shape[1], mix.shape[1] - i)
    if n > 0:
        mix[:, i:i + n] += ganho * sinal[:, :n]


def gerar(nome, dur):
    cfg = TRILHAS[nome]; rng = np.random.default_rng(7 + cfg['tom'])
    cauda = 1.3
    comp0 = 240.0 / cfg['bpm']
    n = max(3, int(round((dur - cauda) / comp0)))
    if n % 2 == 0:                       # n ímpar: os compassos antes do final fecham em pares
        n += 1 if (dur - cauda) / comp0 > n else -1
    comp = (dur - cauda) / n; col = comp / 8
    ciclo = cfg['ciclo']; fim = cfg.get('fim', ciclo[2:4])
    seq = [ciclo[i % 4] for i in range(n - 1)]
    if (n - 1) % 4 == 2:                 # termina em IV – V antes de voltar ao tom
        seq[-2:] = fim
    seq.append(ciclo[0])
    teclas = np.zeros((2, int(dur * SR))); cama = np.zeros((2, int(dur * SR)))
    for k, (bx, notas, desenho) in enumerate(seq):
        t0 = k * comp; ultimo = k == n - 1
        d = (dur - t0) if ultimo else comp
        somar(cama, fundo(notas, d + (0 if ultimo else 0.6)), t0, 0.050)
        somar(cama, baixo(bx, d), t0, 0.13)
        if cfg['sino']:
            somar(teclas, tecla(hz(notas[-1]) * 2, 2.2, 0.5), t0, 0.10, 0.3 if k % 2 else -0.3)
        passos = desenho[:4] if ultimo else desenho
        for j, nota in enumerate(passos):
            forca = (0.95 if j % 4 == 0 else 0.72) * (0.92 + 0.16 * rng.random())
            somar(teclas, tecla(hz(nota), 2.4 if ultimo else 1.5, forca), t0 + j * col + 0.004 * rng.random(),
                  0.36, 0.28 * (-1) ** j)
        if ultimo:                       # fecha com a tônica uma oitava acima
            somar(teclas, tecla(hz(desenho[0]) * 2, 2.6, 0.8), t0 + 4 * col, 0.32, 0.0)
    # eco alternando os canais (colcheia pontuada)
    eco = np.zeros_like(teclas); atraso = int(3 * col * SR)
    for r, g in enumerate([0.30, 0.15, 0.07], start=1):
        desloc = atraso * r
        if desloc < teclas.shape[1]:
            origem = teclas[::-1] if r % 2 else teclas
            eco[:, desloc:] += g * origem[:, :-desloc]
    seco = cama + teclas + eco
    gerar.camadas = dict(cama=cama, teclas=teclas + eco)
    # reverberação: ruído que decai, filtrado
    tr = np.arange(int(2.2 * SR)) / SR
    sos = butter(2, 4500, 'low', fs=SR, output='sos')
    molhado = np.zeros_like(seco)
    for c in range(2):
        ir = sosfilt(sos, rng.standard_normal(len(tr)) * np.exp(-tr / 0.55))
        ir /= np.sqrt(np.sum(ir ** 2))
        molhado[c] = fftconvolve(seco[c], ir)[:seco.shape[1]]
    mix = seco + 0.30 * molhado
    mix = sosfilt(butter(2, 45, 'high', fs=SR, output='sos'), mix, axis=1)
    mix = sosfilt(butter(2, 10500, 'low', fs=SR, output='sos'), mix, axis=1)
    m = mix.shape[1]
    mix[:, :int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))
    q = int(1.5 * SR); mix[:, m - q:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(q) / q)
    return mix / np.max(np.abs(mix)) * 0.8


def gravar_wav(mix, caminho):
    import wave
    dados = (np.clip(mix.T, -1, 1) * 32767).astype('<i2')
    with wave.open(caminho, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(dados.tobytes())


def duracao(video):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', video]).decode().strip())


if __name__ == '__main__':
    if sys.argv[1] == '--embutir':
        _, _, nome, video, saida = sys.argv
        wav = saida.rsplit('.', 1)[0] + '.wav'
        gravar_wav(gerar(nome, duracao(video)), wav)
        subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v:0', '-map', '1:a:0',
                               '-c:v', 'copy', '-af', 'loudnorm=I=-17:TP=-1.5:LRA=11', '-ar', '44100',
                               '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', saida])
        subprocess.call(['rm', '-f', wav])
    else:
        gravar_wav(gerar(sys.argv[1], float(sys.argv[2])), sys.argv[3])
