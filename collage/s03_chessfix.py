"""puts king and queen on their right squares in both chess drawings (seen from black's side the king stands left of the queen)"""
import cv2, numpy as np, os, shutil
F = "s03_masters/final/"
for n in "ab":
    if not os.path.exists(f"{F}chess_{n}_raw.png"): shutil.copy(f"{F}chess_{n}.png", f"{F}chess_{n}_raw.png")
a, b = cv2.imread(F + "chess_a_raw.png"), cv2.imread(F + "chess_b_raw.png")
def cut(im, x0, y0, x1, y1, pad=4):  # cream piece plus its black outline
    c = im[y0:y1, x0:x1].astype(int); m = ((c[..., 2] > 150) & (c[..., 2] - c[..., 0] > 40) & (c[..., 1] > 105)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(m, np.ones((3, 3), np.uint8))); k = np.isin(lab, [j for j in range(1, n) if st[j, 4] > 60]).astype(np.uint8)
    cs, _ = cv2.findContours(cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((13, 13), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); o = np.zeros(im.shape[:2], np.uint8); cv2.drawContours(o, [max(cs, key=cv2.contourArea) + [x0, y0]], -1, 1, -1); return cv2.dilate(o, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * pad + 1,) * 2))
king = cut(a, 958, 708, 1090, 978); shape = np.zeros_like(king); cv2.fillPoly(shape, [np.int32([(996, 706), (1052, 706), (1052, 752), (1078, 756), (1076, 800), (1074, 838), (1058, 846), (1062, 900), (1082, 920), (1090, 950), (1090, 984), (956, 984), (956, 950), (972, 920), (984, 900), (986, 846), (974, 838), (974, 800), (970, 756), (996, 752)])], 1); king &= shape; queen = cut(a, 808, 728, 916, 852); pawn = cut(a, 812, 862, 930, 1034); queen[846:] = 0; pawn_ = pawn
D = 158; mv = lambda i, dx, dy=0: cv2.warpAffine(i, np.float32([[1, 0, dx], [0, 1, dy]]), (i.shape[1], i.shape[0]), borderMode=cv2.BORDER_REPLICATE)
def put(im, src, m): k = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0)[..., None]; return (im * (1 - k) + src * k).astype(np.uint8)
def fix(im, has_king, front):
    o = im.copy(); hole = np.zeros(im.shape[:2], np.uint8); hole[728:852, 806:918] = 1; hole &= cv2.dilate(queen, np.ones((7, 7), np.uint8)); 
    if has_king: h2 = cv2.dilate(king, np.ones((5, 5), np.uint8)); h2[850:] = 0; hole |= h2
    o = cv2.inpaint(o, hole, 5, cv2.INPAINT_TELEA)
    body = king.copy(); body[:838] = 0; q = o.copy()  # queen = her head on the same turned body
    q = put(q, a, body) if has_king else put(q, a, body * (1 - front)); q = put(q, mv(a, D), mv(queen, D) * (1 - front)); q = put(q, mv(a, -D), mv(king, -D)); return put(q, a, pawn_)
front = np.zeros(a.shape[:2], np.uint8); cv2.fillPoly(front, [np.int32([(1087, 694), (1062, 781), (1050, 797), (1042, 812), (1041, 885), (1056, 912), (1086, 925), (1100, 1070), (1400, 1070), (1400, 690)])], 1)
cv2.imwrite(F + "chess_a.png", fix(a, True, front * 0)); cv2.imwrite(F + "chess_b.png", fix(b, False, front))
v = [cv2.imread(f"{F}chess_{n}.png")[560:1152, 200:1500] for n in "ab"]; cv2.imwrite("/tmp/film/kq.png", np.vstack(v))
