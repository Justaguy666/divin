import glob, os, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hd_paths import ENV, OUT as _O
E = os.path.join(ENV, sys.argv[1] if len(sys.argv) > 1 else 'clear_spring') + '/'
OUT = os.path.join(_O, 'props') + '/'

def to_lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)

def from_lab(lab):
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    fy = (L + 16) / 116; fx = fy + a / 500; fz = fy - b / 200
    g = lambda t: np.where(t ** 3 > 0.008856, t ** 3, (t - 16 / 116) / 7.787)
    X, Y, Z = g(fx) * 0.9505, g(fy), g(fz) * 1.089
    M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
    rgb = np.stack([X, Y, Z], -1) @ M.T
    rgb = np.clip(rgb, 0, 1)
    rgb = np.where(rgb > 0.0031308, 1.055 * rgb ** (1 / 2.4) - 0.055, 12.92 * rgb)
    return np.clip(np.round(rgb * 255), 0, 255)

# water fish band went L 65 -> 52; props keep their relation to the water: lightness x k, a touch more chroma,
# deepest shadows kept (so outlines do not crush), highlights compressed a little less (wet sunlit tops stay readable)
def tone(im, k=0.82, chroma=1.08):
    a = np.array(im.convert('RGBA')).astype(float)
    lab = to_lab(a[..., :3])
    L = lab[..., 0]
    Lt = np.where(L < 20, L * (0.9 + 0.1 * (1 - L / 20)), L * k + (L > 75) * (L - 75) * 0.15)
    lab[..., 0] = Lt
    lab[..., 1] *= chroma; lab[..., 2] *= chroma
    rgb = from_lab(lab)
    out = a.copy(); out[..., :3] = np.where(a[..., 3:] > 0, rgb, a[..., :3])
    return Image.fromarray(out.astype(np.uint8))

if __name__ == '__main__':
    files = [p for p in glob.glob(E + '**/*.png', recursive=True) if '/background/' not in p and '/effects/' not in p and '/water/' not in p]
    rep = {}
    for p in sorted(files):
        rel = p[len(E):]
        im = Image.open(p)
        k = 0.84 if '/tiles/' in rel else 0.82
        new = tone(im, k=k)
        os.makedirs(os.path.dirname(OUT + rel), exist_ok=True)
        new.save(OUT + rel)
        a = np.array(im.convert('RGBA')).astype(float); b = np.array(new).astype(float)
        m = a[..., 3] > 0
        rep[rel] = (round(float(to_lab(a[..., :3][m]).mean(0)[0]), 1), round(float(to_lab(b[..., :3][m]).mean(0)[0]), 1))
    for r, (x, y) in rep.items(): print(f'{r:52s} L {x:5.1f} -> {y:5.1f}')
