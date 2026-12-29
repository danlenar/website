#!/usr/bin/env python3
# Draws img/charge.svg: ranks of winged hussars charging, for the header banner. In the front rank, near
# the middle, one rider has broken his lance; a fallen janissary lies in front of him. One rider to his left
# raises a sabre (szabla); to his right a standard-bearer carries the banner of the Polish-Lithuanian Commonwealth,
# and another charges with a koncerz, the long straight thrusting sword. Original artwork.
# Run from the site folder: python3 tools/make-charge.py
import random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from hussar import symbol, janissary, CSS

W, H = 1600, 300
random.seed(1683)
ranks = [  # (scale, ground y, spacing, colour, pennant colours, opacity)
  (0.42, 196, 92, '#5a3a33', ('#8a3b3b', '#c9b9a6'), 0.55),
  (0.66, 236, 150, '#2c1f1d', ('#a3292d', '#e6dccb'), 0.85),
  (1.00, 292, 250, '#0c0c0e', ('#c0373c', '#f1ebe0'), 1.0),
]
riders = []
HERO_X = 640  # the front-rank rider nearest this x has the broken lance
ARMED = [('hussar-sabre', 380), ('hussar-flag', 1120), ('hussar-koncerz', 1340)]  # front-rank riders with a raised sabre / the Commonwealth banner / a koncerz
fallen = ''
for r, (sc, gy, gap, col, pens, op) in enumerate(ranks):
    front = r == len(ranks) - 1
    if front:
        riders.append('<!--fallen-->')
    x = -random.uniform(0, gap)
    k = 0
    while x < W + 40:
        jx = random.uniform(-gap * .18, gap * .18)
        jy = random.uniform(-6, 6) * sc
        pen = pens[k % 2]
        delay = random.uniform(0, .6)
        hero = front and abs(x - HERO_X) <= gap / 2
        if hero:
            jx, jy = 0, 0
            # He lies just ahead of the horse's forefeet, on the ground line.
            fallen = (f'<g transform="translate({x + 160:.1f},{gy - 64:.1f}) scale(1.25)" color="{col}">'
                      f'<use href="#janissary" width="240" height="50"/></g>')
        weapon = 'hussar-broken' if hero else next((w for w, wx in ARMED if front and abs(x - wx) <= gap / 2), 'hussar')
        riders.append(f'<g transform="translate({x + jx:.1f},{gy - 140 * sc + jy:.1f}) scale({sc})" color="{col}" opacity="{op}">'
                      f'<g class="bob" style="animation-delay:-{delay:.2f}s;--pen:{pen}"><use href="#{weapon}" width="270" height="150"/></g></g>')
        if hero:
            x += 120  # room for him before the next rider
        x += gap
        k += 1
dust = ''.join(f'<ellipse cx="{random.uniform(0, W):.0f}" cy="{random.uniform(230, 300):.0f}" rx="{random.uniform(60, 180):.0f}" ry="{random.uniform(10, 26):.0f}" fill="#c9a24a" opacity="{random.uniform(.05, .14):.2f}"/>' for _ in range(26))
clouds = ''.join(f'<ellipse cx="{random.uniform(0, W):.0f}" cy="{random.uniform(20, 120):.0f}" rx="{random.uniform(180, 420):.0f}" ry="{random.uniform(10, 26):.0f}" fill="#0f1012" opacity="{random.uniform(.12, .28):.2f}"/>' for _ in range(16))
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Winged hussars charging">
<title>Winged hussars charging</title>
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#15171a"/><stop offset=".45" stop-color="#3a1416"/><stop offset=".72" stop-color="#8f3a1f"/><stop offset=".86" stop-color="#c9a24a"/><stop offset="1" stop-color="#6b4a2a"/>
  </linearGradient>
  <radialGradient id="sun" cx=".62" cy=".78" r=".5"><stop offset="0" stop-color="#f3d58a" stop-opacity=".55"/><stop offset="1" stop-color="#f3d58a" stop-opacity="0"/></radialGradient>
  <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2a20"/><stop offset="1" stop-color="#0c0c0e"/></linearGradient>
  <filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
  <filter id="cloud" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="30"/></filter>
  {symbol()}{symbol('hussar-broken', broken=True)}{symbol('hussar-sabre', weapon='sabre')}{symbol('hussar-koncerz', weapon='koncerz')}{symbol('hussar-flag', weapon='flag')}{janissary()}
</defs>
<style>{CSS}.pen{{fill:var(--pen,#c0373c)}}
.bob{{animation:gallop .55s ease-in-out infinite alternate;transform-box:fill-box}}
@keyframes gallop{{from{{transform:translateY(0)}}to{{transform:translateY(-5px)}}}}
@media (prefers-reduced-motion: reduce){{.bob{{animation:none}}}}</style>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
<rect width="{W}" height="{H}" fill="url(#sun)"/>
<g filter="url(#cloud)">{clouds}</g>
<path d="M0,{H - 92} C300,{H - 104} 700,{H - 84} 1000,{H - 96} S1450,{H - 90} {W},{H - 100} L{W},{H} L0,{H}Z" fill="url(#ground)"/>
<g filter="url(#soft)">{dust}</g>
{''.join(riders).replace('<!--fallen-->', fallen)}
<rect y="{H - 6}" width="{W}" height="6" fill="#0c0c0e"/>
</svg>'''
open('img/charge.svg', 'w').write(svg)
print(f'img/charge.svg: {len(riders)} riders, {len(svg) // 1024} KB')
