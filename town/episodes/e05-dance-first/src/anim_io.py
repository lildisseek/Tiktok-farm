"""Матрицы → ключи костей (быстро, через foreach_set)."""
import bpy,numpy as np
from mathutils import Matrix,Vector,Quaternion
def bake(arm,fr,poses,lag=3,jaw=None,cont=None):
    """fr: номера кадров; poses: [{bone:(pos,R,k)}] мировые в системе рига; последний кадр куска — CONSTANT"""
    act=arm.animation_data and arm.animation_data.action
    if not act:
        arm.animation_data_create();act=bpy.data.actions.new(arm.name);arm.animation_data.action=act
    data=getattr(arm,"_d",None)
    n=len(fr)
    for pb in arm.pose.bones:
        b=pb.name;base=b.replace(".lag","");src="head" if base=="jaw" else base
        rm=pb.bone.matrix_local;ri=rm.inverted();L=[];Q=[];S=[];last=None
        for i in range(n):
            P,R,k=poses[i][src]
            if b.endswith(".lag"):
                q=Matrix(R.tolist()).to_quaternion();w=q.copy()
                for j in range(1,lag+1):
                    a=Matrix(poses[max(0,i-j)][src][1].tolist()).to_quaternion();w=w.slerp(a,1/(j+1))
                pm=[Vector(poses[max(0,i-j)][src][0]) for j in range(lag+1)];pp=sum(pm,Vector())/(lag+1);M=w.to_matrix().to_4x4();M.translation=pp
            else: M=Matrix(R.tolist()).to_4x4();M.translation=Vector(P)
            if base=="jaw" and jaw is not None: M=M@Matrix.Translation((0,.05,.46))@Matrix.Rotation(-jaw[i]*.75 if False else jaw[i]*.8,4,'X')@Matrix.Translation((0,-.05,-.46))
            full=M@rm.to_3x3().to_4x4();b_=ri@full
            l,q,_=b_.decompose()
            if last and last.dot(q)<0:q.negate()
            last=q.copy();L.append(l);Q.append(q);S.append(k)
        for path,arr,m in(("location",np.array([x[:] for x in L]),3),("rotation_quaternion",np.array([x[:] for x in Q]),4),("scale",np.stack([1/np.sqrt(np.array(S)) if b in("chest","head") else np.ones(n),np.array(S),1/np.sqrt(np.array(S)) if b in("chest","head") else np.ones(n)],1),3)):
            dp=f'pose.bones["{b}"].{path}'
            for c in range(m): addkeys(act,dp,c,fr,arr[:,c],b)
    slot(arm)
def slot(o):
    ad=o.animation_data
    if ad.action and ad.action.slots and ad.action_slot is None: ad.action_slot=ad.action.slots[0]
def fc(act,dp,i,grp=None):
    f=act.fcurves.find(dp,index=i)
    return f or act.fcurves.new(dp,index=i,action_group=grp or "")
def addkeys(act,dp,i,fr,val,grp=None):
    f=fc(act,dp,i,grp);o=len(f.keyframe_points);n=len(fr);f.keyframe_points.add(n)
    if o:
        co=np.zeros((o+n)*2);f.keyframe_points.foreach_get("co",co);ip=np.zeros(o+n,int);f.keyframe_points.foreach_get("interpolation",ip)
    else: co=np.zeros(n*2);ip=np.zeros(n,int)
    co[o*2::2]=fr;co[o*2+1::2]=val;ip[o:]=1;ip[-1]=0
    f.keyframe_points.foreach_set("co",co);f.keyframe_points.foreach_set("interpolation",ip)
    # порядок гарантирует вызывающий: куски идут по возрастанию
