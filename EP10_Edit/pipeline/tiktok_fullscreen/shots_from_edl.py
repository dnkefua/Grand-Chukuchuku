"""Ep 10: write <work>/shots.json from the edit's own cut list (build/edl.json) instead of scene detection.
Night shots cut dark-to-dark, so ffmpeg's scene filter found only 15 of the 24 cuts. Same auto-centre as tt_analyze.py.
usage: python3 shots_from_edl.py <edl.json> <clean master.mp4> <work dir> <tools/tiktok_vertical>"""
import json, sys, cv2, numpy as np
edl, master, work, tools = sys.argv[1:5]
sys.path.insert(0, tools); from tt_common import CROP_FRAC
E = json.load(open(edl)); cap = cv2.VideoCapture(master); fps = cap.get(cv2.CAP_PROP_FPS); G = []
while True:
    ok, f = cap.read()
    if not ok: break
    G.append(cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (192, 108), interpolation=cv2.INTER_AREA).astype(np.float32))
G = np.array(G); N = len(G); b = [int(round(e['start'] * fps)) for e in E] + [N]; W = CROP_FRAC * 192; shots = []
for i, (fa, fb) in enumerate(zip(b[:-1], b[1:])):
    tot = np.zeros(192)
    for k in range(fa + 1, fb):
        d = np.abs(G[k] - G[k - 1]); d[d < 6] = 0; tot += d.sum(0)
    tot /= tot.sum() + 1e-9; best, bx = -1, 96
    for c in np.arange(W / 2, 192 - W / 2 + 0.01, 1):
        sc = tot[int(c - W / 2):int(c + W / 2)].sum() - 0.0015 * abs(c - 96)
        if sc > best: best, bx = sc, c
    shots.append(dict(a=round(fa / fps, 3), b=round(fb / fps, 3), fa=fa, fb=fb, c=round(float(bx) / 192, 3), id=E[i]['id']))
json.dump(shots, open(f'{work}/shots.json', 'w'), indent=0)
print(len(shots), 'shots')
