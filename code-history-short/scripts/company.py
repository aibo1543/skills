"""Caricature study. The officer is anchored at the bridge of his nose."""

from functools import lru_cache
from math import atan2, cos, pi, sin

from storybook import (
    BLUE,
    BRASS,
    CHEEK,
    GOLD,
    HAIR,
    INK,
    IVORY,
    NOSE,
    PINK,
    RED,
    SKIN,
    SLATE,
    WHITE,
    box,
    cat,
    dot,
    eye,
    g,
    line,
    oval,
    p,
    star,
    ticks,
)

COAT = '#5a8261'
TRIM = '#395640'
LAPEL = '#91a963'
KHAKI = '#cba268'
BAND = '#805039'
CLOUD = '#6ec6f5'
PLUME = '#85766c'
BLUEGREY = '#96b4c5'


@lru_cache(None)
def hat(farmer=False):
    felt = '#eeb04e' if farmer else KHAKI
    cord = RED if farmer else BAND
    crown = p(
        'M-205 -80 L-156 -263 Q-146 -300 -81 -292 Q0 -265 82 -305 Q153 -328 168 -258 L208 -88 Z', felt
    )
    crown += line('M-124 -255 Q-76 -221 -19 -248 M103 -260 L127 -233', 3.2, BAND)
    crown += p('M-188 -161 Q-16 -126 185 -170 L200 -117 Q-5 -75 -202 -114Z', cord)
    crown += line('M-186 -150 Q-30 -116 179 -159', 4, GOLD)
    if not farmer:
        crown += p('M216 -51 C299 -84 403 -144 372 -257 Q305 -171 178 -153Z', felt)
        crown += line('M363 -227 Q307 -119 223 -96', 4, BAND)
        crown += p('M254 -166 Q274 -272 336 -323 Q350 -239 272 -151Z', SLATE)
        crown += line('M328 -306 L256 -143', 3, IVORY)
    crown += p(
        'M-358 -83 Q-327 -134 -139 -126 C29 -116 178 -122 301 -170 Q338 -107 252 -74 Q153 -37 35 -59 Q-251 -30 -358 -83Z',
        felt,
    )
    crown += line('M-326 -86 Q-202 -95 -81 -82 Q201 -66 302 -139', 3.2, BAND)
    if not farmer:
        crown += dot(0, -126, 30, GOLD, INK) + dot(0, -126, 18, BRASS, INK, 3)
        crown += p(
            'M0 -144 L5 -131 L19 -131 L8 -121 L11 -106 L0 -116 L-12 -106 L-9 -121 L-19 -131 L-5 -131Z',
            IVORY,
            INK,
            2,
        )
    return crown


def officer_head(
    t,
    mood='smug',
    gaze=(0, 0),
    blink=False,
    tilt=0,
    hat_on=True,
    hat_angle=0,
    rank='major',
    sweat=0,
    flash=0,
    open_mouth=0,
):
    farmer = rank == 'farmer'
    servant = rank == 'troop'
    big = mood in ('shock', 'shout', 'fear')
    hair = '#92482d' if farmer else HAIR
    face = []
    for side in [-1, 1]:
        face.append(g(oval(176, 32, 35, 53, SKIN) + line('M180 6 Q154 21 176 50', 3.4), flip=side))
    face += [
        p(
            'M-154 -79 C-158 -202 -93 -222 0 -222 C105 -222 159 -187 156 -75 C157 36 205 114 161 194 C124 259 64 269 0 269 Q-130 267 -164 195 C-203 111 -157 35 -154 -79Z',
            SKIN,
        ),
        p(
            'M-169 36 L-174 -116 Q-166 -224 -73 -228 L-109 -268 Q-25 -263 -3 -232 Q66 -271 107 -231 L97 -218 Q177 -207 172 -108 L169 36 L144 32 L135 -72 Q61 -173 -136 -81 L-144 31Z',
            hair,
        ),
        p('M-131 -93 Q-85 -67 -6 -93 Q-81 -104 -55 -155Z', hair),
    ]
    for k in [-1, 1]:
        face.extend(
            [
                ticks(k * 157, -19, 9, 43, 12, 9, 13 + k, INK, 1.9, 90, 21),
                dot(k * 109, 89, 35, CHEEK),
                ticks(k * 109, 89, 23, 21, 9, 7, 35 + k, '#a83c49', 1.85, 65, 155),
            ]
        )
    face += [
        ticks(0, 226, 119, 23, 36, 9, 4, '#6b3e36', 2, 90, 53),
        line('M-16 243 Q0 256 16 243', 3),
    ]
    for k in [-1, 1]:
        lid = 0.68 if mood in ('smug', 'dead') else 0.34 if mood == 'aim' else 0
        face.append(
            eye(
                k * 49,
                0,
                41 if big else 35,
                gaze[0] - 0.17 * k,
                gaze[1],
                lid,
                blink or (mood == 'aim' and k == -1),
                0.30 if big else 0.34,
            )
        )
        brow = {
            'aim': 'M12 -33 L91 -72',
            'angry': 'M12 -33 L91 -72',
            'sad': 'M16 -73 Q68 -55 97 -36',
            'fear': 'M17 -81 Q61 -62 95 -63',
            'shock': 'M17 -66 Q59 -98 96 -74',
        }.get(mood, 'M16 -50 Q50 -80 93 -59')
        face.append(g(line(brow, 14, hair) + line(brow, 3), flip=k))
    if mood in ('smug', 'grin', 'aim'):
        face.append(p('M-80 177 Q-3 167 80 177 Q2 251 -80 177Z', WHITE))
        for x in range(-48, 49, 24):
            face.append(line(f'M{x} 175 V{213 - 37 * (x / 80) ** 2:.2f}', 2.7))
        face.append(line('M-91 171 Q-103 192 -82 199 M91 171 Q103 192 82 199', 3.6))
        if flash:
            face.append(star(47, 192, 24 * flash))
    elif mood == 'fear':
        face.append(
            box(-66, 166, 132, 44, WHITE, 14)
            + line('M-64 188 H64 M-41 168 V208 M-15 168 V208 M13 168 V208 M39 168 V208', 3)
        )
    elif big:
        face.append(oval(0, 185, 27 if mood == 'shock' else 62, 25 + 15 * open_mouth, INK))
        face.append(oval(0, 198 + 10 * open_mouth, 15 if mood == 'shock' else 33, 8, CHEEK, 'none'))
    else:
        face.append(line('M-50 197 Q0 164 50 197' if mood != 'dead' else 'M-49 189 H49', 6))
    if not servant:
        for k in [-1, 1]:
            face.append(
                g(
                    p('M-6 140 Q4 106 42 119 Q114 142 119 105 Q130 164 48 158 Q23 159 -6 140Z', hair)
                    + line('M34 133 Q73 151 100 139', 2.2),
                    flip=k,
                )
            )
    face.append(p('M-15 2 C-19 58 -57 110 -24 133 Q4 157 32 131 C55 104 22 60 15 2Z', NOSE))
    face.append(line('M-20 104 L-13 96 M14 99 L20 108', 3.2))
    if hat_on:
        face.append(g(hat(farmer), -7, -62, 1, hat_angle))
    if sweat:
        face.append(
            g(
                p('M0 -44 C-19 -9 -33 16 -10 27 Q14 39 22 16 Q24 -1 0 -44Z', CLOUD)
                + line('M-10 5 l2 -9', 4, WHITE),
                139,
                -3 + 59 * sweat,
                0.97,
            )
        )
    return g(face, r=tilt)


def hand(finger=False, skin=SKIN):
    if finger:
        return p(
            'M-44 21 Q-61 -9 -38 -24 L-16 -39 L10 -42 L24 -100 Q40 -126 54 -92 L52 -10 Q67 54 -12 56Z',
            skin,
        ) + line('M12 -37 Q15 -19 2 -9 M-13 -33 L-10 -17 M-39 -22 Q-6 -24 -2 9 L-25 13', 4)
    return oval(0, 0, 47, 48, skin) + line('M-42 -12 L-10 -9 M-44 9 L-13 12 M-32 30 L-9 29', 3.4)


def grip():
    return cat(
        [
            box(-38, -41 + 19 * j, 76, 22, IVORY, 11) + line(f'M13 {-36 + 19 * j} v10', 2.3)
            for j in range(4)
        ]
    ) + oval(-36, -14, 18, 25, IVORY)


def jacket(rank='major'):
    farm = rank == 'farmer'
    head = rank == 'major'
    c = COAT if head else BLUE if farm else '#799365'
    panel = LAPEL if head else '#f2deba' if farm else '#a2b568'
    a = [
        p(
            'M-192 227 Q-107 182 0 186 Q142 183 201 227 L235 824 Q116 851 0 841 Q-112 853 -233 824Z',
            c,
        ),
        p('M-128 204 L0 453 L128 204Z', IVORY),
        p('M-37 241 L0 232 L37 241 L18 291 L31 382 L0 423 L-31 382 L-18 291Z', SLATE),
        line('M0 463 V840', 4),
    ]
    for k in (-1, 1):
        a.append(
            g(
                p('M122 196 L178 291 L122 305 L152 340 L0 465Z', panel)
                + box(50, 431, 129, 141, c, 7)
                + line('M106 441 V563 M125 441 V563', 3)
                + p('M50 431 H179 V477 L114 501 L50 477Z', panel)
                + dot(115, 475, 11, GOLD, INK, 3.2),
                flip=k,
            )
        )
    for y in (480, 547, 614, 752):
        a.append(dot(0, y, 11, GOLD, INK, 4))
    a.extend(
        [
            p('M-224 643 Q0 658 225 643 V705 Q0 724 -224 705Z', BAND),
            box(-43, 641, 86, 72, GOLD, 8),
            box(-29, 656, 58, 42, BAND, 5),
            line('M5 675 H36', 7, GOLD),
        ]
    )
    if head:
        a.append(p('M-197 233 L-151 213 L211 642 L162 679Z', BAND))
        a.append(line('M-176 238 L172 654', 3, '#c88a57'))
        for j, col in enumerate([RED, BLUE, GOLD, IVORY]):
            a.append(box(78 + j * 23, 376, 24, 32, col, 1, INK, 3.1))
    return cat(a)


def arms(t, pose='hips', rank='major', wrists=None):
    c = COAT if rank == 'major' else BLUE if rank == 'farmer' else '#799365'
    back, front = [], []
    for k in [-1, 1]:
        # Every sleeve terminates in the same wrist coordinate used by the hand.
        palm = (k * 229, 619)
        elbow = (k * 364, 534)
        if pose == 'point' and k == -1:
            palm = (-392, 112)
            elbow = (-358, 484)
        if pose == 'shrug':
            palm = (k * 372, 189)
            elbow = (k * 331, 482)
        if pose == 'march':
            palm = (k * (252 + 69 * sin(12 * t + k * 1.5)), 662 + 83 * cos(t * 12 + k))
            elbow = (k * 279, 483)
        if wrists:
            palm = wrists[k]
            elbow = (k * 335, 496 + max(0, (palm[1] - 421) * 0.4))
        x, y = palm
        ex, ey = elbow
        a = atan2(y - ey - 65, x - ex)
        end = (x - 93 * cos(a), y - 93 * sin(a))
        d = f'M{k * 168} 284 Q{ex} {ey - 129} {ex} {ey} Q{ex} {ey + 65} {end[0]} {end[1]}'
        back.append(line(d, 132) + line(d, 121, c))
        # Forearm bend and tailored cuff in front of the jacket.
        if wrists or pose != 'hips':
            d = f'M{ex} {ey} Q{ex} {ey + 65} {end[0]} {end[1]}'
            front.append(line(d, 131) + line(d, 120, c))
        a = 180 / pi * a
        front.append(
            g(
                box(-98, -58, 66, 116, c, 2)
                + line('M-58 -53 V53', 9, GOLD if rank == 'major' else IVORY),
                x,
                y,
                1,
                a,
            )
        )
        if not wrists:
            front.append(g(hand(pose == 'point' and k == -1), x, y, 0.98, 0, k))
        if rank != 'farmer':
            ep = box(123, 207, 176, 57, '#a6b474' if rank == 'major' else COAT, 22) + dot(
                147, 235, 12, GOLD, INK, 3
            )
            if rank == 'major':
                ep += ''.join(g(star(0, 0, 17, GOLD), 186 + 36 * j, 236) for j in range(3))
            front.append(g(ep, 0, 0, 1, 9 * k, k))
    return cat(back), cat(front)


def officer(t, mood='smug', rank='major', pose='hips', wrists=None, stride=0, **kw):
    feet = []
    for k in [-1, 1]:
        feet.append(
            g(
                box(-74, -58, 148, 501, '#646044', 24)
                + box(-70, 225, 140, 215, BAND, 9)
                + line('M-59 239 H59 M-43 301 l19 -21 M-27 313 l20 -26', 5)
                + p('M-70 403 H73 Q178 423 143 483 H-67Z', INK)
                + line('M-59 465 H129', 6, SLATE),
                k * 111,
                806,
                1,
                stride * k,
                k,
            )
        )
    back, front = arms(t, pose, rank, wrists)
    return cat(feet) + back + jacket(rank) + front + officer_head(t, mood, rank=rank, **kw)


def sprig(angle=0):
    blade = line('M0 19 Q-5 -68 0 -208', 11, INK) + line('M0 19 Q-5 -68 0 -208', 5, '#c08b36')
    blade += p('M0 -55 Q24 -90 52 -88 Q45 -69 0 -55Z', LAPEL, INK, 3.8)
    for k in (1, -1):
        blade += g(
            [g(oval(0, 0, 11, 25, GOLD, INK, 3.2), 16, -112 - j * 28, 1, 36) for j in range(4)],
            flip=k,
        )
    return g(blade + oval(0, -226, 11, 23, GOLD, INK, 3.2), r=angle)


DOWN = '#ddd5c6'
FACE = '#f4eee1'
BLACK = '#393947'
NECK = '#94b5c2'


def emu_head(
    t, look='flat', gaze=(0, 0), chew=0, dilate=0, cap=False, blink=False, angle=0, sprout=False
):
    # Round feathered head with a pale mask, flat eyelids and a dark hooked bill.
    d = p(
        'M-164 16 Q-181 -72 -131 -110 L-154 -140 L-103 -129 Q-92 -170 -32 -162 L-43 -195 L3 -167 L41 -202 L39 -165 Q113 -157 139 -93 L169 -112 L157 -55 Q184 27 145 99 L159 125 L112 126 Q26 178 -86 140 L-138 150 L-128 118 Q-165 93 -164 16Z',
        PLUME,
    )
    d += p(
        'M-145 22 Q-158 -76 -86 -83 Q-42 -93 0 -64 Q48 -95 89 -81 Q151 -72 146 23 Q144 112 62 135 L30 147 L2 131 L-38 147 L-63 132 Q-141 107 -145 22Z',
        FACE,
        INK,
        3.6,
    )
    d += ticks(0, -114, 67, 24, 15, 14, 5, BLACK, 2.8, 78, 33)
    for k in (-1, 1):
        d += dot(k * 103, 65, 30, PINK)
        d += ticks(105 * k, 66, 17, 14, 5, 6, 86 + k, '#bf657b', 1.8)
        d += eye(
            k * 57,
            0,
            48,
            gaze[0] - 0.08 * k,
            gaze[1],
            0.83 if look == 'flat' else 0.1,
            blink,
            0.38 + 0.48 * dilate,
            FACE,
            dilate > 0.32,
        )
        d += g(line('M125 -45 l11 -16 M118 -53 l8 -18', 3.2), flip=k)
    gap = chew * (0.5 + 0.5 * sin(t * 22))
    d += g(p('M-41 59 Q0 137 41 59Z', '#cc7858'), 0, 10 + 19 * gap)
    if sprout:
        d += g(sprig(75 + 7 * gap), 23, 84 + 7 * gap, 0.91)
    d += p(f'M-50 61 Q-40 37 -12 35 Q19 28 50 61 Q28 62 3 {94 - 6 * gap} Q-23 63 -50 61Z', SLATE)
    d += line('M-16 49 l-7 3 M13 48 l7 3', 3.1, INK)
    if cap:
        d += g(hat(), -9, -50, 0.93, -7)
    return g(d, r=angle)


def emu(t, look='flat', salute=0, reach=0, **kw):
    body = p(
        'M-221 645 Q-243 404 -98 309 L-120 268 L-66 293 Q-8 238 74 285 L128 254 L118 308 C199 333 249 484 222 650 L247 676 L198 682 Q-10 791 -200 684 L-244 702Z',
        PLUME,
    )
    body += p('M-94 419 C-116 331 54 333 79 436 Q154 670 45 693 Q-130 720 -94 419Z', DOWN, 'none')
    body += p(
        'M-45 93 C-33 210 -72 272 -90 319 L-62 306 L-51 355 L-25 325 L0 366 L29 323 L61 351 L63 301 L94 320 C69 238 48 195 51 90Z',
        NECK,
    )
    body += ticks(0, 257, 34, 44, 12, 17, 46, '#536677', 2.9)
    body += ticks(-140, 507, 45, 110, 18, 25, 47, '#493f3b', 3)
    body += ticks(153, 482, 38, 87, 16, 21, 37, '#493f3b', 3)
    arm = ''
    if salute:
        # Sweep a fan of feathers up toward the hat, hold the gesture.
        a = salute
        x, y = 170 + 132 * sin(a * pi), 597 - 600 * a
        stem = f'M126 407 Q{289 + 31 * a} {445 - 108 * a} {x} {y}'
        arm = line(stem, 102) + line(stem, 92, PLUME)
        arm += g(
            p('M-45 21 L-59 -51 L-31 -33 L-26 -79 L-7 -45 L1 -106 Q27 -94 42 -39 L51 5', PLUME)
            + line('M-32 -25 L-23 4 M-4 -38 L3 -6 M18 -57 L28 -20', 3),
            x,
            y,
            1,
            151 * (1 - a) - 9,
        )
    legs = cat(
        g(
            box(-22, 0, 44, 300, '#c48c65', 17)
            + p('M-20 261 L21 261 L91 294 L77 305 L23 293 L11 309 L-68 300Z', '#e8ae70'),
            k * 91,
            650,
            1,
            0,
            k,
        )
        for k in [-1, 1]
    )
    return legs + body + emu_head(t, look, **kw) + arm


def runner(t, run=1, peck=0, phase=0, food=False):
    # Side view looks left. Feet recover below the body on alternating arcs.
    phi = t * 13 + phase
    dip = abs(sin(phi)) * run
    dy = -27 * dip
    parts = []
    for k in (-1, 1):
        beat = phi + (pi if k < 0 else 0)
        stride = 193 * run * cos(beat)
        x = k * 49 + stride
        y = 322 - 113 * run * max(0, sin(beat))
        leg = f'M{k * 44} {dy + 40} L{64 + stride * 0.29 + k * 52} {157 + dy} L{x} {y}'
        parts += [
            line(leg, 33),
            line(leg, 23, '#c48c65'),
            g(
                p('M14 -13 Q-8 -30 -38 -8 L-99 4 Q-88 16 -58 11 L-70 23 H16Z', '#c48c65'),
                x,
                y,
                1,
                26 * run * sin(beat),
            ),
        ]
    hx, hy = -184 - 64 * run - 108 * peck, -321 + 68 * run + dy + 549 * peck + sin(5 * t + phase) * 6
    n = f'M-85 {dy - 30} Q-205 {hy + 139 - peck * 285} {hx} {hy}'
    parts += [
        line(n, 70),
        line(n, 59, NECK),
        g(
            p(
                'M-194 -18 C-204 -150 -17 -208 126 -121 L176 -126 L164 -94 L220 -65 L191 -52 L221 -13 L185 -11 Q145 102 16 105 L-13 117 L-48 94 Q-180 76 -194 -18Z',
                PLUME,
            )
            + p(
                'M-114 -6 Q-55 -117 123 -57 L101 -27 L154 -17 L120 7 L128 26 Q-14 89 -114 -6Z',
                '#ac917d',
            )
            + ticks(8, -4, 68, 28, 19, 17, 75, '#684d40', 3, 142, 21),
            0,
            dy,
            1,
            -10 * run + 6 * peck,
        ),
    ]
    profile = p(
        'M-121 0 Q-136 -127 -22 -123 L54 -158 L36 -117 Q122 -108 123 -8 L145 44 L111 33 Q46 101 -20 89 Q-115 87 -121 0Z',
        PLUME,
    )
    profile += oval(-27, -5, 85, 81, FACE, INK, 3.7) + dot(-7, 28, 22, PINK)
    profile += p('M-98 -29 Q-143 -26 -202 26 L-91 46 L-64 12Z', SLATE) + line('M-190 26 L-98 21', 3)
    profile += eye(-62, -25, 41, -0.58, 0, 0.49, False, 0.36, FACE)
    profile += ticks(50, -81, 39, 13, 8, 13, 25, INK, 2.5, 47, 18)
    if food:
        profile += g(sprig(-75), -154, 24, 0.58)
    parts.append(g(profile, hx, hy, 0.68, -48 * peck + 4 * run * sin(phi)))
    return cat(parts)
