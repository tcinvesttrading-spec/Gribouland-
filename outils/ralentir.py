#!/usr/bin/env python3
"""Pose une leçon de Gribi déjà montée, sans la refaire.
- la voix n'est JAMAIS étirée (Tony, 29/12 : « trop lent, on dirait un robot ») : seules les pauses entre les groupes de mots s'allongent, un peu ;
- image recalée sur la nouvelle voix : la bouche suit, les sauts gardent leur vitesse ;
- musique de fond remise en boucle à sa vitesse normale.
Usage : ralentir.py entree.mp4 sortie.mp4 [--max SECONDES] [--carte carte.json]"""
import sys, os, json, glob, subprocess, tempfile, shutil
import numpy as np, cv2, scipy.io.wavfile as W, scipy.signal as S
VIT = 1.0
SR = 44100

def cmd(*a, **k): return subprocess.run(a, check=True, **k)

def separe(src, d):
    cmd("ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-ar", str(SR), "-ac", "2", d + "/mix.wav")
    cmd("audio-separator", d + "/mix.wav", "--model_filename", "UVR-MDX-NET-Inst_HQ_3.onnx", "--output_format", "WAV", "--output_dir", d + "/st", "--log_level", "warning")
    lis = lambda m: W.read(glob.glob(d + f"/st/*{m}*")[0])[1].astype(np.float64).mean(1) / 32768
    v, m = lis("Vocals"), lis("Instrumental")
    n = min(len(v), len(m)); v, m = v[:n], m[:n]
    vo = S.sosfiltfilt(S.butter(6, 150, "hp", fs=SR, output="sos"), v)
    return vo, m + (v - vo)

def paroles(vo):
    h = SR // 100
    d = 20 * np.log10(np.sqrt((vo[:len(vo) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-6)
    on = d > max(-40, np.percentile(d, 90) - 28); s = []; i = 0
    while i < len(on):
        if on[i]:
            j = last = i
            while j < len(on) and j - last <= 15:
                if on[j]: last = j
                j += 1
            if last - i >= 5: s.append((i / 100, (last + 1) / 100))
            i = j
        else: i += 1
    return s

def pause(g, k=1.0):
    """durée de la nouvelle pause selon la pause d'origine : une respiration, pas un blanc"""
    if g >= 3: p = g                         # temps de réflexion, compte à rebours, dictée : déjà assez long
    elif g >= 1.5: p = max(1.8 * k, g)
    else: p = min(1.5, .15 + 1.5 * g) * k
    return max(p, g)

def boucle(mu, L):
    """musique : une période répétée si on la trouve, sinon fondu enchaîné"""
    x = S.resample_poly(mu, 1, 20); r = SR / 20
    x = x[int(r):len(x) - int(2 * r)]; F = np.fft.rfft(x, 2 * len(x)); ac = np.fft.irfft(F * F.conj())[:len(x)]
    ac /= ac[0] * (1 - np.arange(len(x)) / len(x)) + 1e-9
    a, b = int(6 * r), int(len(x) * .55)
    if b > a:
        k = a + int(ac[a:b].argmax()); z = ac[a:b]
        pics = [a + q for q in range(1, len(z) - 1) if z[q] >= z[q - 1] and z[q] > z[q + 1] and z[q] > .8 * z.max()]
        k = max(pics) if pics else k         # la plus longue phrase musicale qui se répète
        if ac[k] > .45:
            P = int(round(k * 20)); q = SR; ref = mu[q:q + P]; best = (-9, P)
            for dp in range(-40, 41):
                y = mu[q + P + dp:q + 2 * P + dp]
                if len(y) == P: best = max(best, (float(ref @ y), P + dp))
            P = best[1]; b2 = .5 * (mu[q:q + P] + mu[q + P:q + 2 * P]) if q + 2 * P <= len(mu) else mu[q:q + P]
            return np.roll(np.tile(b2, L // P + 2), q)[:L], round(P / SR, 2)
    c = int(1.5 * SR); u = mu[SR // 2:-2 * SR].copy(); f = np.linspace(0, 1, c)
    u2 = u[:-c].copy(); u2[:c] = u[:c] * np.sqrt(f) + u[-c:] * np.sqrt(1 - f)
    return np.tile(u2, L // len(u2) + 2)[:L], None

def main(src, dst, maxi=None, carte=None):
    d = tempfile.mkdtemp()
    cap = cv2.VideoCapture(src); FPS = cap.get(cv2.CAP_PROP_FPS); w, h = int(cap.get(3)), int(cap.get(4))
    # zone de Gribi (mouvement lissé) ; tableau et sous-titres sont repris tels quels
    y0, y1, x0, x1 = (0, 880, 0, 648) if w > h else (880, 1400, 0, w)
    p = []
    while True:
        ok, f = cap.read()
        if not ok: break
        p.append((cv2.resize(f[y0:y1, x0:x1], (160, 200), interpolation=cv2.INTER_AREA).astype(np.int16), cv2.resize(f[:int(h * .8)], (192, 108), interpolation=cv2.INTER_AREA).astype(np.int16)))
    N = len(p); ag = np.array([0.] + [max(np.abs(p[i][0] - p[i - 1][0]).mean(), 1.5 * np.abs(p[i][1] - p[i - 1][1]).mean()) for i in range(1, N)]); del p
    ag = np.convolve(ag, np.ones(3) / 3, "same")
    vo, mu = separe(src, d); seg = paroles(vo); fin = N / FPS
    if len(seg) < 4: raise SystemExit("voix non trouvée")
    dt = .01; n = int(fin / dt); vit, k = VIT, 1.0
    for _ in range(12):
        bornes = [(0, seg[0][0], max(.5, seg[0][0]))] + [(seg[i][1], seg[i + 1][0], pause(seg[i + 1][0] - seg[i][1], k)) for i in range(len(seg) - 1)] + [(seg[-1][1], fin, max(1.4, fin - seg[-1][1]))]
        tot = sum(c for *_, c in bornes) + vit * sum(b - a for a, b in seg)
        if not maxi or tot <= maxi: break
        k *= .9
    D = np.full(n, dt * vit)
    for a, b, c in bornes:
        i0, i1 = round(a / dt), min(n, round(b / dt)); m = i1 - i0
        if m <= 0: continue
        base = dt; reste = c - m * base
        if reste <= 0: D[i0:i1] = c / m; continue
        q = np.minimum(N - 1, ((np.arange(i0, i1) + .5) * dt * FPS).astype(int)); wg = 1 / (.12 + ag[q]) ** 2
        wg = np.convolve(np.pad(wg, 4, "edge"), np.ones(9) / 9, "valid"); D[i0:i1] = base + reste * wg / wg.sum()
    T = np.concatenate([[0], np.cumsum(D)]); ts = np.arange(n + 1) * dt; M = lambda t: float(np.interp(t, ts, T)); DUR = float(T[-1])
    if carte: json.dump({"src": [round(float(x), 2) for x in ts[::5]] + [round(fin, 3)], "out": [round(float(x), 3) for x in T[::5]] + [round(DUR, 3)], "duree": round(DUR, 3), "voix": seg}, open(carte, "w"))
    # --- son
    L = int(DUR * SR) + SR; out = np.zeros(L)
    for i, (a, b) in enumerate(seg):
        av = min(.05, (a - seg[i - 1][1]) / 2 if i else a); ap = min(.09, (seg[i + 1][0] - b) / 2 if i + 1 < len(seg) else .09)
        x = vo[int((a - av) * SR):int((b + ap) * SR)].copy(); q = min(int(.02 * SR), len(x) // 4); x[:q] *= np.linspace(0, 1, q); q = min(int(.05 * SR), len(x) // 4); x[-q:] *= np.linspace(1, 0, q)
        if vit == 1: y = x; s = max(0, int((M(a) - av) * SR)); y = y[:L - s]; out[s:s + len(y)] += y; continue      # la voix d'origine, intacte
        r = cmd("ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"apad=pad_dur=0.3,rubberband=tempo={1 / vit:.5f}:pitchq=quality:formant=preserved:transients=smooth", "-f", "f32le", "-", input=x.astype(np.float32).tobytes(), capture_output=True)
        y = np.frombuffer(r.stdout, np.float32)[:int(len(x) * vit) + int(.02 * SR)]; s = max(0, int((M(a) - av * vit) * SR)); y = y[:L - s]; out[s:s + len(y)] += y
    mus, per = boucle(mu, L); e = int(DUR * SR); f = np.ones(L); q = int(1.5 * SR); f[e - q:e] = np.linspace(1, 0, q); f[:SR // 2] = np.linspace(0, 1, SR // 2)
    son = (out + mus * f)[:e]; son = son / max(1., np.abs(son).max() / .97); W.write(d + "/son.wav", SR, (np.stack([son, son], 1) * 32767).astype(np.int16))
    # --- image
    NO = int(round(DUR * FPS)); tmp = d + "/v.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", f"{FPS:g}", "-i", "-", "-i", d + "/son.wav", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", tmp], stdin=subprocess.PIPE)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST); H, Wd = y1 - y0, x1 - x0
    gx, gy = np.meshgrid(np.arange(Wd, dtype=np.float32), np.arange(H, dtype=np.float32)); der = -1; F = {}; lu = 0; nb = [0, 0]; cap = cv2.VideoCapture(src); R = cv2.BORDER_REPLICATE
    for o in range(NO):
        t = np.interp((o + .5) / FPS, T, ts) * FPS - .5; i = int(np.clip(np.floor(t), 0, N - 1)); j = min(i + 1, N - 1); u = float(np.clip(t - i, 0, 1))
        while lu <= j: F[lu] = cap.read()[1]; lu += 1
        for q in [q for q in F if q < i - 1]: del F[q]
        im = F[i if u < .5 else j].copy()
        if .04 < u < .96 and j != i and ag[j] > .02:
            if i != der:
                A, B = F[i][y0:y1, x0:x1], F[j][y0:y1, x0:x1]; ga, gb = (cv2.cvtColor(cv2.resize(z, None, fx=.5, fy=.5), cv2.COLOR_BGR2GRAY) for z in (A, B))
                fl, bl = cv2.resize(dis.calc(ga, gb, None), (Wd, H)) * 2, cv2.resize(dis.calc(gb, ga, None), (Wd, H)) * 2; der = i
            a = cv2.remap(A, gx - u * fl[..., 0], gy - u * fl[..., 1], cv2.INTER_LINEAR, borderMode=R); b = cv2.remap(B, gx - (1 - u) * bl[..., 0], gy - (1 - u) * bl[..., 1], cv2.INTER_LINEAR, borderMode=R)
            mal = (cv2.resize(cv2.cvtColor(cv2.absdiff(a, b), cv2.COLOR_BGR2GRAY), (Wd // 24, H // 24), interpolation=cv2.INTER_AREA) >= 14).astype(np.uint8)
            if mal.mean() < .03:             # petits défauts (neige à la fenêtre) : image d'origine à cet endroit seulement
                z = cv2.addWeighted(a, 1 - u, b, u, 0)
                if mal.any():
                    g = cv2.resize(cv2.GaussianBlur(cv2.dilate(mal, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0), (Wd, H))[..., None]
                    z = (im[y0:y1, x0:x1] * g + z * (1 - g)).astype(np.uint8)
                im[y0:y1, x0:x1] = z; nb[0] += 1
            else: nb[1] += 1                 # saut, geste rapide : image d'origine, pas de fantôme
        enc.stdin.write(im.tobytes())
    enc.stdin.close()
    if enc.wait(): raise SystemExit("encodage raté")
    # --- garde-fou : durée plausible, voix bien présente à chaque endroit prévu
    c = cv2.VideoCapture(tmp); dur = c.get(cv2.CAP_PROP_FRAME_COUNT) / c.get(cv2.CAP_PROP_FPS)
    muets = sum(1 for a, b in seg if np.sqrt((out[int(M(a) * SR):int(M(b) * SR)] ** 2).mean()) < .25 * np.sqrt((vo[int(a * SR):int(b * SR)] ** 2).mean()))
    if abs(dur - DUR) > .2 or muets or not .99 < DUR / fin < 2.6: raise SystemExit(f"contrôle raté : durée {dur:.1f}/{DUR:.1f}, muets {muets}")
    shutil.move(tmp, dst); shutil.rmtree(d, ignore_errors=True)
    print(json.dumps({"avant": round(fin, 1), "apres": round(DUR, 1), "groupes": len(seg), "vitesse": round(vit, 2), "pauses": round(k, 2), "musique_boucle_s": per, "images": nb}))

if __name__ == "__main__":
    a = sys.argv[1:]; mx = float(a[a.index("--max") + 1]) if "--max" in a else None
    main(a[0], a[1], mx, a[a.index("--carte") + 1] if "--carte" in a else None)
