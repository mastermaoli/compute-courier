"""Apply to a copy of V4. Replace the two B necks, retain the V4 animation."""
import bpy as b, math, sys
from math import sin,cos,tau
from mathutils import Vector as V,Matrix
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene
b.context.preferences.filepaths.save_version=0
seated=b.data.collections['V4 • B | performance']
stand=b.data.collections['V3 • B | Standing']
rig=next(o for o in seated.objects if o.type=='ARMATURE')
def pick(c,prefix):return next(o for o in c.objects if o.name.startswith(prefix))
def objmesh(o,rows,cap=True):
 n=len(rows[0]);verts=[v for row in rows for v in row];faces=[]
 for k in range(len(rows)-1):
  for j in range(n):
   a=k*n+j;c=k*n+(j+1)%n;faces.append((a,c,c+n,a+n))
 if cap:faces.extend([list(reversed(range(n))),list(range(len(verts)-n,len(verts)))])
 data=o.data;data.clear_geometry();data.from_pydata(verts,[],faces);data.update()
 data.polygons.foreach_set('use_smooth',[True]*len(faces))
def change(c):
 seat=c==seated
 root=pick(c,'Maoli B');h=pick(c,'Head • B');o=pick(c,'Velvet • B')
 b.data.objects.remove(pick(c,'Neck.'),do_unlink=True)
 h.location.z-=.037
 rest=h.location+(rig.data.bones['Look'].tail_local if seat else V())
 matrix=Matrix.LocRotScale(rest,h.rotation_euler,h.scale)
 inv=matrix.inverted()
 # The same 72 meridians now run from the shoulder opening to the crown.
 # Blend forward-projecting chin into the throat and keep the nape full.
 n=72;angles=[tau*i/n for i in range(n)]
 rows=[];weights=[]
 for z,w,r,y,wt in [(5.26,.24,.204,-.006,0),(5.36,.216,.178,-.009,0),(5.425,.191,.164,-.012,.03),(5.48,.171,.158,-.016,.18),(5.519,.168,.163,-.021,.44)]:
  row=[]
  for a in angles:
   t=a+h.rotation_euler.z;flank=sin(t)**2
   row.append(inv@V(((w+.005*sin(3*t))*sin(t),y-r*cos(t),z+.012*flank)))
  rows.append(row);weights.append(wt)
 for z,w,depth,y,drop,wt in [(-.443,.18,.195,.058,.011,.69),(-.424,.2,.224,.036,.016,.9),(-.399,.226,.252,.013,.011,1)]:
  rows.append([(w*sin(t),y-depth*cos(t),z-drop*cos(t)+.014*max(0,-cos(t))) for t in angles])
  weights.append(wt)
 original=[v.co.copy() for v in o.data.vertices]
 for i in range(2,9):
  rows.append(original[n*i:n*(i+1)]);weights.append(1)
 objmesh(o,rows);o.name='B • Jaw to shoulder'
 if seat:
  o.parent=root;o.location=rest;o.rotation_euler=h.rotation_euler;o.scale=h.scale
  for name in ('Spine','Look'):
   vg=o.vertex_groups.new(name=name)
   for i,w in enumerate(weights):vg.add(list(range(i*n,i*n+n)),w if name=='Look' else 1-w,'REPLACE')
  skin=o.modifiers.new('Neck • distributed turn','ARMATURE');skin.object=rig;skin.use_deform_preserve_volume=True
  o.modifiers.move(1,0)
  # Rest-space coordinates keep the brush grain fixed through rotations.
  uv=o.data.attributes.new(name='rest_ink',type='FLOAT_VECTOR',domain='POINT')
  for a,v in zip(uv.data,o.data.vertices):a.vector=v.co
  mat=o.active_material.copy();mat.name='B • graphite | rest ink';o.active_material=mat
  nt=mat.node_tree;mapping=next(x for x in nt.nodes if x.type=='MAPPING')
  tex=nt.nodes.new('ShaderNodeAttribute');tex.attribute_name='rest_ink';tex.location=(-1500,-350)
  nt.links.new(tex.outputs['Vector'],mapping.inputs['Vector'])
 # Soften the short brush tips at the turn under the jaw.
 for edge in [a for a in h.children if a.name.startswith('Dry edge')]:
  pts=edge.data.splines[0].bezier_points;z=pts[1].co.z
  if z<-.292:
   for pt in pts:pt.radius*=max(0,(z+.356)/.064)
 # A folded mint rib that rises towards the nape.
 rib=pick(c,'Neck rib');rows=[]
 for z,w,r,k in [(5.22,.37,.322,0),(5.314,.336,.29,.2),(5.403,.287,.261,.7),(5.446,.25,.233,.94),(5.456,.232,.216,1),(5.452,.209,.19,1),(5.427,.177,.152,.9),(5.363,.155,.136,.3)]:
  rows.append([(w*sin(a),-.004-r*cos(a),z+k*(.023-.024*cos(a)+.006*sin(3*a))) for a in angles])
 objmesh(rib,rows,False)
 rib.modifiers[0].render_levels=2
 rib.name='B • turned collar'
def studio(version):
 for c in s.collection.children:
  if c==stand or c.name=='V3 • Photostage':c.hide_render=c.hide_viewport=False
  else:c.hide_render=c.hide_viewport=True
 s.camera=b.data.objects['Orthographic'];cam=s.camera
 cam.location=(35,-14,6.44);cam.data.ortho_scale=1.988
 s.render.resolution_x=960;s.render.resolution_y=960;s.eevee.taa_render_samples=18
 for deg in [0,-45,-90]:
  pick(stand,'Maoli B').rotation_euler.z=math.radians(deg)
  s.render.filepath=str(D/'stills'/f'{version}-{abs(deg)}.png')
  b.ops.render.render(write_still=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'old' in args:studio('v4')
else:
 change(seated);change(stand)
 seated.name='V5 • B | performance';stand.name='V5 • B | Standing'
 s.name='Courier | B • V5';s.render.filepath='//frames/B-'
 s.frame_set(81)
 b.ops.wm.save_as_mainfile(filepath=str(D/'Maoli-B-V5.blend'))
 if 'new' in args:studio('v5')

