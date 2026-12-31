"""Blender 5.3.1. Apply only to a fresh copy of the approved Maoli-V3.blend."""
import bpy as b, math, sys
from mathutils import Vector as V
from math import radians as d, atan2,cos,sin
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene
b.context.preferences.filepaths.save_version=0
s.name='Courier | B • Look and select'
s.frame_start=1;s.frame_end=108;s.render.fps=24
s.render.resolution_x=1280;s.render.resolution_y=720
s.render.filepath='//frames/B-';s.eevee.taa_render_samples=12;s.eevee.use_overscan=True;s.eevee.overscan_size=3.0
def curves(a):
 for layer in a.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:
    yield from bag.fcurves
# Shift the original curves, preserve their slopes. Hold discrete gates and the cut.
for action in b.data.actions:
 for fc in curves(action):
  for k in fc.keyframe_points:
   f=k.co.x
   for p in (k.handle_left,k.handle_right,k.co): p.x=2*(p.x-247)+1
   if f==264 or (fc.data_path=='scale' and f in (260,286)):k.interpolation='CONSTANT'
  fc.update()
s.timeline_markers.clear()
for f,n in [(1,'A • LOW'),(29,'C • SKIP'),(37,'08 / T4 selected'),(81,'B • MATCH'),(93,'Nod')]:
 s.timeline_markers.new(n,frame=f)
s.frame_set(1)
col=b.data.collections['V3 • B | 252']
for c in s.collection.children:
 if c.name.startswith('V3 • ') and 'Photostage' not in c.name:c.hide_render=c.hide_viewport=c!=col
b.context.view_layer.update()
obs=list(col.objects);root=obs[0];head=obs[143]
assert root.name.startswith('Maoli B') and head.name.startswith('Head • B')
col.name='V4 • B | performance'
arm=b.data.armatures.new('Courier • FK');rig=b.data.objects.new('Maoli • motion controls',arm)
col.objects.link(rig);rig.parent=root;rig.show_in_front=True;arm.display_type='STICK'
b.context.view_layer.objects.active=rig;rig.select_set(True)
b.ops.object.mode_set(mode='EDIT')
def bone(name,at,parent=None):
 a=arm.edit_bones.new(name);a.head=at;a.tail=V(at)+V((0,.25,0))
 if parent:a.parent=arm.edit_bones[parent]
bone('Spine',(0,0,3.4))
bone('Look',(0,-.088,5.79),'Spine')
for side,start,elbow in [('Open',444,(-.931,-.176,3.951)),('Point',537,(1.696,-.341,4.681))]:
 bone(side,(-.625 if side=='Open' else .625,0,5.018),'Spine')
 bone(side+'.elbow',elbow,side)
 bone(side+'.wrist',obs[start+62].location,side+'.elbow')
b.ops.object.mode_set(mode='OBJECT')
def bind(o,name):
 assert o.parent==root
 o.parent=rig;o.parent_type='BONE';o.parent_bone=name;o.location-=arm.bones[name].tail_local
for o in obs[1:143]:bind(o,'Spine')
bind(head,'Look')
def keys(o,frames):
 o.rotation_mode='XYZ'
 for f,x,y,z in frames:
  o.rotation_euler=(d(x),d(y),d(z));o.keyframe_insert(data_path='rotation_euler',frame=f)
def pose(name,frames):keys(rig.pose.bones[name],frames)
pose('Spine',[(1,2,1,3),(9,2.8,1.6,3),(27,-1.3,-1,5),(39,-.4,0,3),(55,1,-2,-2),(65,1.9,-2,-4),(78,.7,1.8,1),(82,.4,2.6,2),(90,.6,1.6,1),(108,-.7,-.3,-2)])
pose('Look',[(1,7,-4,21),(9,10,-5,25),(14,8,-6,24),(26,-10,4,17),(33,-9,6,16),(40,-5,4,15),(53,1,-5,-1),(61,6,-6,-4),(66,4,-6,-3),(76,-2,2,22),(81,1,3,24),(85,1,2,23),(91,-3,-1,2),(96,7,-3,-6),(103,-3,-2,-8),(108,-1,-1,-7)])
pose('Point',[(1,0,14,-4),(9,1,16,-4),(15,0,19,-6),(27,-3,-7,-7),(32,-2,-6,-7),(40,-1,0,-9),(54,1,35,-20),(63,3,41,-21),(68,2,42,-20),(76,1,14,-9),(81,0,-1,-3),(86,1,3,-5),(95,1,4,-6),(108,1,19,-10)])
pose('Point.elbow',[(1,1,-4,-2),(9,0,-6,-4),(15,1,-20,-7),(27,0,-12,-3),(32,0,-11,-4),(40,2,-19,-4),(54,3,-65,-8),(64,1,-76,-7),(69,0,-77,-5),(76,1,-22,-3),(81,0,0,0),(86,0,-9,-2),(95,0,-10,-3),(108,1,-31,-5)])
pose('Point.wrist',[(1,0,4,2),(10,-3,7,2),(19,-1,-6,0),(28,-2,-2,1),(44,1,-5,1),(57,-8,4,-4),(66,-12,7,-2),(74,2,5,1),(81,0,0,1),(87,0,1,0),(99,0,2,1),(108,-3,-2,1)])
pose('Open',[(1,3,1,1),(11,0,2,1),(27,-3,3,2),(48,1,-1,2),(60,6,0,-2),(75,3,1,0),(88,-2,2,1),(106,1,0,1)])
pose('Open.elbow',[(1,-5,0,0),(17,-1,2,3),(32,-9,2,6),(45,-4,0,12),(62,-18,1,20),(79,-5,0,10),(97,-2,0,16),(108,-5,0,25)])
pose('Open.wrist',[(1,0,0,0),(30,-6,5,-5),(50,2,1,2),(61,-9,-6,-7),(85,0,0,0),(106,4,2,1)])
rig.animation_data.action.name='B • Evaluate and confirm'
for i,side in [(444,'Open'),(537,'Point')]:
 sleeve=obs[i];assert sleeve.name.startswith('Articulated') and len(sleeve.data.vertices)==5200
 up=sleeve.vertex_groups.new(name=side);lo=sleeve.vertex_groups.new(name=side+'.elbow')
 for row in range(100):
  t=max(0,min(1,(row*.935/99-.387)/.218));w=t*t*(3-2*t)
  ids=list(range(52*row,52*(row+1)));up.add(ids,1-w,'REPLACE');lo.add(ids,w,'REPLACE')
 md=sleeve.modifiers.new('Elbow • skin','ARMATURE');md.object=rig;md.use_deform_preserve_volume=True
 for j in range(5):
  for o in obs[i+1+2*j:i+3+2*j]:bind(o,side if j in (0,3) else side+'.elbow')
 bind(obs[i+11],side+'.elbow');bind(obs[i+62],side+'.wrist');bind(obs[i+63],side+'.wrist')
 for j in range(5):
  digit,tip=obs[i+65+j*2:i+67+j*2]
  assert digit.name.startswith('Glove digit')
  joint=b.data.objects.new(side+' • '+['Index','Middle','Ring','Little','Thumb'][j],None)
  col.objects.link(joint);joint.empty_display_size=.05;joint.parent=digit.parent
  joint.location=digit.data.splines[0].bezier_points[0].co
  for o in [digit,tip]:o.parent=joint;o.location-=joint.location
  if side=='Point':
   times=[(1,1),(11,3),(17,20),(25,0),(33,0),(49,24),(58,38),(66,34),(74,6),(79,-2),(86,0),(97,0),(108,17)]
   fac=[1,-.2,-.14,-.09,.25][j]
  else:
   times=[(1,3),(16,13),(33,4),(45,14),(59,-3),(71,2),(91,12),(108,8)]
   fac=[.59,.85,1.12,1.27,.4][j]
  keys(joint,[(f+j%3,angle*fac,0,angle*.18 if j==4 else 0) for f,angle in times])

# Follow the cheek when glancing or closing. Keep the same eye contour at rest.
for eye in [o for o in head.children if o.name.startswith('Inlaid cobalt')]:
 base=eye.shape_key_add(name='Basis')
 for label,angle,dz,blink in [('Routes',.094,0,False),('Near',-.076,0,False),('High',0,.018,False),('Low',0,-.026,False),('Blink',0,0,True)]:
  key=eye.shape_key_add(name=label)
  for a,p in zip(key.data,base.data):
   x,y,z=p.co;t=atan2(x,-y)+angle;h=.006+(z-.006)*.053 if blink else z+dz
   r=math.hypot(x,y)+.76*(z*z-h*h)
   a.co=(r*sin(t),-r*cos(t),h)
  if label=='Blink':track=[(1,0),(17,0),(19,1),(20,.83),(23,0),(64,0),(66,1),(69,0),(98,0),(101,1),(104,0)]
  else:
   colnum={'Routes':1,'Near':2,'High':3,'Low':4}[label]
   track=[(p[0],p[colnum]) for p in [(1,.7,0,0,.8),(12,.7,0,0,1),(16,.93,0,.92,0),(29,.65,0,.75,0),(39,.61,0,.47,0),(44,0,.95,0,.1),(59,0,.61,0,.8),(63,0,0,0,0),(69,1,0,0,0),(83,.91,0,0,0),(87,0,.86,0,0),(94,0,.36,0,0),(108,0,.1,0,0)]]
  for f,v in track:key.value=v;key.keyframe_insert(data_path='value',frame=f)
s.frame_set(81)
b.data.texts.remove(b.data.texts['V3 • Read me'])
b.data.texts.new('V4 • Read me').write('B / 1–108 / 24 fps. Maoli • motion controls: Pose Mode. Point = pointing arm, Open = open arm. Glove digit controls: animated empties. Inlaid cobalt: glance and blink shape keys. V3 legacy poses disabled.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Maoli-B-motion.blend'))
if '--' in sys.argv:
 s.eevee.taa_render_samples=5;s.render.resolution_percentage=63
 for n in sys.argv[sys.argv.index('--')+1:]:
  s.frame_set(int(n));s.render.filepath=str(D/'qa'/('p'+n+'.png'));b.ops.render.render(write_still=True)

