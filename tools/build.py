"""Builds the pixel-art SVGs for the CHUKEPC GitHub profile README.

    python tools/build.py

Needs only Pillow. The font is Press Start 2P (OFL); every glyph is drawn
as SVG pixels, so GitHub loads nothing external.
All texts live in the CONTENT block below: edit them and rebuild.
The palette is sampled from the avatar (chocolate, cream, caramel, red tie).
"""
import os
import random

from PIL import Image, ImageDraw, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, 'assets')

PX = 2      # one layout pixel = 2 screen px
W = 420     # width of every block in layout pixels (840 px)

# ───────────────────────────── palette ──────────────────────────────

SNOW = '#fbf8f0'
PAPER = '#f6efe1'
CREAM = '#ecdcc2'
SAND = '#dec4a2'
LATTE = '#c3a488'
CARAMEL = '#d39a5b'
CARAMEL_DK = '#a8733f'
MILK = '#9b775f'
COCOA = '#8f5539'
CHOC = '#6b452f'
CHOC_DK = '#4f2a18'
INK = '#2e170b'
RED = '#c6423d'
RED_DK = '#8e2c28'
RED_LT = '#e07462'
GREY = '#8a7f76'
PINE = '#5b6a4e'
PINE_DK = '#3f4a37'
PINE_LT = '#7d8a68'

# ───────────────────────────── CONTENT ──────────────────────────────

NICK = 'CHUKEPC'
NAME = 'Artyom'
TAGLINE = 'Python Backend Developer · FastAPI & Django'

ABOUT = ("Hi, I'm Artyom, a Python backend developer. I build async APIs "
         'with FastAPI and Django and keep the code clean: layered '
         'architecture, mypy strict, 80%+ test coverage. I also love '
         'automating the Telegram & TON ecosystem. Picking up new tech '
         'is the fun part.')

JOURNEY = [
    ('2019', 'First lines of code',
     'Got into programming in 7th grade: simple websites and bots.'),
    ('2021', 'Harder problems',
     'By 9th grade I was taking on much more complex tasks.'),
    ('2023', 'First big project',
     'In 11th grade built a custom website + Telegram bot system '
     'for 8 Minecraft servers.'),
    ('TON', 'Telegram & TON ecosystem',
     'Went deep into Telegram and TON: monitors, market parsers and '
     'sniper bots.'),
    ('NOW', 'Python backend',
     'Building client projects with FastAPI and Django and contributing '
     'to Telegram for macOS.'),
]

HIGHLIGHTS = [
    ('gift', 'Telegram gift sniper',
     'Watches for new Telegram gifts and buys them the moment they drop.'),
    ('search', 'Gift market scanner',
     'Parses the Telegram market for underpriced gifts that can be '
     'resold higher.'),
    ('coin', 'TON coin sniper',
     'Spots new coin launches in the TON ecosystem and buys right away.'),
    ('lock', 'Client work under NDA',
     'Most commercial projects are private by agreement with clients.'),
]

OSS_INTRO = ['Authored 105 pull requests to the official',
             'Telegram repos: Telegram for macOS and Loom.']
OSS_BARS = [
    ('AUTHORED', 105, MILK),
    ('MERGED', 56, RED),
    ('ADAPTED BY TEAM', 26, CARAMEL),
    ('IN LOOM MAIN', 4, PINE),
]
OSS_ACCEPTED = (86, 105)
OSS_PRS = [
    ('#403', 'Render large WebP stickers inline'),
    ('#304', 'Enable polls in Saved Messages'),
    ('#381', 'Keep table-cell formatting on paste'),
]

REPOS = [
    ('Relay', '★4', 'API client for testing HTTP APIs'),
    ('api-test-framework', '', 'REST API tests: YAML DSL + pytest plugin'),
    ('rate-limiter', '', '5 rate-limit algorithms, Redis, FastAPI'),
    ('microservice-kit', '', 'FastAPI + RabbitMQ microservice starter'),
    ('service-dashboard', '', 'BFF admin UI over 8 microservices'),
]

STACK = [
    ('CORE', RED, ['Python 3.11+', 'asyncio', 'aiohttp', 'asyncpg']),
    ('API', COCOA, ['FastAPI', 'Pydantic v2', 'WebSockets']),
    ('DJANGO', CARAMEL_DK, ['Django', 'DRF', 'Django ORM', 'django-filter']),
    ('DATA', CHOC, ['PostgreSQL', 'SQLAlchemy 2.0', 'Alembic']),
    ('QUEUES', MILK, ['RabbitMQ', 'Celery', 'APScheduler', 'Redis']),
    ('INFRA', PINE, ['Docker', 'Compose', 'GitHub Actions', 'CI/CD']),
    ('QUALITY', RED_DK, ['pytest', 'mypy strict', 'Ruff', 'coverage 80%+']),
    ('ARCH', COCOA, ['Clean Architecture', 'Service layer', 'DI']),
    ('TELEGRAM', PINE_DK, ['aiogram', 'Telethon', 'Pyrogram', 'TON']),
    ('ALSO', GREY, ['C', 'C++', 'C#', 'Swift', 'Rust']),
]
STACK_FOCUS = ['Python 3.11+', 'FastAPI', 'Django', 'PostgreSQL', 'Docker',
               'pytest', 'Clean Architecture', 'asyncio']
STACK_DIM = {'ALSO'}

CONTACT_TEXT = ['Open to new opportunities and interesting tasks.',
                'Reach me on Telegram or by email']

BUTTONS = [
    ('btn-telegram.svg', 'plane', '@ArtyomRoyal', 'Telegram @ArtyomRoyal'),
    ('btn-mail.svg', 'mail', 'klopot543@gmail.com', 'Email klopot543@gmail.com'),
]

# ───────────────────────────── font ─────────────────────────────────


class PixelFont:
    """Press Start 2P at its native 8 px size: every glyph is an 8×8 grid."""

    def __init__(self, path):
        self.font = ImageFont.truetype(path, 8)
        self.cache = {}

    def runs(self, ch):
        if ch not in self.cache:
            img = Image.new('L', (16, 16), 0)
            d = ImageDraw.Draw(img)
            d.fontmode = '1'
            d.text((4, 4), ch, font=self.font, fill=255)
            px = img.load()
            runs = []
            for y in range(16):
                x = 0
                while x < 16:
                    if px[x, y]:
                        s = x
                        while x < 16 and px[x, y]:
                            x += 1
                        runs.append((s - 4, y - 4, x - s))
                    else:
                        x += 1
            self.cache[ch] = runs
        return self.cache[ch]


FONT = PixelFont(os.path.join(HERE, 'fonts', 'PressStart2P-Regular.ttf'))


def tw(s, scale=1):
    return len(s) * 8 * scale


def wrap(text, width):
    """Word wrap; width is the line length in characters."""
    lines, cur = [], ''
    for word in text.split():
        cand = (cur + ' ' + word).strip()
        if len(cand) <= width:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


# ───────────────────────────── svg ──────────────────────────────────

BASE_CSS = (
    '@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}'
    '@keyframes fall{to{transform:translateY(var(--h))}}'
    '@keyframes drift{to{transform:translateX(-420px)}}'
    '@keyframes hide{from,to{opacity:0}}'
    '@keyframes bob{0%,49%{transform:translateY(0)}50%,100%{transform:translateY(2px)}}'
    '@media (prefers-reduced-motion:reduce){*{animation:none!important}}'
)


class Svg:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.css, self.defs, self.body = [BASE_CSS], [], []
        self.glyphs = {}
        self.n = 0

    def uid(self, p):
        self.n += 1
        return f'{p}{self.n}'

    def add(self, s):
        self.body.append(s)

    def rect(self, x, y, w, h, fill, attrs=''):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{attrs}/>')

    def glyph(self, ch):
        gid = 'g%x' % ord(ch)
        if gid not in self.glyphs:
            d = ''.join(f'M{x} {y}h{w}v1h-{w}z' for x, y, w in FONT.runs(ch))
            self.glyphs[gid] = f'<path id="{gid}" d="{d}"/>'
        return gid

    def text(self, x, y, s, fill, scale=1, attrs='', char_attrs=None):
        uses, cx = [], 0
        for i, ch in enumerate(s):
            if ch != ' ':
                extra = char_attrs(i) if char_attrs else ''
                uses.append(f'<use href="#{self.glyph(ch)}" x="{cx}"{extra}/>')
            cx += 8
        tr = f'translate({x} {y})' + (f' scale({scale})' if scale != 1 else '')
        self.add(f'<g transform="{tr}" fill="{fill}"{attrs}>{"".join(uses)}</g>')

    def stext(self, x, y, s, fill, shadow, scale=1, attrs=''):
        self.text(x + scale, y + scale, s, shadow, scale, attrs)
        self.text(x, y, s, fill, scale, attrs)

    def render(self):
        defs = ''.join(self.glyphs.values()) + ''.join(self.defs)
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w * PX}" '
            f'height="{self.h * PX}" viewBox="0 0 {self.w} {self.h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{esc(self.label)}">'
            f'<title>{esc(self.label)}</title>'
            f'<style>{"".join(self.css)}</style>'
            f'<defs>{defs}</defs>{"".join(self.body)}</svg>')

    def save(self, name):
        path = os.path.join(ASSETS, name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(self.render())
        print(f'{name:22s} {os.path.getsize(path) / 1024:6.1f} KB')


def rrect_d(x, y, w, h, r=2):
    if r == 0:
        rs = [(x, y, w, h)]
    elif r == 1:
        rs = [(x + 1, y, w - 2, h), (x, y + 1, w, h - 2)]
    else:
        rs = [(x + 2, y, w - 4, h), (x + 1, y + 1, w - 2, h - 2), (x, y + 2, w, h - 4)]
    return ''.join(f'M{a} {b}h{c}v{e}h-{c}z' for a, b, c, e in rs)


def rrect(svg, x, y, w, h, fill, r=2, attrs=''):
    svg.add(f'<path fill="{fill}" d="{rrect_d(x, y, w, h, r)}"{attrs}/>')


def framed(svg, x, y, w, h, fill, border=CHOC_DK, r=2):
    rrect(svg, x, y, w, h, border, r)
    rrect(svg, x + 1, y + 1, w - 2, h - 2, fill, max(r - 1, 0))


def grid_paths(grid, attrs=''):
    """{(x, y): color} → one <path> per color, rows merged into runs."""
    rows = {}
    for (x, y), c in grid.items():
        if c:
            rows.setdefault(c, {}).setdefault(y, []).append(x)
    out = []
    for c, ys in rows.items():
        d = []
        for y, xs in ys.items():
            xs.sort()
            s = p = xs[0]
            for x in xs[1:] + [None]:
                if x is not None and x == p + 1:
                    p = x
                    continue
                d.append(f'M{s} {y}h{p - s + 1}v1h-{p - s + 1}z')
                if x is not None:
                    s = p = x
        out.append(f'<path fill="{c}" d="{"".join(d)}"{attrs}/>')
    return ''.join(out)


def sprite(rows, colors, x=0, y=0):
    g = {}
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch in colors:
                g[(x + i, y + j)] = colors[ch]
    return g


def put(svg, grid, x, y, s=1, attrs=''):
    svg.add(f'<g transform="translate({x} {y}) scale({s})"{attrs}>{grid_paths(grid)}</g>')


# ───────────────────────────── sprites ──────────────────────────────

ICONS = {
    'bolt': [
        '......oo....',
        '.....oyo....',
        '....oyyo....',
        '...oyyo.....',
        '..oyyyoooo..',
        '.oyyyyyyyo..',
        '.ooooyyyo...',
        '....oyyo....',
        '...oyyo.....',
        '...oyo......',
        '...oo.......',
        '............'],
    'chart': [
        '............',
        '.........oo.',
        '.........rr.',
        '......oo.rr.',
        '......yy.rr.',
        '...oo.yy.rr.',
        '...mm.yy.rr.',
        '...mm.yy.rr.',
        '...mm.yy.rr.',
        '.oooooooooo.',
        '............',
        '............'],
    'cubes': [
        '....oooo....',
        '....oyyo....',
        '....oyyo....',
        '....oooo....',
        '.....oo.....',
        '..oooooooo..',
        '..o......o..',
        'oooo....oooo',
        'orro....omm.',
        'orro....ommo',
        'oooo....oooo',
        '............'],
    'check': [
        '...oooooo...',
        '..oyyyyyyo..',
        '.oooooooooo.',
        '.owwwwwwwwo.',
        '.owwwwwwrwo.',
        '.owwwwwrrwo.',
        '.owrwwrrwwo.',
        '.owrrrrwwwo.',
        '.owwrrwwwwo.',
        '.owwwwwwwwo.',
        '.oooooooooo.',
        '............'],
    'glass': [
        '.oooooooooo.',
        '..oyyyyyyo..',
        '..oyyyyyyo..',
        '...oyyyyo...',
        '....oyyo....',
        '.....oo.....',
        '....owwo....',
        '...owwywo...',
        '..owwyyywo..',
        '..oyyyyyyo..',
        '.oooooooooo.',
        '............'],
    'note': [
        '.....ooooo..',
        '.....orrro..',
        '.....oooro..',
        '.....o..ro..',
        '.....o..ro..',
        '.....o..ro..',
        '..oooo..ro..',
        '.orrro.ooo..',
        '.orrro.orro.',
        '..oooo.orro.',
        '........oo..',
        '............'],
    'gift': [
        '...o....o...',
        '..oyo..oyo..',
        '...oyooyo...',
        '.oooooooooo.',
        '.orrryyrrro.',
        '.oooooooooo.',
        '..orryyrro..',
        '..orryyrro..',
        '..odryyrdo..',
        '..odryyrdo..',
        '..oooooooo..',
        '............'],
    'search': [
        '..oooo......',
        '.owwwwo.....',
        'owwyywwo....',
        'owywwwwo....',
        'owwwwwwo....',
        'owwwwwwo....',
        '.owwwwo.....',
        '..ooooyo....',
        '......oyo...',
        '.......oyo..',
        '........oyo.',
        '.........oo.'],
    'coin': [
        '....oooo....',
        '..ooyyyyoo..',
        '.oyyyoyyyyo.',
        '.oyyowoyyyo.',
        'oyyowwwoyyyo',
        'oyowwwwwoyyo',
        'oyyowwwoyydo',
        '.oyyowoyydo.',
        '.oyyyoyyddo.',
        '..ooyddddo..',
        '....oooo....',
        '............'],
    'laptop': [
        '............',
        '..oooooooo..',
        '..owwwwwwo..',
        '..owrrwwwo..',
        '..owwmmmwo..',
        '..owmmwwwo..',
        '..owwwwwwo..',
        '..oooooooo..',
        '.ommmmmmmmo.',
        'oooooooooooo',
        '............',
        '............'],
    'lock': [
        '....oooo....',
        '...o....o...',
        '..o......o..',
        '..o......o..',
        '.oooooooooo.',
        '.oyyyyyyyyo.',
        '.oyyyooyyyo.',
        '.oyyyooyyyo.',
        '.oyyyyoyyyo.',
        '.oddddddddo.',
        '.oooooooooo.',
        '............'],
    'mail': [
        '............',
        '............',
        'oooooooooooo',
        'oowwwwwwwwoo',
        'owowwwwwwowo',
        'owwowwwwowwo',
        'owwwowwowwwo',
        'owwwwoowwwwo',
        'owwwwwwwwwwo',
        'oooooooooooo',
        '............',
        '............'],
    'plane': [
        '..........oo',
        '........oowo',
        '......oowwso',
        '....oowwwso.',
        '..oowwwwsso.',
        'oowwwwwssso.',
        '..ooowwsso..',
        '....owwsso..',
        '....owsoo...',
        '....oso.....',
        '....oo......',
        '............'],
    'horn': [
        '.........oo.',
        '.......oowo.',
        '.....oowwwo.',
        '.ooooowwwwo.',
        '.oyyyowwwwo.',
        '.oyyyowwwwo.',
        '.ooooowwwwo.',
        '..or.oowwwo.',
        '..or...oowo.',
        '..oo.....oo.',
        '............',
        '............'],
}
ICON_COLORS = dict(o=CHOC_DK, y=CARAMEL, r=RED, m=MILK, w=SNOW, d=CARAMEL_DK, s=SAND)

PINE_TREE = [
    '.......ss.......',
    '......sggs......',
    '.....sgllgs.....',
    '......gggg......',
    '....sgglggs.....',
    '...sglggggls....',
    '.....gggggg.....',
    '...sgggglgggs...',
    '..sglggggggls...',
    '....ggggggggg...',
    '..sggglggggggs..',
    '.sglgggggglgggs.',
    '...ggggggggggg..',
    '.sgggggglgggggs.',
    'sggglggggggglggs',
    '......cccc......',
    '......cddc......',
]
PINE_COLORS = dict(s=SNOW, g=PINE, l=PINE_LT, c=CHOC, d=CHOC_DK)

MUG = [
    '.oooooooooo...',
    '.ossssssssoooo',
    '.occcccccco..o',
    '.owwwwwwwwo..o',
    '.owrrwrrwwo..o',
    '.owwwwwwwwo.o.',
    '.owwrrwwrro.o.',
    '.owwwwwwwwoo..',
    '..owwwwwwo....',
    '...oooooo.....',
]
MUG_COLORS = dict(o=CHOC_DK, s=CREAM, c=CHOC, w=SNOW, r=RED)


def gift(x, y, w, h, body, body_dk, ribbon):
    g = {}
    for j in range(h):
        for i in range(w):
            c = body if i < w - 3 else body_dk
            if j == 0 or j == h - 1 or i == 0 or i == w - 1:
                c = CHOC_DK
            elif i == w // 2 or i == w // 2 - 1 or j == 3:
                c = ribbon
            g[(x + i, y + j)] = c
    # bow
    cx = x + w // 2 - 1
    for dx, dy in [(-3, -2), (-2, -3), (-2, -2), (-1, -1), (0, -1), (1, -1), (2, -1),
                   (3, -2), (3, -3), (4, -2), (-1, -2), (2, -2)]:
        g[(cx + dx, y + dy)] = ribbon
    for dx, dy in [(-3, -3), (-4, -2), (-3, -1), (4, -3), (5, -2), (4, -1), (-2, -4), (3, -4)]:
        g[(cx + dx, y + dy)] = CHOC_DK
    return g


# ───────────────────────────── scene ────────────────────────────────

SKY = ['#6f4a37', '#7a5440', '#855e49', '#916953', '#9d745d', '#a98068', '#b58c74', '#c09a81']


def sky(svg, w, h, top=0):
    pid = svg.uid('d')
    band = max(1, h // len(SKY))
    y = top
    for i, c in enumerate(SKY):
        hh = band if i < len(SKY) - 1 else h - (y - top)
        svg.rect(0, y, w, hh, c)
        if i < len(SKY) - 1:
            nxt = SKY[i + 1]
            svg.defs.append(
                f'<pattern id="{pid}{i}" width="2" height="2" patternUnits="userSpaceOnUse">'
                f'<rect width="1" height="1" fill="{nxt}"/><rect x="1" y="1" width="1" height="1" fill="{nxt}"/></pattern>')
            svg.rect(0, y + hh - 2, w, 2, f'url(#{pid}{i})')
        y += hh


def snow(svg, w, h, seed, n_small=70, n_big=22):
    """Two layers of falling snow, seamlessly looped over height h."""
    rnd = random.Random(seed)
    for cls, n, size, dur in (('sa', n_small, 1, 16), ('sb', n_big, 2, 9)):
        flakes = [(rnd.randrange(w), rnd.randrange(h)) for _ in range(n)]
        d = ''.join(f'M{x} {y}h{size}v{size}h-{size}z' + f'M{x} {y - h}h{size}v{size}h-{size}z'
                    for x, y in flakes)
        svg.css.append(f'.{cls}{seed}{{--h:{h}px;animation:fall {dur}s steps({h}) infinite}}')
        svg.add(f'<path class="{cls}{seed}" fill="{SNOW}" d="{d}"/>')


def ground(svg, w, surface, deep, cols):
    """Snow-capped chocolate blocks. cols is the height of every 12 px
    column, in blocks above the surface line."""
    g = {}
    for k in range((w + 11) // 12):
        bx = k * 12
        top = surface - 12 * (cols[k] if k < len(cols) else 0)
        for by in range(top, deep, 12):
            for j in range(12):
                for i in range(12):
                    if bx + i >= w or by + j >= deep:
                        continue
                    if i == 11 or j == 11:
                        c = CHOC_DK
                    elif i == 0 or j == 0:
                        c = COCOA
                    elif i == 10 or j == 10:
                        c = CHOC
                    else:
                        c = '#7a4a31'
                    g[(bx + i, by + j)] = c
        for i in range(12):
            if bx + i >= w:
                continue
            cap = 3 + (1 if (i + k * 5) % 7 in (1, 2, 3) else 0)
            for j in range(cap):
                g[(bx + i, top - 2 + j)] = SNOW if j < cap - 1 else CREAM
            if (i * 3 + k) % 7 == 2:
                g[(bx + i, top - 2 + cap)] = SNOW
    svg.add(grid_paths(g))


def far_trees(svg, w, base, seed, color):
    rnd = random.Random(seed)
    g = {}
    x = -4
    while x < w + 8:
        h = rnd.choice([10, 14, 18, 12])
        for j in range(h):
            half = j // 2
            for i in range(-half, half + 1):
                g[(x + i, base - h + j)] = color
        x += rnd.choice([7, 9, 11, 13])
    for xx in range(w):
        for j in range(base, base + 30):
            g[(xx, j)] = color
    svg.add(grid_paths({k: v for k, v in g.items() if 0 <= k[0] < w}))


def garland(svg, w, seed):
    """Pine garland along the top with blinking lights."""
    rnd = random.Random(seed)
    g = {}
    pts = []
    for x in range(w):
        sag = int(5 + 4 * abs(((x % 70) - 35) / 35.0) * -1 + 4)
        y0 = max(0, 7 - sag)
        for y in range(0, 4 + (7 - y0)):
            r = rnd.random()
            g[(x, y)] = PINE_DK if r < 0.45 else (PINE if r < 0.85 else PINE_LT)
        if x % 70 in (17, 52):
            pts.append((x, 4 + (7 - y0)))
    for x in range(0, w, 3):
        for y in range(0, 12):
            if (x, y) in g and (x, y + 1) not in g and rnd.random() < 0.5:
                g[(x, y + 1)] = PINE_DK
    svg.add(grid_paths(g))
    # lights
    cols = [RED, CARAMEL, SNOW, RED_LT]
    for k, x in enumerate(range(9, w, 23)):
        y = 6 + (k % 3)
        cls = f'l{k % 3}'
        svg.rect(x, y, 2, 1, CHOC_DK)
        svg.rect(x, y + 1, 2, 2, cols[k % len(cols)], f' class="{cls}"')
    svg.css.append('.l0{animation:blink 1.6s steps(1) infinite}'
                   '.l1{animation:blink 1.6s steps(1) .55s infinite}'
                   '.l2{animation:blink 2.3s steps(1) 1.1s infinite}')
    # baubles
    for i, (x, y) in enumerate(pts):
        c, cd = (RED, RED_DK) if i % 2 == 0 else (CARAMEL, CARAMEL_DK)
        svg.rect(x, y, 1, 3, CHOC_DK)
        svg.add(grid_paths(sprite(['.ooo.', 'occco', 'ocwco', 'occdo', '.ooo.'],
                                  dict(o=CHOC_DK, c=c, d=cd, w=SNOW), x - 2, y + 3)))


def stars(svg, w, top, h, seed, n=14):
    rnd = random.Random(seed)
    for k in range(n):
        x, y = rnd.randrange(w), top + rnd.randrange(h)
        svg.rect(x, y, 1, 1, SNOW, f' class="t{k % 3}"')
    svg.css.append('.t0{animation:blink 2.9s steps(1) infinite}'
                   '.t1{animation:blink 3.7s steps(1) 1s infinite}'
                   '.t2{animation:blink 4.4s steps(1) 2s infinite}')


def steam(svg, x, y):
    a = sprite(['.s...s', 's...s.', '.s...s', '..s.s.', '.s...s'], dict(s=SNOW))
    b = sprite(['..s.s.', '...s.s', '..s.s.', '.s...s', '..s.s.'], dict(s=SNOW))
    svg.add(f'<g transform="translate({x} {y}) scale(2)"><g class="st0">{grid_paths(a)}</g>'
            f'<g class="st1">{grid_paths(b)}</g></g>')
    svg.css.append('.st0{animation:blink 1.4s steps(1) infinite}'
                   '.st1{animation:blink 1.4s steps(1) .7s infinite}')


# ───────────────────────────── animated bits ────────────────────────

def cycle_delay(k, n, t):
    """Negative delay so that item k is 'on' during [k*t, (k+1)*t) of an n*t loop."""
    return -((n - k) % n) * t


def clouds(svg, w, top, seed, n, cls, dur, body, light):
    """Pixel clouds drifting left, seamlessly looped over width w."""
    rnd = random.Random(seed)
    pts = set()
    for _ in range(n):
        cx, cy = rnd.randrange(w), top + rnd.randrange(14)
        for _ in range(rnd.randint(3, 5)):
            ox, oy, r = cx + rnd.randint(-12, 12), cy + rnd.randint(-2, 2), rnd.randint(4, 8)
            for y in range(oy - r, oy + 1):
                for x in range(ox - r, ox + r + 1):
                    if (x - ox) ** 2 + (y - oy) ** 2 <= r * r:
                        pts.add((x % w, y))
    g = {}
    for (x, y) in pts:
        c = light if (x, y - 1) not in pts else body
        g[(x, y)] = c
        g[(x + w, y)] = c
    svg.css.append(f'.{cls}{{animation:drift {dur}s steps({w}) infinite}}')
    svg.add(f'<g class="{cls}">{grid_paths(g)}</g>')


def shooting_star(svg, x, y):
    d = ''.join(f'M{x + i} {y - i // 2}h1v1h-1z' for i in range(0, 12))
    svg.css.append('@keyframes shoot{0%,62%{opacity:0;transform:translate(0,0)}'
                   '63%{opacity:1;transform:translate(0,0)}'
                   '70%{opacity:1;transform:translate(-110px,55px)}'
                   '71%,100%{opacity:0;transform:translate(-110px,55px)}}'
                   '.shoot{animation:shoot 9s linear infinite}')
    svg.add(f'<g class="shoot"><path fill="{SNOW}" d="{d}"/>'
            f'<path fill="{CARAMEL}" d="M{x - 1} {y}h2v2h-2z"/></g>')


# ───────────────────────────── blocks ───────────────────────────────

def hero():
    H = 150
    svg = Svg(W, H, f'{NICK} — {TAGLINE}')
    sky(svg, W, H)
    stars(svg, W, 16, 50, 3)
    clouds(svg, W, 22, 21, 4, 'ca', 160, '#7f5a45', '#8d6751')
    clouds(svg, W, 48, 22, 3, 'cb', 90, '#93705a', '#a27d66')
    shooting_star(svg, 300, 20)
    far_trees(svg, W, 120, 8, '#b08b75')
    far_trees(svg, W, 127, 4, '#9a7560')
    snow(svg, W, H, 1)
    cols = [2, 2, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2]
    ground(svg, W, 136, H, cols)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 0, 78, 2)
    # every object stands on its own block column (all scales are whole numbers)
    put(svg, gift(0, 0, 22, 18, RED, RED_DK, CARAMEL), 25, 106)
    put(svg, gift(0, 0, 14, 11, CARAMEL, CARAMEL_DK, RED), 51, 125)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 136, 119)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 298, 107)
    put(svg, sprite(MUG, MUG_COLORS), 361, 104, 2)
    steam(svg, 366, 93)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 390, 78, 2)
    garland(svg, W, 2)
    # title: every letter is its own group, letters hop in a wave
    s = 4
    tx = (W - tw(NICK, s)) // 2
    ty = 28
    lo = svg.uid('c')
    svg.defs.append(f'<clipPath id="{lo}"><rect x="0" y="{ty + 16}" width="{W}" height="16"/></clipPath>'
                    f'<clipPath id="{lo}b"><rect x="0" y="{ty + 22}" width="{W}" height="12"/></clipPath>')
    svg.css.append('@keyframes wave{0%,24%,100%{transform:translateY(0)}8%,16%{transform:translateY(-3px)}}'
                   '.wv{animation:wave 3.2s steps(1) infinite}')
    for i, ch in enumerate(NICK):
        x = tx + i * 32
        svg.add(f'<g class="wv" style="animation-delay:{i * 0.13:.2f}s">')
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (2, 2), (1, 2), (2, 1), (-1, 1), (1, -1),
                       (-1, -1), (1, 1), (0, 2), (2, 0), (3, 3), (2, 3), (3, 2)]:
            svg.text(x + dx, ty + dy, ch, CHOC_DK, s)
        svg.text(x, ty, ch, SNOW, s)
        svg.add(f'<g clip-path="url(#{lo})">')
        svg.text(x, ty, ch, SAND, s)
        svg.add('</g>')
        svg.add(f'<g clip-path="url(#{lo}b)">')
        svg.text(x, ty, ch, CARAMEL, s)
        svg.add('</g></g>')
    # plate with a blinking cursor
    pw = tw(TAGLINE) + 26
    px = (W - pw) // 2
    py = 72
    rrect(svg, px + 2, py + 2, pw, 18, CHOC_DK)
    framed(svg, px, py, pw, 18, RED, CHOC_DK)
    svg.rect(px + 2, py + 2, pw - 4, 1, RED_LT)
    svg.rect(px + 2, py + 15, pw - 4, 1, RED_DK)
    svg.stext(px + 8, py + 6, TAGLINE, SNOW, RED_DK)
    svg.rect(px + 10 + tw(TAGLINE), py + 5, 6, 8, SNOW, ' class="cur"')
    svg.css.append('.cur{animation:blink 1.1s steps(1) infinite}')
    border(svg, W, H)
    svg.save('hero.svg')


def border(svg, w, h):
    svg.add(f'<path fill="{CHOC_DK}" d="M0 0h{w}v1h-{w}zM0 {h - 1}h{w}v1h-{w}zM0 0h1v{h}h-1zM{w - 1} 0h1v{h}h-1z"/>')


def portrait(size):
    """Pixelated avatar: face close-up, 16-color palette."""
    im = Image.open(os.path.join(HERE, 'avatar.png')).convert('RGB')
    im = im.crop((95, 25, 375, 305))
    im = ImageEnhance.Contrast(im).enhance(1.15)
    im = im.resize((size, size), Image.LANCZOS)
    q = im.quantize(16, method=Image.MEDIANCUT)
    pal = q.getpalette()
    px = q.load()
    return {(x, y): '#%02x%02x%02x' % tuple(pal[px[x, y] * 3:px[x, y] * 3 + 3])
            for y in range(size) for x in range(size)}


def window(svg, x, y, w, h, title):
    rrect(svg, x, y, w, h, CHOC_DK)
    rrect(svg, x + 1, y + 1, w - 2, h - 2, PAPER, 1)
    svg.rect(x + 1, y + 1, w - 2, 12, COCOA)
    svg.rect(x + 1, y + 2, w - 2, 1, '#a8674a')
    svg.rect(x + 1, y + 13, w - 2, 1, CHOC_DK)
    svg.stext(x + 6, y + 4, title, SNOW, CHOC_DK)
    for i, c in enumerate([CARAMEL, RED, SNOW]):
        bx = x + w - 30 + i * 8
        svg.rect(bx, y + 4, 6, 6, CHOC_DK)
        svg.rect(bx + 1, y + 5, 4, 4, c)
    svg.rect(x + 3, y + h - 3, w - 6, 1, CREAM)


def about():
    ps = 84
    lines = wrap(ABOUT, 36)
    th = max(ps + 14, 12 + len(lines) * 12 + 8)
    by = 11
    H = by + th
    svg = Svg(W, H, ABOUT)
    rrect(svg, 0, by, W, th, CHOC_DK)
    rrect(svg, 1, by + 1, W - 2, th - 2, PAPER, 1)
    svg.add(f'<path fill="none" stroke="{SAND}" stroke-width="1" '
            f'd="M3.5 {by + 3.5}h{W - 7}v{th - 7}h-{W - 7}z"/>')
    nw = tw(NAME) + 14
    framed(svg, 10, 0, nw, 15, RED, CHOC_DK)
    svg.rect(11, 1, nw - 2, 1, RED_LT)
    svg.stext(17, 4, NAME, SNOW, RED_DK)
    pxx, pyy = 10, by + 7
    svg.rect(pxx - 2, pyy - 2, ps + 4, ps + 4, CHOC_DK)
    svg.rect(pxx - 1, pyy - 1, ps + 2, ps + 2, CARAMEL)
    svg.add(grid_paths({(pxx + x, pyy + y): c for (x, y), c in portrait(ps).items()}))
    # typewriter: every glyph stays hidden until its moment
    tx = pxx + ps + 12
    svg.css.append('.tw use{animation-name:hide;animation-timing-function:steps(1)}')
    t, step = 0.4, 0.024
    for i, line in enumerate(lines):
        def attr(k, t0=t):
            return f' style="animation-duration:{t0 + k * step:.3f}s"'
        svg.text(tx, by + 11 + i * 12, line, CHOC_DK, attrs=' class="tw"', char_attrs=attr)
        t += (len(line) + 1) * step
    svg.css.append(f'.nx{{animation:hide {t:.2f}s steps(1),bob .9s steps(1) {t:.2f}s infinite}}')
    ay = by + th - 13
    svg.add(f'<g class="nx"><path fill="{RED}" d="M{W - 16} {ay}h7v1h-7zM{W - 15} {ay + 1}h5v1h-5z'
            f'M{W - 14} {ay + 2}h3v1h-3zM{W - 13} {ay + 3}h1v1h-1z"/></g>')
    svg.save('about.svg')


def journey():
    rows = [(tag, title, wrap(text, 40)) for tag, title, text in JOURNEY]
    H = 22 + sum(14 + 10 * len(t) + 8 for *_, t in rows) - 2
    svg = Svg(W, H, 'Journey. ' + ' '.join(f'{a}: {b}. {c}' for a, b, c in JOURNEY))
    window(svg, 0, 0, W, H, 'JOURNEY')
    lx = 32
    # marching dashes along the timeline
    clip = svg.uid('tl')
    svg.defs.append(f'<clipPath id="{clip}"><rect x="{lx}" y="24" width="2" height="{H - 40}"/></clipPath>')
    svg.css.append('@keyframes march{to{transform:translateY(6px)}}.mr{animation:march 1.2s steps(6) infinite}')
    d = ''.join(f'M{lx} {yy}h2v3h-2z' for yy in range(12, H, 6))
    svg.add(f'<g clip-path="url(#{clip})"><path class="mr" fill="{SAND}" d="{d}"/></g>')
    y = 22
    svg.css.append('@keyframes pulse{0%,49%{opacity:1}50%,100%{opacity:0}}.pl{animation:pulse 1.4s steps(1) infinite}')
    for k, (tag, title, lines) in enumerate(rows):
        last = k == len(rows) - 1
        bw = tw(tag) + 8
        bx = lx + 1 - bw // 2
        framed(svg, bx, y - 3, bw, 13, RED if last else CARAMEL, CHOC_DK, 1)
        if last:
            svg.add('<g class="pl">')
            framed(svg, bx, y - 3, bw, 13, RED_LT, CHOC_DK, 1)
            svg.add('</g>')
        svg.text(bx + 4, y, tag, SNOW if last else CHOC_DK)
        cx = 70
        svg.text(cx, y, title, RED_DK if last else COCOA)
        for i, line in enumerate(lines):
            svg.text(cx, y + 14 + i * 10, line, CHOC_DK)
        y += 14 + 10 * len(lines) + 8
    svg.save('journey.svg')


def opensource():
    n_intro, n_pr = len(OSS_INTRO), len(OSS_PRS)
    H = 21 + n_intro * 11 + 6 + len(OSS_BARS) * 16 + 4 + 25 + 13 + n_pr * 13 + 4
    acc, tot = OSS_ACCEPTED
    label = ('Open source. ' + ' '.join(OSS_INTRO) + ' ' +
             ', '.join(f'{a.lower()}: {b}' for a, b, _ in OSS_BARS) +
             f'. {acc} of {tot} accepted. Notable merged PRs: ' +
             '; '.join(f'{a} {b}' for a, b in OSS_PRS) + '.')
    svg = Svg(W, H, label)
    window(svg, 0, 0, W, H, 'OPEN SOURCE')
    y = 21
    for line in OSS_INTRO:
        svg.text(10, y, line, CHOC_DK)
        y += 11
    y += 6
    # bars grow once on load, then a light glint runs along them
    svg.css.append('@keyframes grow{from{transform:scaleX(0)}}'
                   '.gr{transform-box:fill-box;transform-origin:0 0;animation:grow 1.2s steps(24) backwards}'
                   '@keyframes glint{0%{transform:translateX(0)}60%,100%{transform:translateX(230px)}}'
                   '.gl{animation:glint 4s linear infinite}')
    bx, unit = 136, 2
    total = max(v for _, v, _ in OSS_BARS)
    for k, (name, val, color) in enumerate(OSS_BARS):
        delay = 0.3 + k * 0.35
        svg.text(10, y + 2, name, color if color != MILK else COCOA)
        tw_ = total * unit
        svg.rect(bx - 1, y - 1, tw_ + 2, 12, CHOC_DK)
        svg.rect(bx, y, tw_, 10, CREAM)
        w = max(2, val * unit)
        cid = svg.uid('b')
        svg.defs.append(f'<clipPath id="{cid}"><rect x="{bx}" y="{y}" width="{w}" height="10"/></clipPath>')
        svg.add(f'<g class="gr" style="animation-delay:{delay:.2f}s">')
        svg.rect(bx, y, w, 10, color)
        svg.rect(bx, y, w, 2, SNOW, ' opacity=".35"')
        svg.rect(bx, y + 8, w, 2, CHOC_DK, ' opacity=".25"')
        svg.add('</g>')
        svg.add(f'<g clip-path="url(#{cid})"><g class="gl" style="animation-delay:{1.8 + k * 0.5:.2f}s">'
                f'<rect x="{bx - 8}" y="{y}" width="3" height="10" fill="{SNOW}" opacity=".55"/></g></g>')
        svg.text(bx + tw_ + 8, y + 2, str(val), CHOC_DK,
                 attrs=f' style="animation:hide {delay + 1.2:.2f}s steps(1)"')
        y += 16
    y += 4
    # accepted summary plate
    msg = f'{acc} OF {tot} ACCEPTED · {round(100 * acc / tot)}%'
    pw = tw(msg) + 30
    framed(svg, 10, y, pw, 15, RED, CHOC_DK)
    svg.rect(11, y + 1, pw - 2, 1, RED_LT)
    svg.add('<g class="cur">')
    svg.text(16, y + 4, '★', CARAMEL)
    svg.add('</g>')
    svg.css.append('.cur{animation:blink 1.1s steps(1) infinite}')
    svg.stext(28, y + 4, msg, SNOW, RED_DK)
    y += 15 + 10
    svg.text(10, y, 'NOTABLE MERGED PRS', COCOA)
    y += 13
    for num, title in OSS_PRS:
        framed(svg, 10, y - 3, tw(num) + 8, 13, CARAMEL, CHOC_DK, 1)
        svg.text(14, y, num, CHOC_DK)
        svg.text(10 + tw(num) + 14, y, title, CHOC_DK)
        y += 13
    svg.save('opensource.svg')


def highlights():
    blocks = [(icon, title, wrap(text, 44)) for icon, title, text in HIGHLIGHTS]
    H = 20 + sum(max(28, 14 + 10 * len(t)) + 10 for *_, t in blocks) - 4
    svg = Svg(W, H, 'Highlights: ' + '; '.join(f'{a} — {b}' for _, a, b in HIGHLIGHTS))
    window(svg, 0, 0, W, H, 'HIGHLIGHTS')
    n, T = len(blocks), 1.1
    svg.css.append(f'@keyframes hop{{0%{{transform:translateY(-3px)}}{100 * 0.35 / (n * T):.2f}%,100%'
                   f'{{transform:translateY(0)}}}}.hp{{animation:hop {n * T:.2f}s steps(1) infinite}}')
    y = 20
    for k, (icon, title, lines) in enumerate(blocks):
        framed(svg, 10, y + 1, 24, 24, CREAM, CHOC_DK)
        svg.rect(11, y + 2, 22, 1, SNOW)
        svg.rect(11, y + 23, 22, 1, SAND)
        svg.add(f'<g class="hp" style="animation-delay:{cycle_delay(k, n, T):.2f}s">')
        put(svg, sprite(ICONS[icon], ICON_COLORS), 16, y + 7)
        svg.add('</g>')
        tx = 44
        svg.text(tx, y + 3, title, RED_DK)
        for i, line in enumerate(lines):
            svg.text(tx, y + 16 + i * 10, line, CHOC_DK)
        y += max(28, 14 + 10 * len(lines)) + 10
        if k < n - 1:
            svg.add(f'<path fill="{SAND}" d="' + ''.join(
                f'M{xx} {y - 6}h2v1h-2z' for xx in range(10, W - 10, 4)) + '"/>')
    svg.save('highlights.svg')


def repos():
    rh = 26
    H = 20 + len(REPOS) * rh + 4
    svg = Svg(W, H, 'Public repositories: ' + '; '.join(f'{a} — {c}' for a, _, c in REPOS))
    window(svg, 0, 0, W, H, 'PUBLIC REPOS')
    n, T = len(REPOS), 1.8
    svg.css.append(f'@keyframes on{{0%{{opacity:1}}{100 / n:.2f}%,100%{{opacity:0}}}}'
                   f'.on{{animation:on {n * T:.2f}s steps(1) infinite}}')
    y = 19
    for k, (name, star, desc) in enumerate(REPOS):
        dl = f' style="animation-delay:{cycle_delay(k, n, T):.2f}s"'
        # menu highlight + cursor, one row at a time
        svg.add(f'<g class="on"{dl}>')
        svg.rect(6, y, W - 12, rh - 2, CREAM)
        svg.add(grid_paths(sprite(['o....', 'oo...', 'oyo..', 'oyyo.', 'oyyyo', 'oyyo.', 'oyo..', 'oo...', 'o....'],
                                  dict(o=CHOC_DK, y=CARAMEL), 11, y + 6)))
        svg.add('</g>')
        svg.text(22, y + 3, name, RED_DK)
        if star:
            svg.text(22 + tw(name) + 8, y + 3, star, CARAMEL_DK)
        svg.text(22, y + 13, desc, CHOC_DK)
        y += rh
    svg.save('repos.svg')


def stack():
    lx, cx0, cx1 = 10, 84, W - 8
    rows = []
    for label, color, items in STACK:
        lines, cur, x = [], [], cx0
        for it in items:
            cw = tw(it) + 10
            if x + cw > cx1 and cur:
                lines.append(cur)
                cur, x = [], cx0
            cur.append((x, it))
            x += cw + 4
        lines.append(cur)
        rows.append((label, color, lines))
    H = 22 + sum(len(l) * 18 + 2 for *_, l in rows) + 4
    svg = Svg(W, H, 'Stack: ' + '; '.join(f'{a}: {", ".join(c)}' for a, _, c in STACK))
    window(svg, 0, 0, W, H, 'STACK')
    focus_pos = {}
    y = 22
    for label, color, lines in rows:
        dim = label in STACK_DIM
        svg.text(lx, y + 4, label, color)
        for line in lines:
            for x, it in line:
                cw = tw(it) + 10
                focus = it in STACK_FOCUS
                fill = '#f5d6a6' if focus else ('#efe6d8' if dim else '#f1e4cf')
                rrect(svg, x, y, cw, 15, MILK if dim else CHOC_DK, 1)
                svg.rect(x + 1, y + 1, cw - 2, 13, fill)
                svg.rect(x + 1, y + 1, 2, 13, color)
                svg.rect(x + 3, y + 13, cw - 4, 1, CARAMEL if focus else SAND)
                svg.text(x + 6, y + 4, it, MILK if dim else CHOC_DK)
                if focus:
                    focus_pos[it] = (x, y, cw)
            y += 18
        y += 2
    # selection frame hopping between the main tools
    order = [f for f in STACK_FOCUS if f in focus_pos]
    n, T = len(order), 1.3
    svg.css.append(f'@keyframes sel{{0%{{opacity:1}}{100 / n:.2f}%,100%{{opacity:0}}}}'
                   f'.sel{{animation:sel {n * T:.2f}s steps(1) infinite}}')
    for k, it in enumerate(order):
        x, y, cw = focus_pos[it]
        x0, y0, x1, y1 = x - 2, y - 2, x + cw + 1, y + 16
        d = ''.join(f'M{a} {b}h{c}v{e}h-{c}z' for a, b, c, e in [
            (x0, y0, 4, 1), (x0, y0, 1, 4), (x1 - 3, y0, 4, 1), (x1, y0, 1, 4),
            (x0, y1, 4, 1), (x0, y1 - 3, 1, 4), (x1 - 3, y1, 4, 1), (x1, y1 - 3, 1, 4)])
        svg.add(f'<path class="sel" style="animation-delay:{cycle_delay(k, n, T):.2f}s" fill="{RED}" d="{d}"/>')
    svg.save('stack.svg')


def contacts():
    H = 24 + len(CONTACT_TEXT) * 12 + 6
    svg = Svg(W, H, 'Contact. ' + ' '.join(CONTACT_TEXT))
    window(svg, 0, 0, W, H, 'CONTACT')
    for i, line in enumerate(CONTACT_TEXT):
        svg.text(12, 24 + i * 12, line, CHOC_DK)
    last = CONTACT_TEXT[-1]
    svg.css.append('.ar{animation:bob .9s steps(1) infinite}')
    svg.add('<g class="ar">')
    svg.text(12 + tw(last) + 8, 24 + (len(CONTACT_TEXT) - 1) * 12, '↓', RED)
    svg.add('</g>')
    svg.save('contacts.svg')


def button(name, icon, label, aria):
    w = 12 + 16 + tw(label) + 12
    h = 26
    svg = Svg(w, h, aria)
    rrect(svg, 2, 2, w - 2, h - 2, CHOC_DK)
    framed(svg, 0, 0, w - 2, h - 2, CREAM, CHOC_DK)
    svg.rect(2, 2, w - 6, 1, SNOW)
    svg.rect(2, h - 5, w - 6, 1, SAND)
    svg.css.append('.ic{animation:bob 1.2s steps(1) infinite}')
    svg.add('<g class="ic">')
    put(svg, sprite(ICONS[icon], ICON_COLORS), 10, 5)
    svg.add('</g>')
    svg.stext(28, 8, label, CHOC_DK, SAND)
    svg.save(name)


def footer():
    H = 44
    svg = Svg(W, H, '')
    sky(svg, W, H)
    stars(svg, W, 2, 14, 9, 6)
    clouds(svg, W, 8, 31, 3, 'ca', 120, '#93705a', '#a27d66')
    far_trees(svg, W, 24, 12, '#b08b75')
    far_trees(svg, W, 30, 13, '#9a7560')
    snow(svg, W, H, 7, 30, 10)
    cols = [0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0]
    ground(svg, W, 36, H, cols)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 88, 7)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 150, 19)
    put(svg, gift(0, 0, 12, 10, CARAMEL, CARAMEL_DK, RED), 204, 14)
    put(svg, gift(0, 0, 10, 8, RED, RED_DK, CARAMEL), 260, 28)
    put(svg, sprite(PINE_TREE, PINE_COLORS), 316, 7)
    border(svg, W, H)
    svg.save('footer.svg')


if __name__ == '__main__':
    os.makedirs(ASSETS, exist_ok=True)
    for f in os.listdir(ASSETS):
        if f.endswith('.svg'):
            os.remove(os.path.join(ASSETS, f))
    hero()
    about()
    opensource()
    journey()
    highlights()
    repos()
    stack()
    contacts()
    for b in BUTTONS:
        button(*b)
    footer()
