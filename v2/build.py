"""THE COMPUTE COURIER / native Blender 5.3, no external assets."""
import bpy as b, sys, random, math, time
from mathutils import Vector as V, Euler
from math import sin,cos,sqrt,atan2,pi,tau,radians as deg
from pathlib import Path
D=Path(__file__).resolve().parent
for folder in ['preflight','frames']:(D/folder).mkdir(exist_ok=True)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name='COURIER | 52s | 12fps'
FPS=12;s.frame_start=1;s.frame_end=624;s.render.fps=FPS
s.render.engine='BLENDER_EEVEE';s.eevee.taa_render_samples=6
s.render.resolution_x=640;s.render.resolution_y=360;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.compression=14
s.render.filepath='//frames/C_';s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Blue hour');s.world.color=(.053,.087,.139);s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.014,.038,.066,1)
b.context.preferences.filepaths.save_version=0
random.seed(501);U=random.uniform;choose=random.choice
O=(0,0,0)
def group(n):
 global col
 col=b.data.collections.new(n);s.collection.children.link(col)
def link(n,data,p,at):
 o=b.data.objects.new(n,data);col.objects.link(o);o.parent=p;o.location=at;return o
def rig(n,p=None,at=O):
 o=link(n,None,p,at);o.empty_display_size=.1;return o
def key(o,t,at=None,rt=None,k=None):
 for field,v in [('location',at),('rotation_euler',rt),('scale',k)]:
  if v is not None:
   setattr(o,field,(v,)*3 if isinstance(v,(int,float)) else v);o.keyframe_insert(data_path=field,frame=round(FPS*t)+1)
def gate(o,start=0,end=52):
 for t,k in [(start-1/FPS,0),(start,1),(end-1/FPS,1),(end,0)]:key(o,t,k=k)
def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def M(n,h,r=.45,met=0,e=0,grain=0):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*rgb(h),1)
 nd=m.node_tree.nodes;ln=m.node_tree.links.new;q=nd.get('Principled BSDF').inputs
 q['Base Color'].default_value=m.diffuse_color;q['Roughness'].default_value=r;q['Metallic'].default_value=met
 if e:q['Emission Color'].default_value=m.diffuse_color;q['Emission Strength'].default_value=e
 if grain:
  a=nd.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=grain;a.inputs['Detail'].default_value=2
  u=nd.new('ShaderNodeBump');u.inputs['Strength'].default_value=.19;u.inputs['Distance'].default_value=.009
  ln(a.outputs['Fac'],u.inputs['Height']);ln(u.outputs['Normal'],q['Normal'])
 return m
def mesh(n,p,at,vs,fs,m,smooth=False,bev=0):
 d=b.data.meshes.new(n);d.from_pydata(vs,[],fs);d.update();d.materials.append(m)
 if smooth:d.polygons.foreach_set('use_smooth',[True]*len(fs))
 o=link(n,d,p,at)
 if bev:
  a=o.modifiers.new('Specular edge','BEVEL');a.width=bev;a.segments=2;a.harden_normals=True
 return o
faces=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)]
def corners(d):return [(x*d[0]/2,y*d[1]/2,z*d[2]/2) for z in (-1,1) for y in (-1,1) for x in (-1,1)]
def box(p,at,d,m,be=0,n='Case',rz=0):
 o=mesh(n,p,at,corners(d),faces,m,False,be);o.rotation_euler.z=rz;return o
class Batch:
 def __init__(self,p,n):self.p=p;self.n=n;self.parts={}
 def add(self,at,d,m,rz=0,be=0):
  vs,fs=self.parts.setdefault((m,be),([],[]));i=len(vs);a=cos(rz);b1=sin(rz)
  vs.extend((at[0]+a*x-b1*y,at[1]+b1*x+a*y,at[2]+z) for x,y,z in corners(d))
  fs.extend(tuple(i+j for j in f) for f in faces)
 def end(self):
  for (m,be),(vs,fs) in self.parts.items():mesh(self.n+' / '+m.name,self.p,O,vs,fs,m,False,be)
def loft(p,at,rings,m,n=36,sub=0,name='Turned'):
 vs=[];fs=[]
 for j,(z,x,y,*offset) in enumerate(rings):
  a,c=(offset+[0,0])[:2]
  for i in range(n):
   vs.append((a+x*sin(tau*i/n),c-y*cos(tau*i/n),z))
   if j:
    l=(j-1)*n+i;r=(j-1)*n+(i+1)%n;fs.append((l,r,r+n,l+n))
 fs.extend([tuple(reversed(range(n))),tuple(range(len(vs)-n,len(vs)))])
 o=mesh(name,p,at,vs,fs,m,True)
 if sub:
  u=o.modifiers.new('Soft form','SUBSURF');u.levels=sub;u.render_levels=sub
 return o
def orb(p,at,d,m,n=24):
 return loft(p,at,[(d[2]*sin(a),d[0]*cos(a),d[1]*cos(a)) for a in [pi*(i/(n//2)-.5)*.999 for i in range(n//2+1)]],m,n)
def cyl(p,at,r,h,m,n=32):
 return loft(p,at,[(-h*.5,r*.93,r*.93),(-h*.46,r,r),(h*.46,r,r),(h*.5,r*.93,r*.93)],m,n)
def tube(p,pts,r,m,loop=False,soft=True,w=None,name='Trace'):
 c=b.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.resolution_u=5;c.use_fill_caps=True
 sp=c.splines.new('BEZIER' if soft else 'POLY');q=sp.bezier_points if soft else sp.points;q.add(len(pts)-1)
 for i,pt in enumerate(pts):
  q[i].co=pt if soft else (*pt,1)
  if soft:q[i].handle_left_type=q[i].handle_right_type='AUTO'
  if w:q[i].radius=w[i]
 sp.use_cyclic_u=loop;c.materials.append(m);return link(name,c,p,O)
def label(p,at,st,h,m,align='CENTER'):
 d=b.data.curves.new(st,'FONT');d.body=st;d.align_x=align;d.align_y='CENTER';d.size=h;d.offset=h*.009;d.materials.append(m)
 o=link(st,d,p,at);o.rotation_euler.x=pi*.5;return o
def softbox(at,target,h,power,size,shadow=False,width=0):
 l=b.data.lights.new('Panel','AREA');l.shape='RECTANGLE' if width else 'DISK';l.energy=power;l.color=rgb(h);l.size=size
 if width:l.size_y=width
 l.use_shadow=shadow;o=link('Panel',l,None,at);o.rotation_euler=(V(target)-V(at)).to_track_quat('-Z','Y').to_euler();return o
silver=M('Aluminium','A7B6C4',.25,.82);steel=M('Titanium','556779',.28,.72);gold=M('Electrum','DE9C4E',.25,.77)
board=M('Solder mask','101C29',.42,.45,0,136);black=M('Carbon','080F18',.38,.27)
glass=M('Coated glass','12394B',.14,.55);glass.node_tree.nodes.get('Principled BSDF').inputs['Coat Weight'].default_value=.68
road=M('Black chrome','24344A',.19,.65);warm=M('Amber diode','FF9D34',e=5);copper=M('Conductive ink','FF9D3C',.32,.62,.46)
aqua=M('Data','06F9EA',e=5);sky=M('Info','29CAFB',e=2.2);light=M('Paper','D1E7F5',e=1.5)
red=M('Blocked','FF2010',e=5.4);green=M('Available','53FF73',e=4.6);muted=M('Standby','56819B',e=.5)
# Slight optical halation from the practical LEDs.
tree=b.data.node_groups.new('Lens diffusion','CompositorNodeTree');s.compositing_node_group=tree
tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
a=tree.nodes.new('CompositorNodeRLayers');g=tree.nodes.new('CompositorNodeGlare');e=tree.nodes.new('NodeGroupOutput')
a.location.x=-310;e.location.x=300
for k,v in [('Type','Fog Glow'),('Quality','Low'),('Threshold',1.16),('Strength',.46),('Size',.28)]:g.inputs[k].default_value=v
tree.links.new(a.outputs['Image'],g.inputs['Image']);tree.links.new(g.outputs[0],e.inputs[0])
for file in ['city','cast','office','camera']:
 exec(compile((D/'src'/(file+'.py')).read_text(),file+'.py','exec'))
s.frame_set(1)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
b.ops.wm.save_as_mainfile(filepath=str(D/'Courier-v2.blend'))
if '--' in sys.argv:
 for n in sys.argv[sys.argv.index('--')+1:]:
  s.frame_set(int(n));s.render.filepath=str(D/'preflight'/('f'+n+'.png'));b.ops.render.render(write_still=True)

