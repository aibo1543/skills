"""Farm scene studies. Run beside storybook.py to export layered SVGs and PNGs."""
from math import sin
from pathlib import Path
from random import Random
import resvg_py
from storybook import INK, g, cat, p, line, box, dot, oval, ticks

W, H = 540, 960
CREAM, SLATE, IRON = '#ffe2b3', '#485373', '#7785a3'
RED, WOOD, DARK = '#c44c46', '#b56a42', '#794239'
GOLD, LEAF, GREEN = '#ffc65a', '#72954d', '#38644f'
BLACK, PINK = '#302d43', '#ed8392'


def layer(name, content):
    return f'<g id="{name}">{cat(content)}</g>'


def fill(d, color):
    return p(d, color, 'none')


def pen(d, color=INK, w=1.35):
    return line(d, w, color)


def sky(sun_x, sun_y, birds=False):
    b = ('<defs><linearGradient id="sky" x2="0" y2="1">'
         '<stop stop-color="#97afe6"/><stop offset=".56" stop-color="#ef9fb8"/>'
         '<stop offset="1" stop-color="#ffb39d"/></linearGradient></defs>')
    b += box(0,0,W,H,'url(#sky)',stroke='none') + dot(sun_x,sun_y,91,'#ffcfaa')
    cloud = fill('M-129 3 Q-118 -6 -63 -7 Q-47 -22 -33 -16 C-20 -62 41 -46 50 -18 '
                 'Q69 -22 79 -9 L147 2 Q64 6 -129 3Z','#ffdacb')
    for x,y,s in [(31,191,.94),(506,296,1.24),(127,340,.58),(389,92,.59)]:
        b += g(cloud,x,y,s,opacity=.61)
    if birds:
        bird = fill('M-21 -9 Q-10 -11 0 -1 Q11 -15 24 -11 Q9 -7 0 6 Q-11 -5 -21 -9Z','#59415c')
        b += g(bird,95,102,.8,-8)+g(bird,145,80,.5,8)+g(bird,159,121,.6)
    return b


def hills(y):
    return g(fill('M-5 27 Q134 -96 358 31 L555 10 V510 H-5Z','#c3839a') +
             fill('M-7 59 Q219 32 377 -1 Q480 -19 553 11 V550 H-7Z','#a47990') +
             fill('M-5 42 Q172 16 327 43 T555 44 V550 H-5Z','#f5b474'),0,y)


def poplar(x,y,s,flip=1):
    z = p('M-7 -92 H8 L6 -23 L12 1 H-9Z','#79434a')
    z += p('M0 -219 Q12 -218 18 -184 Q34 -175 29 -146 Q43 -129 35 -99 '
           'Q50 -65 26 -47 Q20 -32 -6 -38 Q-39 -36 -33 -68 Q-51 -83 -34 -123 '
           'Q-37 -165 -19 -179 Q-18 -207 0 -219Z','#55826b')
    z += pen('M0 -33 Q-8 -78 -1 -161 M-4 -90l-16 -26 M-3 -71l25 -30 M-3 -128l12 -19',INK,2)
    z += ticks(8,-169,9,19,7,7,4,'#305655',1.4,65,20)
    return g(z,x,y,s,flip=flip)


def field(y,seed=9):
    rng = Random(seed)
    z = box(0,y,540,960-y,'#f6bd76',stroke='none')
    for i in range(58):
        x=i*10-9
        z += g(pen('M0 68V0 M0 6l-5 -9 M0 15l6 -13 M0 23l-7 -13 M0 29l6 -9',
                   '#d08b62',1.6),x,y+rng.uniform(-22,0),r=rng.uniform(-5,7))
    z += fill(f'M-4 {y+53} q99 -14 246 1 t306 -3 V961 H-4Z','#ed9a91')
    for i in range(52):
        x=rng.randint(3,537)
        yy=rng.randint(y+64,960)
        z += g(pen('M0 0l14 1m-7 4l4 0','#c77276',1.5),x,yy,rng.uniform(.4,1.3))
    return z


def shadow(x,y,rx,ry):
    return oval(x,y,rx,ry,'#be6b77','none')


def mill(angle=32, detail=True):
    """Origin is the sail axle. The threshold is at y=330."""
    z = p('M-77 -28 Q-84 141 -126 327 Q-9 343 127 327 Q91 154 75 -26Z',CREAM)
    z += fill('M70 26 Q86 212 125 326 L75 330 Q74 235 48 28Z','#efb788')
    z += p('M-125 303 Q-11 317 121 305 L127 327 Q-6 344 -127 327Z','#bb7860')
    z += p('M-83 27 L-81 -23 Q-70 -91 -5 -129 Q65 -104 84 -23 L86 27Z',SLATE)
    z += pen('M-73 -45Q-11 -36 74 -45 M-50 -79Q-6 -68 49 -78 M-7 -122Q-30 -80 -30 -47 '
             'M-43 -74l-9 10 M41 -38l4 8','#9a9cb3',1.8)
    z += p('M-89 14 Q-21 28 88 14 L92 32 Q1 46 -93 32Z',DARK)
    z += pen('M-4 -124v-52',INK,4)
    z += p('M-3 -175 Q19 -189 46 -177 Q66 -171 79 -177 L62 -161 L74 -148 '
           'Q58 -143 32 -151 Q12 -156 -3 -148Z',RED) + dot(-4,-179,5,GOLD,INK)
    z += p('M-36 332 L-35 245 C-33 194 35 200 36 246 V333Z',DARK)
    z += p('M-26 332 V246 Q-24 220 0 220 Q29 221 28 253 V332Z','#ad4940')
    z += pen('M-11 227V327 M4 222V327 M17 228V327','#682e39')
    z += dot(15,283,4,GOLD,INK,1.4)
    for x,y in [(0,105),(-71,238),(74,238)]:
        z += g(box(-14,-22,28,42,SLATE,3)+pen('M0 -21v41 M-12 -5h25',CREAM,2.2)
               +box(-18,19,36,6,WOOD,1),x,y)
    if detail:
        for x,y in [(-60,64),(26,138),(-50,187),(58,201),(-89,288),(47,289)]:
            z+=g(pen('M-15 0h28 M-6 -7v7 M2 0v8 M-8 8h17 M18 -8h5','#ba7458',1.6),x,y)
        z += pen('M-113 307l-3 19 M-95 309l-3 18 M79 311l2 15 M109 309l2 19','#774044')
    blade = p('M0 -238 L47 -242 L45 -66 L4 -56Z','#fbdfaa')
    blade += p('M-5 -250 L5 -250 L8 0 H-7Z',WOOD)
    blade += pen('M24 -237L24 -59','#845141',2)
    for y in range(-222,-65,23):
        blade+=pen(f'M6 {y}l40 -4','#633c35',2.2)
    z += g([g(blade,r=i*90) for i in range(4)],r=angle)
    z += dot(0,0,19,DARK,INK)+dot(0,0,12,WOOD,INK)+dot(0,0,5,IRON,INK,1.3)
    return z


def mill_view():
    b=sky(452,412,True)+hills(521)
    b+=poplar(78,633,.83)+poplar(41,628,.61,-1)+poplar(457,633,1.04)+poplar(511,643,.7)
    b+=field(564)
    b+=fill('M266 673 Q391 702 250 757 Q134 821 460 968 H76 Q-18 812 177 751 '
            'Q323 691 182 679Z','#f7bc91')
    z=layer('distance',b+shadow(272,677,160,13))
    z+=layer('windmill',g(mill(38),265,357,.97))
    z+=layer('verge',g(wheat(7),-18,995,.91,12)+g(wheat(11),74,989,.63,-9)
             +g(wheat(4),546,998,.81,-12)+g(poppy(),490,990,.61,-21))
    return z


def grain_sack(opened=False):
    z=p('M-17 -100 Q-36 -118 -26 -128 L-14 -122 L-4 -130 L6 -123 L21 -128 '
        'L26 -120 L14 -97 Q60 -63 51 -1 Q1 19 -51 0 Q-66 -64 -17 -100Z','#e7ba7a')
    z+=pen('M-18 -97L-32 -79 M-8 -96l-3 15 M7 -101l14 16 M-19 -118l9 14 '
           'M9 -118l-6 15 M-38 -65Q-48 -43 -43 -23','#86523f',1.6)
    z+=box(-19,-104,38,9,'#966043',3)
    z+=pen('M-12 -103l-3 7 M-4 -103l-3 7 M4 -103l-3 7 M12 -103l-3 7')
    z+=ticks(34,-48,6,23,10,4,18,'#774238',1.1,66,19)
    z+=g(oval(0,0,23,24,'none','#ac523d',2.2)
         +pen('M0 15v-31 M0 -5l-8 -10 M0 -1l8 -10 M0 4l-11 -9 M0 10l11 -10','#ac523d',3.5),0,-46,r=-9)
    if opened:
        z+=p('M27 -57 L32 -65 L37 -56 L45 -59 L50 -48 L43 -40 L38 -46 L30 -43Z','#643739')
        z+=g(kernel(),37,-54,.72,23)+g(kernel(),44,-49,.74)
    return z


def kernel():
    return p('M-9 0Q0 -9 10 -1 Q2 10 -9 0Z',GOLD,INK,1.35)+pen('M-4 1L5 -1','#b06937',1)


def wheel(turn=0):
    # Open spokes are drawn over the actual chassis and ground.
    z=p('M0 -84 A84 84 0 1 1 -.1 -84Z M0 -66 A66 66 0 1 0 .1 -66Z',WOOD)
    for i in range(10):
        z+=g(p('M-5 -66H5L4 -10H-4Z','#ca8047',INK,1.7)
             +dot(0,-72,2.5,IRON,INK,1),r=i*36)
    z+=dot(0,0,82,'none',INK,8)+dot(0,0,82,'none',SLATE,4.5)
    z+=dot(0,0,19,DARK,INK)+dot(0,0,13,IRON,INK)+dot(0,0,5,INK)
    z+=pen('M-15 -6l6 -7 M7 7l3 -3','#c4bdaf')
    return g(z,r=turn)


def cart(turn=0):
    """Origin is the wheel hub. Both the wheel and the prop stand on y=86."""
    z=p('M-94 -34 L-122 85 H-101 L-73 -32Z',WOOD)
    z+=p('M-237 -64 L128 -43 V-19 L-238 -50Z',DARK)
    z+=p('M-239 -66l53 4v16l-54 -2Z',WOOD)
    z+=pen('M-233 -60l18 2 M-205 -53h12')
    z+=p('M-151 -143 L144 -134 L123 -46 L-123 -50Z',DARK)
    for x,y,r in [(-42,-127,-13),(26,-129,19),(-90,-66,-20),(1,-53,3),(84,-64,17)]:
        z+=g(grain_sack(x==84),x,y-(37 if x==84 else 0),1,r)
    for i,c in enumerate(['#c95747','#db694b','#b74540']):
        w=151-8*i
        y=-120+28*i
        z+=p(f'M{-w} {y}H{w}l-8 28H{-w+8}Z',c)
        z+=pen(f'M{-w+16} {y+9}l31 1m22 1l8 0 M{w-13} {y+19}l-21 1 M8 {y+16}l57 1','#803042')
    for side in [-1,1]:
        z+=g(p('M103 -127 H120 L103 -28 H85Z',SLATE)
             +dot(109,-111,3,IRON,INK,1.2)+dot(96,-44,3,IRON,INK,1.2),flip=side)
    z+=p('M-21 1L-24 -61H24L15 3Z',DARK)
    return z+wheel(turn)


def trail(x,y):
    rng=Random(62)
    z=''
    for i in range(24):
        z+=g(kernel(),x+rng.uniform(-53,62),y+rng.uniform(-6,24),rng.uniform(.52,1),rng.uniform(-30,31))
    return z


def landscape():
    return sky(121,301,True)+hills(312)+g(mill(42,False),467,204,.32,opacity=.56)+field(429)


def cart_view():
    z=layer('distance',landscape())
    z+=layer('load',shadow(290,685,231,18)+g(cart(11),307,584,1.19))
    z+=layer('spilled-grain',trail(471,712)+trail(422,758)
             +cat(g(kernel(),489+9*sin(i),431+i*44,.87,47*i) for i in range(7)))
    return z+layer('foreground',g(poppy(),46,998,.75,4)+g(wheat(1),121,996,.52,6)
                   +g(wheat(2),547,1025,.63,-20))


def pig_eye(look):
    z=p('M-34 -8 Q-34 28 -3 31 Q28 33 31 -8Z','#f8eeeb')
    z+=dot(look,10,13,'#171726')
    z+=p('M-40 -8 Q-2 -39 39 -8 Q-6 -12 -40 -8Z','#564762')
    z+=pen('M-39 -8 Q-15 -12 38 -8',INK,4)
    z+=pen('M-20 34q16 8 32 3','#84748c',1.4)
    return z


def pig_head(look=-5):
    z = p('M-125 -49 Q-129 -139 -45 -147 Q82 -162 118 -99 '
          'Q144 -43 136 23 L146 35 L137 34 Q143 107 58 130 '
          'Q7 142 -50 131 Q-137 117 -137 48 L-147 55 L-138 29Z',BLACK)
    for side in [-1,1]:
        ear=p('M82 -114 Q109 -176 157 -174 Q217 -163 199 -103 '
              'Q195 -82 166 -38 Q161 -28 149 -41 L92 -94',BLACK)
        ear+=p('M118 -101 Q159 -154 183 -129 Q168 -85 157 -61Z','#a44561')
        ear+=pen('M106 -116 Q133 -150 152 -147 M98 -105l14 -13','#73667b')
        z+=g(ear,0,0,1,(-5 if side==1 else 8),side)
        z+=ticks(side*104,-44,11,35,12,7,18+side,'#746178',1.4,68,32)
        z+=ticks(side*99,44,17,19,10,7,3+side,'#75667c',1.2,68,34)
    z+=fill('M-30 -145 Q-10 -157 10 -148 C33 -129 6 -51 41 1 L65 60 L56 97 Q45 122 17 135 '
            'L-28 133 L-68 94 L-41 -7 Q-12 -66 -30 -145Z','#f5e6e0')
    z+=g(pig_eye(look),-68,-33,r=5)+g(pig_eye(look),68,-32,r=-6)
    z+=pen('M-34 -16 Q-10 -27 29 -17 M-26 -6Q4 -14 39 -4','#594859',1.8)
    z+=p('M-66 84 C-66 142 36 136 72 81Z','#4c2136')
    z+=pen('M-55 107 Q-1 119 41 108','#e28589',3.8)
    z+=p('M-85 43 Q-84 4 -44 1 Q1 -6 48 3 Q84 7 88 45 Q99 100 50 104 '
         'Q5 114 -48 106 Q-98 102 -85 43Z',PINK)
    for x in [-31,31]:
        z+=oval(x,55,13,25,'#59233c',INK)
        z+=ticks(x*1.86,30,12,9,10,4,97+x,'#a53c56',1.3,30,41)
    z+=pen('M-60 88l9 2 M-56 94l4 1 M52 94l9 -2','#b44557')
    return z


def pig(look=-5,chew=0):
    """Front three-quarter view. Ground y=197, wheat starts at the mouth."""
    z=pen('M151 -50 C207 -63 207 -98 185 -94 C159 -90 201 -55 212 -87',INK,10)
    z+=pen('M151 -50 C207 -63 207 -98 185 -94 C159 -90 201 -55 212 -87',PINK,5)
    for x,y in [(103,173),(-28,167),(151,186),(-104,197)]:
        z+=g(p('M-24 -118L-19 -17 L-24 -3 L-4 -1 L1 -10 L5 0 L25 0 L18 -20 L26 -115Z',BLACK)
             +p('M-21 -36 Q-3 -31 20 -39 L18 -20 L-19 -17Z','#f4deda'),x,y)
    z+=p('M-142 -44 Q-104 -154 29 -140 C213 -145 219 86 120 111 '
         'Q52 137 -64 118 Q-169 100 -142 -44Z',BLACK)
    z+=ticks(132,-27,30,56,20,10,16,'#6e627c',1.6,63,30)
    z+=g(pig_head(look),-49,-14,.76,3)
    return z+g(sprig(),-82,71,.58,-99+chew)


def pig_view():
    z=layer('field',sky(390,280)+hills(462)+field(518))
    z+=layer('pig',g(p('M-241 409 Q-228 178 -69 111 H77 Q230 174 250 409Z',BLACK)
                     +ticks(111,241,40,55,27,9,72,'#6b627a',1.6,68,23)+pig_head(-5),270,417,1.46))
    z+=layer('straw',g(wheat(1),495,1119,1.16,-8)+g(wheat(44),529,1048,.70,5)
              +g(wheat(18),47,1145,.90,14)+g(poppy(),393,1087,.91,-9))
    return z+layer('mouthful',g(sprig(),202,582,1.12,-143))


def ear(seed=4):
    """A wheat ear, anchored where it joins the culm."""
    rng=Random(seed)
    z=pen('M0 0L0 -112','#82522e',4)
    for i in range(7,-1,-1):
        for side in [-1,1]:
            k=p('M0 1 Q-5 -16 18 -25 Q21 -5 0 1Z',GOLD)
            k+=pen('M6 -8l8 -12','#bc733c',1.2)
            k+=pen(f'M18 -25l{rng.randint(6,14)} {-rng.randint(20,47)}', INK,1.3)
            z+=g(k,0,(-i*12+3*side),1-i*.031,0,side)
    z+=p('M-1 -104 Q-14 -122 2 -136 Q12 -117 -1 -104Z',GOLD)
    return z+pen('M2 -135l-1 -29 M6 -127l5 -24',INK,1.3)


def sprig():
    return pen('M0 0Q0 -42 12 -66',INK,5)+pen('M0 0Q0 -42 12 -66',GOLD,2.4)+g(ear(),12,-66,.76,13)


def wheat(seed, leaves=True):
    z=p('M-4 5 Q25 -161 0 -260 L5 -261 Q31 -173 4 5Z','#c7ad4b')
    if leaves:
        z+=p('M11 -53 Q-62 -150 -68 -240 Q-10 -184 13 -80Z',LEAF)
        z+=pen('M-53 -194Q-34 -139 9 -76','#36583e')
        z+=p('M15 -115 Q42 -225 108 -235 Q55 -194 16 -96Z',GREEN)
        z+=pen('M24 -139 Q53 -188 73 -205','#8eac67')
    return z+g(ear(seed),2,-259,1,-9)


def poppy():
    stem=pen('M0 5Q63 -126 0 -194',INK,7)+pen('M0 5Q63 -126 0 -194',GREEN,3.8)
    stem+=p('M17 -48 Q-17 -67 -33 -110 L-14 -102 L-18 -125 Q22 -98 17 -48Z',GREEN)
    stem+=p('M24 -94 Q31 -145 67 -157 L61 -140 L80 -138 Q58 -107 24 -94Z',LEAF)
    petals=''
    for i,c in enumerate(['#c63444','#e64645','#c22e45','#f05646','#d92f39']):
        petals+=g(p('M0 0 Q-48 -44 -25 -55 Q-13 -65 -1 -60 Q13 -68 30 -51 Q44 -26 0 0Z',c)
                  +pen('M4 -10l14 -23 M1 -12l5 -24 M-3 -10l-8 -25','#992637'),r=i*72)
    petals+=dot(0,0,15,INK)+dot(0,0,6,'#6a5364')
    for i in range(10):
        petals+=g(dot(12,0,1.8,GOLD),r=i*36)
    return stem+g(petals,0,-194,r=11)


def ladybird():
    z=pen('M-8 -9l-12 -5 M-10 2l-12 2 M-9 13l-11 5 M7 -9l12 -4 M9 0l13 3 M8 12l13 4',INK,2.2)
    z+=dot(0,-14,9,INK)+oval(0,2,15,18,'#db3740',INK)+pen('M0 -15V20',INK,2)
    for x,y in [(-7,7),(7,7),(-6,-5),(6,-5)]:
        z+=dot(x,y,3,INK)
    return z


def plants_view():
    z=layer('pasture',sky(120,324)+hills(465)+field(524))
    for i in range(16):
        z+=g(wheat(56+i,False),i*42-37,978,1+.18*sin(i*9),r=9*sin(i*15),opacity=.80)
    return z+layer('seedheads',g(wheat(43),17,1050,1.82,-3)+g(wheat(18),385,986,2.01,9)
                   +g(wheat(4),270,1071,2.37,-7))+layer('flowers',g(poppy(),109,1010,1.39,-13)
                   +g(poppy(),449,999,1.76,-8)+g(ladybird(),425,606,1.13,12))


def farm_view():
    z=layer('skyline',sky(424,290,True)+hills(370))
    z+=layer('mill',poplar(452,476,.86)+poplar(500,477,.68)
             +g(mill(41,False),339,278,.58)+field(443))
    z+=layer('wagon',shadow(117,672,182,10)+g(cart(18),77,584,1.02))
    z+=layer('crumbs',trail(219,699)+trail(265,742)
             +cat(g(kernel(),225+6*sin(i),458+i*34,.68,49*i) for i in range(7)))
    z+=layer('pig',shadow(388,759,134,12)+g(pig(look=-10),378,616,.74))
    return z+layer('verge',g(wheat(2),19,1043,.93,13)+g(wheat(3),58,1001,.81,-9)
                   +g(poppy(),75,1001,.86,14)+g(wheat(4),543,1035,.59,-12)+g(poppy(),419,1030,.78,4))


def svg(body, width=1080, height=1920, view_width=W):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {view_width} {H}" stroke-linecap="round" stroke-linejoin="round" '
            f'stroke-width="2.3">{body}</svg>')


def render_samples(folder):
    folder.mkdir(parents=True, exist_ok=True)
    studies=[('architecture',mill_view()),('prop',cart_view()),('animal',pig_view()),
             ('plants',plants_view()),('farm',farm_view())]
    sheet=box(0,0,2732,H,'#fff9ed',stroke='none')
    for i,(name,body) in enumerate(studies):
        doc=svg(body)
        (folder/f'{name}.svg').write_text(doc,encoding='utf-8')
        (folder/f'{name}.png').write_bytes(resvg_py.svg_to_bytes(svg_string=doc))
        pane=body.replace('id="',f'id="{name}-').replace('url(#sky)',f'url(#{name}-sky)')
        sheet+=f'<svg x="{548*i}" width="540" height="960" overflow="hidden">{pane}</svg>'
    (folder/'scenes.png').write_bytes(resvg_py.svg_to_bytes(svg_string=svg(sheet,1708,600,2732)))


if __name__=='__main__':
    render_samples(Path('out/scene_sample'))
