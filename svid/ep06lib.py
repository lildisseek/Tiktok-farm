"""Дверь 24 и шаги — функции шестой серии для остальных."""
from common import *
from ep05lib import *
def dl(f,a,handle=0.,shake=0.):f.prop("leaf%d"%int(round(handle)),lambda h=handle:ST.door(f.ep.tx,num="24",fr=0,handle=h),ST.hinge(a+shake))
def land(f,a=0.,handle=0.,shake=0.,keys=0.,ks=1.):
    f.set("landing",num="24",opn=1);Ld(f);dl(f,a,handle,shake)
    if keys is not None and abs(a)<1:f.prop("keys",ST.keyring,T(-.361,KY,.105)@Rz(keys)@S(ks))
def Lk(f):f.light((.2,1.75,2.3),"#ffd9ad",1.9,5,size=.4,wrap=.3);f.light((1.0,2.1,.4),"#ffce94",2.6,7,size=.3,wrap=.3);f.light((-.4,2.6,2.2),"#ffe6c4",1.6,7,cone=75,sh=True,size=.5);f.light((-.75,1.7,-.4),"#7fa0dc",.7,4)
def slip_(f):
    for q,x,z,a in (("L",.10,2.25,-14),("R",-.09,2.12,9)):f.prop("slip",lambda:slipper(DIM["lida"]),T(x,DIM["lida"]["ank"],z)@Ry(180+a))
