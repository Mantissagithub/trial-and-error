"""one locked image call for the whole film: 2.6 sunburst, xhigh, 2k. spend goes to spend.jsonl"""
import base64, json, os, time
import requests

ROOT = os.path.expanduser("~/Videos/2026-revisit/collage")


def call(refs, prompt, out, cutout=False, quality="xhigh"):
    if os.path.exists(out): return True
    key = open(os.path.expanduser("~/.openai_key")).read().strip()
    data = {"model": "gpt-image-2.6-sunburst", "prompt": prompt, "size": "2048x1152", "quality": quality, "output_format": "png"}
    if cutout: data["background"] = "transparent"
    for attempt in range(6):
        t = time.time()
        r = requests.post("https://api.openai.com/v1/images/edits", headers={"Authorization": f"Bearer {key}"}, timeout=600, data=data,
                          files=[("image[]", (os.path.basename(p), open(p, "rb"), "image/png")) for p in refs])
        if r.status_code != 429: break
        time.sleep(15 * (attempt + 1))
    if r.status_code != 200: print("FAIL", out, r.status_code, r.text[:400], flush=True); return False
    d = r.json(); open(out, "wb").write(base64.b64decode(d["data"][0]["b64_json"]))
    u = d["usage"]; i = u["input_tokens_details"]
    usd = round((i["image_tokens"] * 8 + i["text_tokens"] * 5 + u["output_tokens"] * 30) / 1e6, 4)
    open(f"{ROOT}/spend.jsonl", "a").write(json.dumps(dict(out=os.path.relpath(out, ROOT), usd=usd)) + "\n")
    print(os.path.basename(out), f"{time.time() - t:.0f}s ${usd}", flush=True)
    return True
