"""Quality checks for Part 5.

1. Face identity: SSIM (grey) of the face crop of the base model vs each try-on.
   The face box is found once on the base image (OpenCV Haar cascade, padded 25 %),
   then matched in each try-on inside a +-40 px window (template matching), so a
   small shift of the head does not count as a different face.
2. Garment colour: CIEDE2000 between the median Lab colour of a patch on the
   packshot and a patch on the worn garment (patches picked by hand, listed below).
4. Clasp colour: median Lab b* (yellowness) inside an 18 px disk at the clasp
   (the clasp sits at the same spot in every colourway, around x 520, y 480).
3. Bag shape: IoU of the bag silhouette (pixels darker/more saturated than the
   white background) between the original packshot and each colourway.
"""
import json, sys
import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim
from skimage.color import rgb2lab, deltaE_ciede2000

D = sys.argv[1]  # folder with the PNGs (names without the ComfyUI counter)


def load(n):
    return cv2.imread(f"{D}/{n}.png", cv2.IMREAD_COLOR)


def face_box(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    f = cc.detectMultiScale(g, 1.1, 5, minSize=(40, 40))
    x, y, w, h = max(f, key=lambda r: r[2] * r[3])
    p = int(0.25 * w)
    return x - p, y - p, w + 2 * p, h + 2 * p


def face_ssim(base, other, box):
    x, y, w, h = box
    tmpl = cv2.cvtColor(base[y:y + h, x:x + w], cv2.COLOR_BGR2GRAY)
    g = cv2.cvtColor(other, cv2.COLOR_BGR2GRAY)
    m = 40
    win = g[max(0, y - m):y + h + m, max(0, x - m):x + w + m]
    r = cv2.matchTemplate(win, tmpl, cv2.TM_CCOEFF_NORMED)
    _, _, _, (dx, dy) = cv2.minMaxLoc(r)
    crop = win[dy:dy + h, dx:dx + w]
    return float(ssim(tmpl, crop)), (dx - min(m, x), dy - min(m, y))


def lab_median(img, box):
    x0, y0, x1, y1 = box
    rgb = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2RGB) / 255.0
    return np.median(rgb2lab(rgb).reshape(-1, 3), axis=0)


def silhouette(img):
    # distance from the background colour (median of the four corners) in Lab
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    c = np.concatenate([lab[:20, :20], lab[:20, -20:], lab[-20:, :20], lab[-20:, -20:]]).reshape(-1, 3)
    d = np.linalg.norm(lab - np.median(c, axis=0), axis=2)
    m = (d > 9).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    out = np.zeros_like(m)
    cv2.drawContours(out, [max(cs, key=cv2.contourArea)], -1, 1, cv2.FILLED)
    return out.astype(bool)


if __name__ == "__main__":
    patches = json.load(open(sys.argv[2]))
    out = {"face": {}, "colour": {}, "bag_iou": {}}
    base = load("70_model_base")
    box = face_box(base)
    out["face_box"] = [int(v) for v in box]
    for n in patches["tryons"]:
        s, shift = face_ssim(base, load(n), box)
        out["face"][n] = {"ssim": round(s, 3), "shift_px": [int(v) for v in shift]}
    for name, (pk, pbox, mo, mbox) in patches["colour"].items():
        a, b = lab_median(load(pk), pbox), lab_median(load(mo), mbox)
        out["colour"][name] = {"dE2000": round(float(deltaE_ciede2000(a, b)), 1),
                               "packshot_Lab": [round(float(v), 1) for v in a],
                               "worn_Lab": [round(float(v), 1) for v in b]}
    ref = silhouette(load("74_bag_packshot"))
    for n in patches["bags"]:
        m = silhouette(load(n))
        out["bag_iou"][n] = round(float((ref & m).sum() / (ref | m).sum()), 3)
    out["clasp_b_star"] = {}
    for n in ["74_bag_packshot"] + patches["bags"]:
        reg = cv2.cvtColor(load(n)[430:530, 460:580], cv2.COLOR_BGR2RGB) / 255.0
        Y, X = np.ogrid[:100, :120]
        disk = ((Y - 50) ** 2 + (X - 60) ** 2) < 18 ** 2
        out["clasp_b_star"][n] = round(float(np.median(rgb2lab(reg)[disk], axis=0)[2]), 1)
    print(json.dumps(out, indent=1))
    json.dump(out, open("qc_part5_results.json", "w"), indent=1)
