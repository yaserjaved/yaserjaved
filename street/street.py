"""Draws the canal street in the README. The 45 windows are the last 45 weeks: a light is on
if there was a contribution on GitHub that week. Run: python street/street.py (needs gh)."""
import json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).parent
LETTERS = json.loads((HERE / 'letters.json').read_text())
USER = 'yaserjaved'
INK = '#1f2430'

def lights():
    q = 'query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}'
    r = subprocess.run(['gh', 'api', 'graphql', '-f', 'query=' + q, '-f', 'u=' + USER], capture_output=True, text=True, check=True)
    weeks = json.loads(r.stdout)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    return [any(d['contributionCount'] for d in w['contributionDays']) for w in weeks][-45:]

THEME = {
    'day': dict(sky=('#8fd0ee', '#d9f0ee', '#fdeccb'), text='#17304a', brick=('#c8553d', '#2f5d73', '#e0a03a', '#4b7f5c', '#d98a83'), trim='#fffaf0', lit='#ffd65c', dark='#3d5566',
                shop='#fff3d6', sign=INK, signtext='#fffaf0', quay='#b9ab98', quay2='#978a79', water='#4f93a8', wave='#8cc3cf', glow=.0, cloud='#ffffff', tree='#5c9650', reflect='#ffe9a6'),
    'night': dict(sky=('#0d1530', '#1c2a55', '#4a3f74'), text='#fff3d6', brick=('#7d3530', '#21445a', '#93672a', '#2e5443', '#8a4f57'), trim='#d9d2c5', lit='#ffcf4d', dark='#182238',
                  shop='#ffe2a0', sign='#10162a', signtext='#ffe9b8', quay='#575269', quay2='#403c52', water='#16274a', wave='#2f4a7c', glow=.32, cloud='#2b3966', tree='#2c5240', reflect='#ffcf4d'),
}

def text(s, x, y, size, fill, mid=False):
    w, d = LETTERS[s]; k = size / 100
    return f'<path transform="translate({x - w * k / 2 if mid else x:.1f} {y}) scale({k})" fill="{fill}" d="{d}"/>'

def gable(kind, x, e, c, trim):
    """The top of a house, above the eaves at height e."""
    if kind == 'step':
        d = f'M{x} {e}V{e-14}H{x+26}V{e-32}H{x+50}V{e-50}H{x+74}V{e-68}H{x+126}V{e-50}H{x+150}V{e-32}H{x+174}V{e-14}H{x+200}V{e}Z'
        cap = ''.join(f'<path d="M{a} {b}h{w}" stroke="{trim}" stroke-width="6"/>' for a, b, w in [(x, e-14, 27), (x+24, e-32, 28), (x+48, e-50, 28), (x+72, e-68, 56), (x+124, e-50, 28), (x+148, e-32, 28), (x+173, e-14, 27)])
    elif kind == 'neck':
        d = f'M{x} {e}C{x+40} {e} {x+56} {e-14} {x+58} {e-58}H{x+142}C{x+144} {e-14} {x+160} {e} {x+200} {e}Z'
        cap = f'<path d="M{x+4} {e-2}C{x+42} {e-2} {x+56} {e-16} {x+58} {e-56}M{x+196} {e-2}C{x+158} {e-2} {x+144} {e-16} {x+142} {e-56}" fill="none" stroke="{trim}" stroke-width="7" stroke-linecap="round"/><path d="M{x+50} {e-56}H{x+150}L{x+100} {e-84}Z" fill="{trim}"/>'
    elif kind == 'bell':
        d = f'M{x} {e}C{x+34} {e-4} {x+30} {e-42} {x+58} {e-58}C{x+74} {e-84} {x+126} {e-84} {x+142} {e-58}C{x+170} {e-42} {x+166} {e-4} {x+200} {e}Z'
        cap = f'<path d="M{x+3} {e-3}C{x+34} {e-6} {x+30} {e-42} {x+58} {e-58}C{x+74} {e-84} {x+126} {e-84} {x+142} {e-58}C{x+170} {e-42} {x+166} {e-6} {x+197} {e-3}" fill="none" stroke="{trim}" stroke-width="7" stroke-linecap="round"/>'
    elif kind == 'spout':
        d = f'M{x} {e}L{x+78} {e-70}H{x+122}L{x+200} {e}Z'
        cap = f'<path d="M{x+3} {e-3}L{x+79} {e-70}H{x+121}L{x+197} {e-3}" fill="none" stroke="{trim}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
    else:
        d = f'M{x} {e}V{e-34}H{x+200}V{e}Z'
        cap = f'<path d="M{x} {e-36}h200" stroke="{trim}" stroke-width="13"/><path d="' + ''.join(f'M{x+14+i*24.6:.0f} {e-28}v12' for i in range(8)) + f'" stroke="{trim}" stroke-width="7"/>'
    hook = f'<path d="M{x+100} {e-46 if kind != "flat" else e-10}v10" stroke="{INK}" stroke-width="4"/>' if kind != 'flat' else ''
    return f'<path d="{d}" fill="{c}"/>{cap}{hook}'

FUR, PALE, DARK = '#d6a063', '#f5dfb8', '#5b3d28'
PROPS = {  # each drawn in a 116 x 84 shop window
    'signal-check': f'''<g class="peek" transform="translate(58 84)"><g class="duck" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-17 12C-20 -10 -16 -20 -12 -26H12C16 -20 20 -10 17 12Z" fill="{FUR}"/><circle cx="-23" cy="-46" r="5.500" fill="{DARK}"/><circle cx="23" cy="-46" r="5.500" fill="{DARK}"/><path d="M0 -72C18 -72 25 -59 23 -44C21 -28 11 -18 0 -18C-11 -18 -21 -28 -23 -44C-25 -59 -18 -72 0 -72Z" fill="{FUR}"/><path d="M0 -44C10 -44 15 -37 13 -30C11 -23 6 -20 0 -20C-6 -20 -11 -23 -13 -30C-15 -37 -10 -44 0 -44Z" fill="{PALE}" stroke="none"/><path d="M-4 -50h8" stroke-width="5"/><rect x="-23" y="-58" width="20" height="17" rx="6" fill="#2f6b43"/><rect x="3" y="-58" width="20" height="17" rx="6" fill="#2f6b43"/><circle cx="-13" cy="-49.500" r="4.800" fill="#cfe9f2" stroke-width="2"/><circle cx="13" cy="-49.500" r="4.800" fill="#cfe9f2" stroke-width="2"/><path d="M-4 -38Q0 -41 4 -38Q3 -33 0 -33Q-3 -33 -4 -38Z" fill="{INK}" stroke="none"/></g></g>''',
    'countess': f'<g stroke="{INK}" stroke-width="2.6" stroke-linejoin="round">' + ''.join(f'<g transform="translate({x} {y})"><rect width="34" height="25" rx="2" fill="{c}"/><path d="M1 9h32M1 17h32" stroke-width="2"/></g>' for x, y, c in [(6, 58, '#d9904a'), (41, 58, '#d9904a'), (76, 58, '#d9904a'), (23, 32, '#e7ab62'), (58, 32, '#e7ab62')]) + f'<rect class="gone" x="41" y="6" width="34" height="25" rx="2" fill="none" stroke="#d8402c" stroke-width="3" stroke-dasharray="6 5"/></g>',
    'founder-challenge': f'''<g stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="8" y="20" width="44" height="56" rx="4" fill="#fff"/><path d="M17 33h26M17 43h26M17 53h16" stroke-width="3"/><rect x="64" y="20" width="44" height="56" rx="4" fill="#fff"/><path d="M73 33h26M73 43h12" stroke-width="3"/><path d="M95 45l3.500 8.500L107 57l-8.500 3.500L95 69l-3.500 -8.500L83 57l8.500 -3.500Z" fill="#8a7ad0"/></g>''',
    'call-first': f'''<g class="ring" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M24 78C24 58 38 46 58 46C78 46 92 58 92 78Z" fill="#d8402c"/><circle cx="58" cy="63" r="10.500" fill="#fff"/><circle cx="58" cy="63" r="3" fill="{INK}"/><g class="lift"><path d="M20 42C18 24 36 17 58 17C80 17 98 24 96 42C95 47 78 47 77 41C76 34 70 33 58 33C46 33 40 34 39 41C38 47 21 47 20 42Z" fill="#d8402c"/></g></g>''',
    'hello-toqan': f'''<g stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"><path d="M10 50H106L88 76H28Z" fill="#fff"/><path d="M58 12L86 50H30Z" fill="#fff"/><path d="M58 12V50L30 50Z" fill="#d7e6ee"/><path d="M10 50L58 76L106 50" fill="none"/></g>''',
}
HOUSES = [('signal-check', ['Signal Check'], 'bell', 346), ('countess', ['Countess'], 'step', 334), ('founder-challenge', ['Founder', 'Challenge'], 'neck', 350), ('call-first', ['Call First'], 'flat', 318), ('hello-toqan', ['Hello toqan'], 'spout', 340)]

def house(i, on, t):
    slug, name, kind, e = HOUSES[i]; x = i * 200; c = t['brick'][i]
    o = [gable(kind, x, e, c, t['trim']), f'<rect x="{x-9}" y="{e-1}" width="218" height="{662-e}" fill="{c}"/>']
    step = (532 - e) / 3
    for n, lit in enumerate(on):
        a, b = x + 23 + (n % 3) * 57, e + 5 + (n // 3) * step; h = step - 15
        if lit and t['glow']: o.append(f'<rect x="{a-7}" y="{b-7:.1f}" width="54" height="{h+14:.1f}" rx="9" fill="{t["lit"]}" opacity="{t["glow"]}"/>')
        o.append(f'<rect x="{a}" y="{b:.1f}" width="40" height="{h:.1f}" fill="{t["lit"] if lit else t["dark"]}" stroke="{t["trim"]}" stroke-width="4"/><path d="M{a+20} {b:.1f}v{h:.1f}M{a} {b+h*.4:.1f}h40" stroke="{t["trim"]}" stroke-width="2.500"/>')
    o.append(f'<rect x="{x+6}" y="536" width="188" height="36" rx="4" fill="{t["sign"]}"/>')
    s = name[0] if len(name) == 1 else None
    if s: o.append(text(s, x + 100, 562, 25, t['signtext'], True))
    else:
        w = (LETTERS[name[0]][0] + LETTERS[name[1]][0] + 24) * .2; left = x + 100 - w / 2
        o += [text(name[0], left, 561, 20, t['signtext']), text(name[1], left + (LETTERS[name[0]][0] + 24) * .2, 561, 20, t['signtext'])]
    if t['glow']: o.append(f'<rect x="{x+4}" y="574" width="192" height="90" fill="{t["lit"]}" opacity=".22"/>')
    o.append(f'<svg x="{x+12}" y="578" width="116" height="84" viewBox="0 0 116 84"><rect width="116" height="84" fill="{t["shop"]}"/>{PROPS[slug]}</svg><rect x="{x+12}" y="578" width="116" height="84" fill="none" stroke="{t["trim"]}" stroke-width="5"/>')
    o.append(f'<rect x="{x+142}" y="578" width="44" height="84" fill="{t["sign"]}" stroke="{t["trim"]}" stroke-width="5"/><rect x="{x+151}" y="587" width="26" height="34" fill="{t["shop"]}"/><circle cx="{x+176}" cy="634" r="3" fill="{t["trim"]}"/>')
    o.append(f'<rect x="{x-9}" y="662" width="218" height="27" fill="{t["quay"]}"/>')
    return ''.join(o)

def sky(t, night):
    o = []
    if night:
        o += ['<path d="M934 22A30 30 0 1 1 903 66A32 32 0 0 0 934 22Z" fill="#fff0c4"/>']
        o += [f'<circle class="star s{n % 3}" cx="{(n * 197 + 60) % 1000}" cy="{(n * 71 + 17) % 214}" r="{1.3 + n % 3 * .6:.1f}" fill="#fff3d6"/>' for n in range(38) if not (90 < (n * 71 + 17) % 214 < 200 and 70 < (n * 197 + 60) % 1000 < 930)]
    else:
        o += ['<circle cx="926" cy="54" r="30" fill="#ffd65c"/>', '<g class="drift" fill="#fff" opacity=".9"><path d="M92 66a17 17 0 0 1 30 -9a22 22 0 0 1 40 5a13 13 0 0 1 8 24H94a12 12 0 0 1 -2 -20Z"/><path d="M640 42a12 12 0 0 1 22 -5a16 16 0 0 1 29 4a9 9 0 0 1 5 17H641a8 8 0 0 1 -1 -16Z"/></g>']
    return ''.join(o) + text('Yaser Javed Mohammed', 500, 150, 76, t['text'], True) + text('I look after customers and build the tools that help.', 500, 197, 30, t['text'], True)

def canal(on, t):
    o = [f'<rect x="-9" y="680" width="1018" height="140" fill="{t["water"]}"/><rect x="-9" y="671" width="1018" height="31" fill="{t["quay2"]}"/><path d="' + ''.join(f'M{x} {680 + (x // 50 % 2) * 11}v11' for x in range(25, 1000, 50)) + f'M0 691H1000" stroke="{t["quay"]}" stroke-width="2"/>']
    for i in range(5):
        lit = sum(on[i * 9:i * 9 + 9]) / 9  # a busier house throws more light on the water
        o.append(f'<g class="shine s{i % 3}" fill="{t["reflect"]}" opacity="{.15 + .5 * lit:.2f}">' + ''.join(f'<rect x="{i*200+36+n*9}" y="{712+n*17}" width="{124-n*18}" height="5" rx="2.500"/>' for n in range(5)) + '</g>')
    o.append(f'<path d="' + ''.join(f'M{(n * 137) % 980} {716 + n * 29 % 94}h{22 + n % 3 * 12}' for n in range(20)) + f'" stroke="{t["wave"]}" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'''<g class="boat"><g class="bob"><g stroke="{INK}" stroke-width="3.500" stroke-linejoin="round" stroke-linecap="round"><path d="M-92 748H84C80 772 66 784 44 784H-64C-80 784 -90 768 -92 748Z" fill="#c8553d"/><path d="M-92 748H84L82 757H-91Z" fill="#fffaf0"/><path d="M-58 748V722H26L36 748Z" fill="#fffaf0"/><rect x="-48" y="729" width="19" height="12" fill="{t["lit"]}"/><rect x="-22" y="729" width="19" height="12" fill="{t["lit"]}"/><rect x="4" y="729" width="19" height="12" fill="{t["lit"]}"/><path d="M-80 748V716"/><path d="M-80 716L-104 722L-80 730Z" fill="#f2a02c"/></g></g><path d="M-112 790h52M-40 794h96M70 789h34" stroke="{t["wave"]}" stroke-width="3.500" stroke-linecap="round"/></g>''')
    return ''.join(o)

CSS = '''.duck{animation:duck 9s ease-in-out 2s infinite}.lift{animation:ring 5s linear 1s infinite;transform-origin:58px 34px}.gone{animation:gone 4s ease-in-out infinite}.boat{transform:translateX(660px);animation:sail 46s linear infinite}.bob{animation:bob 4s ease-in-out infinite}.star.s1{animation:gone 5s ease-in-out infinite}.drift{transform:translateY(-12px);animation:drift 30s ease-in-out infinite alternate}
@keyframes duck{0%,70%,92%,100%{transform:none}76%,86%{transform:translateY(46px)}}@keyframes ring{0%,16%,100%{transform:none}2%,6%,10%,14%{transform:translateY(-4px) rotate(-5deg)}4%,8%,12%{transform:translateY(-4px) rotate(5deg)}}@keyframes gone{50%{opacity:.25}}@keyframes sail{0%{transform:translateX(660px)}42%{transform:translateX(1130px)}42.01%{transform:translateX(-120px)}100%{transform:translateX(660px)}}@keyframes bob{50%{transform:translateY(3px)}}@keyframes drift{to{transform:translate(50px,-12px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''

def picture(name, x, y, w, h, body, t, theme):
    a, b, c = t['sky']
    bg = f'<defs><linearGradient id="k" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="560"><stop stop-color="{a}"/><stop offset=".45" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs><rect x="{x-9}" y="{y-9}" width="{w+18}" height="{h+18}" fill="url(#k)"/>'
    (HERE / f'{name}-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}" preserveAspectRatio="none"><style>{CSS}</style>{bg}{body}</svg>\n', encoding='utf8', newline='\n')

on = lights()
for theme, t in THEME.items():
    picture('sky', 0, 0, 1000, 236, sky(t, theme == 'night'), t, theme)
    for i, h in enumerate(HOUSES): picture(h[0], i * 200, 236, 200, 444, house(i, on[i * 9:i * 9 + 9], t), t, theme)
    picture('canal', 0, 680, 1000, 130, canal(on, t), t, theme)
print(sum(on), 'of', len(on), 'windows lit')
