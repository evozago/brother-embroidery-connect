"""Confere se algum ponto do bordado fica sobrecarregado (agulha furando demais o mesmo lugar).
Uso: python3 conferir_furos.py arquivo.pes   -> lista os 4 lugares mais carregados.
Limite: até ~70 furos num círculo de 1,5 mm é normal; acima de ~90 refazer (o laço que quebrou a agulha tinha 143)."""
import sys, numpy as np, pyembroidery as pe, cv2
p = pe.read(sys.argv[1]); st = p.stitches
pts = np.array([(x / 10, y / 10) for x, y, c in st if (c & 255) == pe.STITCH]); pts -= pts.min(0)
g = np.zeros((int(pts[:, 1].max() * 4) + 2, int(pts[:, 0].max() * 4) + 2), np.float32)   # células de 0,25 mm
for x, y in pts: g[int(y * 4), int(x * 4)] += 1
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)).astype(np.float32)          # raio ~1,5 mm
d = cv2.filter2D(g, -1, k, borderType=cv2.BORDER_CONSTANT)
order = np.dstack(np.unravel_index(np.argsort(-d.ravel()), d.shape))[0]
seen = []
for yy, xx in order:
    if all(abs(yy - a) + abs(xx - b) > 24 for a, b in seen):
        seen.append((yy, xx)); print('  %s %3d furos num círculo de 1,5 mm em (%.1f, %.1f) mm' % ('OK ' if d[yy, xx] <= 70 else ('ATENÇÃO' if d[yy, xx] <= 90 else 'REFAZER'), d[yy, xx], xx / 4, yy / 4))
    if len(seen) == 4: break
