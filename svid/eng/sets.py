"""Декорации. Каждая функция → dict(m=сетка, L=лампы, env=…, glow=[…]). Текстуры регистрируются один раз."""
import numpy as np
from mesh import *
from gl import Light
import tex as X
inner_=inner
NIGHT=dict(amb0=hx("#33445f"),amb1=hx("#141b29"),fogc=hx("#070b14"),fogk=.045,ex=1.15,bl=.55,vg=.80,gr=.010,sat=1.05,tint=(.94,1.0,1.08),faceglow=.62,bth=.8)
WARM=dict(NIGHT,amb0=hx("#4a3a33"),amb1=hx("#1c1412"),fogc=hx("#0d0807"),tint=(1.06,.99,.92),fogk=.03)
def E(b=NIGHT,**k):return dict(b,**k)
class Tx:
    """текстуры по именам, создаются по требованию"""
    F=dict(floor=lambda:X.tiles("#5d6b73",4,1),floorn=lambda:X.tiles("#46535c",4,21,g=(3,8)),gtile=lambda:X.tiles("#2f5a5c",4,2,g=(2,6),speck=80),btile=lambda:X.tiles("#5f8f8c",4,3),plast=lambda:X.plaster("#ffffff",4,.10),wood=lambda:X.wood("#7a4a33",5,3),woodl=lambda:X.wood("#b98a55",6,0),
      doorw=lambda:X.wood("#6e412e",7,0,.30),rug=lambda:X.rug("#7d4b34","#5d3325"),rugy=lambda:X.rug("#8d6a34","#6b4c22"),parq=lambda:X.boards("#8a5a38",6,8),wallp=lambda:X.stripes("#7b5a48","#6e4f40",9,9),corr=lambda:X.corrug("#8d99a6",9),asph=lambda:X.asphalt(),win=lambda:X.windows(9,.10),win2=lambda:X.windows(19,.16),
      roof=lambda:X.plaster("#39424e",10,.18,160),brick=lambda:X.tiles("#5a4238",8,11,grout="#1a1312",g=(1,3),speck=90),pinkw=lambda:X.stripes("#8f6f86","#836479",8,12),metal=lambda:X.plaster("#7c8794",13,.08,30))
    def __init__(s,r):s.r=r;s.i={}
    def __call__(s,n,im=None):
        if n not in s.i:s.i[n]=s.r.tex(n,s.F[n]() if im is None else im)
        return s.i[n]
    def digits(s,t,**k):
        n="d_"+t+"_".join(map(str,k.values()));return s(n,X.seg7(t,**k))
    def label(s,t,**k):
        n="l_"+str(t)+str(sorted(k.items()));return s(n,X.text(t,**k))
def door(tx,w=.95,h=2.05,num=None,frame_="#1b2230",col="#ffffff",knob=1,peep=1,t="wood",lock=1,leaf=1,fr=1,handle=0.):
    """дверь лицом в +Z, низ в y=0"""
    P=[box(.10,h+.12,.10,frame_,-w/2-.05,h/2+.03,.01),box(.10,h+.12,.10,frame_,w/2+.05,h/2+.03,.01),box(w+.2,.12,.10,frame_,0,h+.06,.01)] if fr else []
    if not leaf:return join(P)
    P.append(box(w,h,.05,col,0,h/2,0,tex=tx(t),uvs=1.))
    for y in (.30,.62):P.append(box(w*.98,.012,.008,"#3b2018",0,h*y,.027))
    if num:P+=[box(.34,.17,.02,"#12151b",0,h*.74,.032),plane(.30,.14,tex=tx.digits(num,w=512,h=512,col="#efe2b4",bg="#12151b",th=.07,sc=.50)).at(0,h*.74,.0435)]
    if peep:P+=[cyl(.022,.022,.02,10,"#c79a4a").rot(x=90).at(0,h*.70 if not num else h*.86,.03),cyl(.013,.013,.024,8,"#0a0a0d").rot(x=90).at(0,h*.70 if not num else h*.86,.03)]
    if knob:P+=[box(.09,.24,.02,"#c3a15c",-w*.38 if knob>0 else w*.38,h*.47,.035),box(.19,.032,.035,"#e2c27a",.07 if knob>0 else -.07,0,0,spec=.3).rot(z=-handle if knob>0 else handle).at(-w*.38 if knob>0 else w*.38,h*.485,.075),box(.022,.045,.006,"#17120c",-w*.38 if knob>0 else w*.38,h*.435,.047)]
    return join(P)
def tube_lamp(w=.9,col="#e8f4e6",e=3.2,wd=.09):return join([box(w,.05,wd,col,em=e),box(w+.05,.03,wd*.8,"#2a3340",0,.035,0)])
def rail(p0,p1,n,h=.92,wood="#8a5b3a",post="#2b323d",grid=5):
    """перила: стойки, поручень, сетка"""
    p0,p1=np.array(p0,float),np.array(p1,float);P=[]
    for i in range(n+1):q=p0+(p1-p0)*i/n;P.append(box(.03,h,.03,post).at(*(q+[0,h/2,0])))
    up=np.array([0,h,0]);d=(p1-p0)/np.linalg.norm(p1-p0);L=np.linalg.norm(p1-p0);P.append(box(.07,L+.1,.055,wood).tf(frame((p0+p1)/2+up,d,(0,1,0))))
    for k in range(1,grid):q=np.array([0,h*k/grid,0]);P.append(box(.010,L,.010,post).tf(frame((p0+p1)/2+q,d,(0,1,0))))
    m=int(L/.16)
    for i in range(m):q=p0+(p1-p0)*(i+.5)/m;P.append(box(.009,h*.94,.009,post).at(*(q+[0,h/2,0])))
    return join(P)
def plate8(tx,t="8"):return join([box(.52,.72,.025,"#25405f"),plane(.46,.66,tex=tx.digits(t,w=512,h=512,col="#e9d68f",bg="#25405f",th=.075,sc=.66)).at(0,0,.0135)]+[box(.03,.03,.01,"#7f93ad",x*.22,y*.32,.016) for x in (-1,1) for y in (-1,1)])
def sensor(tape=True):
    P=[cyl(.012,.012,.55,6,"#5a6a80").at(0,.10,0),box(.20,.10,.16,"#cfd6e2",0,.06,0),ball(.075,.055,.075,8,5,"#eaf2ff",em=.6).at(0,.005,.0),box(.025,.018,.02,"#ff4a2a",0,.115,.075,em=3.)]
    if tape:
        for a in (28,-28):P.append(join([box(.36,.045,.006,"#0c1018",0,0,.092),box(.36,.045,.006,"#0c1018",0,0,-.092),box(.012,.045,.18,"#0c1018",.178,0,0),box(.012,.045,.18,"#0c1018",-.178,0,0)]).rot(z=a).at(0,.03,0))
    return join(P)
# ---------- лестница восьмого этажа
def stairs(tx,num="8",tape=True,lampdn=1):
    P=[];W=2.0;P.append(box(2*W,.12,3.0,cy=-.06,cz=1.1,tex=tx("floorn"),uvs=.55))
    r,d,n=.17,.30,9;c="#7d8894"
    for i in range(n):P+=[box(3.2,r,d+.02,"#69747f",0,r*(i+.5),-.4-d*(i+.5),tex=tx("plast"),uvs=.4),box(3.2,.022,.05,"#aab4bd",0,r*(i+1),-.4-d*i-.0)]
    top=r*n;zt=-.4-d*n;P+=[box(2*W,.1,1.6,"#69747f",0,top-.05,zt-.8,tex=tx("floorn"),uvs=.55),box(2*W,1.35,.1,cy=top+.675,cz=zt-1.6,tex=tx("gtile"),uvs=.62),box(2*W,2.4,.1,"#33486a",0,top+2.55,zt-1.62,tex=tx("plast"),uvs=.3),box(2*W,.05,.06,"#8794a6",0,top+1.37,zt-1.55),plate8(tx,num).at(.55,top+.78,zt-1.52)]
    for x in (-1,1):
        P+=[box(.1,6.5,14.6,"#33486a",x*(W+.05),1.2,2.4,tex=tx("plast"),uvs=.25),box(.04,1.15,3.0,x*0,x*(W-.0),.575,1.1,tex=tx("gtile"),uvs=.62) if 0 else box(.05,1.15,3.0,"#ffffff",x*(W-.01),.575,1.1,tex=tx("gtile"),uvs=.62),box(.07,.045,3.0,"#8794a6",x*(W-.02),1.17,1.1)]
        P.append(rail((x*1.62,.0,-.42),(x*1.62,top,zt),9))
        P.append(box(.40,.05,.05,"#5a6a80",x*1.82,.5,-.4))
    r2,d2,m=.16,.28,18;z0=2.6
    for i in range(m):P+=[box(3.2,r2,d2+.02,"#6b7580",0,-r2*(i+.5)-.0,z0+d2*(i+.5),tex=tx("plast"),uvs=.4),box(3.2,.020,.045,"#aeb7bf",0,-r2*i-.01,z0+d2*i+.02)]
    yb,zb=-r2*m,z0+d2*m
    for x in (-1,1):P.append(rail((x*1.62,0,z0),(x*1.62,yb,zb),16))
    P+=[box(2*W,.1,2.2,"#69747f",0,yb-.05,zb+1.1,tex=tx("floorn"),uvs=.55),box(2*W,4.4,.1,"#33486a",0,yb+2.2,zb+2.2,tex=tx("plast"),uvs=.3),box(1.15,2.0,.06,"#1e2b40",0,yb+1.5,zb+2.12)]+[box(.50,1.86,.03,"#6f93bf",x*.27,yb+1.5,zb+2.08,em=.75) for x in (-1,1)]
    P+=[box(2*W,.1,3.4,"#1b2433",0,3.1,1.0),box(2*W,.1,7.6,"#1b2433",0,0,0).rot(x=30).at(0,1.35,5.9),box(2*W,.1,4.6,"#1b2433",0,0,0).rot(x=30).at(0,4.05,-2.2)]
    P+=[box(1.0,.05,.34,"#c4d8f2",0,3.02,1.1,em=.9)]+[box(1.0,.05,.34,"#c4d8f2",em=1.5).rot(x=30).at(0,1.35-(z-5.9)*np.tan(np.radians(30))-.09,z) for z in (4.0,6.0,8.0)]
    lamps=[(0,2.9,1.1)]
    return dict(m=inner(join(P),(0,1.4,1.2)),lamps=lamps,tex=tx,env=E(),top=top)
def step(z):
    """высота ступеньки вниз по z и вверх"""
    if z>2.6:return -.16*int(np.floor((z-2.6)/.28)+1) if z<2.6+.28*18 else -2.88
    if z<-.4:return .17*min(9,int(np.floor((-.4-z)/.30)+1))
    return 0.
def wall8(tx,num="8",tape=True,lit=0):
    P=[box(5 if not lit else 8,1.62,.1,cy=.81,cz=-.05,tex=tx("btile" if lit else "gtile"),uvs=.62),box(5 if not lit else 8,.05,.10 if not lit else .02,"#8794a6" if not lit else "#c9d2d8",0,1.64,.0),box(5 if not lit else 8,2.6,.1,"#2f4a58" if not lit else "#a9b8bd",0,2.95,-.05,tex=tx("plast"),uvs=.3),box(5 if not lit else 8,.40,.55,"#59636e",0,.20,.27,tex=tx("plast"),uvs=.4),box(5 if not lit else 8,.022,.05,"#aab4bd",0,.40,.53),box(5 if not lit else 8,.1,4,cy=-.05,cz=2.3,tex=tx("floorn"),uvs=.55),plate8(tx,num).at(.92 if not lit else -2.0,1.20,.02),box(5 if not lit else 8,.05,.05,"#4d5a6a",0,3.3,.02)]
    return dict(m=join(P),env=E(),sensor=(0.0,2.22,.45))
# ---------- лифт: площадка и кабина
def lift(tx,num="9",wall="#36585e",inner="#c08a4a"):
    ow,oh=1.24,2.12;W=2.5;P=[box(6,.1,5.5,cy=-.05,cz=2.75,tex=tx("floor"),uvs=.55)]
    for x in (-1,1):P.append(box(W-ow/2,3.4,.12,wall,x*(ow/2+(W-ow/2)/2),1.7,-.06,tex=tx("plast"),uvs=.3))
    P+=[box(ow,3.4-oh,.12,wall,0,oh+(3.4-oh)/2,-.06,tex=tx("plast"),uvs=.3),box(.14,oh+.14,.20,"#1b2230",-ow/2-.05,oh/2+.05,.0),box(.14,oh+.14,.20,"#1b2230",ow/2+.05,oh/2+.05,.0),box(ow+.24,.14,.20,"#1b2230",0,oh+.07,.0)]
    P+=[box(.60,.30,.05,"#101318",0,2.52,.03),plane(.54,.26,tex=tx.digits(num,w=512,h=246,col="#ff4430",bg="#0c0a0d",th=.075,sc=.68) if 0 else tx("ld_"+num,X.seg7(num,512,512,"#ff4430","#0c0a0d",.07,.60)),em=2.2).at(0,2.52,.058),box(.20,.46,.04,"#26303c",-1.05,1.20,.02),box(.10,.10,.03,"#ffa23c",-1.05,1.26,.045,em=2.),box(.10,.10,.03,"#40372c",-1.05,1.12,.045)]
    for x in (-1,1):P+=[box(.12,3.4,5.5,wall,x*W,1.7,2.75,tex=tx("plast"),uvs=.3)]
    P.append(box(6,.1,5.5,"#0e141d",0,3.4,2.75))
    c=cabin(tx,inner);return dict(m=globals()['inner_'](join(P),(0,1.6,2.0)),cab=c,env=E(),ow=ow,oh=oh)
def cabin(tx,inner="#c08a4a",lamp=3.,rail=1,lampbox=1):
    """внутренность кабины: дверной проём в z=0, вглубь до −1.7"""
    w,h,d=1.5,2.35,1.7;P=[box(w,.08,d,"#6b6f76",0,-.04,-d/2-.05,tex=tx("floor"),uvs=.9),box(.06,h,d,inner,-w/2,h/2,-d/2-.05,tex=tx("plast"),uvs=.4),box(.06,h,d,inner,w/2,h/2,-d/2-.05,tex=tx("plast"),uvs=.4),box(w,h,.06,inner,0,h/2,-d-.05,tex=tx("plast"),uvs=.4),box(w,.06,d,"#d8c39a",0,h,-d/2-.05)]
    if rail:P+=[box(w*.92,.05,.05,"#e7e2d2",0,.98,-d+.03,spec=.3),box(.05,.05,d*.86,"#e7e2d2",-w/2+.07,.98,-d/2-.05,spec=.3),box(.05,.05,d*.86,"#e7e2d2",w/2-.07,.98,-d/2-.05,spec=.3)]
    for y in (.72,1.5):P.append(box(w*.96,.012,.012,"#7d5629",0,y,-d+.01))
    
    if lampbox:P.append(box(.80,.05,.30,"#fff1cc",0,h-.05,-d/2-.05,em=lamp))
    return inner_(join(P),(0,1.2,-.9))
def panel(tx,lit=("5",),k=9,dark=False):
    """пульт в кабине крупно: кнопки 3×3, вызов, динамик"""
    P=[box(1.15,2.0,.04,"#8c949d" if not dark else "#59626d",0,0,-.02,tex=tx("metal"),uvs=.8)]
    for i in range(9):
        t=str(i+1);x,y=(i%3-1)*.30,(i//3-1)*.29+.18;on=t in lit;P+=[box(.235,.235,.02,"#14181f",x,y,.005),box(.205,.205,.03,"#ff3524" if on else "#a9b1ba",x,y,.012,em=1.6 if on else 0),plane(.18,.18,tex=tx("pb_"+t+str(on),X.seg7(t,512,512,"#ffe9c4" if on else "#232932","#ff3524" if on else "#a9b1ba",.07,.62)),em=1.7 if on else 0).at(x,y,.029)]
    P+=[box(.235,.235,.02,"#14181f",-.30,-.47,.005),box(.205,.205,.03,"#e6b332",-.30,-.47,.012),box(.10,.03,.02,"#2a2412",-.30,-.47,.03),box(.03,.10,.02,"#2a2412",-.30,-.47,.03)]
    for i in range(6):P.append(box(.42,.014,.01,"#1a1f27",.14,-.38-.032*i,.004))
    return dict(m=join(P),env=E())
def liftdoor(tx,s=1):return box(.625,2.12,.05,"#ffffff",0,1.06,0,tex=tx("corr"),uvs=1.).at(0,0,0)
# ---------- площадка с дверью
def landing(tx,num="24",lamp=1,low="#1d4a45",up="#3b4a5a",keys=False,opn=None):
    P=[box(7,.1,5,cy=-.05,cz=2.5,tex=tx("floor"),uvs=.55),box(7,1.25,.1,low,0,.625,-.05,tex=tx("plast"),uvs=.3),box(7,.035,.04,"#8a8a6a",0,1.26,.01),box(7,2.2,.1,up,0,2.36,-.05,tex=tx("plast"),uvs=.3),box(7,.1,5,"#0c1119",0,3.4,2.5)]
    if opn is None:P.append(door(tx,num=num).at(0,0,.03))
    else:P+=[door(tx,leaf=0).at(0,0,.03),box(.95,2.05,.012,"#04060a",0,1.025,.006)]
    P+=[tube_lamp(1.1).at(-.1,2.88,.10)]
    for x in (-1.75,-1.62):P+=[cyl(.05,.05,3.4,7,"#4b5561").at(x,0,.12)]+[box(.13,.05,.15,"#77808a",x,y,.10) for y in (.5,1.4,2.3)]
    for x in (-1,1):P.append(box(.1,3.4,5,up,x*3.0,1.7,2.5,tex=tx("plast"),uvs=.3))
    P.append(box(.50,.62,.03,"#2f3c4a",1.55,1.75,.02));P+=[box(.42,.012,.01,"#9fb0c0",1.55,1.95-.07*i,.04) for i in range(5)]
    return dict(m=inner_(join(P),(0,1.6,1.6)),env=E())
def keyring(n=3):
    """связка: ключ торчит из замка вдоль −Z, остальные висят"""
    P=[box(.012,.010,.05,"#c9ced6",0,0,-.02,spec=.5),cyl(.022,.022,.006,10,"#c9ced6",spec=.5).rot(x=90).at(0,0,.018),tube([(.022*np.sin(a),-.030+.022*np.cos(a),.022) for a in np.linspace(0,2*PI,13)],.0022,5,"#aab0ba")]
    for i in range(n):P.append(join([box(.010,.052,.004,["#d8b35a","#c9ced6","#b0763f"][i%3],0,-.052,0),cyl(.017,.017,.005,9,["#d8b35a","#c9ced6","#b0763f"][i%3]).rot(x=90).at(0,-.012,.002)]).rot(z=(i-1)*24).at(0,-.045,.024))
    P.append(join([box(.032,.045,.007,"#7c2440",0,-.05,0),box(.012,.012,.009,"#e8bf3a",0,-.05,.001)]).rot(z=10).at(0,-.052,.030));return join(P)
# ---------- тёплая комната: воспоминание
def home(tx):
    P=[box(6,.1,5,cy=-.05,cz=1.5,tex=tx("parq"),uvs=.5),box(6,3.2,.1,"#d9b48c",0,1.6,-1.0,tex=tx("wallp"),uvs=.35),box(6,.10,.05,"#4a2f22",0,.05,-.93),box(6,.1,5,"#5b4638",0,3.1,1.5)]
    for x in (-1,1):P.append(box(.1,3.2,5,"#d9b48c",x*2.8,1.6,1.5,tex=tx("wallp"),uvs=.35))
    P+=[box(1.5,1.35,.06,"#0c1420",-1.35,1.75,-.93),plane(1.4,1.25,tex=tx("win2"),uvs=.45,col="#8fb0e0").at(-1.35,1.75,-.895),box(1.6,.07,.10,"#e8dcc4",-1.35,1.05,-.90),box(1.6,.07,.10,"#e8dcc4",-1.35,2.44,-.90),box(.07,1.45,.10,"#e8dcc4",-2.12,1.75,-.90),box(.07,1.45,.10,"#e8dcc4",-.58,1.75,-.90),box(.05,1.4,.08,"#e8dcc4",-1.35,1.75,-.90)]
    P+=[box(1.0,.05,.5,"#7a4a2c",1.45,.74,-.55,tex=tx("wood")),box(.05,.72,.05,"#5a3420",1.0,.36,-.35),box(.05,.72,.05,"#5a3420",1.9,.36,-.35),cyl(.09,.07,.20,8,"#c65a3a").at(1.75,.77,-.6),cyl(.02,.02,.26,6,"#c9a86a").at(1.25,.77,-.6),cyl(.17,.10,.20,10,"#ffdf9c",em=2.2).at(1.25,1.02,-.6),box(.5,.36,.02,"#2c3a52",1.35,1.75,-.93),box(.42,.28,.02,"#9ab7c9",1.35,1.75,-.92)]
    return dict(m=inner(join(P),(0,1.5,1.5)),env=E(WARM,ex=1.2,vg=.6))
# ---------- фасад: лестничные окна
FH=2.8
def facade(tx,n=9):
    P=[box(16,n*FH+4,.2,"#2a3a52",0,(n*FH)/2,-1.4,tex=tx("plast"),uvs=.12)];r=np.random.RandomState(4)
    for i in range(n):
        y=i*FH;P+=[box(16,.10,.12,"#0b111c",0,y,-.05),box(6.7,FH,.2,"#24344b",-1.6-3.35,y+FH/2,-.1,tex=tx("plast"),uvs=.2),box(6.7,FH,.2,"#24344b",1.6+3.35,y+FH/2,-.1,tex=tx("plast"),uvs=.2),box(3.2,.45,.2,"#1e2c41",0,y+.22,-.1),box(3.2,.32,.2,"#1e2c41",0,y+FH-.16,-.1)]
        for x in (-1,1):P.append(box(.14,FH,.24,"#31455f",x*1.55,y+FH/2,0))
        P+=[box(3.0,.06,.06,"#0f1724",0,y+1.45,.0),box(.05,2.0,.06,"#0f1724",-.75,y+1.45,.0),box(.05,2.0,.06,"#0f1724",.75,y+1.45,.0)]
        P.append(box(3.0,2.05,.04,"#131d2d",0,y+1.45,-1.25));P.append(box(.9,.05,.04,"#33425a",.25,y+2.15,-1.2))
        P.append(plane(.42,.58,tex=tx("fd"+str(i+1),X.seg7(str(i+1),512,512,"#8ea0b8","#131d2d",.07,.66))).at(-.95,y+1.75,-1.2))
        for x in (-5.6,-3.3,3.3,5.6):
            on=r.rand()<.24;P+=[box(1.25,1.45,.05,"#e09a42" if on else "#0c131f",x,y+1.5,.01,em=.85 if on else 0),box(.05,1.45,.07,"#1a2638",x,y+1.5,.03),box(1.35,.06,.10,"#3a4d68",x,y+.76,.04)]
    return dict(m=join(P),env=E(rain=.40,fogk=.028,vg=.7))
def facade_lit(tx,i):
    """горящее окно лестницы этажа i (с 1), задник в z=−1.18"""
    y=0;P=[box(2.9,2.0,.02,"#e8b45e",0,y+1.45,-1.18,em=1.05),box(2.9,.5,.02,"#c98f3f",0,y+.70,-1.165,em=.85),box(.95,.07,.05,"#fff6d8",.30,y+2.2,-1.12,em=2.6),box(.52,.68,.03,"#2a2016",-.95,y+1.72,-1.15),plane(.40,.56,tex=tx("fl"+str(i),X.seg7(str(i),512,512,"#ffe7a6","#2a2016",.08,.66)),em=1.1).at(-.95,y+1.72,-1.13)]
    a,b=np.array([-1.45,.95,-1.0]),np.array([1.45,.55,-1.0]);d=(b-a)/np.linalg.norm(b-a);P.append(box(.05,np.linalg.norm(b-a),.05,"#4a3420").tf(frame((a+b)/2+[0,.35,0],d,(0,1,0))))
    for k in range(9):q=a+(b-a)*(k+.5)/9;P.append(box(.03,.9,.03,"#4a3420").at(*(q+[0,-.1,0])))
    return join(P)
# ---------- окно изнутри: ливень
def rainwin(tx):
    P=[box(6,1.0,.2,"#2f4a58",0,.5,0,tex=tx("plast"),uvs=.3),box(6,2.0,.2,"#2f4a58",0,4.0,0,tex=tx("plast"),uvs=.3)]
    for x in (-1,1):P.append(box(2.2,2.2,.2,"#2f4a58",x*2.0,2.0,0,tex=tx("plast"),uvs=.3))
    P+=[box(2.0,.08,.34,"#c9d2d8",0,.98,.10),box(.07,2.1,.12,"#c9d2d8",-.93,2.0,.05),box(.07,2.1,.12,"#c9d2d8",.93,2.0,.05),box(.08,2.1,.10,"#c9d2d8",0,2.0,.05),box(1.9,.07,.12,"#c9d2d8",0,3.02,.05),plane(22,22,tex=tx("win2"),uvs=.085,col="#cfe0ff",em=1.).at(0,3,-14)]
    r=np.random.RandomState(6)
    for i in range(70):x,y=r.uniform(-.88,.88),r.uniform(1.05,2.95);l=r.uniform(.012,.05);P.append(box(.008,l,.004,"#a9c6ea",x,y,.0,em=.5))
    return dict(m=join(P),env=E(rain=.75,fogk=.02))

def cabset(tx,**k):return dict(m=cabin(tx,**k),env=E())
# ---------- квартира 24
def bed(tx,cover="#d85f8c",pillow="#f3e7ee",frame_="#8a5a3c",w=1.0,l=1.9):
    """изголовье у z=0, лежит вдоль +Z"""
    P=[box(w+.08,.55,.07,frame_,0,.45,0,tex=tx("wood")),box(w+.08,.16,l,frame_,0,.26,l/2,tex=tx("wood")),box(w,.16,l-.04,"#e9e2d6",0,.40,l/2),box(w+.06,.14,l*.68,cover,0,.46,l*.66),box(w+.04,.05,.18,"#ffffff",0,.525,l*.36),loft([ring_rect(w*.62,.34,.08,.48,0,.24),ring_rect(w*.66,.38,.10,.55,0,.24),ring_rect(w*.52,.28,.08,.62,0,.24)],pillow)]
    for x in (-1,1):P.append(box(.07,.20,.07,frame_,x*(w/2),.10,l-.05))
    return join(P)
def cloth(col,seed=0,s=.34,fl=False):
    """смятая куртка на полу"""
    r=np.random.RandomState(seed);P=[]
    for i in range(3):a=r.rand(9)*.35+.75;q=np.linspace(0,2*PI,10)[:-1];h=.05+.035*i;P.append(loft([np.c_[s*(1-.2*i)*a*np.cos(-q),np.full(9,.0+.035*i),s*.8*(1-.2*i)*a*np.sin(-q)],np.c_[s*(.72-.2*i)*a*np.cos(-q),np.full(9,h),s*.6*(1-.2*i)*a*np.sin(-q)]],col).jit(.16,seed+i).at(r.uniform(-.05,.05),0,r.uniform(-.05,.05)))
    P.append(loft([ring_ell(.05,.04,-.18,7),ring_ell(.07,.05,.0,7),ring_ell(.05,.04,.10,7)],col).jit(.1,seed).rot(x=90,z=r.uniform(-50,50)).at(s*.8,.05,.1));return join(P)
def teddy(col="#b07a4a"):
    P=[ball(.12,.13,.10,8,6,col).at(0,.13,0),ball(.095,.09,.085,8,6,col).at(0,.31,.01),ball(.04,.032,.03,7,4,"#e8c9a0").at(0,.285,.085),ball(.012,col="#20140c",nu=6,nv=4).at(0,.30,.115)]
    for q in (-1,1):P+=[ball(.035,col=col,nu=7,nv=4).at(.075*q,.385,0),ball(.012,col="#20140c",nu=6,nv=4).at(.035*q,.335,.083),ball(.042,.075,.042,7,5,col).rot(z=40*q).at(.13*q,.17,.02),ball(.05,.05,.08,7,5,col).at(.075*q,.045,.09)]
    return join(P).jit(.06,3)
def room(tx,kind="masha"):
    c=dict(masha=("pinkw","#c98fb4","#d85f8c"),papa=("wallp","#8e8478","#4a6a8c"),vasya=("plast","#4d6a86","#3f8a5e"))[kind];P=[box(5,.1,4.6,cy=-.05,cz=1.8,tex=tx("parq"),uvs=.5),box(5,3,.1,c[1],0,1.5,-.55,tex=tx(c[0]),uvs=.4),box(5,.10,.05,"#e8e0d4",0,.05,-.48),box(5,.1,4.6,"#141a24",0,3.0,1.8)]
    for x in (-1,1):P.append(box(.1,3,4.6,c[1],x*2.4,1.5,1.8,tex=tx(c[0]),uvs=.4))
    if kind!="masha":
        P.append(bed(tx,c[2]).at(-1.1,0,-.42));P+=[box(1.3,.05,.55,"#7a4a2c",1.1,.74,-.18,tex=tx("wood")),box(.05,.74,.5,"#5a3420",.50,.37,-.18),box(.05,.74,.5,"#5a3420",1.70,.37,-.18),cyl(.10,.07,.02,10,"#2c3442").at(1.45,.765,-.2),cyl(.012,.012,.30,6,"#2c3442").at(1.45,.77,-.2),cyl(.11,.05,.12,10,"#c94f3a" if kind=="papa" else "#3b86c8").at(1.45,1.05,-.2),box(.55,.75,.02,"#20293a",.2,1.85,-.485),box(.48,.68,.02,"#8fb0c4" if kind=="papa" else "#d8a63a",.2,1.85,-.478)]
        for i in range(6):P.append(box(.045,.20+.02*(i%3),.15,["#8c3b3b","#3b5f8c","#c9a24a","#3f7a56"][i%4],.72+i*.052,.87,-.22))
        if kind=="vasya":P+=[ball(.12,col="#e07b2f",nu=10,nv=6).at(1.85,.12,.7),box(.36,.24,.03,"#141a26",1.05,.93,-.25),box(.32,.20,.01,"#2f5fa0",1.05,.93,-.232,em=.25)]
        return dict(m=inner(join(P),(0,1.4,1.6)),env=E())
    P.append(bed(tx,c[2]).rot(y=9).at(-1.35,0,-.40));P.append(box(.95,.05,.7,"#f3e7ee",0,0,0).rot(x=8,z=-24,y=20).at(-.75,.50,.95))
    # шкаф: дверцы настежь, вешалки, ящики вытащены
    w="#cfd6da";P+=[box(1.15,2.0,.04,w,1.25,1.0,-.46),box(.04,2.0,.5,w,.68,1.0,-.23),box(.04,2.0,.5,w,1.82,1.0,-.23),box(1.18,.04,.52,w,1.25,2.0,-.23),box(1.15,.04,.5,w,1.25,.52,-.23),box(1.06,.02,.02,"#8a919c",1.25,1.82,-.22)]
    P+=[box(.57,1.45,.03,"#dfe5e8",.285,0,0).rot(y=-118).at(1.82,1.26,.02),box(.57,1.45,.03,"#dfe5e8",-.285,0,0).rot(y=104).at(.68,1.26,.02)]
    for i,x in enumerate((.86,1.02,1.2,1.42,1.6)):P+=[tube([(x-.13,1.70,-.22),(x,1.79,-.22),(x+.13,1.70,-.22),(x-.13,1.70,-.22)],.006,5,"#c9b48a")]+([box(.24,.55,.05,["#5fa8c9","#e3b021","#8c5fb8"][i%3],x,1.42,-.22).rot()] if i in(1,) else [])
    for i in range(2):P.append(join([box(.52,.17,.40,"#dfe5e8",0,0,0),box(.46,.10,.34,"#3a4150",0,.05,.0),box(.09,.02,.03,"#8a919c",0,0,.21)]).rot(x=10*i,z=6*i).at(1.0+.5*i,.34-.17*i,.18+.16*i))
    cols=["#5fa8c9","#d8574a","#7bb661","#e0a23a","#8c5fb8","#3f73c4"]
    for i,(x,z) in enumerate([(.35,.55),(.95,.95),(-.25,1.15),(.55,1.55),(1.55,1.25),(-.75,1.75)]):P.append(cloth(cols[i],i+2).rot(y=i*47).at(x,0,z))
    P.append(teddy().rot(x=-72,y=30).at(.05,.10,.85));P.append(teddy("#8fa3b8").rot(z=80).at(-.35,.12,2.0))
    r=np.random.RandomState(8)
    for i in range(12):P.append(box(.085,.085,.085,["#e0574a","#4aa0e0","#f2c14e","#62b56b"][i%4]).rot(y=r.uniform(0,90)).at(r.uniform(-1.0,1.7),.043,r.uniform(.3,2.4)))
    for i in range(6):P.append(join([box(.22,.03,.30,["#c94f6a","#3b86c8","#f2c14e"][i%3]),box(.20,.034,.29,"#f6f0e2",.012,0,0)]).rot(y=r.uniform(0,180)).at(r.uniform(-1.2,1.8),.018,r.uniform(.4,2.3)))
    P+=[box(.50,.62,.02,"#f6f0e2",-.35,1.75,-.485),ball(.14,.14,.01,10,6,"#f2c14e").at(-.35,1.82,-.47),box(.34,.03,.01,"#62b56b",-.35,1.56,-.47),box(.42,.52,.02,"#dfeefa",.20,1.62,-.485),box(.16,.16,.01,"#d8574a",.20,1.58,-.47),box(.06,.20,.01,"#8a5a3c",.32,1.60,-.47)]
    return dict(m=inner(join(P),(0,1.4,1.6)),env=E())
def button(col="#e8bf3a"):return join([cyl(.030,.030,.006,14,col,spec=1.),cyl(.026,.022,.005,14,col,spec=1.).at(0,.006,0)]+[cyl(.0045,.0045,.002,7,"#4a3510").at(x*.008,.0112,z*.008) for x in (-1,1) for z in (-1,1)])
MZ=0. # плоскость зеркала
def hall24(tx,mw=.92,mh=1.72,my=1.18):
    """прихожая: зеркало в стене z=0 (дыра, за ней отражение), сзади входная дверь и шкаф"""
    c="#7f8fa0";P=[box(3.4,.1,4.2,cy=-.05,cz=2.1,tex=tx("parq"),uvs=.5),box(3.4,.1,4.2,"#12171f",0,2.9,2.1)];H=2.9;a=(3.4-mw)/2
    for x in (-1,1):P+=[box(a,H,.06,c,x*(mw/2+a/2),H/2,-.03,tex=tx("wallp"),uvs=.4),box(.1,H,4.2,c,x*1.7,H/2,2.1,tex=tx("wallp"),uvs=.4)]
    y0,y1=my-mh/2,my+mh/2;P+=[box(mw,y0,.06,c,0,y0/2,-.03,tex=tx("wallp"),uvs=.4),box(mw,H-y1,.06,c,0,(y1+H)/2,-.03,tex=tx("wallp"),uvs=.4)]
    f="#6a4128";P+=[box(.07,mh+.14,.07,f,-mw/2-.03,my,.02),box(.07,mh+.14,.07,f,mw/2+.03,my,.02),box(mw+.13,.07,.07,f,0,y1+.03,.02),box(mw+.13,.07,.07,f,0,y0-.03,.02)]
    P.append(box(3.4,H,.1,c,0,H/2,4.2,tex=tx("wallp"),uvs=.4));P.append(door(tx,num=None,peep=1).rot(y=180).at(.55,0,4.12))
    P+=[box(.9,2.1,.5,"#4a3324",-1.1,1.05,3.85,tex=tx("wood"),uvs=.7),box(.012,2.0,.01,"#1a100a",-1.1,1.05,3.595),box(.02,.12,.03,"#c79a4a",-1.05,1.05,3.58),box(.02,.12,.03,"#c79a4a",-1.15,1.05,3.58)]
    P+=[box(.9,.10,.03,"#6a4128",-1.62,1.75,1.3).rot() if 0 else box(.03,.10,.9,"#6a4128",-1.63,1.75,1.3)]
    for i,(z,cl) in enumerate(((1.0,"#3f4d66"),(1.35,"#5a3a44"),(1.62,"#38553f"))):P+=[box(.10,.03,.03,"#c79a4a",-1.58,1.72,z),loft([ring_rect(.10,.30,.03,.75,-1.55,z),ring_rect(.16,.28,.04,1.2,-1.55,z),ring_rect(.10,.16,.03,1.70,-1.56,z)],cl).jit(.06,i)]
    return dict(m=inner(join(P),(0,1.4,1.9),.5),env=E())
def reflect(z=0.):A=np.eye(4);A[2,2]=-1;A[2,3]=2*z;return A

def hinge(a,x=.475,z=.03):return T(x,0,z)@Ry(a)@T(-x,0,0)
# ---------- комната соседки (47): окно, стол с чаем
def flat47(tx):
    c="#a97f63";P=[box(6,.1,5,cy=-.05,cz=1.5,tex=tx("parq"),uvs=.5),box(6,3.2,.1,c,0,1.6,-1.0,tex=tx("wallp"),uvs=.35),box(6,.10,.05,"#4a2f22",0,.05,-.93),box(6,.1,5,"#3b2c24",0,3.1,1.5)]
    for x in (-1,1):P.append(box(.1,3.2,5,c,x*2.8,1.6,1.5,tex=tx("wallp"),uvs=.35))
    P+=[plane(1.7,1.5,tex=tx("win2"),uvs=.45,col="#8fb0e0",em=.8).at(-.75,1.75,-.94)]+[box(1.86,.08,.12,"#eadfc6",-.75,y,-.90) for y in (.98,2.54)]+[box(.08,1.6,.12,"#eadfc6",x,1.75,-.90) for x in (-1.64,.14)]+[box(.06,1.5,.10,"#eadfc6",-.75,1.75,-.90)]
    for x in (-1.85,.36):P.append(loft([ring_rect(.40,.10,.03,.35,x,-.86),ring_rect(.30,.12,.04,1.6,x,-.86),ring_rect(.42,.12,.03,2.72,x,-.86)],"#8c3d52").jit(.10,3))
    P+=[cyl(.52,.52,.04,14,"#7a4a2c").at(0,.70,.55),cyl(.05,.05,.70,8,"#5a3420").at(0,0,.55),cyl(.26,.30,.04,10,"#5a3420").at(0,0,.55),cyl(.53,.50,.03,14,"#e8d5c0").at(0,.735,.55)]
    P+=[cyl(.16,.12,.17,10,"#d8574a").at(-.05,.76,.45),ball(.16,.06,.16,10,4,"#d8574a").at(-.05,.93,.45),ball(.025,col="#f2c14e",nu=7,nv=4).at(-.05,1.0,.45),tube([(.09,.84,.45),(.20,.88,.45),(.26,.96,.45)],.022,6,"#d8574a"),tube([(-.20,.80,.45),(-.30,.86,.45),(-.21,.92,.45)],.014,5,"#d8574a")]
    for x,z in ((.26,.72),(-.30,.78)):P+=[cyl(.10,.10,.012,10,"#f4efe6").at(x,.765,z),cyl(.045,.055,.075,9,"#f4efe6").at(x,.775,z),cyl(.048,.048,.004,9,"#8a4a22").at(x,.842,z)]
    P+=[cyl(.24,.34,.26,10,"#f0c27a",em=1.5).at(1.0,2.35,.2),cyl(.012,.012,.6,6,"#3a2a20").at(1.0,2.6,.2),box(.9,1.7,.4,"#5e3d2a",2.2,.85,-.7,tex=tx("wood")),box(.6,.45,.02,"#e8d5c0",2.2,2.15,-.93),box(.52,.37,.02,"#c98f8f",2.2,2.15,-.92)]
    return dict(m=inner(join(P),(0,1.5,1.5)),env=E(WARM,ex=1.2,vg=.7))
# ---------- квартира 47: коридор и последняя комната
def corr47(tx,open_=0.):
    c="#7a5a44";W=1.15;P=[box(2*W,.1,8.5,cy=-.05,cz=0,tex=tx("rug"),uvs=.55),box(2*W,.1,8.5,"#2c2220",0,2.75,0)]
    for x in (-1,1):
        P+=[box(.1,2.75,8.5,c,x*(W+.05),1.375,0,tex=tx("wallp"),uvs=.4),box(.04,.12,8.5,"#4a3022",x*(W-.02),.06,0)]
        for z in (-2.4,.2,2.6):P.append(door(tx,w=.85,h=2.0,frame_="#4a3022",knob=1).rot(y=-90*x).at(x*(W-.01),0,z))
    P+=[box(2*W,2.75,.1,c,0,1.375,-4.2,tex=tx("wallp"),uvs=.4),box(2*W,2.75,.1,c,0,1.375,4.2,tex=tx("wallp"),uvs=.4),door(tx,num="47").at(0,0,-4.12)]
    for z in (-2.6,.0,2.6):P.append(box(.42,.09,.42,"#ffe2a6",0,2.68,z,em=1.7))
    P+=[box(.40,.30,.02,"#3a4f5e",-W+.02,1.6,1.35).rot() if 0 else box(.02,.36,.46,"#2f6470",W-.01,1.65,1.4),box(.02,.46,.36,"#8c6a3a",-W+.01,1.65,-1.1)]
    return dict(m=inner(join(P),(0,1.3,0)),env=E(WARM,ex=1.25,vg=.8,fogk=.05))
BD=(-1.05,-.35) # кровать в комнате 47: x, z изголовья
def bed47(tx):
    """высокая кровать: под ней можно спрятаться"""
    w,l=1.5,2.05;P=[box(w+.1,1.0,.08,"#4a3022",0,.55,0,tex=tx("wood")),box(w+.06,.10,l,"#4a3022",0,.44,l/2,tex=tx("wood")),box(w,.20,l-.05,"#d9d2c4",0,.58,l/2),box(w+.10,.18,l*.70,"#34507a",0,.63,l*.65),box(w+.08,.05,.22,"#e9eef6",0,.72,l*.33)]
    for x in (-.36,.36):P.append(loft([ring_rect(.60,.36,.08,.66,x,.26),ring_rect(.62,.40,.10,.75,x,.26),ring_rect(.46,.28,.08,.82,x,.26)],"#eef1f6"))
    for x in (-1,1):
        for z in (.08,l-.08):P.append(box(.08,.42,.08,"#3a2418",x*(w/2-.02),.21,z))
    return join(P)
def room47(tx,photos=(),bedx=1):
    """photos: [(слой,x,y,w,h,поворот)] на стене z=−.5"""
    c="#5d6f82";P=[box(5.6,.1,5,cy=-.05,cz=2.0,tex=tx("parq"),uvs=.5),box(5.6,3,.1,c,0,1.5,-.55,tex=tx("wallp"),uvs=.35),box(5.6,.10,.05,"#d8d0c0",0,.05,-.48),box(5.6,.1,5,"#10151d",0,3.0,2.0)]
    P.append(box(.1,3,5,c,-2.75,1.5,2.0,tex=tx("wallp"),uvs=.35))
    # справа — балконная дверь и окно
    P+=[box(.1,.95,1.5,c,2.75,.47,2.6,tex=tx("wallp"),uvs=.35),box(.1,3,1.3,c,2.75,1.5,.1,tex=tx("wallp"),uvs=.35),box(.1,3,1.2,c,2.75,1.5,3.95,tex=tx("wallp"),uvs=.35),box(.1,.55,2.7,c,2.75,2.75,2.05,tex=tx("wallp"),uvs=.35)]
    P+=[plane(3.6,3.2,tex=tx("win2"),uvs=.3,col="#a9c4ec",em=.75).rot(y=-90).at(4.6,1.6,2.0)]+[box(.12,2.45,.07,"#dfe5ea",2.72,1.23,z) for z in (.78,1.72)]+[box(.12,.08,.95,"#dfe5ea",2.72,2.45,1.25),box(.12,.65,.90,"#cfd6dc",2.73,.34,1.25)]+[box(.12,1.5,.07,"#dfe5ea",2.72,1.72,z) for z in (1.80,3.33)]+[box(.12,.08,1.6,"#dfe5ea",2.72,y,2.57) for y in (.97,2.45)]
    P+=[box(.10,.55,1.2,"#cfd6dc",2.62,.42,2.6)]+[box(.03,.52,.05,"#aab3bc",2.555,.42,2.1+.13*i) for i in range(9)]
    if bedx:P.append(bed47(tx).at(BD[0],0,BD[1]))
    P+=[box(.45,.5,.42,"#4a3022",.05,.25,-.22,tex=tx("wood")),cyl(.10,.13,.16,9,"#c9b48a").at(.05,.66,-.24),cyl(.02,.03,.16,7,"#7a5a3c").at(.05,.50,-.24)]
    for l,x,y,w,h,a in photos:P.append(join([box(w+.05,h+.05,.008,"#f2efe6",0,0,0),plane(w,h,tex=l).at(0,0,.0055),ball(.014,col="#d8232b",nu=7,nv=4,em=.2).at(0,h/2+.005,.012)]).rot(z=a).at(x,y,-.488))
    return dict(m=inner(join(P),(0,1.4,1.8)),env=E(fogk=.04))
def string(pts):return tube([(x,y,-.468) for x,y in pts],.004,4,"#c9202a",em=.25)
def flower(s=1.):return join([box(.024,.024,.010,"#ffffff",x*.024,y*.024,0,em=.10) for x,y in ((1,0),(-1,0),(0,1),(0,-1))]+[box(.026,.026,.014,"#d3222a",em=.10)]).scl(s)
def sdcard():
    P=[box(.11,.15,.010,"#15181f"),box(.03,.03,.012,"#15181f",.065,.045,0),box(.085,.05,.0115,"#d8574a",-.004,-.02,0),box(.06,.008,.012,"#f4f0e6",-.004,-.012,0),box(.045,.008,.012,"#f4f0e6",-.012,-.028,0)]+[box(.008,.026,.0115,"#e8bf3a",-.040+.0125*i,.055,0,spec=1.,em=.15) for i in range(7)]
    return join(P)
def school(tx):
    P=[box(14,.1,9,"#8e979c",0,-.05,3,tex=tx("asph"),uvs=.3),box(12,6,.2,"#c9a27a",0,3,-1.2,tex=tx("brick"),uvs=.4),box(1.9,2.4,.1,"#5a3a28",0,1.2,-1.06),box(.06,2.4,.12,"#2c1c14",0,1.2,-1.0),box(3.2,.55,.12,"#2c4f8c",0,3.0,-1.05),plane(3.0,.48,tex=tx.label("ШКОЛА",f="Inter-900.ttf",size=110,bg="#2c4f8c",fg="#ffffff")).at(0,3.0,-.985),box(2.6,.12,1.2,"#a9afb4",0,.0,-.5)]
    for x in (-3.6,-2.2,2.2,3.6):
        for y in (1.6,4.2):P+=[box(1.0,1.3,.08,"#e8eef2",x,y,-1.06),box(.88,1.18,.06,"#6f9ac4",x,y,-1.03,em=.2)]
    for x in (-5.,5.2):P+=[cyl(.12,.10,1.6,7,"#6b4a30").at(x,0,.6),ball(.8,.9,.8,8,5,"#4f8a4a").at(x,2.2,.6)]
    return dict(m=join(P),env=E(amb0=hx("#b9cbe0"),amb1=hx("#5c6470"),fogc=hx("#c5d3e2"),fogk=.02,ex=.95,vg=.45,tint=(1.02,1.0,.98)))
def candy():return join([loft([ring_ell(.020,.020,-.032,8),ring_ell(.030,.028,-.015,8),ring_ell(.030,.028,.015,8),ring_ell(.020,.020,.032,8)],"#d8324a").jit(.1,1),loft([ring_ell(.006,.006,.030,6),ring_ell(.034,.010,.070,6)],"#f2c14e"),loft([ring_ell(.034,.010,-.070,6),ring_ell(.006,.006,-.030,6)],"#f2c14e"),cyl(.0305,.0305,.012,8,"#f7efe0").at(0,-.006,0)]).rot(z=90)
def ticket(tx):return join([box(.17,.002,.095,"#f1e6c8"),plane(.165,.09,tex=tx.label([("ТРАМВАЙ",62),("048 345",120)],f="Inter-900.ttf",bg="#f1e6c8",fg="#8a2f2f")).rot(x=-90).at(0,.0016,0)])
def jacket(fl=True):
    y="#e3b021";o_="#c25a1c";P=[loft([ring_rect(.40,.12,.04,-.24),ring_rect(.38,.11,.04,.10),ring_rect(.36,.09,.04,.22),ring_rect(.16,.07,.03,.25)],y).jit(.06,2),loft([ring_rect(.41,.13,.04,-.27),ring_rect(.41,.13,.04,-.235)],o_),box(.016,.42,.01,"#b5531b",0,-.01,.060),cyl(.08,.07,.035,9,o_).at(0,.235,0)]
    for q in (-1,1):P.append(join([loft([ring_ell(.05,.04,-.30,8),ring_ell(.065,.05,-.10,8),ring_ell(.06,.05,.05,8)],y).jit(.06,3),cyl(.053,.053,.03,8,o_).at(0,-.32,0)]).rot(z=26*q).at(.215*q,.14,0))
    if fl:P.append(flower(1.).at(.09,.06,.062))
    return join(P)
def stitch(tx):
    """ткань крупно и кривые стежки вокруг места под цветком"""
    P=[box(1.6,2.4,.04,"#d9a61e",0,0,-.02,tex=tx("plast"),uvs=1.2)];r=np.random.RandomState(4)
    for i in range(16):a=i/16*2*PI+r.uniform(-.12,.12);R_=.215+r.uniform(-.035,.03);P.append(box(.052+r.uniform(-.012,.02),.012,.012,"#2a3352").rot(z=np.degrees(a)+90+r.uniform(-34,34)).at(R_*np.cos(a),R_*np.sin(a),.006))
    P.append(box(.06,2.4,.02,"#b5531b",-.62,0,.005));return dict(m=join(P),env=E())
def underdoor(tx):
    P=[box(4,.1,4,cy=-.05,cz=1.6,tex=tx("parq"),uvs=.5),box(4,2.6,.1,"#5d6f82",0,1.36,-.35,tex=tx("wallp"),uvs=.35),box(1.1,2.2,.05,"#4a3022",0,1.17,-.27,tex=tx("wood")),box(1.02,.050,.02,"#ffd58a",0,.045,-.262,em=3.0),box(.16,2.2,.09,"#d8d0c0",-.62,1.1,-.26),box(.16,2.2,.09,"#d8d0c0",.62,1.1,-.26)]
    return dict(m=join(P),env=E(fogk=.05))
# ---------- под кроватью
def under(tx):
    """изнутри: доски кровати над головой, край покрывала спереди, комната за ним"""
    P=[box(7,.1,9,cy=-.05,cz=2.4,tex=tx("parq"),uvs=.5)]
    for i in range(9):P.append(box(2.6,.05,.20,"#6a4a34",0,.84,-1.15+.27*i,tex=tx("wood")))
    P+=[box(2.7,.12,.07,"#4a3022",0,.79,1.10,tex=tx("wood")),box(2.7,.55,2.4,"#1a2230",0,1.19,-.05),box(2.86,.62,.05,"#34507a",0,1.03,1.16)]
    for x in (-1.25,1.25):
        for z in (-1.1,1.05):P.append(box(.09,.8,.09,"#3a2418",x,.40,z))
    P+=[box(5,1.0,.1,"#2a3542",0,.5,-1.3,tex=tx("wallp"),uvs=.35),box(7,3,.1,"#5d6f82",0,1.5,5.6,tex=tx("wallp"),uvs=.35),box(1.5,2.3,.04,"#e9b765",.45,1.15,5.53,em=.55),box(.12,2.35,.10,"#d8d0c0",-.36,1.17,5.5),box(.12,2.35,.10,"#d8d0c0",1.26,1.17,5.5)]
    r=np.random.RandomState(3)
    for i in range(16):P.append(ball(r.uniform(.012,.035),nu=6,nv=4,col="#4b5563").at(r.uniform(-1.1,1.1),.012,r.uniform(-1.,.9)))
    P+=[box(.10,.012,.03,"#d8574a").rot(y=30).at(-.75,.008,.35),ball(.05,col="#e0a23a",nu=9,nv=6).at(.85,.05,-.2)]
    return dict(m=inner(join(P),(0,.4,2.5),.9),env=E(fogk=.06))
def cat_body():
    c="#d9782e";d="#a9501c";P=[loft([ring_ell(.17,.20,0,10),ring_ell(.215,.25,.06,10),ring_ell(.20,.235,.15,10),ring_ell(.14,.17,.235,10),ring_ell(.05,.07,.27,10)],c).jit(.05,2),ball(.13,.13,.06,9,6,"#f3dcc0").at(0,.12,.185)]
    for z in (-.12,-.02,.08):P.append(tube([(.19*np.cos(a),.13+.13*np.sin(a),z) for a in np.linspace(.35,PI-.35,8)],.016,5,d))
    for q in (-1,1):P.append(ball(.05,.035,.075,7,5,"#f3dcc0").at(.085*q,.03,.23))
    return join(P)
def cat_head(lid=1.):
    c="#d9782e";d="#a9501c";P=[loft([ring_ell(.10,.08,-.095,10),ring_ell(.145,.115,-.04,10),ring_ell(.145,.115,.03,10),ring_ell(.10,.085,.09,10),ring_ell(.04,.04,.105,10)],c).jit(.05,3),ball(.062,.045,.045,8,5,"#f3dcc0").at(0,-.045,.105),ball(.016,.012,.012,6,4,"#e88a8a").at(0,-.022,.148)]
    for q in (-1,1):
        P+=[loft([ring_ell(.050,.022,0,5),ring_ell(.004,.004,.095,5)],c).rot(z=-16*q).at(.085*q,.070,0),loft([ring_ell(.028,.008,0,5),ring_ell(.003,.003,.062,5)],"#f0a9a0").rot(z=-16*q).at(.085*q,.078,.022)]
        if lid>.5:P+=[ball(.034,.036,.014,10,6,"#9dff6a",em=1.5).at(.058*q,.012,.108),ball(.009,.028,.006,7,5,"#0c1408").at(.058*q,.012,.121)]
        else:P.append(box(.060,.010,.010,"#3a1c0c",.058*q,.010,.116))
        for k in (-1,0,1):P.append(box(.13,.003,.003,"#f7efe2").rot(z=(6*k)*q).at(.115*q,-.045+.014*k,.118))
    for x in (-.035,0,.035):P.append(box(.014,.05,.01,d,x,.075,.100-abs(x)*.3))
    return join(P)
def cat_tail(k):return limb_(.030-.004*k,.028-.004*k,.13,"#d9782e" if k!=2 else "#a9501c")
def limb_(r0,r1,l,c):return loft([ring_ell(r0,r0,0,7),ring_ell(r1,r1,l,7),ring_ell(r1*.4,r1*.4,l+.02,7)],c)
# ---------- двор ночью
def umbrella():
    P=[];n=8;c=["#d6242c","#c21d26"]
    for i in range(n):
        a,b=2*PI*i/n,2*PI*(i+1)/n;f=lambda r,y,t:(r*np.sin(t),y,r*np.cos(t));m=(a+b)/2
        P+=[faces([[f(0,.42,a),f(.36,.33,a),f(.36,.33,b)],[f(.36,.33,a),f(.62,.08,a),f(.60,.12,m),f(.36,.33,b)],[f(.60,.12,m),f(.62,.08,b),f(.36,.33,b)]],c[i%2]),faces([[f(.36,.325,b),f(.36,.325,a),f(0,.41,a)],[f(.36,.325,b),f(.60,.115,m),f(.62,.075,a),f(.36,.325,a)],[f(.36,.325,b),f(.62,.075,b),f(.60,.115,m)]],"#7c1218")]
    P+=[cyl(.011,.011,.86,7,"#2a2f3a").at(0,-.40,0),cyl(.012,.006,.07,7,"#2a2f3a").at(0,.42,0),tube([(0,-.40,0),(0,-.46,.01),(0,-.49,.045),(0,-.47,.085),(0,-.43,.09)],.017,7,"#8a5a3b")];return join(P)
def bench(tx):
    P=[]
    for i in range(3):P+=[box(1.7,.035,.12,"#c9743a",0,.46,-.13+.14*i,tex=tx("woodl")),]
    for i in range(3):P.append(box(1.7,.11,.03,"#c9743a",0,.62+.14*i,-.24-.02*i,tex=tx("woodl")))
    for x in (-.7,.7):P+=[box(.07,.46,.42,"#26303d",x,.23,0),box(.07,.55,.05,"#26303d",x,.72,-.27)]
    return join(P)
def yard(tx,steps=True,umb=True,cars=False):
    P=[box(30,.1,26,"#ffffff",0,-.05,2,tex=tx("asph"),uvs=.36)]
    P+=[plane(34,22,tex=tx("win2"),uvs=.09,col="#9fb0d0",em=.55).at(0,10.6,-9),box(10,.5,.6,"#1d2836",0,.25,-8.6)]
    # подъезд
    P+=[box(3.6,5.5,.4,"#22303f",5.2,2.7,-4.6,tex=tx("plast"),uvs=.2),box(1.3,2.3,.1,"#3d2a20",5.2,1.15,-4.36,tex=tx("wood")),box(2.6,.14,1.5,"#33465c",5.2,2.75,-3.8),box(2.4,.16,1.6,"#59636e",5.2,.08,-3.7),box(.30,.12,.16,"#ffdf9c",5.2,2.60,-4.2,em=2.6),box(.5,.32,.04,"#25405f",6.2,1.7,-4.36),plane(.44,.27,tex=tx.label("2",f="Inter-900.ttf",size=300,bg="#25405f",fg="#e9d68f")).at(6.2,1.7,-4.335)]
    P+=[cyl(.07,.05,4.2,8,"#26303d").at(-1.5,0,-1.2),tube([(-1.5,4.2,-1.2),(-1.4,4.45,-1.1),(-.9,4.5,-.7)],.04,6,"#26303d"),cyl(.22,.10,.16,9,"#26303d").at(-.85,4.38,-.66),cyl(.17,.17,.03,9,"#fff0cc",em=3.).at(-.85,4.36,-.66)]
    P.append(bench(tx).rot(y=8).at(-.2,0,-1.75))
    for x,z,a,b in ((-2.4,1.2,.9,.5),(1.9,.6,.7,.4),(.4,2.6,1.1,.5),(3.4,-1.2,.8,.4),(-3.2,-1.8,.7,.45)):P.append(faces([[(x+a*np.cos(t),.004,z+b*np.sin(t)) for t in np.linspace(0,-2*PI,17)[:-1]]],"#3f5d7a",spec=1.2))
    if umb:P.append(umbrella().rot(x=68,z=24,y=0).rot(y=35).at(.10,.34,.55))
    if steps:
        A_,B_=np.array([.45,.35]),np.array([5.0,-3.0]);d=(B_-A_)/np.linalg.norm(B_-A_);n=np.array([-d[1],d[0]]);L=np.linalg.norm(B_-A_)
        for i in range(int(L/.42)):
            c=A_+d*(.25+.42*i)+n*.11*(-1)**i;y=.0045 if c[1]>-2.9 else .165;a=np.degrees(np.arctan2(d[0],d[1]));P.append(join([faces([[(.055*np.cos(t),0,.10+.075*np.sin(t)) for t in np.linspace(0,-2*PI,11)[:-1]]],"#6f9ac4",spec=2.,em=.10),faces([[(.042*np.cos(t),0,-.06+.045*np.sin(t)) for t in np.linspace(0,-2*PI,9)[:-1]]],"#6f9ac4",spec=2.,em=.10)]).rot(y=a).at(c[0],y,c[1]))
    return dict(m=join(P),env=E(rain=.45,fogk=.03,vg=.8))

# ---------- 9: шахта в разрезе, будка диспетчера
def shaft(tx,a="7",b="6"):
    """разрез дома: шахта посередине, пол верхнего этажа в y=0, нижнего — в y=−2.8; кабину ставим отдельно"""
    c="#33465c";P=[box(2.3,13,.1,"#6a5c54",0,-.5,-2.15,tex=tx("brick"),uvs=.45)]
    for x in (-1,1):
        P+=[box(.12,13,2.2,"#5a4e48",x*1.12,-.5,-1.08,tex=tx("brick"),uvs=.45),box(.05,13,.05,"#8794a6",x*.96,-.5,-.9),box(4.6,13,.1,c,x*(1.06+2.3),-.5,-.02,tex=tx("plast"),uvs=.22),box(.10,13,.16,"#8fa0b4",x*1.10,-.5,.02)]
        for y in (2.8,0,-2.8,-5.6):P+=[box(4.6,.24,.16,"#93a3b5",x*(1.06+2.3),y-.12,.05,tex=tx("plast"),uvs=.3),box(.30,.24,.5,"#93a3b5",x*1.22,y-.12,-.1)]
        for y in (2.8,0,-2.8):P+=[box(.86,.86,.03,"#1a2434",x*2.55,y+1.55,.035),box(.76,.76,.03,"#0e1622",x*2.55,y+1.55,.045),box(.04,.76,.04,"#2a3a50",x*2.55,y+1.55,.05)]
    for t,y in ((a,1.25),(b,-1.55)):P.append(plate8(tx,t).scl(.56).em(.55).at(-1.235,y,.16))
    for i in range(5):P.append(box(.30,.03,.05,"#6b7686",0,-4.8+2.8*i,-2.07))
    return dict(m=join(P),env=E(fogk=.02,vg=.95))
def cabframe():
    """рама и крыша кабины снаружи, тросы вверх"""
    m="#7b8896";P=[box(.14,2.5,.12,m,x*.70,1.16,.0) for x in (-1,1)]+[box(1.54,.24,.12,m,0,2.35,.0),box(1.54,.12,.12,m,0,-.07,.0),box(1.6,.10,1.8,"#56626f",0,2.47,-.9),box(.42,.16,.42,"#3a4450",0,2.60,-.9),box(1.0,.07,.12,"#8a97a6",0,2.72,-.9)]
    for x in (-.06,.0,.06):P.append(cyl(.012,.012,9,6,"#aeb9c6").at(x,2.7,-.9))
    for x in (-1,1):P.append(box(.14,.20,.14,"#e0a23a",x*.86,2.3,-.9));P.append(box(.14,.20,.14,"#e0a23a",x*.86,.1,-.9))
    return join(P)
def wires():
    """угол кабины: рамка от снятой камеры и торчащие провода"""
    P=[box(.20,.16,.02,"#e6d3a6",0,0,0),box(.10,.08,.03,"#20242c",0,0,.012),box(.035,.02,.012,"#8a919c",-.075,.055,.014),box(.035,.02,.012,"#8a919c",.075,-.055,.014)]
    for i,(c,a,b,d) in enumerate((("#d8322c",-.05,-.17,.12),("#2f73d8",.02,-.22,.09),("#e8c23a",.07,-.13,.15),("#2fa45a",-.01,-.10,.18))):
        q=[(.02*(i-1.5),0,.02),(a*.5+.01*i,.035-.02*i,d*.55),(a,b*.35,d),(a*1.2,b*.8,d*.96),(a*1.05,b,d*.86)];P+=[tube(q,.0065,6,c),tube([q[-1],(q[-1][0]*1.02,q[-1][1]-.022,q[-1][2]-.005)],.0032,5,"#f2b25a",em=.5)]
    return join(P)
def lcamera(led=1):
    """та самая камера лифта"""
    P=[box(.16,.10,.10,"#cfd6e2",0,0,0),box(.17,.02,.12,"#aeb8c6",0,.055,.01),cyl(.036,.036,.05,10,"#1a1f28").rot(x=90).at(0,-.004,.05),cyl(.024,.024,.055,10,"#0a0c12",spec=1.).rot(x=90).at(0,-.004,.05),box(.012,.012,.01,"#ff3a2a",.058,.028,.052,em=3. if led else 0),box(.03,.05,.05,"#8a95a4",0,-.02,-.07)];return join(P)
def booth(tx):
    """будка диспетчера: стол у стены, пульт лифтов, часы, ключи"""
    P=[box(5,.1,4,cy=-.05,cz=1.2,tex=tx("parq"),uvs=.5),box(5,3,.1,"#5f7466",0,1.5,-.55,tex=tx("plast"),uvs=.3),box(5,1.0,.03,"#4a5a4e",0,.5,-.49),box(5,.04,.05,"#8a7a4a",0,1.01,-.48),box(2.6,.07,.95,"#8a5a3a",0,.755,-.04,tex=tx("wood"),uvs=.8),box(2.6,.70,.05,"#5a3826",0,.37,.36,tex=tx("wood"))]
    # пульт
    P+=[box(.92,1.30,.12,"#717d88",-.18,1.66,-.45,tex=tx("metal"),uvs=.8),box(.98,.05,.14,"#4a545e",-.18,2.33,-.45),box(.98,.05,.14,"#4a545e",-.18,1.0,-.45),plane(.78,.13,tex=tx("bt",X.text("ЛИФТЫ",512,512,"#25405f","#e9d68f","Inter-900.ttf",150)),uvs=None).at(-.18,2.22,-.385)]
    P.append(box(.030,1.02,.012,"#20262e",-.44,1.60,-.384))
    for i in range(9):y=1.13+.115*i;P+=[box(.085,.085,.012,"#20262e",-.56,y,-.386),plane(.078,.078,tex=tx("pb_"+str(i+1)+"False",X.seg7(str(i+1),512,512,"#232932","#a9b1ba",.07,.62))).at(-.56,y,-.378),ball(.018,.018,.010,8,5,"#3a2420").at(-.44,y,-.378)]
    P+=[box(.40,.52,.02,"#2a3138",.05,1.50,-.386),plane(.17,.075,tex=tx("btx",X.text("ХОД",512,512,"#2f7a46","#ffffff","Inter-900.ttf",210))).at(.05,1.70,-.374),plane(.20,.085,tex=tx("bts",X.text("СТОП",512,512,"#b3231f","#ffffff","Inter-900.ttf",180))).at(.05,1.30,-.374),cyl(.040,.040,.018,12,"#aab4bd").rot(x=90).at(.05,1.50,-.380)]
    for i in range(5):P.append(box(.26,.012,.01,"#14181d",.05,1.96+.026*i,-.386))
    # ключи, календарь
    P.append(box(.62,.46,.03,"#7a5236",.95,1.85,-.48,tex=tx("wood")))
    for i in range(8):x,y=.74+.14*(i%4),1.98-.20*(i//4);P+=[box(.012,.03,.03,"#d8b35a",x,y,-.455),box(.030,.055,.006,["#d8b35a","#c9ced6"][i%2],x,y-.05,-.445),box(.034,.034,.005,["#7c2440","#2f5fa0","#3f7a56"][i%3],x+.004,y-.095,-.443)]
    P+=[box(.40,.30,.02,"#f1e6c8",-1.05,1.85,-.49),box(.40,.09,.022,"#b3231f",-1.05,1.975,-.488)]+[box(.030,.022,.004,"#5a5146",-1.19+.056*(i%6),1.88-.045*(i//6),-.478) for i in range(22)]
    return dict(m=inner(join(P),(0,1.4,1.6),.5),env=E(WARM,ex=1.15,vg=.95,fogk=.05))
def mic():
    P=[loft([ring_ell(.10,.08,0,12),ring_ell(.095,.075,.03,12),ring_ell(.05,.04,.045,12)],"#2a3038"),box(.03,.012,.03,"#d8322c",.05,.045,.03,em=.3),tube([(0,.04,0),(0,.16,-.012),(.012,.27,.0),(.035,.34,.045)],.010,7,"#8a95a4"),ball(.040,.046,.040,10,7,"#171b22").at(.050,.375,.075),loft([ring_ell(.041,.041,-.005,10),ring_ell(.041,.041,.008,10)],"#aab4bd",spec=.6).rot(x=40).at(.050,.372,.072)];return join(P)
def tea():
    """чай в подстаканнике"""
    P=[cyl(.040,.043,.112,12,"#8a3a12").at(0,.008,0),cyl(.0415,.0445,.022,12,"#cfe0ea").at(0,.110,0),cyl(.041,.041,.003,12,"#a84a16",em=.10).at(0,.118,0),cyl(.030,.030,.006,10,"#f2d84a").rot(z=8).at(.004,.119,.004)]
    P+=[cyl(.047,.048,.062,12,"#c9ced6",spec=.8),cyl(.052,.050,.008,12,"#c9ced6",spec=.8),tube([(.047,.056,0),(.080,.058,0),(.088,.035,0),(.070,.012,0),(.046,.014,0)],.0055,6,"#c9ced6",spec=.8)]+[box(.010,.018,.006,"#8d96a2",.0485*np.cos(a),.034,.0485*np.sin(a)).copy() for a in np.linspace(0,2*PI,9)[:-1]];return join(P)
def spoon():return join([cyl(.0032,.0032,.16,6,"#dfe5ec",spec=1.),ball(.013,.018,.006,7,5,"#dfe5ec",spec=1.).at(0,-.006,0),box(.012,.020,.004,"#dfe5ec",0,.165,0,spec=1.)])
def saucer():return join([cyl(.085,.095,.012,14,"#f0ece2"),box(.052,.018,.036,"#d9a55a",-.02,.022,.0).rot(y=20),box(.052,.018,.036,"#e2b36c",.022,.038,.008).rot(y=-30)])
def landglow(tx,h=.82):
    """за дверями кабины между этажами: бетон шахты и площадка над ним, свет сзади"""
    P=[box(1.6,h,.20,"#6b645c",0,h/2-.01,.16,tex=tx("brick"),uvs=.5),box(1.6,.05,.26,"#aab4bd",0,h-.02,.15),box(3.0,.10,3.0,"#59636e",0,h-.06,1.70,tex=tx("floor"),uvs=.55),box(3.4,2.8,.1,"#2f4a58",0,h+1.4,3.1,tex=tx("plast"),uvs=.3),box(.9,.05,.30,"#dcebff",0,h+2.05,1.7,em=2.4)]
    return dict(m=join(P),env=E())
def pane(h=.82):
    """яркий свет площадки сразу за щелью"""
    return join([plane(1.5,1.6,"#cfe2ff",em=1.35).at(0,h+.8,0)])
def dropm():return ball(.010,.016,.010,6,5,"#a9d0ff",spec=2.,em=.35)
# ---------- 10: сумка, удостоверение
def bag():
    """тёмная спортивная сумка, ручки в y=0"""
    c="#2c3440";P=[loft([ring_rect(.50,.22,.07,-.44),ring_rect(.56,.28,.08,-.38),ring_rect(.56,.28,.08,-.24),ring_rect(.50,.20,.07,-.17),ring_rect(.40,.06,.03,-.155)],c).jit(.08,3),box(.44,.012,.018,"#aab4bd",0,-.150,0),box(.02,.02,.05,"#d8322c",.20,-.150,.02)]
    for q in (-1,1):P.append(tube([(-.13,-.20,.12*q),(-.12,-.06,.05*q),(-.06,.0,.012*q),(.06,.0,.012*q),(.12,-.06,.05*q),(.13,-.20,.12*q)],.012,6,"#171c24"))
    for x in (-.13,.13):P.append(box(.045,.22,.285,"#171c24",x,-.31,0))
    return join(P)
def badge(tx,im):
    """раскрытое удостоверение: низ в y=0, лицом в +Z"""
    P=[box(.44,.30,.012,"#7c1a22",0,0,-.008),box(.012,.30,.016,"#5a1218",0,0,-.006),plane(.40,.265,tex=tx("badge",im)).at(0,0,.0005)];return join(P)
def cctvcab(tx):
    """кабина для съёмки сверху из угла: стены — односторонние плоскости, снаружи их не видно"""
    c="#c08a4a";w,h,d=1.5,2.35,1.75;ow,oh=1.24,2.12;P=[plane(w,d,"#6b6f76",tex=tx("floor"),uvs=.9).rot(x=-90).at(0,0,-d/2),plane(d,h,c,tex=tx("plast"),uvs=.4).rot(y=-90).at(w/2,h/2,-d/2),plane(d,h,c,tex=tx("plast"),uvs=.4).rot(y=90).at(-w/2,h/2,-d/2),plane(w,h,c,tex=tx("plast"),uvs=.4).at(0,h/2,-d)]
    a=(w-ow)/2
    for x in (-1,1):P.append(plane(a,h,"#a8753c").rot(y=180).at(x*(ow/2+a/2),h/2,0))
    P+=[plane(ow,h-oh,"#a8753c").rot(y=180).at(0,oh+(h-oh)/2,0),box(.04,.05,d*.9,"#e7e2d2",w/2-.05,.98,-d/2,spec=.3)]
    P+=[plane(4.,3.,"#4a545e",tex=tx("floor"),uvs=.55).rot(x=-90).at(0,0,1.5)];return dict(m=join(P),env=E())
# ---------- 12: мусоропровод, чердак, крыша, машинное отделение
def chutewall(tx,num="8"):
    """площадка с трубой мусоропровода; ковш — отдельно (hopper), ось в (0,.98,.36)"""
    c="#33465c";P=[box(6,.1,5,cy=-.05,cz=2.3,tex=tx("floorn"),uvs=.55),box(6,1.25,.1,"#1d4a45",0,.625,-.05,tex=tx("plast"),uvs=.3),box(6,.035,.04,"#8a8a6a",0,1.26,.01),box(6,2.2,.1,c,0,2.36,-.05,tex=tx("plast"),uvs=.3),box(6,.1,5,"#0c1119",0,3.4,2.3),plate8(tx,num).at(1.15,1.65,.02),tube_lamp(1.0).at(.3,2.95,.10)]
    P+=[cyl(.30,.30,3.4,14,"#5f7a72").at(0,0,.18)]+[cyl(.325,.325,.06,14,"#77908a").at(0,y,.18) for y in (.42,1.62,2.9)]+[box(.56,.60,.24,"#6f8a82",0,1.14,.38),box(.46,.48,.03,"#0a0d10",0,1.16,.495)]
    for x in (-1,1):P.append(box(.1,3.4,5,c,x*2.6,1.7,2.3,tex=tx("plast"),uvs=.3))
    return dict(m=inner_(join(P),(0,1.6,1.8)),env=E())
def hopper():
    """ковш: ось внизу, y вверх, лицом в +Z"""
    P=[box(.46,.50,.03,"#8fa9a2",0,.25,0),box(.30,.035,.04,"#c9d2d8",0,.42,.03),box(.46,.03,.22,"#77908a",0,.015,-.11)]
    for x in (-1,1):P.append(faces([[(x*.22,0,0),(x*.22,.46,0),(x*.22,0,-.24)],[(x*.22,0,-.24),(x*.22,.46,0),(x*.22,0,0)]],"#77908a"))
    return join(P)
def chute(tx,n=9):
    """труба изнутри: ось Y, пол верхнего этажа в y=0, вниз"""
    r=.52;P=[];k=14;V=lambda a,y:(r*np.sin(a),y,r*np.cos(a))
    for i in range(n*4):
        y0,y1=.8-i*.7,.8-(i+1)*.7;c=["#6a7f78","#5d716b","#657a73","#586b66"][i%4]
        P.append(faces([[V(2*PI*(j+1)/k,y1),V(2*PI*j/k,y1),V(2*PI*j/k,y0),V(2*PI*(j+1)/k,y0)] for j in range(k)],c).jit(.10,i))
        P.append(faces([[(.97*x,y1+.03*q,.97*z) for (x,_,z),q in ((V(2*PI*(j+1)/k,0),-1),(V(2*PI*j/k,0),-1),(V(2*PI*j/k,0),1),(V(2*PI*(j+1)/k,0),1))] for j in range(k)],"#3d4b47"))
    for i in range(n):
        t=str(9-i) if 9-i>0 else "1";P.append(plane(.30,.40,tex=tx("ch_"+t,X.seg7(t,512,512,"#ffd98a","#2a3633",.09,.70)),em=.55).at(0,-2.8*i-.55,-r*.955));P.append(box(.36,.06,.02,"#ffcf90",0,-2.8*i-.12,-r*.95,em=1.3))
    return dict(m=join(P),env=E(fogk=.10,vg=1.1))
def attic(tx):
    P=[box(8,.1,9,"#5a4636",0,-.05,0,tex=tx("wood"),uvs=.4)]
    for q in (-1,1):P.append(box(.1,5.2,9,"#3a2d24",0,0,0,tex=tx("wood"),uvs=.4).rot(z=48*q).at(q*1.75,1.55,0))
    for z in (-3,-1.5,0,1.5,3):
        for q in (-1,1):P.append(box(.14,4.9,.14,"#7a5a40").rot(z=48*q).at(q*1.62,1.50,z))
        P+=[box(2.6,.12,.12,"#7a5a40",0,2.15,z)]
    P+=[box(8,4,.1,"#2c3642",0,2,-4.2,tex=tx("plast"),uvs=.3),box(.12,2.1,.10,"#8a97a6",-.55,1.05,-4.1),box(.12,2.1,.10,"#8a97a6",.55,1.05,-4.1),box(1.2,.12,.10,"#8a97a6",0,2.1,-4.1),box(1.0,2.0,.05,"#46586e",0,1.0,-4.12),box(.03,1.9,.02,"#cfe0ff",.49,1.0,-4.08,em=2.),box(.9,.02,.02,"#cfe0ff",0,.03,-4.08,em=2.)]
    r=np.random.RandomState(3)
    for i in range(9):P.append(box(r.uniform(.3,.6),r.uniform(.2,.5),r.uniform(.3,.5),["#6a5a44","#4d5a66","#7a4a3a"][i%3]).rot(y=r.uniform(0,90)).at(r.choice([-1,1])*r.uniform(1.0,1.6),.2,r.uniform(-3,2)))
    return dict(m=inner_(join(P),(0,1.0,0),.8),env=E(fogk=.07))
RZ=3.6 # край крыши
def rail_roof(x0,x1,z,h=.95,c="#8a97a6"):
    P=[tube([(x0,h,z),(x1,h,z)],.028,7,c),tube([(x0,h*.52,z),(x1,h*.52,z)],.018,6,c)];n=int((x1-x0)/.8)
    for i in range(n+1):P.append(cyl(.022,.022,h,6,c).at(x0+(x1-x0)*i/n,0,z))
    return join(P)
def roof(tx,booth_=1):
    """крыша девятиэтажки: край с перилами в z=RZ, будка выхода сзади, огни города вокруг"""
    P=[box(16,.2,12.2,"#ffffff",0,-.10,RZ-6.0,tex=tx("roof"),uvs=.32),box(16,.34,.26,"#4d5a68",0,.12,RZ+.02,tex=tx("plast"),uvs=.4),box(16,.05,.34,"#7d8a98",0,.31,RZ+.02),rail_roof(-7.8,7.8,RZ-.02).at(0,.20,0)]
    for z in (-3.5,-.6,2.0):P.append(box(16,.012,.05,"#1a212b",0,.004,z))
    for x in (-5,-1.6,2.2,5.4):P.append(box(.05,.012,12,"#1a212b",x,.004,RZ-6))
    if booth_:P+=[box(2.6,2.7,2.2,"#46586e",0,1.35,-4.0,tex=tx("plast"),uvs=.3),box(2.9,.14,2.5,"#2a3442",0,2.76,-4.0),box(1.02,2.06,.06,"#0a0e14",0,1.03,-2.89),box(.10,2.14,.10,"#8a97a6",-.55,1.05,-2.87),box(.10,2.14,.10,"#8a97a6",.55,1.05,-2.87),box(1.2,.10,.10,"#8a97a6",0,2.12,-2.87),box(.26,.12,.14,"#ffe2b0",0,2.36,-2.84,em=2.4)]
    for x,z,h in ((-3.6,-2.,1.0),(3.4,-1.2,1.2),(5.6,1.2,.9),(-5.8,.8,1.1)):P+=[cyl(.20,.20,h,9,"#5f6c7a").at(x,0,z),cyl(.34,.16,.22,9,"#77848f").at(x,h+.10,z)]
    P+=[cyl(.03,.02,3.4,6,"#8a97a6").at(4.4,0,-3.4)]+[box(1.4-.25*i,.025,.025,"#8a97a6",4.4,2.4+.30*i,-3.4) for i in range(4)]
    P+=[plane(60,26,tex=tx("win2"),uvs=.055,col="#9fb0d0",em=.60).at(0,-9.5,30).rot(y=180).at(0,0,60) if 0 else plane(70,24,tex=tx("win2"),uvs=.055,col="#9fb0d0",em=.60).rot(y=180).at(0,-10.5,34)]
    for x,z,w,h in ((-15,26,9,4.5),(12,28,11,6.),(26,24,8,2.5),(-28,25,9,2.)):P.append(plane(w,24,tex=tx("win2"),uvs=.07,col="#a9b9d8",em=.60).rot(y=180).at(x,-12+h,z))
    P+=[plane(60,24,tex=tx("win2"),uvs=.055,col="#9fb0d0",em=.5).at(0,-10.5,-26)]
    return dict(m=join(P),env=E(rain=.50,fogk=.016,vg=.85,fogc=hx("#0c1422")))
def roofdoor(tx):return join([box(.98,2.0,.05,"#5f738a",.49,1.0,0,tex=tx("metal"),uvs=.6),box(.05,.16,.10,"#c9d2d8",.88,1.0,.05)])
def machroom(tx):
    """машинное отделение: лебёдка, шкаф с рубильником, динамик на стене"""
    c="#59655f";P=[box(6,.1,5,"#7a838a",0,-.05,1.7,tex=tx("floorn"),uvs=.5),box(6,3,.1,c,0,1.5,-.55,tex=tx("plast"),uvs=.3),box(6,1.1,.02,"#3f5a52",0,.55,-.49),box(6,.1,5,"#141a22",0,3.0,1.7)]
    for x in (-1,1):P.append(box(.1,3,5,c,x*2.8,1.5,1.7,tex=tx("plast"),uvs=.3))
    # лебёдка
    P+=[box(1.3,.30,.9,"#3a4450",-1.5,.15,.2),cyl(.52,.52,.26,20,"#a9762c").rot(x=90).at(-1.5,.95,.05),cyl(.44,.44,.30,20,"#6a4a1c").rot(x=90).at(-1.5,.95,.03),cyl(.12,.12,.50,10,"#8a97a6").rot(x=90).at(-1.5,.95,-.05),box(.5,.5,.6,"#4d6a8a",-.75,.55,.1),cyl(.24,.24,.55,12,"#4d6a8a").rot(z=90).at(-.45,.75,.1)]
    for x in (-1.98,-1.94,-1.06,-1.02):P.append(cyl(.012,.012,2.2 if x<-1.5 else .9,6,"#c9d2d8").at(x,.95 if x<-1.5 else .05,.18))
    # шкаф и рубильник (рычаг отдельно)
    P+=[box(.90,1.50,.26,"#8a97a6",.55,1.30,-.38,tex=tx("metal"),uvs=.7),box(.94,.05,.30,"#59646f",.55,2.07,-.37),box(.50,.70,.03,"#2a3138",.42,1.42,-.24),plane(.30,.085,tex=tx("btx",X.text("ХОД",512,512,"#2f7a46","#ffffff","Inter-900.ttf",210))).at(.42,1.71,-.222),plane(.30,.085,tex=tx("bts",X.text("СТОП",512,512,"#b3231f","#ffffff","Inter-900.ttf",180))).at(.42,1.13,-.222),cyl(.05,.05,.05,12,"#c9d2d8").rot(x=90).at(.42,1.42,-.215)]+[ball(.022,.022,.012,8,5,q,em=1.2).at(.84,1.75-.12*i,-.24) for i,q in enumerate(("#3adf6a","#ffc23a","#ff4a3a"))]
    # динамик
    P+=[box(.40,.56,.10,"#cfc7b2",1.70,1.62,-.45),box(.34,.50,.02,"#e4dcc6",1.70,1.62,-.395)]+[box(.24,.014,.012,"#3a342a",1.70,1.70-.030*i,-.382) for i in range(6)]+[cyl(.035,.035,.02,10,"#b3231f").rot(x=90).at(1.70,1.44,-.38)]
    P+=[box(.9,.05,.05,"#4d5a6a",1.5,2.4,-.47),cyl(.02,.02,.5,6,"#4d5a6a").at(1.70,1.90,-.47),tube_lamp(1.0).at(0,2.9,.8)]
    return dict(m=inner_(join(P),(0,1.5,1.8)),env=E())
def pcar(tx,on=1):
    """полицейская машина, носом в +X"""
    w="#e6ecf4";b="#2b55b0";P=[loft([ring_rect(4.2,1.7,.25,.32),ring_rect(4.25,1.74,.25,.62),ring_rect(4.1,1.66,.22,.92)],w),loft([ring_rect(2.3,1.55,.2,.90,-.15),ring_rect(1.7,1.36,.2,1.42,-.20)],"#1b2433"),box(1.72,.05,1.38,w,-.20,1.44,0),box(4.27,.16,1.76,b,0,.66,0),box(.5,.12,1.1,"#1a2030",-.20,1.52,0),box(.24,.14,.42,"#2f6bff",-.20,1.56,.36,em=1.6 if on==1 else .2),box(.24,.14,.42,"#ff3a2a" if on>1 else "#2f6bff",-.20,1.56,-.36,em=1.6 if on==2 else .2),box(.05,.16,.34,"#fff6d8",2.12,.72,.58,em=2.4),box(.05,.16,.34,"#fff6d8",2.12,.72,-.58,em=2.4),box(.05,.14,.34,"#ff3a2a",-2.12,.74,.58,em=1.),box(.05,.14,.34,"#ff3a2a",-2.12,.74,-.58,em=1.)]
    for x in (-1.35,1.35):
        for z in (-.80,.80):P+=[cyl(.34,.34,.20,12,"#10141c").rot(x=90).at(x,.34,z-.10),cyl(.17,.17,.22,8,"#8a97a6").rot(x=90).at(x,.34,z-.11)]
    for z,a in ((.885,0),(-.885,180)):P.append(plane(1.5,.20,tex=tx("pcar",X.text("ПОЛИЦИЯ",512,512,"#2b55b0","#ffffff","Inter-900.ttf",110))).rot(y=a).at(0,.66,z))
    return join(P)
def cuffs():
    """наручники: два кольца и цепочка"""
    P=[]
    for q in (-1,1):P+=[tube([(.052*np.cos(a)+q*.085,.0,.040*np.sin(a)) for a in np.linspace(0,2*PI,13)],.0105,6,"#c9d2dc",spec=1.),box(.028,.030,.022,"#aeb9c6",q*.030,0,0,spec=1.)]
    P.append(box(.05,.010,.012,"#c9d2dc",spec=1.));return join(P)
def umbk(k):
    """зонт: k — раскрытие 0…1 (0 — сложен)"""
    m=umbrella();s=.13+.87*k;p=m.p.copy();w=p[:,1]>-.02;r=np.hypot(p[:,0],p[:,2]);q=w&(r>.02);p[q,0]*=s;p[q,2]*=s;p[q,1]=np.where(q,p[:,1],0)[q]*(1-.0*(1-k))-(1-k)*r[q]*.62
    t=p.reshape(-1,3,3);n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);return M(p,np.repeat(n,3,0),m.c,m.uv,m.m)
