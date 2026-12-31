# Baixa em alta as fotos das cenas (Pexels, licença livre, sem crédito obrigatório) para a pasta alta/
import json,subprocess
from pathlib import Path
A=Path(__file__).resolve().parent; (A/"alta").mkdir(exist_ok=True)
for f in json.load(open(A/"fotos.json",encoding="utf-8")):
    subprocess.run(["curl","-s","-m","120","-o",str(A/"alta"/f"{f['id']}.jpg"),f"https://images.pexels.com/photos/{f['id']}/pexels-photo-{f['id']}.jpeg?cs=srgb&fm=jpg"],check=True)
