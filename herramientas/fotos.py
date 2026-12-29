"""Uso: python3 -I fotos.py DIR_ORIGINALES DIR_SALIDA PREFIJO_HOJAS [--prueba]
Originales: <slot>.jpg. Sin --prueba exige >=1920 px de ancho y procesa solo los que existan."""
import sys,os
from PIL import Image,ImageOps,ImageDraw
# slot: (id stock, codigo preview, foco cabecera x,y, foco tarjeta x,y)
S={
'res-hero':(9242278,'1217-1989',.5,.60,.62,.5),
'res-blog':(9242277,'1217-1988',.5,.55,.5,.5),
'res-mudarte':(10672501,'329181-145',.5,.33,.55,.45),
'res-salud-residencia':(26607060,'637285-8987',.5,.42,.5,.5),
'res-sanidad':(32746989,'482257-51641',.5,.48,.5,.5),
'res-traer-coche':(11723193,'23-2148801474',.5,.40,.6,.5),
'res-carnet':(30561271,'181624-61254',.5,.45,.5,.5),
'res-historial':(15037267,'1303-27559',.5,.38,.45,.45),
'res-comprar-casa':(9081986,'1217-1911',.5,.45,.7,.45),
'res-alquilar':(13104889,'23-2148895448',.5,.35,.5,.45),
'res-volcan':(5209735,'23-2148248990',.5,.36,.5,.4),
'res-norte-sur':(59153124,'1268-23498',.5,.52,.5,.5),
'res-mudanza':(13757304,'23-2148943311',.5,.40,.5,.5),
'res-documentos':(18895534,'23-2149117773',.5,.5,.6,.5),
'res-ano-nuevo':(13180121,'343596-4094',.5,.48,.6,.5),
'res-jubilarse':(24706296,'74855-23397',.5,.5,.6,.5),
'res-teletrabajo':(13658999,'23-2148931345',.5,.55,.6,.5),
'res-comunidad':(906906,'1156-37',.5,.6,.5,.5),
'res-mascotas':(6613321,'23-2148415176',.5,.38,.6,.45),
'res-segunda-residencia':(975717,'1203-2101',.5,.45,.55,.45),
'res-calima':(7677901,'181624-759',.5,.55,.5,.5),
'res-hipoteca':(25591840,'637285-910',.5,.42,.5,.45),
'res-moverte':(1957028,'23-2147770970',.5,.55,.5,.5),
'res-piscina':(4097989,'74190-6507',.5,.6,.5,.5),
'res-vacacional':(35237643,'23-2149986627',.5,.32,.5,.45),
'res-ninos':(32518320,'23-2149748229',.5,.40,.5,.45),
'res-invertir':(17248573,'181624-46610',.5,.45,.55,.5),
'res-edificio':(7546200,'140725-7608',.5,.5,.4,.5),
'res-comprar-alquilar':(26345032,'637285-6087',.5,.5,.6,.5),
'res-reforma':(23177928,'574295-1600',.5,.5,.62,.5),
'res-no-residente':(5209734,'23-2148248993',.5,.62,.5,.6),
'res-empresa':(15114721,'7861-3174',.5,.5,.45,.5)}
CARD=[(400,250),(800,500)]; CAB=[(768,320),(1280,533),(1920,800)]
def crop(im,r,fx,fy):
    w,h=im.size
    cw,ch=(w,round(w/r)) if w/h<r else (round(h*r),h)
    x=min(max(0,round(fx*w-cw/2)),w-cw); y=min(max(0,round(fy*h-ch/2)),h-ch)
    return im.crop((x,y,x+cw,y+ch))
def save(im,f,tope=None):
    q=78
    while True:
        im.save(f,'WEBP',quality=q,method=6)
        if not tope or os.path.getsize(f)<=tope or q<=56: return
        q-=4
def hoja(sl,suf,W,H,N,out,d):
    im=Image.new('RGB',(N*W,-(-len(sl)//N)*(H+14)),'white'); dr=ImageDraw.Draw(im)
    for i,s in enumerate(sl):
        x,y=i%N*W,i//N*(H+14); im.paste(Image.open(f'{d}/{s}{suf}').convert('RGB').resize((W-4,H-2)),(x,y+12)); dr.text((x+2,y),s,fill='red')
    im.save(out,quality=85)
def main(o,d,pre,prueba):
    os.makedirs(d,exist_ok=True); ok=[]
    for s,(i,_,cx,cy,tx,ty) in S.items():
        f=f'{o}/{s}.jpg'
        if not os.path.exists(f): print('FALTA',s,i); continue
        im=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
        if im.width<1920 and not prueba: print('PEQUENA',s,im.size); continue
        t=crop(im,1.6,tx,ty)
        for w,h in CARD: save(t.resize((w,h),Image.LANCZOS),f'{d}/{s}-{w}.webp')
        c=crop(im,2.4,cx,cy)
        for w,h in CAB: save(c.resize((w,h),Image.LANCZOS),f'{d}/{s}-cab-{w}.webp',250000 if w==1920 else None)
        ok.append(s); print('OK',s,im.size,os.path.getsize(f'{d}/{s}-cab-1920.webp')//1000,'KB')
    if ok:
        hoja(ok,'-800.webp',320,200,5,pre+'tarjetas.jpg',d); hoja(ok,'-cab-1280.webp',600,250,3,pre+'cabeceras.jpg',d)
    print(len(ok),'de',len(S))
if __name__=='__main__': main(*sys.argv[1:4],'--prueba' in sys.argv)
