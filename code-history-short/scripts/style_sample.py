"""Render four original expression studies at 1080 × 1920, plus comparison sheets."""
from math import cos, sin, pi
from pathlib import Path
from random import Random

import resvg_py
from storybook import g, p, line, cat, oval, dot, box, ticks, INK

skin, red, blush = '#ed8c90', '#d8575a', '#df676f'
wine, milk, white = '#9b4249', '#f4e7cd', '#f6eff0'
gold, dark, hair = '#e7bd61', '#302d42', '#342831'
stamp, blue, navy, fur = '#c63740', '#3f6382', '#233453', '#2a283b'


def L(d, c=INK, w=1.35):
    return line(d, w, c)


def F(d, c):
    return p(d, c, 'none')


def layer(name, s):
    return f'<g id="{name}">{cat(s)}</g>'


def pair(s):
    return s + g(s, flip=-1)


def sky():
    return ('<defs><linearGradient id="sky" x2="0" y2="1">'
            '<stop stop-color="#a8b1e2"/><stop offset=".56" stop-color="#ea97b4"/>'
            '<stop offset="1" stop-color="#f7aeaa"/></linearGradient></defs>'
            + box(0, 0, 540, 960, 'url(#sky)', stroke='none'))


def ear(x,y,s=1):
    return g(p('M8 -21 C-5 -48 -35 -39 -34 -9 Q-32 30 -11 39 Q6 45 9 22Z',skin)+L('M-24 1 Q-27 -24 -14 -18 Q-7 -15 -7 4 Q-22 -3 -13 15 M-19 24l4 4'),x,y,flip=s)

def qhat():
    z=p('M-119 -112 Q-100 -189 0 -198 Q95 -186 122 -109Z','#ba3544')
    z+=p('M-134 -136 Q-122 -75 -101 -68 Q-9 -86 103 -70 Q132 -84 136 -133 Q14 -105 -134 -136Z',dark)
    z+=L('M-125 -119 Q-12 -97 127 -118 M-118 -95 Q-108 -86 -100 -85','#534859',1.7)
    for side in [-1,1]:
        z+=g(ticks(90,-96,21,9,21,6,33,'#75606a',1.2,60,28),flip=side)
    z+=p('M-129 -132 Q-83 -145 -53 -181 Q-26 -202 -2 -204 Q40 -203 76 -162 Q92 -149 129 -131 L111 -132 L116 -126 Q54 -112 11 -114 L13 -111 Q-49 -110 -111 -124 L-106 -128Z','#db444c')
    for i in range(-16,17):
        u=i/16
        z+=L(f'M{u*14:.1f} -195 Q{u*38:.1f} {-147-9*u*u:.1f} {u*103:.1f} {-120-12*u*u-i%3:.1f}', '#952e3c' if i%3 else '#f28868',1.3)
    z+=box(-20,-211,40,12,gold,5)+box(-11,-225,22,14,'#c58c36',3)+dot(0,-239,17,'#c83646',INK)+dot(-6,-245,4,'#f89c81')
    z+=oval(0,-94,12,15,gold)+oval(0,-94,7,10,'#9acebc',INK,1.5)
    return z

def qbody():
    z=p('M-283 690 L-268 265 Q-264 203 -208 195 L-89 150 L-62 128 H71 L92 151 L203 192 Q264 204 278 299 L290 690Z',blue)
    z+=pair(p('M-208 195 Q-146 199 -164 318 L-186 465 L-282 470 L-272 272 Q-267 197 -208 195',blue)+L('M-233 212q15 -7 26 -5 M-191 231q8 13 9 27 M-242 290l6 -12 M-227 286l2 -8','#253c60'))
    z+=p('M-121 168 L-83 130 L80 130 L122 168 L0 267Z',navy)+L('M-112 160 L0 250 L113 162','#87b1b1',4)
    z+=p('M-96 268 H96 V469 H-96Z',navy)+box(-88,276,176,183,'none',0,gold,3)+dot(54,304,17,'#df675b')
    z+=L('M-60 382 Q47 449 43 357 T68 338',milk,8)
    z+=pair(cat(dot(-114-12*sin(i/7),179+i*13,6.8,'#63aaa1' if i%6 else '#d77b52',INK,1.6) for i in range(20)))
    return z

def pad(c):
    z=p('M-34 10 Q-20 -14 -7 -11 C9 -16 17 -10 24 2 Q61 44 19 43 Q1 34 -17 42 C-50 50 -54 26 -34 10Z',c,'none')
    for x,y,r in [(-46,-15,-26),(-18,-37,-9),(15,-40,9),(44,-19,28)]:
        z+=g(oval(0,0,12,18,c,'none'),x,y,r=r)
    return z

def fingers():
    z=''
    for i,w in enumerate([60,66,61,49]):
        z+=g(box(0,0,w,25,skin,11)+L(f'M{w-23} 7l-1 10m-4 -10l-1 8 M11 6l-1 6')+p(f'M{w-14} 5h5q8 7 0 14h-6Z','#f8ada6','#ae5656',1),i%2*2,i*24,r=1-i)
    return z

def scroll():
    z=box(-3,-9,298,363,'#cb8453',5)
    z+=p('M0 0 H277 Q272 181 283 343 L-6 341 Q4 187 0 0Z','#ffedc8')
    z+=L('M13 16 H264 L267 327 H10Z','#cb7e59',2)
    z+=L('M25 32 V237 M254 33V135 M22 307h95 M25 313h47 M240 248 l-10 12 M248 246l-9 11','#d3ac78',1.6)
    for y in [0,343]:
        z+=box(-36,y-7,340,17,'#99553d',4)+box(-13,y-12,301,26,'#ecc387',6)
        for x in [-21,289]:z+=box(x,y-9,9,21,gold,2)
    z+=g(pad(stamp),144,173,1.63,-14)
    z+=L('M54 66l15 17 M42 85l16 9 M208 63l-8 11 M226 74l-14 9',stamp,3)
    z+=g(fingers(),-34,107,r=-3)
    return z

def kitty(sly):
    z=p('M-97 280 Q-106 105 -63 39 L60 50 Q115 101 117 277Z',fur)
    z+=F('M-56 231 Q-75 75 -19 55 L25 46 Q66 138 46 187 L33 176 L31 207 L18 201 L8 257Z',milk)
    z+=p('M-95 -9 L-91 -106 Q-76 -107 -28 -60 Q1 -66 32 -61 L87 -107 L93 -13 L104 19 L94 18 L103 32 Q82 74 10 75 Q-72 78 -101 37 L-94 34 L-104 29Z',fur)
    z+=pair(F('M-81 -86L-49 -57 L-84 -34Z','#df858d')+L('M-76 -67l13 11 M-79 -59l7 8','#ac5566'))
    z+=F('M-3 -32 Q1 -38 6 -26 C20 17 35 14 55 28 Q71 47 45 67 Q5 80 -40 69 Q-76 43 -46 27 Q-17 17 -3 -32Z',milk)
    for x in [-40,39]:
        if sly:
            z+=g(p('M-29 -7 H27 Q28 21 0 22 Q-28 22 -29 -7Z','#ffd478')+dot(-7,3,11,INK)+L('M-32 -7H31',INK,3),x,-6,r=(-4 if x<0 else 4))
        else:
            z+=dot(x,-5,29,'#ffd478',INK)+dot(x-5,-15,17,INK)+dot(x-10,-21,4,white)
    z+=p('M-11 22 Q-12 16 0 17 Q12 16 11 22 L0 31Z','#ed9392')+L('M0 31 V35 M-21 36 Q-15 47 0 35 Q16 47 22 36',INK,2)
    z+=pair(L('M-35 28l-74 -8 M-35 37l-80 11 M-35 44l-59 21',INK,1.9)+ticks(-67,14,9,8,8,4,4,'#635b68',1.45,50,25))
    z+=p('M-67 65Q-12 88 68 66L72 82 Q-5 107 -70 81Z','#ce3b43')
    z+=dot(0,100,16,gold,INK)+L('M-15 97h29 M0 115V106',INK,1.8)+dot(0,106,3,INK)
    return z

def top():
    z=p('M-96 -91 C-96 -163 -144 -246 -108 -250 Q-9 -268 102 -252 Q127 -251 119 -218 L94 -90Z',dark)
    z+=p('M-104 -143 Q-19 -132 104 -146 L98 -92 Q0 -82 -99 -91Z','#bc3844')
    z+=L('M-83 -130 Q-9 -116 89 -134 M-94 -115 q21 5 34 4','#842c3d')
    z+=p('M-154 -118 Q-102 -96 -30 -100 Q112 -98 153 -121 Q145 -69 26 -81 Q-86 -75 -122 -84 Q-144 -88 -154 -118Z',dark)
    z+=L('M-140 -107q11 12 45 13 M-94 -234l4 24 M-89 -203l3 15 M97 -235l-6 29 M113 -99q12 -2 25 -8','#625267',1.5)
    z+=ticks(-67,-213,17,21,11,9,14,'#554959',1.1,68,16)+ticks(56,-168,27,7,8,7,33,'#554959',1.1,88,21)
    return z


def oval_eye(x, y, direction, tilt):
    eye = p('M-30 0 C-21 -22 20 -20 30 -1 Q25 17 1 17 Q-28 16 -30 0Z', white)
    eye += F('M-34 -4 Q-5 -23 33 -6 L32 -1 Q-5 -14 -32 0Z', INK)
    eye += dot(direction, 3, 7, '#1a1922')
    eye += L('M-24 17 Q-7 26 16 20 M-19 25 Q-3 31 10 26 M-8 33l8 1')
    return g(eye, x, y, r=tilt)


def qhead():
    z = pair(ear(-87, 8))
    z += p('M-87 -104 Q-87 -44 -86 -17 C-83 63 -119 90 -116 144 '
           'C-113 193 -60 207 -13 196 Q0 190 11 195 C59 208 110 190 113 149 '
           'C117 107 88 77 87 19 L86 -114Z', skin)
    z += pair(p('M-91 -85 L-89 29 L-81 17 L-77 -79Z', hair)
              + ticks(-85, -30, 3, 29, 15, 5, 33, '#895051', 1.1, 69, 22))
    for x, seed in [(-62, 71), (63, 31)]:
        z += oval(x, 59, 24, 19, blush, 'none')
        z += ticks(x, 61, 25, 18, 17, 4, seed, wine, 1.1, 51, 29)
    z += oval_eye(-39, 2, 6, 6) + oval_eye(39, 2, 5, -3)
    z += p('M-77 -29 Q-51 -38 -13 -20 L-19 -17 L-15 -14 Q-62 -27 -77 -29Z', hair)
    z += p('M12 -26 Q40 -58 78 -33 Q47 -39 17 -20Z', hair)
    z += L('M-8 -38 Q13 -38 24 -45 M-6 -46l11 -1 M-73 4l-5 3 M70 6l6 2')
    z += p('M-4 -9 Q-5 20 -20 50 C-32 70 -16 78 -1 77 Q19 77 26 63 Q11 39 8 -3',red)
    z += L('M-18 66q2 -4 7 -4 M17 63l2 4 M-6 43l-2 6 M-1 48l-1 2')
    z += p('M-63 103 Q-23 131 60 99 C55 158 -40 163 -63 103Z',white)
    z += L('M-56 116Q-8 147 56 113 M-44 113l5 18 M-31 115l4 23 M-16 117l2 26 '
           'M1 116v28 M17 113l-1 28 M33 110l-3 25 M47 104l-3 23 M-70 111q0 -11 9 -15 M57 93l9 12')
    z += pair(p('M0 84 Q-22 72 -55 93 L-71 114 L-56 104 L-59 111 L-39 98 '
                'L-42 103 L-21 94 L-23 98 L-8 91 L-7 95 L0 90Z',hair)
              + ticks(-30,90,19,4,16,5,12,'#ab7964',1.1,117,26))
    z += ticks(-1,167,79,17,80,5,81,'#773939',1.1,85,36)
    for side in [-1,1]:
        z += ticks(side*85,134,16,31,27,6,18+side,'#7d3943',1.15,86,34)
    z += L('M-9 154q9 4 21 -1 M0 181q-6 7 1 12 M5 186l1 4')
    z += g(pad(stamp),63,65,.39,-28)
    return z


def qing():
    rays = g([g(F('M0 0 L1040 -71 L1040 71Z','#ffe6cd'), r=i*15+5)
              for i in range(24)], 255, 585, opacity=.33)
    roof = p('M-120 90 V0 H116 V90Z','#c36c76') + p('M-133 0 Q-62 -12 -34 -48 '
            'H34 Q67 -12 133 0 L101 12 H-101Z','#987087')
    back = sky()+rays+g(g(roof,2,453)+g(roof,534,453),opacity=.58)
    z = layer('background', back)
    z += layer('robe', g(qbody(),243,306,1.12))
    z += layer('face', g(qhead(),243,302,1.1,-3))
    z += layer('hat', g(qhat(),243,320,1.18,-6))
    z += layer('edict', g(scroll(),48,598,1.06,3))
    paw = p('M2 337 Q-25 289 -40 232 Q-21 116 -29 38 C-59 10 -51 -24 -36 -29 '
            'Q-34 -48 -16 -45 Q-2 -65 12 -48 Q33 -53 37 -26 Q62 -2 33 34 Q54 214 88 327',milk)
    paw += g(pad(stamp),-1,-4,.66)+L('M-17 -45l-1 10 M12 -48l1 9 M-36 -29l3 9 M37 -26l-2 7')
    z += layer('raised-paw',g(paw,408,592,r=-6))
    return z + layer('cat',g(kitty(True),443,790,1.06,3))


def side_hair():
    """A brushed, broken silhouette. Internal hair marks never move between frames."""
    rng = Random(19)
    d = 'M-111 -99 Q-156 -95 -151 -28 '
    for i in range(16):
        x, y = -153-2.6*i, -22+i*17
        d += f'L{x+rng.uniform(-11,0):.1f} {y} l9 -6 '
    d += 'L-104 253 L-38 187 L-84 -80Z'
    shape = p(d, '#f4e6cf')
    for j in range(102):
        y = rng.uniform(-74,215)
        x = rng.uniform(-140-y*.16, -116-y*.05)
        shape += L(f'M{x:.1f} {y:.1f}l{rng.uniform(-7,-2):.1f} {rng.uniform(3,12):.1f}', '#442e32',1.6)
    return shape


def ehead():
    z = p('M-121 -98 Q-131 65 -97 121 L-51 192 Q-43 207 -3 207 '
          'Q44 207 54 192 L103 114 Q128 60 118 -97Z', '#e68182')
    z += pair(oval(-88,73,28,23,'#cb464e','#9d363f',1.5))
    for x in [-43,43]:
        z += g(p('M-35 -22 L35 -20 Q39 38 0 37 Q-37 37 -35 -22Z',white)
               +dot(-2,7,10,INK),x,0)
    z += pair(L('M-81 -23 L-5 -19',INK,4)+L('M-67 35 Q-53 43 -36 40'))
    brow = p('M-112 -66 L-98 -63 L-103 -71 Q-42 -70 -9 -29 L-29 -34 L-27 -29 '
             'L-46 -40 L-44 -35 L-64 -47 L-63 -41 L-90 -56 L-84 -51Z',milk)
    brow += ticks(-63,-54,28,4,22,6,7,'#51403c',1.3,45,19)
    z += pair(brow)
    z += L('M-7 -45l4 10 M6 -49L4 -42 M-8 -59q11 -5 21 -1')
    z += L('M86 9 Q103 46 121 123 L146 234',INK,3.4)+L('M86 9 Q103 46 121 123 L146 234',gold,2)
    z += dot(146,234,5,gold,INK,1.2)
    z += dot(43,0,43,'none',INK,8)+dot(43,0,43,'none',gold,5)
    z += p('M-17 20 Q-17 6 0 7 Q16 6 16 21 C16 61 54 66 47 87 '
           'C27 126 -30 123 -47 88 C-53 68 -17 65 -17 20Z', '#dc5656')
    z += p('M-53 145 C-57 119 -32 124 -10 123 C30 123 57 118 55 144 '
           'L47 182 Q45 194 0 191 Q-44 195 -48 181Z', '#2c1623')
    z += p('M-47 145 Q-53 127 -30 128 Q0 125 31 128 Q51 127 48 144 '
           'Q44 150 20 145 L-8 145 Q-42 151 -47 145Z',milk)
    return z


def europe():
    b = box(0,0,540,960,'#b8576e',stroke='none')
    for x in range(-38,560,104):
        b += box(x,0,55,960,'#a54860',stroke='none')
        b += box(x+56,0,14,960,'#be6377',stroke='none')
    z = layer('background',b)
    z += layer('coat',p('M-43 968 L-4 864 L176 790 L364 791 L542 863 L592 965Z','#962e43')
               +p('M123 821 L270 986 L421 812Z',milk))
    z += layer('whiskers',g(pair(side_hair()),266,551,1.53))
    z += layer('face',g(ehead(),266,551,1.53))
    z += layer('hat',g(top(),266,562,1.89,4))
    z += layer('cravat',g(p('M-29 -6 Q-165 -64 -150 -3 L-143 56 Q-138 77 -24 36 '
                'L21 38 Q137 73 143 47 L146 -11 Q147 -56 21 -6Z','#b52e38')
                +box(-31,-14,59,68,'#df4952',10)+L('M-91 11l54 9 M39 22l47 -14','#712739',3),266,901,1.2))
    return z


def woman():
    """Quiet reaction shot. Keep the three-quarter eyelid line and sparse ink accents."""
    black = '#100e1b'
    pink = '#f28490'
    z = layer('background', box(0,0,540,960,black,stroke='none'))
    face = p('M-300 93 Q-392 538 -265 739 Q-119 994 1 1001 Q115 986 256 748 '
             'Q365 577 298 132Z',pink,black,2.4)
    z += layer('face',g(face,270,0))
    locks = F('M-41 -20 H590 V441 Q527 426 482 332 Q488 391 529 436 '
              'Q406 406 386 258 Q381 373 432 419 Q324 381 297 146 '
              'C267 285 293 377 352 425 Q286 404 264 338 L262 409 L242 402 '
              'Q225 370 235 279 Q198 406 105 431 Q165 369 153 316 '
              'Q81 429 -49 456Z', black)
    locks += L('M-20 440Q106 399 123 341 M4 449Q61 434 86 403 '
               'M145 430 Q210 373 215 300 M277 244 Q264 380 321 429 '
               'M398 406Q328 340 317 225 M411 343 Q447 419 507 430',black,2.1)
    rng=Random(201)
    for x in range(7,527,4):
        y=107+sin(x/57)*13+rng.uniform(-15,12)
        dx=23*cos(x/95)
        h=rng.uniform(13,42)
        locks+=F(f'M{x} {y}l{dx:.1f} {h:.1f}l{-dx+4:.1f} {-h*.78:.1f}Z',
                 rng.choice(['#31304a','#252539','#19182d','#494565']))
    z += layer('hair',locks)
    eye = F('M-118 12 Q-71 -64 -4 -55 Q49 -51 93 33 C38 -28 -28 -77 -118 12Z', '#170e1b')
    eye += L('M-108 5 C-64 61 30 53 87 29 M-79 -37 Q-27 -92 39 -52 M73 -20l7 13', '#4c1828',2.2)
    eye += dot(3,-1,27,'#100e19') + dot(12,-4,4,'#84434c')
    for x,y in [(-88,32),(-66,43),(-43,51),(-12,54),(22,52),(62,42)]:
        eye += F(f'M{x} {y}l-8 13q7 -1 11 -14Z','#431322')
    z += layer('eyes',g(eye,99,520)+g(eye,445,522,1,0,-1)+dot(510,605,4,'#421326'))
    z += layer('nose',L('M243 505 C287 518 269 586 269 658 M245 710 q10 -9 18 0 '
                         'M289 711q6 -12 18 -4 M315 706q11 -5 12 -17','#792135',2.65)
               +L('M284 610v52','#ffb2a5',3))
    z += layer('lips',F('M174 830 Q212 795 236 777 Q252 769 268 783 Q283 767 302 778 '
                  'L369 828 Q319 893 266 876 Q205 884 174 830Z','#c32e45')
               +L('M174 830 Q230 773 244 776 L267 785 Q288 763 310 783 L370 829 '
                  'C327 821 304 794 268 814 Q248 801 221 815 Q192 831 174 830 '
                  'M238 876Q273 872 300 877','#5c152a',3.1))
    return z


def bird_eye(tilt, lid=.56):
    """Cover the iris geometrically, keeping the lid and gaze independent."""
    y=round(110*max(0,min(lid,1))-55,2)
    w=(55**2-y**2)**.5
    z=dot(0,0,55,'#f2a447',INK,2.5)+dot(-3,7,20,'#161725')
    if lid>=1:
        return g(dot(0,0,55,'#7398d0',INK,2.5)+L('M-51 6 Q0 35 51 6',INK,4),r=tilt)
    z+=p(f'M{-w} {y} A55 55 0 {int(y>0)} 1 {w} {y} Q0 {y-6} {-w} {y}Z','#7398d0',INK,2)
    z+=F(f'M{-w-5} {y+1}Q-5 {y-11} {w+6} {y}Q0 {y-2} {-w-5} {y+1}Z',INK)
    if y>-18:
        z+=L('M-30 -31 Q-2 -47 31 -30',INK,1.8)
    z+=L('M-36 55 Q-20 73 22 65 M-32 68l10 5 M-25 78l5 1',INK,1.7)
    return g(z,r=tilt)


def emu_head(lid=.56):
    rng=Random(491)
    points=[]
    for i in range(162):
        angle=2*pi*i/162
        r=1+rng.uniform(.015,.125) if i%2 else .95
        points.append((r*190*cos(angle),r*186*sin(angle)-10))
    d='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in points)+'Z'
    z=p(d,'#743d48',INK,3.2)
    for i in range(160):
        a=rng.random()*pi*2
        radius=rng.uniform(148,183)
        x=radius*cos(a)
        y=radius*sin(a)-13
        z+=L(f'M{x:.1f} {y:.1f} l{cos(a)*rng.uniform(5,15)-4:.1f} {sin(a)*rng.uniform(5,17):.1f}', '#301e29',1.65)
    z+=p('M-149 -45 Q-135 -141 -56 -113 Q-4 -95 51 -112 Q142 -140 154 -38 '
         'Q161 71 86 142 L0 165 L-94 138 Q-163 62 -149 -45Z','#739bd7',INK,2.5)
    brow=p('M-177 -100 Q-121 -124 -62 -90 L-39 -70 Q-130 -83 -177 -100Z','#713d49')
    brow+=ticks(-105,-92,41,6,31,8,17,'#311f29',1.6,52,22)
    z+=pair(brow+L('M-160 -101l-33 -10 M-147 -99l-36 -5 M-10 -69l-1 6 M-18 -66l-1 4',INK,1.8))
    z+=g(bird_eye(-2,lid),-80,-4)+g(bird_eye(5,lid),81,0,1,0,-1)
    z+=p('M-38 -12 Q-32 -42 0 -41 Q39 -40 40 -6 C46 90 128 140 127 180 '
         'C124 252 -117 256 -129 180 C-127 140 -42 97 -38 -12Z','#343547',INK,3)
    z+=pair(F('M-21 82 Q-51 105 -43 126 Q-19 116 -21 82Z','#15171e')
            +L('M-9 -25 Q-12 43 -20 67 M-86 152l-13 14','#949abb',1.9))
    z+=L('M-126 174 C-100 211 -62 196 -24 187 C11 178 23 197 66 197 '
         'Q106 197 126 172 M-31 211q28 10 58 2','#a2a4c2',2.7)
    return z


def emu():
    field=sky()+box(0,563,540,208,'#f0b18f',stroke='none')+box(0,770,540,200,'#ef9397',stroke='none')
    wheat=''
    for x in range(-4,552,12):
        wheat+=g(L('M0 148V0 M0 25l-7 -18 M0 16l7 -13 M0 9l-6 -16 M0 10l4 -19','#bd7668',1.9),
                 x,525+9*sin(x/7))
    field+=g(wheat,opacity=.54)+ticks(254,842,348,51,46,18,25,'#ca6e7c',1.4,3,6)
    neck=p('M-53 135 C-103 307 -8 378 -53 546 L58 531 C94 377 -5 258 58 124Z','#7098d1')
    for y,x in [(265,-12),(318,-8),(375,3),(429,10),(492,9)]:
        neck+=ticks(x,y,35,32,20,11,y,'#242739',1.8,78,34)
    neck+=F('M-53 242Q0 262 45 235L42 201H-53Z','#151823')
    return layer('background',field)+layer('neck',g(neck,270,425,1.12))+layer('head',g(emu_head(),270,425,1.12))


def svg(body, width=1080, height=1920, view='0 0 540 960'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="{view}" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.1">'
            f'{body}</svg>')


def render_samples(folder):
    folder.mkdir(parents=True, exist_ok=True)
    items = [('qing',qing()),('europe',europe()),('woman',woman()),('emu',emu())]
    for name, body in items:
        doc=svg(body)
        (folder/f'{name}.svg').write_text(doc,encoding='utf-8')
        (folder/f'{name}.png').write_bytes(resvg_py.svg_to_bytes(svg_string=doc))
    for filename, cols in [('pair',2), ('cast',4)]:
        width=548*cols-8
        sheet=box(0,0,width,960,'#fff9ef',stroke='none')
        for i,(name,body) in enumerate(items[:cols]):
            body=body.replace('id="',f'id="{name}-').replace('url(#sky)',f'url(#{name}-sky)')
            sheet+=f'<svg x="{548*i}" width="540" height="960" overflow="hidden">{body}</svg>'
        scale=1 if cols==2 else 2/3
        doc=svg(sheet,round(width*scale),round(960*scale),f'0 0 {width} 960')
        (folder/f'{filename}.png').write_bytes(resvg_py.svg_to_bytes(svg_string=doc))


if __name__=='__main__':
    render_samples(Path('out/style_sample'))
