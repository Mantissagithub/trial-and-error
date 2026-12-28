"""every page of the six papers, once. pages with a mail address stay out.  python3 title/pages.py"""
import cv2, glob, os, subprocess, numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = A + "/../s02_morning/papers/"; O = A + "/title/pages/"; T = O + "t/"; os.makedirs(T, exist_ok=True)
J = [subprocess.Popen(["pdftoppm", "-r", "92", "-png", f"{P}{n}.pdf", T + n], stderr=subprocess.DEVNULL) for n in ("composer2", "dppo", "hc", "maxrl", "mhc", "polar")]; [j.wait() for j in J]; k = 0
for f in sorted(glob.glob(T + "*.png")):
    n, q = os.path.basename(f)[:-4].rsplit("-", 1); q = int(q); t = subprocess.run(["pdftotext", "-f", str(q), "-l", str(q), f"{P}{n}.pdf", "-"], capture_output=True, text=True).stdout; a = cv2.imread(f); os.remove(f)
    if q == 1 or "@" in t or len(t) < 300 or (a.min(2) < 160).mean() < .03: continue  # page one is in title/tex already, without the addresses
    a = cv2.resize(a, (1000, int(1000 * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; a = np.ascontiguousarray(a ** 1.9 * np.float32([.86, .91, .93])); cv2.rectangle(a, (0, 0), (999, a.shape[0] - 1), (.05, .03, .06), 7); cv2.imwrite(f"{O}{n}_{q:02d}.png", (a * 255).astype(np.uint8)); k += 1
os.rmdir(T); print(k, "pages")
