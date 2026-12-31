# Blender 5.3 / Maoli 03 : authored meshes, no image assets
import bpy as b, math, sys, random
from mathutils import Vector as V, Matrix, Euler
from math import sin,cos,pi,tau,exp,radians as rad,sqrt
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene;s.frame_set(252)
b.context.preferences.filepaths.save_version=0
def collection(name):
 global col
 col=b.data.collections.new(name);s.collection.children.link(col);return col
def obj(p,n,pos,d=None):
 o=b.data.objects.new(n,d);col.objects.link(o);o.parent=p;o.location=pos
 if not d:o.empty_display_size=.08
 return o
O=(0,0,0)
def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def mat(n,h,r=.6,met=0,grain=0,emit=0):
 m=b.data.materials.new('03 '+n);m.use_nodes=True;m.diffuse_color=(*rgb(h),1)
 nodes=m.node_tree.nodes;ln=m.node_tree.links.new;bs=nodes.get('Principled BSDF').inputs;bs['Base Color'].default_value=m.diffuse_color
 bs['Roughness'].default_value=r;bs['Metallic'].default_value=met;bs['Specular IOR Level'].default_value=.26
 if emit:bs['Emission Color'].default_value=m.diffuse_color;bs['Emission Strength'].default_value=emit
 if grain:
  t=nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=grain;t.inputs['Detail'].default_value=2.6
  a=nodes.new('ShaderNodeBump');a.inputs['Strength'].default_value=.31;a.inputs['Distance'].default_value=.009
  ln(t.outputs['Fac'],a.inputs['Height']);ln(a.outputs[0],bs['Normal']);bs['Sheen Weight'].default_value=.083
 return m
def faceShader(n,rough):
 m=mat(n,'090A0D',.88);nodes=m.node_tree.nodes;ln=m.node_tree.links.new
 def N(t,x,y):
  a=nodes.new('ShaderNode'+t);a.location=(x,y);return a
 bs=nodes.get('Principled BSDF').inputs;bs['Specular IOR Level'].default_value=.125
 co=N('TexCoord',-1490,0);mp=N('Mapping',-1260,0);mp.inputs['Rotation'].default_value=(0,.19,0);mp.inputs['Scale'].default_value=(1,1,16 if rough else 4)
 ln(co.outputs['Object'],mp.inputs['Vector'])
 t=N('TexNoise',-1030,0);t.inputs['Scale'].default_value=8 if rough else 26;t.inputs['Detail'].default_value=4;t.inputs['Distortion'].default_value=.31
 ln(mp.outputs[0],t.inputs['Vector'])
 cr=N('ValToRGB',-760,100);r=cr.color_ramp;r.elements[0].position=.41;r.elements[1].position=.68
 r.elements[0].color=(*rgb('040509' if rough else '080910'),1);r.elements[1].color=(*rgb('383A43' if rough else '191A23'),1)
 ln(t.outputs[0],cr.inputs[0]);ln(cr.outputs[0],bs['Base Color'])
 a=N('Bump',-540,-160);a.inputs['Strength'].default_value=.17;a.inputs['Distance'].default_value=.004;ln(t.outputs[0],a.inputs['Height']);ln(a.outputs[0],bs['Normal'])
 return m
fa=faceShader('A | carbon',False);fb=faceShader('B | graphite',True)
black=mat('Raglan black','13131B',.76,grain=167);deep=mat('India ink','060609',.91);chalk=mat('Dry brush','272932',.86)
blue=mat('Cobalt','1032BF',.64,.0,0,.24)
blue.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.062
orange=mat('Mandarin','CD4805',.82,grain=138);rib=mat('Tangerine ply','D55107',.78,grain=134);cinn=mat('Burnt orange','B93706',.83,grain=106)
mint=mat('Fleece','61ACA6',.75,grain=196);lining=mat('Vanilla jersey','E6D2AE',.76,grain=188);edge=mat('Seafoam','60ACA9',.71,grain=130)
teal=mat('Lagoon','187F8A',.74,grain=129);pink=mat('Raspberry','D43061',.64);blush=mat('Petal','FD8693',.69);aqua=mat('Pool','56C2BC',.7)
honey=mat('Gold','FFAF10',.34,.11,0,.11);amber=mat('Saffron','E18708',.52);butter=mat('Lemon','FFC43D',.71)
red=mat('Pepper','C12B0B',.38);crust=mat('Crust','ED8622',.52,grain=67);cheese=mat('Cheese','FFC53A',.55)
steel=mat('Pewter','ADB5BA',.31,.65);pants=mat('Night twill','1C2734',.78,grain=231);p2=mat('Pocket','293443',.77,grain=160)
rubber=mat('Outsole','0F1823',.6);shoe=mat('Bone leather','E3E0CB',.5,grain=102)
def mesh(p,n,vs,fs,m,sub=0,be=0,smooth=True):
 d=b.data.meshes.new(n);d.from_pydata(vs,[],fs);d.materials.append(m);d.update()
 if smooth:d.polygons.foreach_set('use_smooth',[True]*len(fs))
 o=obj(p,n,O,d)
 if sub:
  a=o.modifiers.new('Surface','SUBSURF');a.levels=min(1,sub);a.render_levels=sub
 if be:
  a=o.modifiers.new('Edgebreak','BEVEL');a.width=be;a.segments=3;a.harden_normals=True
 return o
def box(p,pos,d,m,be=.009,n='Detail'):
 vs=[(i*d[0]/2,j*d[1]/2,k*d[2]/2) for k in [-1,1] for j in [-1,1] for i in [-1,1]]
 o=mesh(p,n,vs,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,0,4,6),(1,3,7,5),(3,2,6,7)],m,0,be,False);o.location=pos;return o
def rings(p,n,rows,m,sub=1,cap=True):
 N=len(rows[0]);vs=sum(rows,[]);fs=[]
 for k in range(len(rows)-1):
  for i in range(N):
   a=k*N+i;c=k*N+(i+1)%N;fs.append((a,c,c+N,a+N))
 if cap and N<100:fs.extend([tuple(reversed(range(N))),tuple(range(len(vs)-N,len(vs)))])
 return mesh(p,n,vs,fs,m,sub)
def loft(p,n,data,m,N=40,sub=1):
 return rings(p,n,[[(x*sin(tau*i/N)+((v+[0])[0]),-y*cos(tau*i/N)+((v+[0,0])[1]),z) for i in range(N)] for z,x,y,*v in data],m,sub)
def orb(p,pos,d,m,N=24):
 o=loft(p,'Form',[(d[2]*sin(a),d[0]*cos(a),d[1]*cos(a)) for a in [(i/(N//2)-.5)*3.139 for i in range(N//2+1)]],m,N,0)
 o.location=pos;return o
def line(p,pts,r,m,loop=False,soft=True,w=None,n='Topstitch'):
 c=b.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.resolution_u=5;c.use_fill_caps=True
 sp=c.splines.new('BEZIER' if soft else 'POLY');q=sp.bezier_points if soft else sp.points;q.add(len(pts)-1)
 for i,pt in enumerate(pts):
  q[i].co=pt if soft else (*pt,1)
  if soft:q[i].handle_left_type=q[i].handle_right_type='AUTO'
  if w:q[i].radius=w[i]
 sp.use_cyclic_u=loop;c.materials.append(m);return obj(p,n,O,c)
def axis(p,name,x,y):
 g=obj(p,name,x);delta=V(y)-V(x);g.rotation_euler=delta.to_track_quat('Z','Y').to_euler();return g,delta.length
def interp(data,z):
 for a,c in zip(data,data[1:]):
  if z<=c[0]:
   t=max(0,(z-a[0])/(c[0]-a[0]));return [u+(v-u)*t for u,v in zip(a[1:],c[1:])]
 return data[-1][1:]
def oval(t):return sin(t),-cos(t)
def headmodel(p,variant):
 h=obj(p,'Head • '+variant,(0,-.115,6.005));h.scale=(.959,)*3
 data=[(-.451,.071,.104,-.022),(-.408,.202,.207,-.032),(-.321,.31,.299,-.014),(-.204,.391,.361,0),(-.087,.432,.389,0),(.05,.437,.394,0),(.198,.416,.377,.013),(.372,.34,.316,.018),(.467,.196,.185,.031)]
 def surface(t,z,offset=0):
  w,d,y=interp(data,z);return ((w+offset)*sin(t),y-(d+offset)*cos(t),z)
 loft(h,'Velvet • '+variant,[(z,w,d,0,y) for z,w,d,y in data],fa if variant=='A' else fb,72,2)
 if variant=='B':
  rnd=random.Random(73);R=rnd.uniform
  for i in range(44):
   z=-.332+i*.0142;ang=R(.104,.172);phase=R(0,7)
   t1=R(-2.75,-1.3);t2=R(1.1,2.85)
   if i%4==1:t1=R(-1.6,.2)
   if i%4==2:t2=R(-.06,1.82)
   vs=[];fs=[]
   for k in range(57):
    u=k/56;t=t1+(t2-t1)*u;zc=z+ang*sin(t)*.68+.006*sin(t*3+phase);th=(.003 if i%3 else .009)*R(.51,1.34)*sin(pi*u)**.39
    oo=.0015+.0012*sin(phase)+.001*(i%3)
    for sg in [-1,1]:vs.append(surface(t,zc+th*sg,oo))
    if k:fs.append((2*k-2,2*k,2*k+1,2*k-1))
   mesh(h,'Graphite hatch',vs,fs,chalk if i%4==2 else deep)
  for sg in [-1,1]:
   for i in range(22):
    z=-.29+i*.024+R(-.01,.01);t=sg*1.41;v=V(surface(t,z+.076*sg,.002))
    line(h,[v-V((sg*.064,.018,.009*sg)),v,v+V((sg*R(.012,.047),-.008,sg*.009))],R(.0016,.007),deep,w=[.18,1,.03],n='Dry edge')
 # Low relief cobalt ovals are built in angular coordinates on the cheek.
 for j in [-1,1]:
  rows=[]
  for r,off in [(1,.005),(.986,.008),(.957,.010),(.8,.011),(.48,.012),(.001,.0125)]:
   row=[]
   for a in [tau*i/56 for i in range(56)]:
    z=.006+.137*r*sin(a);t=j*.352+.211*r*cos(a)-.13*z
    row.append(sum((V(surface(t,z+dz,off)) for dz in (-.03,-.015,0,.015,.03)),V())*.2)
   rows.append(row)
  rings(h,'Inlaid cobalt',rows,blue,1,False)
 zig=[(-.684,-.241),(-.434,-.158),(-.168,-.226),(.081,-.147),(.314,-.211),(.532,-.142),(.744,-.19)]
 pts=[surface(t,z,.017) for t,z in zig];line(h,pts,.0178,honey,False,False,n='Bolt')
 for q in pts:orb(h,q,(.0178,)*3,honey,14)
 sl=obj(h,'Hot slice',surface(.528,-.145,.027));sl.rotation_euler=(.53,-.745,.33)
 o=mesh(sl,'Mozzarella',[ (x,y,z) for y in [-.02,.014] for x,z in [(0,.01),(-.098,-.212),(0,-.23),(.098,-.212)]],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],cheese,0,.006,False)
 line(sl,[(-.104,0,-.21),(0,0,-.233),(.104,0,-.21)],.025,crust)
 for j in [-1,1]:orb(sl,(j*.103,0,-.21),(.025,)*3,crust)
 for x,z,r in [(.012,-.09,.018),(-.033,-.156,.026),(.043,-.174,.022)]:orb(sl,(x,-.019,z),(r,.008,r),red)
 # Crown with fluted surface and a separate folded, rib-knit brim.
 hat=obj(h,'Beanie',(-.014,.001,.225));hat.rotation_euler=(.095,-.19,-.028)
 for k,(spec,m,n) in enumerate([([(-.01,.422,0),(.109,.451,0),(.184,.437,-.012),(.263,.403,-.029),(.327,.34,-.051),(.39,.243,-.069),(.433,.127,-.078),(.445,.026,-.083)],orange,84),([(-.057,.426,0),(-.047,.451,0),(-.021,.471,0),(.027,.478,0),(.096,.472,0),(.129,.459,0),(.139,.438,0)],rib,104)]):
  rows=[]
  for z,r,x in spec:
   row=[]
   for i in range(n*4):
    t=i*tau/(n*4);f=r*(1+.009*cos(n*t)+(.026*sin(7*t+z*16)+.006*cos(12*t-6*z))*(1-k))
    row.append((x+f*sin(t),-.913*f*cos(t),z+.023*cos(t)+.007*sin(3*t+.4)))
   rows.append(row)
  rings(hat,'Rib • brim' if k else 'Rib • crown',rows,m,1)
  if not k:orb(hat,(-.083,0,.432),(.054,.052,.022),orange)
  for i in range(n):
   t=(i+.5)*tau/n
   line(hat,[(x+r*sin(t),-.913*r*cos(t),z+.023*cos(t)+.007*sin(3*t+.4)) for z,r,x in spec],.0015,cinn,soft=False,n='Knit valley')
 return h


# Garment surface and warp-following screen prints
def motif(p,fn,t,z,r,k,radx=.54):
 def run(a,sc):
  x=cos(a);y=sin(a)
  if k==1:
   l=(a/tau*3)%3;i=int(l);u=l-i
   tri=[(-1,-.73),(.96,-.65),(-.21,1),(-1,-.73)]
   x,y=[a1+(a2-a1)*u for a1,a2 in zip(tri[i],tri[i+1])]
  if k==2:
   x,y=[math.copysign(abs(v)**.38,v)*.854 for v in (x,y)]
   x,y=.9*x-.41*y,.41*x+.9*y
  return fn(t+x*r*sc/radx,z+y*r*sc,.0047)
 rows=[[run(tau*i/48,(k+.01)/12.01) for i in range(48)] for k in range(13)]
 o=rings(p,'Printed geometry',list(reversed(rows)),[aqua,blush,butter][k],0,False)
 line(p,rows[-1],.0087,[teal,pink,amber][k],True,False,n='Printed keyline')
def fabric(p,seat):
 data=[(3.206,.653,.452),(3.249,.665,.457),(3.365,.66,.451),(3.413,.652,.436),(3.486,.674,.448),(3.573,.634,.414),(3.7,.644,.409),(3.896,.604,.389),(4.095,.582,.379),(4.35,.608,.39),(4.733,.68,.438),(4.951,.72,.415),(5.134,.727,.368),(5.253,.629,.31),(5.36,.366,.246),(5.43,.234,.205)]
 def F(t,z,off=0):
  w,d=interp(data,z)
  r=(.018*sin(t*7+z*1.9)+.011*sin(t*11-z*2.4)+.013*sin(4*t-.4*z))*exp(-((z-4.1)/.78)**2)+.018*sin(z*32+3*sin(3*t+z))*exp(-((z-3.64)/.28)**2)
  r+=.016*sin(31*z+9*cos(t*2+1))*exp(-((z-4.78)/.31)**2)*sin(t)**2
  lift=.35*max(0,cos(t))**.48*max(0,1-(z-3.207)/1.03)**1.45 if seat else 0
  return ((w+r+off)*sin(t),-(d+r+off)*cos(t),z+lift)
 rings(p,'Hoodie • drape',[[F(tau*i/96,z) for i in range(96)] for z in [3.207+j*.021 for j in range(106)]],mint,1)
 rings(p,'Waist rib',[[F(tau*i/96,z,.009) for i in range(96)] for z in (3.21,3.22,3.35,3.374)],edge,1)
 for j in [-1,1]:
  for dt in (.032,.055):
   line(p,[F(dt*j,z,.008) for z in [3.26+i*.031 for i in range(56)]],.009,teal if dt==.032 else edge)
  line(p,[F(j*1.47,z,.003) for z in [3.38+i*.038 for i in range(39)]],.005,edge)
  # Kangaroo pockets follow the same folds.
  def pocket(u,v):return F(j*(.072+u*(.817-v*.433)),3.468+v*.595,.011)
  vs=[pocket(i/16,k/24) for k in range(25) for i in range(17)]
  fs=[(i,i+1,i+18,i+17) for i in range(408) if i%17!=16]
  mesh(p,'Pocket',vs,fs,mint)
  line(p,[pocket(1,i/18) for i in range(19)],.019,edge)
  line(p,[pocket(i/17,1) for i in range(18)],.006,edge)
 for i in range(88):
  z=3.27+i*.019
  box(p,F(0,z,.01),(.029,.011,.008),steel,.002)
 box(p,F(0,4.918,.029),(.046,.024,.086),steel,.008)
 for x,z,r,k in [(-.656,4.814,.113,1),(.55,4.967,.09,2),(.791,4.591,.099,0),(-.438,4.391,.113,0),(-.902,4.144,.084,2),(.392,4.228,.111,2),(.917,3.89,.096,1),(-1.127,3.641,.101,0),(-2.09,4.56,.093,1),(2.39,4.339,.115,0),(3.06,4.081,.109,2),(-2.433,3.793,.114,0),(2.135,3.68,.104,2)]:motif(p,F,x,z,r,k,.657)
 # hood: outer shell and separate turned lining
 def H(t,h,off):
  return ((.423+off)*sin(t),.042-(.422+off)*cos(t),5.263-.244*cos(t)-.086*cos(2*t)+h+.022*sin(3*t))
 spec=[(-.15,-.113),(-.094,.017),(-.05,.12),(.006,.145),(.073,.089),(.114,.108),(.16,.075),(.14,.016),(.07,-.088),(-.182,-.156)]
 def fold(t,z):
  w,d,y=interp([(4.45,.085,.053,.413),(4.58,.269,.146,.409),(4.807,.421,.209,.391),(5.153,.456,.236,.379),(5.43,.371,.184,.362)],z)
  return w*sin(t),y-(d+.027*sin(7*t+z*3)+.022*sin(29*z+sin(t*3)*3)*sin(t)**2)*cos(t),z+.051*sin(3*t)*sin((z-4.45)*pi)
 rings(p,'Hood • fold',[[fold(tau*i/64,4.45+k*.021) for i in range(64)] for k in range(47)],mint,1)
 line(p,[fold(pi,4.49+.022*k) for k in range(40)],.006,edge)
 loft(p,'Neck rib',[(5.254,.374,.286),(5.33,.317,.249),(5.413,.26,.251),(5.44,.228,.213)],edge)
 rings(p,'Hood shell',[[H(tau*i/72,h,r) for i in range(72)] for h,r in spec[:6]],mint,2,False)
 rings(p,'Cotton lining',[[H(tau*i/72,h,r) for i in range(72)] for h,r in spec[4:]],lining,2,False)
 line(p,[H(tau*i/72,.102,.109) for i in range(72)],.008,lining,True)
 loft(p,'Neck',[(5.11,.219,.205),(5.376,.222,.199),(5.56,.189,.175,0,-.015),(5.76,.214,.21,0,-.034),(5.86,.239,.237,0,-.034)],fa)
 for j in [-1,1]:
  x=j*.15
  a=H(.326*j,.077,.113)
  orb(p,a,(.036,.023,.036),steel)
  pts=[a,(x,-.523,4.935),(x*.89,-.509,4.737+j*.024),(x*1.04,-.48,4.605+j*.044)]
  line(p,pts,.014,lining)
  line(p,[pts[-1],V(pts[-1])-V((0,0,.081))],.016,steel)
def digit(parent,pts,r):
 line(parent,pts,r,black,w=[1.03,1,.914,.807],n='Glove digit')
 orb(parent,pts[-1],(r*.801,)*3,black,16)
def glove(p,w,aim,point,sign):
 g=obj(p,'Glove',w);g.scale=(1.14,)*3
 orb(p,w,(.103,.103,.105),black)
 if not point and w.z<3.3 and sign<0:g.scale.x*=-1
 if point:g.rotation_euler=(0,rad(86),rad(-10))
 elif w.z>3.3:g.rotation_euler=(rad(-78),rad(-5),rad(174))
 else:g.rotation_euler=(rad(172),rad(4*sign),rad(sign*57))
 loft(g,'Palm',[(0,.085,.077),(.091,.12,.076),(.189,.134,.069),(.245,.101,.053)],black,36,2)
 for i in range(4):
  x=(i-1.5)*.062;L=[.205,.226,.204,.16][i]
  if point and i==0:q=[(x,0,.189),(x-.008,-.013,.293),(x-.012,-.026,.406),(x-.013,-.033,.482)]
  elif point:q=[(x,0,.19),(x,-.023,.276),(x,-.089,.264),(x,-.108,.176+i*.008)]
  else:q=[(x,0,.197),(x*1.062,-.012,.217+L*.383),(x*1.04,-.041,.206+L*.738),(x,-.072,.201+L*.923)]
  digit(g,q,.031 if i<3 else .027)
 digit(g,[(-.083,-.023,.087),(-.133,-.065,.129),(-.132,-.107,.177),(-.078,-.136,.20)] if point else [(-.083,-.026,.091),(-.14,-.061,.149),(-.155,-.095,.201),(-.151,-.102,.254)],.042)
def sleeve(p,j,seated):
 point=seated and j==1
 S=V((j*.625,0,5.018))
 if point:E=V((1.696,-.341,4.681));W=V((2.698,-.708,5.018))
 elif seated:E=V((-.931,-.176,3.951));W=V((-.879,-1.152,3.788))
 else:E=V((j*.941,.049,3.968));W=V((j*1.033,-.101,2.952))
 us=[(0,.055),(.016,.173),(.044,.251),(.085,.285),(.156,.289),(.292,.264),(.383,.242),(.425,.245),(.458,.213),(.487,.252),(.506,.213),(.535,.234),(.611,.218),(.736,.19),(.816,.205),(.841,.185),(.874,.207),(.905,.188),(.923,.151),(.935,.145)]
 def C(u):
  a,b=(E-S).normalized(),(W-E).normalized()
  start=S-a*.226;d=u*2-1
  return (E+((E-start)+(W-E))*.5*d+((W-E)-(E-start))*.5*sqrt(d*d+.013))
 def F(t,u,off=0):
  z=(C(u+.001)-C(u-.001)).normalized();x=z.cross(V((0,-1,0))).normalized();y=z.cross(x)
  r=interp(us,u)[0];r+=off+.008*sin(5*t+u*4)+.009*cos(8*t+u*6)+.016*sin(78*u+3*sin(2*t+u*4))*(exp(-((u-.484)/.126)**2)+exp(-((u-.842)/.066)**2))
  return C(u)+r*(sin(t)*x-cos(t)*y)
 rings(p,'Articulated sleeve',[[F(i*tau/52,u*.935/99) for i in range(52)] for u in range(100)],mint,1)
 for t,u,k in [(-.37*j,.307,0),(.261*j,.635,1),(-.269*j,.785,2),(2.03*j,.294,1),(2.882,.712,0)]:
  # Ellipse in sleeve coordinates
  def wrap(a,z,r):return F(a,u+(z-u)/2.23,r+.004)
  motif(p,wrap,t,u,.088,k,interp(us,u)[0])
 cuff,L=axis(p,'Rib cuff',C(.89),W)
 loft(cuff,'Cuff',[(0,.144,.144),(.023,.149,.149),(L-.032,.126,.126),(L,.118,.118)],edge,40,1)
 for i in range(48):
  a=i*tau/48;line(cuff,[(.143*sin(a),.143*cos(a),.03),(.124*sin(a),.124*cos(a),L-.03)],.0025,edge,soft=False)
 loft(cuff,'Hem',[(L-.034,.123,.123),(L-.021,.127,.127),(L,.116,.116)],lining,40,1)
 glove(p,W,E,point,j)


def runner(p,j,pos,ang):
 g=obj(p,'Runner',pos);g.rotation_euler.z=ang
 def outline(t,z,w,l,y):
  return (w*sin(t)*(1+.126*cos(t)),y-l*cos(t),z)
 for spec,m in [([(0,.164,.445,-.117),(.023,.194,.469,-.121),(.073,.195,.47,-.121)],rubber),([(.053,.193,.472,-.12),(.079,.202,.476,-.12),(.154,.204,.47,-.12),(.177,.189,.45,-.12)],shoe),([(.151,.187,.452,-.12),(.22,.19,.442,-.114),(.283,.178,.388,-.079),(.316,.173,.269,-.018),(.461,.15,.185,.047),(.48,.141,.177,.061)],p2)]:
  rings(g,'Runner',[[outline(i*tau/52,*r) for i in range(52)] for r in spec],m,1)
 for sign in [-1,1]:
  line(g,[(sign*.194,-.218,.218),(sign*.188,-.11,.273),(sign*.171,.048,.237),(sign*.149,.178,.314)],.023,edge)
  line(g,[(sign*.197,-.152,.111),(sign*.182,.059,.115),(sign*.132,.219,.118)],.011,orange)
 for i in range(5):
  y=-.372+.056*i;z=.295+.025*i
  line(g,[(-.106,y,z-.044),(0,y-.008,z),(.106,y,z-.044)],.014,shoe)
 box(g,(0,.231,.35),(.064,.034,.19),orange)
def legs(p,j,seated):
 if seated:
  thigh,L=axis(p,'Thigh',(j*.303,.087,3.245),(j*.434,-1.385,3.185))
  calf,M=axis(p,'Lower',(j*.434,-1.337,3.188),(j*.498,-1.78,1.642))
  foot=(j*.498,-1.78,1.301)
 else:
  thigh,L=axis(p,'Thigh',(j*.284,0,3.335),(j*.383,-.084,1.852))
  calf,M=axis(p,'Lower',(j*.383,-.084,1.864),(j*.449,.033,.381))
  foot=(j*.449,.033,0)
 def part(g,spec):
  rings(g,'Tailored twill',[[((w+.009*sin(5*t+z*4))*sin(t),-(d+.009*cos(t*4-z*9))*cos(t),z+.024*sin(t*2+z*6)) for t in [tau*i/44 for i in range(44)]] for z,w,d in spec],pants,2)
 part(thigh,[(-.167,.21,.227),(-.091,.309,.322),(.21,.338,.35),(.68,.303,.313),(L-.32,.244,.238),(L-.193,.256,.278),(L-.114,.218,.229),(L,.242,.254),(L+.166,.189,.187),(L+.225,.063,.061)])
 part(calf,[(-.153,.21,.221),(.002,.219,.245),(.11,.245,.236),(.175,.207,.207),(.21,.233,.232),(.447,.214,.225),(M-.38,.169,.187),(M-.28,.199,.203),(M-.19,.179,.178),(M-.12,.204,.211),(M-.05,.162,.172),(M+.059,.152,.154)])
 if not seated:
  g=obj(p,'Cargo panel',(j*.618,-.053,2.669));g.rotation_euler.y=-j*.073
  box(g,O,(.069,.388,.436),p2,.03);box(g,(j*.027,0,.149),(.062,.399,.119),pants,.025)
  box(g,(j*.066,-.105,.157),(.015,.064,.065),orange)
 runner(p,j,foot,rad(j*13))
def character(v,seat):
 p=obj(None,'Maoli '+v+(' • reach' if seat else ' • neutral'),(-3.245,-7.521,2.04-.795*2.99) if seat else (35,0,.002))
 p.scale=(.795,)*3 if seat else (1,)*3
 p.rotation_euler.z=.07 if seat else 0
 fabric(p,seat);h=headmodel(p,v);h.rotation_euler=(.019,-.078,.328) if seat else (0,0,0)
 if seat:orb(p,(0,0,3.165),(.561,.353,.317),pants,32)
 else:
  loft(p,'Tailored yoke',[(2.793,.093,.079),(2.847,.272,.193),(2.912,.537,.296),(3.132,.626,.364),(3.325,.6,.352)],pants,52,2)
  line(p,[(.015,-.348,3.218),(.023,-.355,3.11),(.025,-.335,3.026),(.0,-.297,2.949)],.007,p2)
 for j in [-1,1]:sleeve(p,j,seat);legs(p,j,seat)
 return p
old=b.data.objects['Courier']
for o in [old,*old.children_recursive]:o.hide_render=True;o.hide_viewport=True
for c in s.collection.children:
 if c.name.startswith('09'):c.hide_render=True;c.hide_viewport=True
roots={}
for k in 'AB':
 for seat in [True,False]:
  group=collection('V3 • '+k+(' | 252' if seat else ' | Standing'))
  roots[k,seat]=(group,character(k,seat))
group=collection('V3 • Photostage')
def lamp(at,tgt,h,power,size,w=0):
 l=b.data.lights.new('Softbox','AREA');l.shape='RECTANGLE' if w else 'DISK';l.size=size;l.color=rgb(h);l.energy=power
 if w:l.size_y=w
 o=obj(None,'Softbox',at,l);o.rotation_euler=(V(tgt)-V(at)).to_track_quat('-Z','Y').to_euler();return o
lamp((-4.96,-6.76,5.63),(-3.3,-7.5,4.15),'FFB358',186,1.34,.56)
lamp((34, -4,8.4),(35,0,3.7),'FFE7C7',711,4)
lamp((38.3,-2.2,5.76),(35,0,4.2),'ABDFFF',373,3.1)
lamp((33.21,1.9,7.3),(35,0,4.6),'FFB465',914,2.55,1)
lamp((37.16,2.37,4.74),(35,0,3.56),'5FBFF6',572,2.33,1)
studio=mat('Slate','1F3546',.91)
box(None,(35,0,-.6),(23,24,1.2),studio)
bg=mesh(None,'Backdrop',[(x+35,y,z) for y,z in [(2,0),(3,0),(4,.35),(4.75,1.3),(5.25,2.81),(5.25,15)] for x in [-12,12]],[(i,i+1,i+3,i+2) for i in range(0,10,2)],studio,2)
cam=obj(None,'Orthographic', (35,-14,4.018),b.data.cameras.new('Ortho'))
cam.rotation_euler.x=pi/2-.048;cam.data.type='ORTHO';cam.data.ortho_scale=7.46
hero=s.camera
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.frame_set(252)
def activate(v,seat,angle=0):
 for o in [old,*old.children_recursive]:o.hide_render=o.hide_viewport=v!='V2'
 for (k,x),(cl,r) in roots.items():
  cl.hide_render=cl.hide_viewport=not(k==v and x==seat)
  if not x:r.rotation_euler.z=angle
 for c in s.collection.children:
  if c.name.startswith(('01','02','03','04','05','06','07','08')):c.hide_render=c.hide_viewport=not seat
 s.camera=hero if seat else cam
activate('A',True)
s.render.resolution_x=2240;s.render.resolution_y=1260;s.eevee.taa_render_samples=32
s.render.filepath='//renders/A-252.png'
for v in 'AB':
 root=roots[v,False][1]
 b.context.view_layer.update()
 head=next(o for o in root.children if o.name.startswith('Head'))
 z=[(o.matrix_world@pt.co).z for o in [head,*head.children_recursive] if o.type=='MESH' for pt in o.data.vertices]
 print('Head',v,min(z),max(z),'ratio with hat',(max(z)-.002)/(max(z)-min(z)),flush=True)
b.data.texts.new('V3 • Read me').write('Frame 252 / static shapes only. Select V3 • A | 252 or V3 • B | 252 by toggling both viewport & render visibility on these two collections. For the full-length references use the supplied renders. Standing root X = 35. No armature or action transfer.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Maoli-V3.blend'))
if '--' in sys.argv:
 for arg in sys.argv[sys.argv.index('--')+1:]:
  mode,arg=arg.split(':');v,view=arg.split('-');seat=view=='252'
  activate(v,seat,{'side':-pi*.5,'back':pi,'three':.59}.get(view,0))
  final=mode=='final'
  w,h=((2240,1260) if seat else (1120,2100)) if final else ((960,540) if seat else (464,870))
  s.render.resolution_x=w;s.render.resolution_y=h;s.eevee.taa_render_samples=32 if final else 8
  s.render.filepath=str(D/('renders' if final else 'tests')/(arg+'.png'));b.ops.render.render(write_still=True)

