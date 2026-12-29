import math, sys
def wing(cx, cy, R, a0, a1, n, L, w):
    p=lambda a:(cx+R*math.cos(math.radians(a)), cy+R*math.sin(math.radians(a)))
    s,e=p(a0),p(a1)
    out=[f'<path d="M{s[0]:.1f},{s[1]:.1f} A{R},{R} 0 0 1 {e[0]:.1f},{e[1]:.1f}" class="wf"/>']
    for k in range(n):
        t=k/(n-1); a=a0+t*(a1-a0); l=L*(0.65+0.35*math.sin(math.pi*(0.2+0.8*t)))
        bx,by=p(a); rot=a+90-8
        out.append(f'<path transform="translate({bx:.1f},{by:.1f}) rotate({rot:.1f})" d="M0,0 C{w},{-l*.3:.1f} {w*.5:.1f},{-l*.85:.1f} 0,{-l:.1f} C{-w*.5:.1f},{-l*.85:.1f} {-w},{-l*.3:.1f} 0,0Z" class="wg"/>')
    return ''.join(out)
HORSE=('M60,82 C78,73 104,75 122,71 C130,64 138,54 146,44 L149,33 L154,41 C160,44 166,48 172,54 '
       'C178,60 184,66 187,71 C188,75 184,78 179,77 C172,75 166,72 160,72 C156,80 155,90 151,98 '
       'C147,105 138,107 128,108 C112,110 96,111 82,107 C70,105 60,99 57,91 C56,87 57,84 60,82Z')
MANE='M124,71 C130,62 137,52 145,43 C142,52 138,62 133,70Z'
TAIL='M60,86 C46,84 34,93 22,103 C31,89 37,81 48,77 C54,76 58,79 60,82Z'
LEGS=[((144,99),(162,110),(184,112)),((139,103),(150,121),(143,138)),((78,102),(60,119),(41,127)),((91,106),(101,124),(113,139))]
RIDER='M100,73 C97,62 103,51 113,43 C118,40 125,41 125,48 C125,55 121,61 118,67 L121,80 L114,93 L107,91 L110,79 Z'
ARM='M118,50 C126,54 132,58 138,62 L136,66 C128,63 121,60 115,57Z'
HELM='M114,40 C113,31 120,26 127,28 C133,30 134,37 132,41 L115,44Z M123,27 L121,19 L127,26Z M131,38 L136,44 L130,43Z'
CAPE='M113,49 C99,53 86,59 72,72 C82,70 95,67 106,64 Z'
LANCE='M64,49 L266,100'
PENNANT='M228,90 L252,82 L243,93 L254,99 L231,96Z'
# The lance snapped a third of the way along: a short splintered stump, no pennant.
LANCE_BROKEN='M64,49 L148,70'
SPLINTER='M146,67 L157,66.5 L151,69.5 L160,72 L150,72.5 L153,75 L145,73Z'
# Raised sabre (szabla): the sword arm lifted overhead, a curved blade sweeping back.
ARM_UP='M114,52 C118,42 124,30 131,20 L137,23 C131,33 125,44 120,55Z'
SABRE='M133,21 C136,6 148,-6 166,-12'
SABRE_HILT='M127,24 L140,19'
# Koncerz: the very long straight thrusting sword, couched like a lance (blade ~1.5 m, about two thirds of the lance).
KONCERZ_GRIP='M122,59 L138,63'
KONCERZ_GUARD='M137,57 L140,69'
KONCERZ='M139,62 L232,86 L139,65Z'
# Standard-bearer (chorąży): the arm raised holding the staff upright, the banner of the Polish-Lithuanian
# Commonwealth streaming back over his shoulder in the charge. Red-white-red (as in the 1605 Stockholm Roll),
# swallow-tailed, with a small quartered royal shield: White Eagle (Poland) and Pogoń (Lithuania), on red.
FLAG_STAFF='M135,72 L123,-44'
FLAG_FINIAL='M123,-44 m-3,0 a3,3.4 0 1,0 6,0 a3,3.4 0 1,0 -6,0'
FLAG_SHAPE=('M124,-39 C104,-46 80,-29 46,-37 L62,-19 L44,-2 C76,4 100,-12 128,-3 Z')
def flag(id):
    clip=f'{id}-cl'
    # Stripes follow the cloth's wave: each band is the area between two wavy lines.
    wave=lambda y: f'M128,{y} C100,{y-7} 78,{y+9} 40,{y+1}'
    band=lambda y0,y1,c: f'<path d="{wave(y0)} L40,{y1+1} C78,{y1+9} 100,{y1-7} 128,{y1} Z" fill="{c}"/>'
    eagle='M-2.2,-1 C-3.5,-3 -4.5,-1 -4.8,0.6 C-3,0 -2,0.4 -1.2,1.6 L-1.6,3.6 L0,2.6 L1.6,3.6 L1.2,1.6 C2,0.4 3,0 4.8,0.6 C4.5,-1 3.5,-3 2.2,-1 C1.6,-2.2 0.9,-3 0,-3.2 C-0.9,-3 -1.6,-2.2 -2.2,-1Z'
    pogon='M-3.6,2.8 L-2.4,0.4 C-1.6,-0.6 0.2,-0.6 1.4,-0.2 L2.6,-1.6 L3.2,-0.8 L2.2,0.4 L3,2.8 L2,2.8 L1.4,1.2 L-1.4,1.2 L-2.6,2.8Z M0,-0.8 L0.2,-3.4 M-0.6,-2.6 L1.2,-3.6'
    q=lambda x,y,shape: f'<g transform="translate({x},{y}) scale(.62)"><path d="{shape}" fill="#f1ebe0" stroke="#f1ebe0" stroke-width=".5"/></g>'
    shield=(f'<g transform="translate(88,-21) rotate(-6)"><path d="M-6,-7 L6,-7 L6,1 C6,5 3,7.5 0,8.5 C-3,7.5 -6,5 -6,1Z" fill="#b3262b" stroke="#d9b45a" stroke-width="1"/>'
            f'<path d="M0,-7 L0,8.5 M-6,0.5 L6,0.5" stroke="#d9b45a" stroke-width=".6"/>'
            f'{q(-3,-3.2,eagle)}{q(3,-3.2,pogon)}{q(-3,4,pogon)}{q(3,4,eagle)}'
            f'<path d="M-4,-9 L-2.4,-11 L0,-9.6 L2.4,-11 L4,-9 Z" fill="#d9b45a"/></g>')
    return (f'<clipPath id="{clip}"><path d="{FLAG_SHAPE}"/></clipPath>'
            f'<g clip-path="url(#{clip})">{band(-50,-27,"#c0373c")}{band(-27,-15,"#f1ebe0")}{band(-15,8,"#c0373c")}</g>'
            f'<path d="{FLAG_SHAPE}" fill="none" stroke="#5c1a1c" stroke-width=".8" opacity=".6"/>{shield}')
def symbol(id='hussar', broken=False, weapon='lance'):
    if broken: weapon = 'broken'
    legs=''.join(f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" class="lu"/><path d="M{b[0]},{b[1]} L{c[0]},{c[1]}" class="ll"/>' for a,b,c in LEGS)
    return (f'<symbol id="{id}" viewBox="0 0 270 150" overflow="visible"><g class="sil">'
            f'{wing(156,64,56,166,262,13,24,4.4)}'
            f'<path d="{TAIL}"/><path d="{HORSE}"/><path d="{MANE}"/>{legs}'
            f'<path d="{CAPE}"/><path d="{RIDER}"/>{"" if weapon in ("sabre", "flag") else f'<path d="{ARM}"/>'}<path d="{HELM}"/>'
            + {'broken': f'<path d="{LANCE_BROKEN}" class="lance"/></g><path d="{SPLINTER}" fill="#d8c7a8"/></symbol>',
               'lance': f'<path d="{LANCE}" class="lance"/></g><path d="{PENNANT}" class="pen"/></symbol>',
               'sabre': f'<path d="{ARM_UP}"/><path d="{SABRE_HILT}" class="lance"/></g><path d="{SABRE}" class="blade"/></symbol>',
               'flag': f'<path d="{FLAG_STAFF}" class="lance" style="stroke-width:3"/><path d="{ARM_UP}"/></g>{flag(id)}<path d="{FLAG_FINIAL}" fill="#d9b45a"/></symbol>',
               'koncerz': f'<path d="{KONCERZ_GRIP}" class="lance" style="stroke-width:4"/><path d="{KONCERZ_GUARD}" class="lance" style="stroke-width:3"/></g>'
                          f'<path d="{KONCERZ}" class="kblade"/></symbol>'}[weapon])
# A fallen janissary lying on the ground (viewBox 0 0 240 40, ground at y=40), head to the right, facing the charge.
# His tall white felt cap (bork) has rolled off; his curved sword lies by his hand; beyond him the broken-off
# half of the hussar's lance with its pennant. Silhouette only.
def janissary(id='janissary'):
    # viewBox 0 0 240 50, ground at y=50
    legs=('<path d="M14,47 L44,45" class="jleg"/><path d="M46,42 L32,28 L16,36" class="jleg"/>'
          '<path d="M10,44 L18,44 L18,50 L8,50Z"/>')
    kaftan='M38,50 C40,40 52,34 70,34 L96,35 C104,36 108,42 108,50 Z'
    sash='M64,35 L66,50'
    head='M118,42 m-9,0 a9,8 0 1,0 18,0 a9,8 0 1,0 -18,0'
    arm='M96,37 C104,27 114,21 126,19'
    sword='M124,21 C142,12 162,14 178,24'
    bork='M130,50 L132,40 C142,31 160,26 176,26 C181,26 183,30 180,33 C168,40 150,46 140,50 Z'
    flap='M176,27 C188,26 196,31 199,40 C190,37 183,35 178,33 Z'
    return (f'<symbol id="{id}" viewBox="0 0 240 50" overflow="visible"><g class="sil">{legs}'
            f'<path d="{kaftan}"/><path d="{head}"/><path d="{arm}" class="jarm"/></g><path d="{sash}" class="band"/>'
            f'<path d="{sword}" class="steel"/><path d="M121,23 L128,18" class="jarm"/>'
            f'<path d="{bork}" class="bork"/><path d="{flap}" class="bork"/><path d="M133,42 L141,49" class="band"/>'
            f'<path d="M204,48 L262,40" class="shaft"/><path d="M200,49 L206,46 L204,49.5 L210,48.5 Z" class="splint"/>'
            f'<path d="M244,42 L264,33 L257,43 L267,48 L247,46 Z" class="pen"/></symbol>')
CSS=('.sil{fill:currentColor}.sil .lu,.sil .ll{fill:none;stroke:currentColor;stroke-linecap:round;stroke-linejoin:round}'
     '.sil .lu{stroke-width:9}.sil .ll{stroke-width:5.5}.sil .lance{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round}'
     '.wf{fill:none;stroke:currentColor;stroke-width:4}.wg{fill:currentColor}'
     '.jarm{fill:none;stroke:currentColor;stroke-width:5.5;stroke-linecap:round}.steel{fill:none;stroke:#8d939b;stroke-width:3;stroke-linecap:round}'
     '.bork{fill:#e6dccb}.band{stroke:#c9a24a;stroke-width:4}.jleg{fill:none;stroke:currentColor;stroke-width:9;stroke-linecap:round;stroke-linejoin:round}.shaft{fill:none;stroke:#2a2016;stroke-width:2.6;stroke-linecap:round}.splint{fill:#2a2016}'
     '.blade{fill:none;stroke:#cfd3d8;stroke-width:3.2;stroke-linecap:round}.kblade{fill:#cfd3d8}')
if False:
    open('.preview/one.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -10 280 160" width="840" height="480" color="#121214"><style>{CSS}.pen{{fill:#b3262b}}</style><rect x="0" y="-10" width="280" height="160" fill="#d9b67a"/>{symbol()}<use href="#hussar" width="270" height="150"/></svg>')
