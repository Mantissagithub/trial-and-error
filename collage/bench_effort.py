#!/usr/bin/env python3
"""same shots across every gpt-image-2.6 effort at 2k, so we can lock one.

usage: python3 bench_effort.py [shot effort take]   # no args = everything missing
"""
import base64, concurrent.futures as cf, json, os, sys, time
import requests

V = os.path.expanduser("~/Videos/2026-revisit")
OUT = f"{V}/collage/bench"
MC, ROKU, ROOM = f"{V}/character/mc/MC_REF_nb.png", f"{V}/character/roku/ROKU_LOCKED_m2_chibi.png", f"{V}/set/plate_A_wide.png"
EFFORTS = ["low", "medium", "high", "xhigh", "max"]
STYLE = ("Hand-drawn 2D anime film frame: clean confident ink outlines, flat cel shading, halftone dots only inside the shadows, "
         "a very thin red/cyan chromatic offset on outer outlines. Palette: deep indigo and purple night with teal accents. "
         "Cinematic 16:9 composition. No text, letters, numbers, logos or watermarks anywhere.")
HIM = ("The young man must match his model sheet exactly: same face shape, skin tone, black rectangular glasses, black mustache, "
       "dark brown eyes, voluminous swept-up black hair with faded sides, charcoal hoodie, black headphones round his neck.")
BOT = ("The small robot must match its model sheet exactly: boxy dark grey body, one large round fan as its face with a black hub and "
       "two round lime eyes, gold connector comb on top, lime side light, yellow-striped fists and feet, two arms, two legs.")
SHOTS = {
    "face": ([MC], f"{STYLE} {HIM} Medium close-up from slightly below: he leans over a chessboard, eyes locked forward, raising a "
                   "black chess knight between thumb and two fingers of his right hand, all five fingers clearly drawn. Cold laptop "
                   "light from the left, warm lamp rim light from the right."),
    "roku": ([ROKU], f"{STYLE} {BOT} It lands in a low hero pose on a giant wooden chessboard, one fist on the board, fan spinning "
                     "fast, eyes blazing, cracks and dust bursting from the impact, tall dark chess pieces looming behind."),
    "wide": ([MC, ROKU, ROOM], f"{STYLE} {HIM} {BOT} The third image is his bedroom: keep its layout. Wide shot at 3am: he sits "
                               "cross-legged on the striped rug, full body visible, with the robot standing beside him at knee height. "
                               "Both look up at a huge glowing ghostly chess knight filling the window."),
}


def run(shot, effort, take):
    out = f"{OUT}/{shot}_{effort}_{take}.png"
    if os.path.exists(out): return
    refs, prompt = SHOTS[shot]
    key = open(os.path.expanduser("~/.openai_key")).read().strip()
    for attempt in range(6):
        t = time.time()
        r = requests.post("https://api.openai.com/v1/images/edits", headers={"Authorization": f"Bearer {key}"}, timeout=600,
                          data={"model": "gpt-image-2.6-sunburst", "prompt": prompt, "size": "2048x1152", "quality": effort,
                                "output_format": "png"},
                          files=[("image[]", (os.path.basename(p), open(p, "rb"), "image/png")) for p in refs])
        code = r.json().get("error", {}).get("code") if r.status_code != 200 else None
        if r.status_code == 429 and code != "insufficient_quota": time.sleep(20 * (attempt + 1)); continue
        break
    if r.status_code != 200:
        print("FAIL", shot, effort, take, r.status_code, r.text[:500], flush=True); return
    d = r.json(); open(out, "wb").write(base64.b64decode(d["data"][0]["b64_json"]))
    u = d["usage"]; i = u["input_tokens_details"]
    usd = (i["image_tokens"] * 8 + i["text_tokens"] * 5 + u["output_tokens"] * 30) / 1e6
    rec = dict(shot=shot, effort=effort, take=take, secs=round(time.time() - t, 1), usd=round(usd, 4), usage=u)
    open(f"{OUT}/log.jsonl", "a").write(json.dumps(rec) + "\n"); print(rec, flush=True)


if __name__ == "__main__":
    if sys.argv[1:]: run(*sys.argv[1:4]); sys.exit()
    jobs = [(s, e, t) for t in "12" for s in SHOTS for e in EFFORTS]
    with cf.ThreadPoolExecutor(3) as ex: list(ex.map(lambda j: run(*j), jobs))
