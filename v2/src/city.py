group('01 • Substrate & die')
city=rig('CITY')
box(city,(0,0,-.43),(36,27,.85),board,.18)
box(city,(0,0,-.56),(36.09,27.08,.075),gold,.025)
box(city,(0,0,-.99),(36.4,27.4,.34),black,.1)
box(city,(0,0,-1.85),(150,150,.5),black)
A=Batch(city,'Traces')
for i in range(116):
 x=U(-16.7,16);y=U(-12.9,11);span=U(1.3,6);rise=U(.25,1.4);le=min(17-x,span);sign=choose([-1,1])
 for j in range(choose([2,3,5])):
  v=y+.103*j;d=rise*sign;c=choose([copper,gold,gold,steel]);w=choose([.016,.029,.024])
  A.add((x+le*.21,v,.018),(le*.42,w,.018),c)
  A.add((x+le*.57,v+d/2,.018),(math.hypot(le*.3,d),w,.018),c,atan2(d,le*.3))
  A.add((x+le*.86,v+d,.018),(le*.28,w,.018),c)
  A.add((x+le,v+d,.024),(.071,.074,.018),copper)
for sign in [-1,1]:
 for i in range(94):A.add((-16.6+i*.356,sign*13.12,.016),(.231,.65,.036),gold)
for i in range(4):
 x,y=[(-17,-12),(17,-12),(-17,12),(17,12)][i];cyl(city,(x,y,.04),.57,.07,gold);cyl(city,(x,y,.091),.396,.072,black)
for k,(w,h,z,m) in enumerate([(8.7,.16,.09,black),(8.32,.2,.265,gold),(7.99,.91,.818,steel),(8.47,.237,1.335,silver),(7.86,.055,1.473,black),(6.56,.152,1.56,gold),(6.43,.128,1.67,glass)]):
 box(city,(0,5.1,z),(w,w*.748,h),m,.049,'GPU stack')
for u in [-1,1]:
 for i in range(50):
  x=-3.89+i*.159
  A.add((x,5.1+u*3.006,.808),(.087,.145,.844),gold if i%5==0 else silver)
  A.add((x,5.1+u*3.098,.716),(.043,.015,.166),warm if i%8==0 else black)
  A.add((u*4.035,5.1+x*.733,.81),(.17,.063,.843),steel)
for i in range(8):
 for j in range(6):
  A.add(((i-3.5)*.769,5.1+(j-2.5)*.757,1.74),(.732,.721,.025),choose([road,glass,steel]))
  for k in range(5):A.add(((i-3.5)*.769-.26+.126*k,5.1+(j-2.5)*.757,1.76),(.042,.672,.012),black)
A.end()
group('02 • Memory district')
B=Batch(city,'Architecture')
def tower(x,y,w,d,h,kind=None):
 main=choose([glass,road,steel]);skin=choose([silver,steel,silver]);nf=max(3,int(h/.205))
 B.add((x,y,.099),(w+.23,d+.22,.2),black,be=.043)
 B.add((x,y,.216),(w+.136,d+.144,.054),gold,be=.012)
 B.add((x,y,h/2+.22),(w,d,h),main,be=.044)
 B.add((x,y,h+.23),(w+.033,d+.03,.078),skin,be=.023)
 B.add((x,y,h+.278),(w*.843,d*.818,.035),black)
 for side in (-1,1):
  for xc in [-.46,-.32,.32,.46]:
   B.add((x+xc*w,y+side*d*.503,.21+h*.5),(w*.055,.053,h),skin)
  for yc in [-.43,.43]:
   B.add((x+w*side*.5,y+yc*d,.21+h*.5),(.047,d*.075,h),skin)
  for i in range(nf):
   z=.316+i*h/nf
   B.add((x+side*w*.51,y,z),(.033,d*.714,.043),steel if i%3 else black)
   B.add((x+side*w*.519,y-d*.24,z),(.031,.044,.044),choose([warm,glass,sky,steel]))
   B.add((x,y+side*d*.506,z),(.577*w,.039,.084),black)
   for j in [-1,0,1]:
    color=kind if kind and i%3!=0 else choose([glass,glass,muted,sky,steel,warm,black])
    B.add((x+j*w*.168,y+side*(d*.5+.032),z),(.113*w,.027,.054 if not kind else .083),color)
  B.add((x+side*.45*w,y-d*.545,.28),(.06,.08,.074),warm)
 for k in range(7):B.add((x+(k-3)*w*.104,y,h+.316),(.047*w,d*.691,.075),skin)
 if h>2.7:
  B.add((x+.26*w,y,h+.5),(.032,.032,.56),silver)
  B.add((x+.26*w,y,h+.78),(.058,.058,.058),warm)
for i in range(-8,9):
 for j in range(-6,7):
  x=i*1.97+U(-.24,.24);y=j*1.901+U(-.19,.19)
  if (abs(x)<5.4 and 1<y<9.2) or (abs(x)<11.5 and -5.54<y<1.1) or (abs(x+2.6)<4.3 and -10<y<-5):continue
  if -13<x<-6 and y<5.8:continue
  if -9<x<-5 and -8<y<-3:continue
  h=U(.51,2.4) if y<8 else U(1.74,5.4)
  if y<-4 and abs(x)<12:h*=.45
  tower(x,y,U(.86,1.41),U(.91,1.42),h)
for i in range(84):
 x=U(-24,24);y=U(15,21)
 if i>48:x,y=-U(18,23),U(-16,14)
 tower(x,y,U(.7,1.7),U(1,1.8),U(1.9,6.3))
for side in [-1,1]:
 for j in range(3):
  tower(side*(7.34+j*1.558),.067,1.23,1.1,[2.43,3.45,2.82][j],green if side==1 else None)
 for j in range(2):tower(side*(8.71+j*1.64),-3.61,1.29,1.19,1.29,green if side==1 else None)
for x,y in [(-13,-7),(-11,-4),(-12,-1),(-8,2.3),(-9.6,3.28),(-11,4.7),(-11.85,-6.64),(-12.59,-7.25)]:tower(x,y,1.41,1.33,U(1.04,2.81))
B.end()
for i in range(25):
 x=choose([1,-1])*U(5.54,16);y=U(-12,-9.1)
 cyl(city,(x,y,.42),.328,.799,steel);cyl(city,(x,y,.831),.317,.063,silver)
 box(city,(x,y,.869),(.476,.034,.012),black)
group('03 • Demand / supply terminals')
for side in [-1,1]:
 x=side*8
 box(city,(x,-1.56,.871),(3.68,1.87,1.74),steel,.093)
 box(city,(x,-1.56,1.761),(3.81,1.96,.133),steel,.035)
 for k in range(19):box(city,(x+(k-9)*.183,-2.519,.86),(.082,.07,1.567),black)
 for k in [0,1]:
  if k and side>0:continue
  pane=rig('Terminal sign',city,(x,-.729,2.684))
  if side<0:gate(pane,0 if not k else 39,39 if not k else 52)
  box(pane,O,(3.35,.106,.646),black,.053)
  col1=green if side>0 else (aqua if k else red)
  label(pane,(0,-.061,.01),'AVAILABLE' if side>0 else ('ONLINE' if k else 'QUEUED'),.432,col1)
  box(pane,(0,-.061,-.304),(3.14,.02,.017),col1)
  box(pane,(0,-1.835,-1.108),(3.35,.038,.066),col1)
 for z in [-1,1]:
  box(city,(x+z*1.49,-.735,2.12),(.067,.063,.87),silver)
  box(city,(x+z*.55,-1.582,1.852),(.87,1.57,.05),road)
# The approach to the red terminal has its own lanes, with individually switched segments.
def feeder(t):
 return V((-8.04-1.52*sin(t*pi)**2-.68*sin(t*3*pi)**2,-1.62-9.96*t,1.897-1.55*t))
for i in range(28):
 a=feeder(i/28);c=feeder((i+1)/28);d=c-a;mid=(a+c)*.5
 o=box(city,mid,(d.length+.083,.85,.13),steel,.028);o.rotation_euler=d.to_track_quat('X','Z').to_euler()
 if i%3==0:cyl(city,(mid.x,mid.y,mid.z/2),.152,mid.z,steel)
 t=37.42+i*.095
 for f0,f1,colour in [(0,t,red),(t,52,aqua)]:
  node=rig('Queue segment',city);gate(node,f0,f1)
  for j in [-1,1]:
   tube(node,[v+V((j*.381,0,.094)) for v in (a,c)],.022,colour,soft=False)
   o=box(node,mid+V((j*.19,0,.16)),(.14,.211,.123),colour,.022);o.rotation_euler.z=atan2(-d.x,d.y)
  
  if colour==red:
   key(node,9,(0,.0,0));key(node,12+i*.037,(0,.147,0));key(node,14,(0,.15,0))
# Rail centreline runs from supply on the right to demand on the left.
group('04 • Telescoping viaduct')
def path(u):
 return V((6.189-12.378*u,-1.59+1.292*sin(tau*u),1.877+.423*sin(pi*u)))
def across(u):
 d=path(u+.001)-path(u-.001)
 return V((d.y,-d.x,0)).normalized()
for i in range(36):
 u=i/36;v=(i+1)/36;a=path(u);c=path(v);d=c-a
 seg=rig('T4 • girder %02d'%i,city,(a+c)*.5);seg.rotation_euler.z=atan2(d.y,d.x)
 t=26.1+3.28*u
 key(seg,t-.18,((a+c)*.5)-V((0,0,.55)),k=.001);key(seg,t+.15,(a+c)*.5,k=1)
 deck=box(seg,(0,0,-.119),(d.length+.122,1.34,.218),silver,.047)
 box(seg,(0,0,.005),(d.length+.128,1.21,.038),road,.008)
 for j in [-1,1]:
  box(seg,(0,j*.585,.097),(d.length+.118,.035,.036),copper)
  box(seg,(0,j*.61,.144),(.026,.027,.291),silver)
  box(seg,(0,j*.611,.271),(d.length+.118,.031,.037),silver)
  strip=rig('Power on',seg);gate(strip,30+u*6.7)
  box(strip,(0,j*.477,.037),(d.length+.123,.025,.025),aqua)
 box(seg,(0,0,.035),(.144,.021,.018),warm)
 if i%6==3:
  h=seg.location.z
  for j in [-1,1]:
   box(seg,(0,.426*j,-h/2),(.168,.175,h),steel,.043)
   box(seg,(0,.433*j,-h+.081),(.346,.32,.157),gold,.032)
   for sign in [-1,1]:
    tube(seg,[(0,j*.425,-h*.7),(.14*sign,j*.425,-.65),(.54*sign,j*.425,-.351),(1.19*sign,j*.425,-.201)],.076,silver)
# Packets use shared mesh data. Keys follow the bridge curve in world space.
group('05 • Authorised flow')
for lane in [-1,0,1]:
 proto=box(city,O,(.238,.131,.111),[aqua,green,sky][lane+1],.019,'Packet')
 for i in range(54):
  o=proto if i==0 else proto.copy()
  if i:o.animation_data_clear();col.objects.link(o)
  t=30+i*.397+abs(lane)*.21+(lane+1)*.067
  for j in range(20):
   u=j/19;d=path(u+.001)-path(u-.001);co=path(u)+across(u)*lane*.292+V((0,0,.12))
   key(o,t+u*6.73,co,(0,0,atan2(-d.y,-d.x)),.001 if j in (0,19) else 1)
  key(o,t-.09,k=0);key(o,t+.073,k=1);key(o,t+6.65,k=1);key(o,t+6.82,k=0)
for i in range(4):
 x=-7.45-i*.864
 for time1,time2,m in [(0,37+i*.607,red),(37+i*.607,52,aqua)]:
  g1=rig('Processing',city);gate(g1,time1,time2)
  for j in range(5):box(g1,(x,-.587,.64+.28*j),(.36,.042,.087),m)
for sign in [-1,1]:
 for n in range(8):
  colr=red if sign<0 else green
  bar=box(city,(sign*(6.54+n*.448),-2.547,1.33),(.215,.061,.154),colr,.013)
  if sign<0: gate(bar,0,37+n*.32)
group('06 • Light stage')
softbox((-6,-4,13),(0,0,0),'FFE1B4',2250,10,True,4)
softbox((13,7,9),(0,1,0),'8ADCFF',3400,9,False,2)
softbox((-8,10,8),(0,1,0),'FF993E',3050,7,False,1.4)
softbox((-5,-9,5),(-3,1,1),'88BBFF',690,9,False,.72)
softbox((8,-2,3.8),(8,-1,0),'34FF9C',188,2)
r=softbox((-8,-2,4),(-8,-2,1),'FF3621',285,2)
for t,h in [(36,'FF3621'),(39,'17EEFF')]:r.data.color=rgb(h);r.data.keyframe_insert(data_path='color',frame=1+12*t)

