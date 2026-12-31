group('09 • Launch studio')
L=V((90,0,0));office=rig('Launch studio',None,L)
skin=M('Warm ochre','BB7252',.6);skin2=M('Hazelnut','784632',.61);skin3=M('Peach','DCA47A',.6)
lips=M('Rosewood','872D28');hair=M('Mahogany','281412',.36,grain=80);hair2=M('Walnut','3B211E',.39)
pullover=M('Graphite knit','242934',.77,grain=93);wall=M('Plaster','DBCBB8',.77);oak=M('Oak','9B6749',.51)
night=M('Window','24374C',.18,.39);eggshell=M('Data panel','091B28',.61)
box(office,(0,5.4,2.14),(16,.45,9),wall)
box(office,(0,5.13,2.633),(14,.08,5.2),night)
C=Batch(office,'Outside')
for i in range(175):
 x=U(-7,7);z=U(.1,4.87)
 C.add((x,5.061,z),(U(.03,.12),.015,.046),choose([warm,light,muted,muted,glass]))
for x in [-5,-3,-1.4,.3,2.4,4.6,6.5]:
 C.add((x,4.88,2.53),(.094,.164,5.7),steel)
 C.add((x-.01,4.776,2.62),(.035,.016,5.2),gold)
for x in [-3.38,.131,3.68]:
 cyl(office,(x,2.46,4.21),.016,1.14,black)
 loft(office,(x,2.46,3.655),[(-.157,.525,.525),(-.1,.52,.52),(.1,.281,.281),(.22,.084,.084)],black)
 cyl(office,(x,2.46,3.494),.489,.031,warm)
C.add((0,2.52,1.136),(15,.51,.209),oak)
C.add((0,2.531,1.017),(15,.51,.042),warm);C.end()
box(office,(0,-1.424,.364),(10,2.37,.185),oak,.035)
box(office,(0,-1.36,.463),(5.84,1.776,.022),pullover,.009)
for j in range(4):
 for i in range(14):box(office,(-1.99+i*.112,-1.098-.118*j,.524),(.103,.104,.088),steel if j==2 and i==1 else black,.013)
cyl(office,(-2.23,-1.379,.773),.201,.608,ivory)
cyl(office,(-2.23,-1.379,1.082),.182,.01,hair)
monitor=rig('Dashboard',office,(1.345,-.614,1.749));monitor.rotation_euler.z=-.284
box(monitor,(0,.11,-.875),(.181,.246,.774),silver,.029)
box(monitor,(0,0,-1.22),(1.16,.538,.065),steel,.025)
box(monitor,O,(2.639,.168,2.024),steel,.061);box(monitor,(0,-.082,0),(2.587,.061,1.978),black,.027)
box(monitor,(0,-.119,0),(2.43,.015,1.827),eggshell)
label(monitor,(-1.069,-.143,.734),'NOVA    /    AI  LAUNCH',.128,light,'LEFT')
for i in range(3):box(monitor,(.808+i*.108,-.14,.744),(.041,.015,.038),muted)
for i in range(4): box(monitor,(0,-.139,.581-i*.101),(2.141,.008,.009),glass)
for a,z,status,c in [(0,1.833,'LAUNCH',light),(1.833,41,'CAPACITY LIMIT',red),(41,43.58,'CONNECTED',aqua),(43.58,52,'LIVE',green)]:
 stage=rig(status,monitor);gate(stage,a,z)
 label(stage,(0,-.15,.052),status,.253,c)
 if a==0 or a>=41:
  label(stage,(0,-.155,-.362),'00:45' if a==0 else ('READY' if a<43 else 'ONLINE'),.382,c)
  label(stage,(0,-.155,-.711),'RELEASE WINDOW' if a==0 else 'CAPACITY CONNECTED',.106,light)
 else:
  for t,dur,st in [(1.833,4,'00:45'),(4,4.75,'064'),(4.75,5.5,'128'),(5.5,6.25,'192'),(6.25,41,'256')]:
   display=rig(st,stage);gate(display,t,dur)
   label(display,(0,-.154,-.362),st,.431,red)
   label(display,(0,-.154,-.711),'RELEASE WINDOW' if t<4 else 'TASKS QUEUED',.118,light)
 for i in range(29):
  x=-1.023+i*.073
  bar=box(stage,(x,-.153,.325),(.052,.012,1),c)
  low=.052+.042*sin(i*.9)**2;hi=low+(.279*(i/28)**2 if a<41 else .052)
  for t,h in [(0,low),(1.83,low),(3.6+i*.09,hi),(40,hi),(41.2,low),(44,hi)]:
   key(bar,t,(x,-.15,.27+h/2),k=(1,1,h))
# Physical launch pad and the under-glass GPU hero prop
pad=rig('Launch key',office,(-.106,-1.223,.536))
box(pad,O,(.475,.401,.113),road,.031)
box(pad,(0,0,.056),(.427,.344,.026),sky,.013)
label(pad,(0,-.008,.076),'GO',.147,black).rotation_euler.x=0
for t in [1.74,5.15,5.54,5.88,6.21,43.42]:
 for dt,z in [(-.12,.536),(0,.497),(.14,.536)]:key(pad,t+dt,(-.106,-1.223,z))
chip=rig('Processor',office,(.914,-1.615,.48))
box(chip,(0,0,.034),(1.187,.87,.061),board,.039)
box(chip,(0,0,.08),(.961,.69,.072),silver,.02)
box(chip,(0,0,.122),(.808,.632,.036),gold,.009)
box(chip,(0,0,.15),(.757,.568,.022),glass)
for i in range(24):
 box(chip,((i-11.5)*.03,0,.165),(.019,.52,.015),steel)
 for j in [-1,1]:box(chip,((i-11.5)*.039,j*.383,.076),(.016,.08,.021),gold)
def staff(x,y,z,tone,dress,main=False):
 human=rig('Lead' if main else 'Team',office,(x,y,z))
 loft(human,O,[(.05,.481,.389),(.16,.563,.414),(1.14,.649,.406),(1.373,.746,.39),(1.469,.569,.323),(1.578,.263,.233),(1.58,.186,.178)],dress,36,2)
 cyl(human,(0,0,1.617),.217,.394,tone)
 loft(human,(0,0,1.486),[(0,.36,.29),(.095,.285,.274),(.16,.252,.249)],dress)
 face=rig('Face',human)
 loft(face,O,[(-.53,.107,.131,0,-.184),(-.496,.208,.27,0,-.114),(-.354,.352,.374,0,-.063),(-.075,.44,.429),(.107,.43,.421),(.382,.404,.398),(.563,.238,.271),(.61,.061,.074)],tone,52,2)
 orb(face,(0,.094,.221),(.484,.456,.514),hair)
 for j in [-1,1]:
  orb(face,(j*.427,-.008,-.07),(.086,.063,.133),tone)
  eye=rig('Focus',face,(.17*j,-.388,.01));eye.rotation_euler.z=j*.382
  orb(eye,O,(.111,.033,.064),ivory)
  orb(eye,(.027,-.028,-.003),(.05,.019,.056),hair)
  orb(eye,(.028,-.041,0),(.031,.011,.036),ink)
  orb(eye,(.013,-.053,.012),(.008,.004,.008),light,12)
  tube(eye,[(-.122,-.01,.005),(-.038,-.028,.069),(.056,-.03,.059),(.116,-.004,.002)],.012,ink,w=[.19,1,1,.21])
  brow=rig('Brow',face,(j*.169,-.387,.135))
  tube(brow,[(-j*.097,-.048,.029),(0,-.022,.038),(j*.073,.009,.016),(j*.129,.058,-.008)],.02,hair,w=[.42,1.13,.91,.19])
  blink(eye,[1.42,2.83,5.21,42.44,44.46,46.02] if main else [2.24,43.81])
  for t,a in [(1,-.256),(2.32,.206),(4,.148),(41,.208),(42.38,-.11),(44.3,-.165)]:key(brow,t,rt=(0,j*a,0))
  if main:
   orb(face,(j*.46,-.057,-.179),(.037,.021,.054),gold)
   for k in range(9):
    tube(face,[(j*(.043+k*.009),-.271,.538+k*.009),(j*(.272+k*.009),-.287,.371+.022*k),(j*(.401+.011*k),-.151,.178+.026*k),(j*.424,.184,.106+k*.038),(j*.266,.489,.093+.012*k)],.042,hair2 if k%3==0 else hair,w=[.55,1.41,1.06,.879,.364])
   tube(face,[(j*.328,-.232,.346),(j*.408,-.156,.186),(j*.371,-.221,-.008),(j*.367,-.137,-.255)],.022,hair,w=[1,.8,.5,.085])
 loft(face,(0,-.398,-.012),[(-.141,.041,.047,0,-.033),(-.114,.088,.078,0,-.033),(-.071,.051,.083,0,-.028),(.101,.032,.029)],tone,24,2)
 for v in [0,1]:
  ex=rig('Smile' if v else 'Concern',face);gate(ex,43 if v else 0,52 if v else 43)
  tube(ex,[(-.137,.032,.044 if v else -.028),(0,0,-.021 if v else .008),(.137,.032,.044 if v else -.028)],.019,lips,w=[.24,1,.24]).location=(0,-.432,-.247)
 if main:
  orb(face,(0,.016,.434),(.435,.361,.255),hair)
  orb(face,(-.146,.469,.216),(.351,.287,.303),hair)
  for i in range(7):orb(face,(-.176+i*.021,.541,.17+i*.036),(.285,.22,.11),hair2 if i%3==0 else hair).rotation_euler.y=.47
  for t,dx,z1,rx,ry,rz in [(0,.07,2.121,4,2,31),(1.76,.139,2.028,15,4,28),(2.18,-.024,2.23,-4,-9,27),(3.29,.051,2.112,3,9,28),(4.6,.076,2.081,6,7,22),(5.98,.112,2.031,13,0,31),(41,.06,2.089,9,7,28),(41.93,.013,2.226,-3,-6,27),(43.42,.13,2.076,11,3,30),(44,.038,2.192,-4,1,19),(45.3,-.067,2.19,-7,-6,-18),(46.82,.071,2.179,-1,2,26)]:
   key(face,t,(dx,-.066-.003*rx,z1),tuple(map(deg,(rx,ry,rz))))
 else:
  box(human,(0,.03,-.396),(.866,.573,1.28),pullover,.161)
  for j in [-1,1]:
   tube(human,[(j*.463,0,1.292),(j*.687,-.02,1.234),(j*.794,-.169,.821),(j*.746,-.198,.291)],.173,dress,w=[1.1,1.16,.89,.694])
   orb(human,(j*.737,-.195,.194),(.123,.098,.175),tone)
  for t,z1,rz in [(0,2.022,-22),(2.43,2.191,18),(4.1,2.088,24),(41,2.093,22),(44.26,2.231,9),(46.46,2.15,-22)]:key(face,t,(0,-.048,z1),(0,.039,deg(rz)))
 return human
for x,y,z,tone,dress in [(-3.04,3.52,.286,skin3,road),(-.31,3.548,.43,skin2,pullover),(1.845,2.73,.302,skin3,oak)]:staff(x,y,z,tone,dress)
lead=staff(-1.19,-.057,0,skin,pullover,True)
for j in [-1,1]:
 values=[]
 for t,h in [(0,.15),(1.57,.168),(1.74,0),(2.12,.173),(3.0,.96),(3.93,.98),(4.96,.106),(5.15,0),(5.32,.104),(5.54,0),(5.73,.113),(5.88,0),(6.04,.112),(6.21,0),(6.45,.108),(41,.847),(42.24,.446),(43.17,.135),(43.42,0),(43.84,.166),(44.88,.68),(45.33,.533),(46.91,.192)]:
  e=(j*(.755-.279*h),-.567,.702+h*.198)
  v=(1.064-.824*h,-.925+.302*h,.774+.866*h) if j==1 else (-.398+.467*h,-1.063+.441*h,.766+.879*h)
  values.append((t,e,v,(94-99*h,17*j*(1-h),-.1)))
 limb(lead,[(t,(j*.56,0,1.286),e) for t,e,v,r in values],pullover,.194,'Wool sleeve')
 fore=limb(lead,[(t,e,v) for t,e,v,r in values],pullover,.166,'Wrist')
 cyl(fore,(0,0,.907),.143,.168,pullover)
 palm=hand(lead,skin,[(t,v,r) for t,e,v,r in values])
 if j==1:
  for f in palm.children:
   if f.name.startswith('Finger'):f.rotation_euler.x=.47
for a,c,h,p,z in [((-3.7,-2.2,4.97),(-1,0,1.8),'FFD19C',333,3.4),((.39,-1.89,2.87),(-1.2,0,1.96),'AFDFFF',78,1.76),((-2,1.59,4.38),(-1,0,1.5),'FFAD55',287,2.28),((1,1.92,4.96),(0,2.92,2.58),'FFD191',148,4.4)]:softbox(L+V(a),L+V(c),h,p,z,True)

