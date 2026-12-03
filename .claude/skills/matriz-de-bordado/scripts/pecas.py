"""Peças de bordado: margarida, florzinha de 5 pétalas, folha, botão, tracejado, laço (mm, y para baixo)."""
import sys, math
import os; sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))
import numpy as np, cv2, pyembroidery as pe
import lettering as L
DENS = 0.40
def subdiv(pts, mx=2.2):
    out = [tuple(pts[0])]
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.ceil(math.dist(a, b) / mx)))
        out += [tuple(np.array(a) + (np.array(b) - np.array(a)) * i / n) for i in range(1, n + 1)]
    return out
def petal(base, ang, Ln, Wd, shape=0.6, pull=0.12):
    """Alinhavo da base até a ponta, ponto cheio de borda a borda voltando até a base."""
    u = np.array([math.cos(ang), math.sin(ang)]); v = np.array([-u[1], u[0]]); b = np.array(base)
    run = subdiv([tuple(b), tuple(b + u * Ln * 0.85)], 1.2)
    for j, t in enumerate(np.arange(Ln - 0.1, Ln * 0.06, -DENS / 2)):   # não desce até a base: o miolo cobre (evita amontoar furos)
        tt = t / Ln; w = Wd / 2 * max(0.0, math.sin(math.pi * tt)) ** shape
        if tt > 0.5: w = max(w, Wd / 2 * math.sqrt(max(0, 1 - ((tt - 0.5) / 0.5) ** 2)) * 0.98)
        s = 1 if j % 2 else -1; run.append(tuple(b + u * t + v * s * (w + pull * min(1, w / 0.5))))
    run.append(tuple(b)); return run
def disk(c, r, ang=0.0, step=DENS / 2):
    c = np.array(c); u = np.array([math.cos(ang), math.sin(ang)]); v = np.array([-u[1], u[0]])
    run = [tuple(c + u * r * 0.55 * math.cos(a) + v * r * 0.55 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 9)]
    for j, t in enumerate(np.arange(-r + 0.1, r, step)):
        w = math.sqrt(max(0, r * r - t * t)) + 0.1; s = 1 if j % 2 else -1; run.append(tuple(c + u * t + v * s * w))
    return run
def daisy(c, R, n=10, rot=0.0):
    """Pétalas brancas; o miolo amarelo é bordado depois (disk)."""
    c = np.array(c); r0 = R * 0.24; run = []
    for k in range(n):                          # pétala a pétala em volta do miolo (sem voltar ao centro)
        a = rot + 2 * math.pi * k / n; u = np.array([math.cos(a), math.sin(a)])
        run += petal(c + u * r0, a, R - r0, min(2.0, 2 * math.pi * R * 0.55 / n), shape=0.5)
    return run
def flower5(c, R, rot=-math.pi / 2):
    c = np.array(c); run = []
    for k in range(5):
        a = rot + 2 * math.pi * k / 5; u = np.array([math.cos(a), math.sin(a)])
        run += petal(c + u * R * 0.22, a, R * 0.78, R * 0.78, shape=0.45)
    return run
def leaf(base, ang, Ln, Wd):
    return petal(base, ang, Ln, Wd, shape=0.75)
def stem(pts):
    return subdiv(L._chaikin([tuple(p) for p in pts], 3), 1.6)
def bean(pts):                                  # ponto triplo (linha mais grossa)
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]): out += [b, a, b]
    return out
def dashed(path_pts, dash=3.0, gap=1.8):
    """Tracejado: trechos em ponto triplo, intervalo com 1 ponto simples (quase some)."""
    from shapely.geometry import LineString
    ls = LineString(path_pts); s = 0.0; run = [ls.interpolate(0).coords[0]]
    while s < ls.length:
        d_pts = [ls.interpolate(min(ls.length, s + x)).coords[0] for x in np.linspace(0, dash, 3)]
        run += bean(d_pts)[1:]
        s += dash + gap
        if s < ls.length: run.append(ls.interpolate(s).coords[0])
    return run
def mask_satin(draw_fn, size, off, pull=0.15, min_w=1.2, extra=0.2):
    """Desenha numa máscara e gera colunas de ponto cheio (motor do letreiro)."""
    m = np.zeros((int(size[1] * L.PX), int(size[0] * L.PX)), np.uint8)
    Q = lambda p: (int(round((p[0] + off[0]) * L.PX)), int(round((p[1] + off[1]) * L.PX)))
    draw_fn(m, Q)
    pieces, m2 = L.plan(m, DENS, pull)
    seq = L.order_and_stitch(pieces, m2, None, dict(pull=pull, min_w=min_w, extra=extra))
    return [[(x - off[0], y - off[1]) for x, y in r] for r in seq]
def write(layers, OUT):
    allp = np.array([p for _, _, rs in layers for r in rs for p in r]); mn = allp.min(0) - 2
    mask = np.zeros((int((allp[:, 1].max() - mn[1] + 4) * L.PX), int((allp[:, 0].max() - mn[0] + 4) * L.PX)), np.uint8)
    pat = pe.EmbPattern(); first = True
    for nm, col, rs in layers:
        rs = [[tuple(np.array(p) - mn) for p in r] for r in rs if len(r) > 1]
        sub = L.to_pattern(rs, mask, col, nm)
        mx = min(p[0] for r in rs for p in r); my = min(p[1] for r in rs for p in r)
        if not first: pat.add_command(pe.COLOR_CHANGE)
        pat.add_thread(sub.threadlist[0]); first = False
        for x, y, c in sub.stitches:
            c &= 0xFF
            if c == pe.END: continue
            pat.add_stitch_absolute(c, x + mx * 10, y + my * 10)
    pat.add_stitch_absolute(pe.END, *pat.stitches[-1][:2])
    pe.write_pes(pat, OUT, {'version': 6})
    p = pe.read(OUT); st = p.stitches
    dd = [math.dist(a[:2], b[:2]) / 10 for a, b in zip(st, st[1:]) if (a[2] & 255) == 0 and (b[2] & 255) == 0]
    n = sum(1 for s in st if (s[2] & 255) == pe.STITCH); tr = sum(1 for s in st if (s[2] & 255) == pe.TRIM)
    b = p.bounds()
    print('%s: %.1f x %.1f mm, %d pontos, %d cortes, %d cores, maior ponto %.1f mm, ~%.0f min' % (OUT.split('/')[-1], (b[2]-b[0])/10, (b[3]-b[1])/10, n, tr, len(p.threadlist), max(dd), n / 700 + tr * 0.1))
def render(path, sc=6, bg=(98, 140, 190)):
    from PIL import Image, ImageDraw
    p = pe.read(path); st = p.stitches; xs = [s[0] for s in st]; ys = [s[1] for s in st]
    im = Image.new('RGB', (int((max(xs) - min(xs)) / 10 * sc) + 40, int((max(ys) - min(ys)) / 10 * sc) + 40), bg); d = ImageDraw.Draw(im)
    prev = None; ci = 0
    for x, y, c in st:
        c &= 255
        if c == pe.COLOR_CHANGE: ci += 1; prev = None; continue
        q = (20 + (x - min(xs)) / 10 * sc, 20 + (y - min(ys)) / 10 * sc)
        if c == pe.STITCH:
            if prev:
                col = p.threadlist[ci].color; rgb = ((col >> 16) & 255, (col >> 8) & 255, col & 255)
                g = 0.85 + 0.15 * abs(math.cos(math.atan2(q[1] - prev[1], q[0] - prev[0]) - 0.7))
                d.line([prev, q], fill=tuple(int(v * g) for v in rgb), width=max(2, int(0.36 * sc)))
            prev = q
        else: prev = None
    return im

def padded_column(col, pull=0.15, step=0.18, pad_gap=0.45, inset=0.5):
    """Enchimento (carreiras no comprimento, por dentro da borda) + ponto cheio fechado de borda a borda por cima."""
    c = col.c; n = len(c); hw = col.h
    def nrm(i):
        a = c[max(0, i - 2)]; b = c[min(n - 1, i + 2)]; dx, dy = b[0] - a[0], b[1] - a[1]; L_ = math.hypot(dx, dy) or 1
        return -dy / L_, dx / L_
    stride = max(1, int(round(1.8 / max(1e-6, math.dist(c[0], c[1])))))
    idx = list(range(0, n, stride)); idx = idx + ([n - 1] if idx[-1] != n - 1 else [])
    hmax = max(hw)
    offs = list(np.arange(-(hmax - inset), hmax - inset + 1e-6, pad_gap))
    offs += [o + pad_gap / 2 for o in offs[:-1]]            # 2a camada entre as carreiras: enchimento bem cheio
    out = []; fwd = True
    for o in offs:
        seq_i = idx if fwd else idx[::-1]; row = []
        for i in seq_i:
            lim = max(0.0, hw[i] - inset); oo = max(-lim, min(lim, o)); nx, ny = nrm(i)
            row.append((c[i][0] + nx * oo, c[i][1] + ny * oo))
        out += row; fwd = not fwd
    # termina no começo da coluna para o ponto cheio sair de c[0]
    if not fwd: out += [c[i] for i in idx[::-1]]
    out.append(c[0])
    L_ = sum(math.dist(c[i], c[i + 1]) for i in range(n - 1)); k = max(2, int(L_ / step))
    from shapely.geometry import LineString
    ls = LineString(c); hs = np.interp(np.linspace(0, 1, k + 1), np.linspace(0, 1, n), hw)
    pts = [ls.interpolate(L_ * j / k).coords[0] for j in range(k + 1)]
    for j, p in enumerate(pts):
        a = pts[max(0, j - 3)]; b = pts[min(k, j + 3)]; dx, dy = b[0] - a[0], b[1] - a[1]; L2 = math.hypot(dx, dy) or 1
        nx, ny = -dy / L2, dx / L2; s = hs[j] + pull
        out.append((p[0] + nx * s, p[1] + ny * s) if j % 2 else (p[0] - nx * s, p[1] - ny * s))
    out.append(c[-1]); return out
def thick_dashed(path_pts, dash=3.2, gap=1.8, lines=3, sep=0.35):
    """Tracejado grosso: cada risco = 3 passadas lado a lado (ponto triplo)."""
    from shapely.geometry import LineString
    ls = LineString(path_pts); s = 0.0; run = [ls.interpolate(0).coords[0]]
    def at(d):
        d = min(max(d, 0), ls.length); p = np.array(ls.interpolate(d).coords[0])
        q = np.array(ls.interpolate(min(ls.length, d + 0.4)).coords[0]); r = np.array(ls.interpolate(max(0, d - 0.4)).coords[0])
        t = q - r; t /= (np.linalg.norm(t) or 1); return p, np.array([-t[1], t[0]])
    offs = [(i - (lines - 1) / 2) * sep for i in range(lines)]
    while s < ls.length:
        e = min(ls.length, s + dash)
        for j, o in enumerate(offs):
            ds = np.linspace(s, e, 4) if j % 2 == 0 else np.linspace(e, s, 4)
            line = [tuple(at(d)[0] + at(d)[1] * o) for d in ds]
            run += bean(line)[1:] if run else bean(line)
        if lines % 2 == 1: pass
        nxt = s + dash + gap
        if nxt < ls.length: run.append(tuple(at(nxt)[0]))
        s = nxt
    return run
