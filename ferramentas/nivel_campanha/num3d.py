# Números de folhagem em 3D (Blender/Cycles), iluminados pelo sol atrás
import bpy,sys,math,random,json
from mathutils import Vector,Matrix,Euler
import numpy as np
cfg=json.loads(sys.argv[1])
TXT=cfg.get("txt","2027"); FONT=cfg["font"]; SX=cfg.get("sx",.8); OUT=cfg["out"]
RES=cfg.get("res",[1080,1350]); SPP=cfg.get("spp",48); N=cfg.get("n",14000)
W_M=cfg.get("larg",24.0)      # largura dos números em metros
PXM=cfg.get("pxm",40.0)       # pixels por metro no plano dos números (na largura RES[0])
HOR=cfg["hor"]                # y do horizonte em pixels (na imagem RES)
CAMH=cfg.get("camh",1.9)      # altura da câmera em metros
CX=cfg.get("cx",0.0)          # deslocamento lateral dos números (m)
SEED=cfg.get("seed",3); random.seed(SEED); np.random.seed(SEED)
sc=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
# ---------- câmera: horizontal, com lens shift para pôr o horizonte no lugar
D=cfg.get("dist",42.0)
cam=bpy.data.cameras.new("c"); co=bpy.data.objects.new("c",cam); sc.collection.objects.link(co); sc.camera=co
co.location=(0,-D,CAMH); co.rotation_euler=(math.pi/2,0,0)
cam.sensor_fit='HORIZONTAL'; cam.sensor_width=36.0
f_px=PXM*D; cam.lens=f_px*36.0/RES[0]
cam.shift_y=(HOR-RES[1]/2)/RES[0]
cam.clip_end=5000
# ---------- texto -> malha
fnt=bpy.data.fonts.load(FONT)
cu=bpy.data.curves.new("t","FONT"); cu.body=TXT; cu.font=fnt; cu.size=10; cu.align_x='CENTER'
cu.space_character=cfg.get("esp",1.0); cu.extrude=cfg.get("prof",.9); cu.bevel_depth=cfg.get("bev",.35); cu.bevel_resolution=4; cu.offset=cfg.get("off",-0.05); cu.resolution_u=24
to=bpy.data.objects.new("t",cu); sc.collection.objects.link(to)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(to.evaluated_get(dg)); bpy.data.objects.remove(to,do_unlink=True)
v=np.array([p.co[:] for p in me.vertices]); mn,mx=v.min(0),v.max(0)
s=W_M/((mx[0]-mn[0])*1.0); # escala para a largura pedida
sy=s*cfg.get("alt_rel",1.25)
M=Matrix(((s,0,0,-(mn[0]+mx[0])/2*s+CX),(0,0,-s,0),(0,sy,0,-mn[1]*sy+cfg.get("zbase",-0.15)),(0,0,0,1)))
me.transform(M); me.update()
core=bpy.data.objects.new("nucleo",me); sc.collection.objects.link(core)
v=np.array([p.co[:] for p in me.vertices]); print("num m:",v.min(0),v.max(0))
# ---------- folha (folíolo ovalado com dobra e curva)
def folha(nome,L,Wd,dobra,curva,nx=4,ny=8):
    vs=[];fs=[]
    for j in range(ny+1):
        t=j/ny; w=Wd*math.sin(math.pi*min(1,t**.72))*(1-.12*t); 
        if j==0: w=Wd*.04
        if j==ny: w=Wd*.01
        for i in range(-nx,nx+1):
            u=i/nx; x=u*w/2; z=abs(u)*w/2*dobra - curva*L*(t**2) + .015*L*math.sin(9*t+3*u)
            vs.append((x,t*L,z))
    k=2*nx+1
    for j in range(ny):
        for i in range(2*nx):
            a=j*k+i; fs.append((a,a+1,a+k+1,a+k))
    m=bpy.data.meshes.new(nome); m.from_pydata(vs,[],fs)
    uv=m.uv_layers.new(name="uv")
    for poly in m.polygons:
        for li in poly.loop_indices:
            vi=m.loops[li].vertex_index; j=vi//k; i=vi%k; uv.data[li].uv=(i/(k-1),j/ny)
    for p in m.polygons: p.use_smooth=True
    m.update(); return m
def trifolio(nome,L,Wd,dobra,curva):
    base=folha(nome+"b",L,Wd,dobra,curva)
    import bmesh
    bm=bmesh.new()
    for ang,dx,dy,sc_ in ((0,0,.30*L,1.0),(62,.05*L,.12*L,.88),(-62,-.05*L,.12*L,.88)):
        t=base.copy(); t.transform(Matrix.Translation((dx,dy,0))@Matrix.Rotation(math.radians(-ang),4,'Z')@Matrix.Scale(sc_,4)); bm.from_mesh(t)
    m=bpy.data.meshes.new(nome); bm.to_mesh(m); bm.free()
    for p in m.polygons: p.use_smooth=True
    return m
# ---------- materiais
def mat_folha():
    m=bpy.data.materials.new("folha"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    out=nt.nodes.new("ShaderNodeOutputMaterial"); mix=nt.nodes.new("ShaderNodeMixShader"); mix.inputs[0].default_value=cfg.get("transl",.42)
    p=nt.nodes.new("ShaderNodeBsdfPrincipled"); tr=nt.nodes.new("ShaderNodeBsdfTranslucent")
    oi=nt.nodes.new("ShaderNodeObjectInfo"); cr=nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color=(.022,.070,.010,1); cr.color_ramp.elements[1].color=(.120,.235,.026,1)
    e=cr.color_ramp.elements.new(.50); e.color=(.052,.140,.016,1)
    e=cr.color_ramp.elements.new(.90); e.color=(.225,.330,.045,1)
    nt.links.new(oi.outputs["Random"],cr.inputs[0])
    # nervura clara
    uv=nt.nodes.new("ShaderNodeUVMap"); uv.uv_map="uv"; sep=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(uv.outputs[0],sep.inputs[0])
    ab=nt.nodes.new("ShaderNodeMath"); ab.operation='SUBTRACT'; ab.inputs[1].default_value=.5; nt.links.new(sep.outputs[0],ab.inputs[0])
    a2=nt.nodes.new("ShaderNodeMath"); a2.operation='ABSOLUTE'; nt.links.new(ab.outputs[0],a2.inputs[0])
    ls=nt.nodes.new("ShaderNodeMath"); ls.operation='LESS_THAN'; ls.inputs[1].default_value=.035; nt.links.new(a2.outputs[0],ls.inputs[0])
    mc=nt.nodes.new("ShaderNodeMix"); mc.data_type='RGBA'; mc.inputs[7].default_value=(.30,.46,.12,1)
    m3=nt.nodes.new("ShaderNodeMath"); m3.operation='MULTIPLY'; m3.inputs[1].default_value=.55; nt.links.new(ls.outputs[0],m3.inputs[0]); nt.links.new(m3.outputs[0],mc.inputs[0])
    nt.links.new(cr.outputs[0],mc.inputs[6])
    nt.links.new(mc.outputs[2],p.inputs["Base Color"]); p.inputs["Roughness"].default_value=.48; p.inputs["Specular IOR Level"].default_value=.32
    hs=nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Hue"].default_value=.475; hs.inputs["Saturation"].default_value=1.1; hs.inputs["Value"].default_value=2.3
    nt.links.new(mc.outputs[2],hs.inputs["Color"]); nt.links.new(hs.outputs[0],tr.inputs[0])
    nt.links.new(p.outputs[0],mix.inputs[1]); nt.links.new(tr.outputs[0],mix.inputs[2]); nt.links.new(mix.outputs[0],out.inputs[0]); return m
mf=mat_folha()
mn_=bpy.data.materials.new("nuc"); mn_.use_nodes=True; b=mn_.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(.018,.05,.010,1); b.inputs["Roughness"].default_value=.9
core.data.materials.clear(); core.data.materials.append(mn_)
F=cfg.get("folha",.62)
tipos=[trifolio(f"tri{k}",F*a,F*b_,d,c) for k,(a,b_,d,c) in enumerate([(1,.74,.32,.20),(.85,.70,.45,.32),(1.10,.78,.25,.12),(.95,.70,.38,.42)])]
for m in tipos: m.materials.append(mf)
# ---------- espalhar
me.calc_loop_triangles(); tri=me.loop_triangles
P=np.array([[v[i] for i in t.vertices] for t in tri]); Nn=np.array([t.normal[:] for t in tri]); A=np.array([t.area for t in tri])
# menos folhas atrás (não aparecem)
pes=A*np.where(Nn[:,1]>.5,.25,1.0); idx=np.random.choice(len(A),N,p=pes/pes.sum())
r1=np.sqrt(np.random.rand(N)); r2=np.random.rand(N)
pts=(1-r1)[:,None]*P[idx,0]+(r1*(1-r2))[:,None]*P[idx,1]+(r1*r2)[:,None]*P[idx,2]; nor=Nn[idx]
col=bpy.data.collections.new("folhas"); sc.collection.children.link(col)
for k in range(N):
    n=Vector(nor[k]); 
    if n.length<1e-6: continue
    # a folha aponta para fora e para cima/baixo, com jogo
    out_=n.normalized(); up=Vector((random.gauss(0,.55),random.gauss(0,.35),random.gauss(.15,.6)))
    d=(out_*random.uniform(.35,1.0)+up*random.uniform(.5,1.0)).normalized()   # direção do comprimento
    z=(out_+Vector((random.gauss(0,.35),random.gauss(0,.35),random.gauss(.35,.35)))).normalized()
    x=d.cross(z); 
    if x.length<1e-4: continue
    x.normalize(); z=x.cross(d).normalized()
    R=Matrix((x,d,z)).transposed().to_4x4(); s_=(random.uniform(.55,.95) if random.random()<.72 else random.uniform(1.0,1.45)); prof_=random.uniform(-.26,.06)
    o=bpy.data.objects.new("f",random.choice(tipos)); o.matrix_world=Matrix.Translation(Vector(pts[k])+out_*prof_)@R@Matrix.Scale(s_,4)
    col.objects.link(o)
# ---------- luz
sun=bpy.data.lights.new("sol","SUN"); sun.energy=cfg.get("sol",7.0); sun.angle=math.radians(2.2); sun.color=(1,.76,.44)
so=bpy.data.objects.new("sol",sun); sc.collection.objects.link(so)
el=math.radians(cfg.get("elev",9)); az=math.radians(cfg.get("azim",0)) # sol atrás dos números, luz vem na direção da câmera
dirv=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),-math.sin(el))); so.rotation_euler=dirv.to_track_quat('-Z','Y').to_euler()
if cfg.get("rim",0):
    for azr in (-28,24):
        r_=bpy.data.lights.new("rim","SUN"); r_.energy=cfg["rim"]; r_.angle=math.radians(12); r_.color=(1,.90,.70)
        q=bpy.data.objects.new("rim",r_); sc.collection.objects.link(q); e2=math.radians(cfg.get("rim_el",48)); a2_=math.radians(azr)
        q.rotation_euler=Vector((math.sin(a2_)*math.cos(e2),-math.cos(a2_)*math.cos(e2),-math.sin(e2))).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new("w"); sc.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes["Background"]
tc=nt.nodes.new("ShaderNodeTexCoord"); sp=nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Generated"],sp.inputs[0])
cr=nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(sp.outputs[2],cr.inputs[0])
cr.color_ramp.elements[0].position=0; cr.color_ramp.elements[0].color=(1.0,.80,.56,1); cr.color_ramp.elements[1].position=1; cr.color_ramp.elements[1].color=(.36,.58,.90,1)
e=cr.color_ramp.elements.new(.22); e.color=(.86,.84,.80,1)
nt.links.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=cfg.get("ceu",1.0)
# preenchimento frontal suave (céu claro atrás da câmera)
al=bpy.data.lights.new("fill","AREA"); al.energy=cfg.get("fill",9000); al.size=40; al.color=(.90,.96,1.0)
ao=bpy.data.objects.new("fill",al); sc.collection.objects.link(ao); ao.location=(-14,-34,24); ao.rotation_euler=(Vector((0,0,5))-ao.location).to_track_quat('-Z','Y').to_euler()
rl=bpy.data.lights.new("reb","AREA"); rl.energy=cfg.get("reb",1500); rl.size=30; rl.color=(1.0,.88,.55)
ro=bpy.data.objects.new("reb",rl); sc.collection.objects.link(ro); ro.location=(0,-16,-3); ro.rotation_euler=(Vector((0,0,6))-ro.location).to_track_quat('-Z','Y').to_euler()
# ---------- chão que só recebe sombra
if cfg.get("chao",True):
    gm=bpy.data.meshes.new("g"); gm.from_pydata([(-300,-60,0),(300,-60,0),(300,900,0),(-300,900,0)],[],[(0,1,2,3)]); g=bpy.data.objects.new("g",gm); sc.collection.objects.link(g); g.is_shadow_catcher=True
# ---------- render
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03
sc.cycles.max_bounces=6; sc.cycles.transparent_max_bounces=6; sc.render.film_transparent=True
sc.render.resolution_x,sc.render.resolution_y=RES; sc.render.resolution_percentage=cfg.get("pct",100)
if cfg.get("borda"):
    b0=cfg["borda"]; sc.render.use_border=True; sc.render.use_crop_to_border=False
    sc.render.border_min_x,sc.render.border_max_x=b0[0],b0[1]; sc.render.border_min_y,sc.render.border_max_y=b0[2],b0[3]
sc.view_settings.view_transform='Standard'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.image_settings.color_depth='16'
sc.render.filepath=OUT; sc.render.threads_mode='AUTO'
import time; t=time.time(); bpy.ops.render.render(write_still=True); print("render s",round(time.time()-t,1))
