"""Run after base.py on Courier-v2.blend. Append only the signed-off B performance."""
import bpy as b, math
from mathutils import Vector as V, Euler, Matrix
from math import radians as d, sin,cos
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene
roof=b.data.objects['Roof'];old=b.data.objects['Courier']
box=b.data.objects['Pizza delivery'];lid=b.data.objects['Lid'];gate=b.data.objects['Carton contents']
box.parent=None
for obj in [*old.children_recursive,old]:b.data.objects.remove(obj,do_unlink=True)
actions=set(b.data.actions)
with b.data.libraries.load(str(D/'source/Maoli-B-V5.blend'),link=False) as (src,dst):
 dst.collections=['V5 • B | performance']
col=dst.collections[0];s.collection.children.link(col)
def obj(prefix):return next(o for o in col.objects if o.name.startswith(prefix))
def curves(action):
 for lay in action.layers:
  for strip in lay.strips:
   for bag in strip.channelbags:yield from bag.fcurves
for act in set(b.data.actions)-actions:
 for fc in curves(act):
  for k in fc.keyframe_points:
   l,r=k.handle_left.copy(),k.handle_right.copy()
   k.co.x+=492;k.handle_left.x=l.x+492;k.handle_right.x=r.x+492
  fc.update()
root=obj('Maoli B');rig=obj('Maoli • motion');pb=rig.pose.bones
col.name='11 • Maoli | B short neck'
root.parent=roof;root.location-=roof.location
def put(o,path,f,vals):
 setattr(o,path,vals);o.keyframe_insert(data_path=path,frame=f)
def rotate(o,f,deg):put(o,'rotation_euler',f,tuple(map(d,deg)))
def poses(name,seq):
 for f,*r in seq:rotate(pb[name],f,r)
# The same warm edge used in the V5 performance, gated to the rooftop.
light=b.data.lights.new('Amber • roof','AREA');light.shape='RECTANGLE';light.size=1.34;light.size_y=.56
light.color=tuple((x/255)**2.2 for x in (255,179,88))
rim=b.data.objects.new('Rim • B',light);col.objects.link(rim)
rim.location=(-4.96,-6.76,5.63);rim.rotation_euler=(V((-3.3,-7.5,4.15))-rim.location).to_track_quat('-Z','Y').to_euler()
for f,p in [(1,0),(360,0),(361,186),(624,186),(625,0),(1128,0),(1129,186),(1248,186)]:put(light,'energy',f,p)
# Seated arrival and a settling movement on the roof.
home=root.location.copy()
for f,x,z,yaw in [(361,-.56,-.33,-10),(374,-.248,-.1,-3),(386,-.06,.035,3),(397,0,0,5),(428,0,0,4),(486,0,0,4.01),(600,0,0,4.01),(624,0,0,4),(1129,0,0,5),(1170,0,0,9),(1201,0,0,4),(1248,0,0,4)]:
 put(root,'location',f,home+V((x,0,z)));rotate(root,f,(0,0,yaw))
poses('Spine',[(361,5,-8,-7),(380,0,1,-5),(391,-2,0,-3),(408,5,1,1),(420,0,-1,2),(434,-1,0,1),(452,-2,-2,2),(473,1,1,4),(487,1,1,3),(614,0,0,1),(624,-1,-1,-1),(1129,1,-2,-1),(1141,3,0,1),(1156,4,0,0),(1171,2,1,0),(1180,-2,0,-1),(1195,0,-2,1),(1210,-2,0,2),(1248,0,-1,0)])
poses('Look',[(361,6,12,3),(371,0,5,-18),(385,-4,-6,-16),(395,3,0,-6),(405,12,1,-4),(415,8,-4,2),(425,-5,-1,7),(435,1,4,14),(450,-4,2,18),(468,0,-3,26),(479,5,-4,25),(488,7,-3,22),(610,-3,0,5),(621,-1,2,-4),(1129,-3,2,-4),(1137,7,0,2),(1153,12,-3,4),(1161,7,1,0),(1171,12,4,-3),(1177,-5,3,-6),(1182,-8,-2,-8),(1188,3,-4,-9),(1194,-2,-1,-8),(1201,-1,0,-3),(1212,-5,-2,5),(1228,-3,-2,10),(1248,-2,-2,10)])
for o in col.objects:
 if not o.name.startswith('Inlaid cobalt'):continue
 for key in o.data.shape_keys.key_blocks[1:]:
  seq={'Routes':[(361,0),(416,0),(424,.87),(452,.6),(489,.72),(611,0),(1129,0),(1209,.35)],'High':[(361,0),(385,.6),(395,0),(490,0),(615,0),(1177,.53),(1188,0)],'Near':[(361,.5),(389,.41),(398,0),(489,0),(609,.5),(1129,.55),(1142,0),(1188,.53),(1206,0)],'Low':[(361,.4),(375,0),(395,.1),(403,.96),(417,.8),(426,0),(472,0),(490,.8),(614,0),(1129,0),(1145,.98),(1170,.93),(1177,.1),(1190,0)],'Blink':[(361,0),(1140,0),(1248,0)]}[key.name]
  if key.name=='Blink':
   for n in [382,409,459,616,1135,1175,1193,1221]:seq.extend([(n-2,0),(n,1),(n+3,0)])
  for f,w in sorted(seq):put(key,'value',f,w)
# The jaw carries the logo slice. A bite reduces the portion at the head lift.
bite=obj('Hot slice');rest=bite.rotation_euler.copy()
for f,sz,twist in [(361,1,0),(401,1,7),(423,1,-3),(485,1,0),(607,1,0),(1129,1,0),(1163,1,-6),(1171,1,8),(1177,.63,-12),(1184,.67,5),(1191,.63,-5),(1204,.62,1),(1248,.62,0)]:
 put(bite,'scale',f,(sz,)*3);put(bite,'rotation_euler',f,(rest.x,rest.y+d(twist),rest.z))
# Preserve the baked 4.5 s performance, expand the lead and release.
poses('Point',[(428,3,45,-16),(435,1,37,-12),(449,0,14,-7),(462,0,5,-7),(476,0,9,-5),(487,0,13,-4),(612,2,24,-9),(624,0,35,-14)])
poses('Point.elbow',[(428,1,-34,-17),(435,2,-52,-15),(449,-2,-30,-9),(462,0,-15,-6),(476,0,-9,-4),(487,0,-6,-2),(612,0,-41,-10),(624,0,-55,-8)])
poses('Point.wrist',[(437,-4,-8,-1),(449,1,0,0),(471,0,1,2),(488,0,3,2),(612,1,-7,0),(624,1,-5,0)])
poses('Open',[(427,2,1,2),(448,-1,2,2),(487,3,1,1),(615,3,0,-1)])
poses('Open.elbow',[(427,0,1,18),(448,-5,1,8),(487,-5,0,0),(614,-2,1,26)])
poses('Open.wrist',[(427,1,0,0),(448,-4,1,0),(487,0,0,0),(615,1,0,1)])
for name in ('Point','Open'):
 for idx,part in enumerate(['Index','Middle','Ring','Little','Thumb']):
  j=obj(name+' • '+part)
  for f,k in [(361,9),(401,8),(422,16),(431,28),(450,1),(486,1),(612,8),(624,15),(1129,9),(1150,5),(1167,12),(1200,8),(1248,9)]:
   amt=(k if idx==0 else -1) if name=='Point' else 5+.26*k
   rotate(j,f,(amt,0,0))

# Reuse the cardboard prop and toppings, hinge the lid around its real back edge.
for o in (box,lid,gate):o.animation_data_clear()
box.parent=rig;box.parent_type='BONE';box.parent_bone='Spine'
tail=rig.data.bones['Spine'].tail_local
box.rotation_euler=(0,0,0);box.scale=(1.47,1.38,1.37)
for j in (-1,1):
 wall=b.data.objects['Case.811'].copy();wall.name='Carton lip';col.objects.link(wall)
 wall.location=(0,j*.384,.077);wall.rotation_euler.z=math.pi/2;wall.scale.y=1.14
for f,w in [(361,1),(414,1),(425,.001),(426,0),(1128,0),(1129,1),(1248,1)]:
 put(gate,'scale',f,(w,)*3)
for a in curves(gate.animation_data.action):
 for k in a.keyframe_points:
  if k.co.x==1128:k.interpolation='CONSTANT'
# Analytic two-link reach, baked into FK channels in spine space.
def arm(side,w,goal,f):
 names=[side,side+'.elbow',side+'.wrist']
 S,E,W=[rig.data.bones[n].head_local for n in names];upper=E-S;lower=W-E
 glove=next(o for o in col.objects if o.name.startswith('Glove.') and o.parent_bone==names[2])
 v=w-S;L=v.length;v.normalize()
 reach=(L*L+upper.length_squared-lower.length_squared)/(2*L)
 assert reach<upper.length,(f,side,L)
 pole=V((1 if side=='Point' else -1,.14,-.62));pole=(pole-v*pole.dot(v)).normalized()
 q=S+v*reach+pole*(upper.length_squared-reach*reach)**.5
 a=upper.rotation_difference(q-S);c=lower.rotation_difference(w-q)
 for name,rot in zip(names,[a,a.inverted()@c,c.inverted()@goal@glove.rotation_euler.to_quaternion().inverted()]):
  e=rot.to_euler('XYZ',Euler((0,0,0)))
  put(pb[name],'rotation_euler',f,e)
def carton(f,angle,drop):
 p=V((0,-1.265,3.836-drop))
 put(box,'location',f,p-tail);put(lid,'rotation_euler',f,(-angle,0,0))
 if drop>.20:return
 # The support wrist rests outside the left wall.
 arm('Open',V((-.883,-1.136,p.z-.243)),Euler((d(-87),d(-7),d(198))).to_quaternion(),f)
 # Closed fingers over the right lip. The raised lid swings toward the back.
 hinge=Matrix.Rotation(-angle,3,'X')
 w=p+V((.905,.559,.207))+hinge@V((0,-.993,.228))
 target=hinge.to_quaternion()@Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_quaternion()
 arm('Point',w,target,f)
for f,r,z in [(361,1.16,0),(377,1.18,0),(393,1.14,0),(398,1.05,0),(401,.79,0),(404,.48,0),(407,.21,0),(410,0,0),(414,0,0),(418,0,.1),(423,0,.54),(428,0,.9),(1129,0,0),(1136,0,0),(1140,.06,0),(1144,.31,0),(1148,.62,0),(1152,.91,0),(1156,1.12,0),(1161,1.21,0),(1170,1.16,0),(1181,1.23,0),(1198,1.16,0),(1225,1.17,0),(1248,1.16,0)]:
 carton(f,r,z)
# Gentle seated foot recoil on entry and at the bite.
for i,calf in enumerate([x for x in col.objects if x.name.startswith('Lower.')]):
 shoe=min([o for o in col.objects if o.parent==root and o.name.startswith('Runner.')],key=lambda a:abs(a.location.x-calf.location.x))
 from mathutils import Matrix
 m=shoe.matrix_basis.copy();shoe.parent=calf;shoe.matrix_basis=calf.matrix_basis.inverted()@m
 r=calf.rotation_euler.copy()
 for f,a in [(361,-9),(378,6),(394,-4),(418,2),(449,-1),(490,0),(602,0),(624,2),(1129,1),(1158,-3),(1181,4),(1194,-2),(1217,2),(1248,0)]:
  put(calf,'rotation_euler',f+i*2,(r.x+d(a)*(.75 if i else 1),r.y,r.z))
s.frame_set(573)
b.ops.wm.save_as_mainfile(filepath=str(D/'Courier-v6.blend'))

