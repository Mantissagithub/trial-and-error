// puts every shot through the same hand drawn finish: light from roku, shadow, red/cyan rims, dust, bloom, shake, grain
// usage: ./finish shot.txt   (one line per frame, see make_shot.py)
#include <opencv2/opencv.hpp>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include "face.hpp"
using namespace cv; using namespace std;
const Scalar INK(6, 3, 4), CREAM(190, 228, 250); const Vec3f LIME(.10f, .95f, .72f);  // bgr
struct Row { string plate, puppet, out; float gx, gy, glow, contact, zoom, sx, sy, ticks; int dust; float lw, planted; Act act; };

Mat load(const string& p) { static map<string, Mat> c; if (!c.count(p)) { c[p] = imread(p, IMREAD_UNCHANGED); if (c[p].empty()) { cerr << "missing " << p << "\n"; exit(1); } } return c[p]; }
float smooth(float a, float b, float x) { x = min(max((x - a) / (b - a), 0.f), 1.f); return x * x * (3 - 2 * x); }

// lime light: pool on the cloth in hard anime steps, softer spill on him and the laptop, only where the art is lit already
void light(Mat& f, const Row& r) {
    parallel_for_(Range(0, f.rows), [&](const Range& R) { for (int y = R.start; y < R.end; y++) for (int x = 0; x < f.cols; x++) {
        float dx = (x - r.gx) / 350.f, dy = (y - 1082) / 60.f, d = sqrt(dx * dx + dy * dy); bool cloth = y > 985;
        float dot = sin(x * CV_PI / 4.f) * sin(y * CV_PI / 4.f) * .10f, pool = cloth ? (d + dot < .66f ? 1.0f : d + dot < 1.f ? .5f : 0.f) : 0.f;
        float ex = (x - r.gx) / 360.f, ey = (y - r.gy) / 300.f, spill = .5f * exp(-(ex * ex + ey * ey) * 1.6f);
        Vec3f& p = f.at<Vec3f>(y, x); float lum = (p[0] + p[1] + p[2]) / 3.f, skin = smooth(.18f, .34f, p[2] - p[0]) * (p[2] > p[1] ? 1 : 0), k = r.glow * spill * smooth(.05f, .55f, lum) * (1 - .72f * skin), m = .62f * pool * r.contact * r.glow; for (int c = 0; c < 3; c++) p[c] = p[c] * (1 - m) + m * LIME[c] * (.30f + 1.1f * lum);
        for (int c = 0; c < 3; c++) p[c] += k * LIME[c] * (.22f + p[c] * .9f); } });
}
void shadow(Mat& f, const Row& r) {
    if (r.contact <= 0) return; Mat m = Mat::zeros(f.size(), CV_32F); float w = 50 + 105 * r.contact;
    ellipse(m, Point2f(r.gx + 6, 1082), Size2f(w, 14), 0, 0, 360, Scalar(1), -1, LINE_AA);
    if (r.contact > .9f) { for (float x : {r.gx - 165 + 85 * (1 - r.planted), r.gx + 100}) ellipse(m, Point2f(x, 1086), Size2f(78, 9), 0, 0, 360, Scalar(1.25), -1, LINE_AA); if (r.planted > .5f) ellipse(m, Point2f(r.gx - 52, 1101), Size2f(56, 8), 0, 0, 360, Scalar(1.25), -1, LINE_AA); GaussianBlur(m, m, Size(), 1.5); }
    for (int y = 1040; y < f.rows; y++) for (int x = 0; x < f.cols; x++) f.at<Vec3f>(y, x) *= 1 - .72f * r.contact * m.at<float>(y, x);
}
void over(Mat& f, const Mat& a, const Mat& rgb) { for (int y = 0; y < f.rows; y++) for (int x = 0; x < f.cols; x++) { float k = a.at<float>(y, x); if (k > 0) f.at<Vec3f>(y, x) = f.at<Vec3f>(y, x) * (1 - k) + rgb.at<Vec3f>(y, x) * k; } }
Mat shifted(const Mat& a, float dx, float dy) { Mat o; Mat M = (Mat_<double>(2, 3) << 1, 0, dx, 0, 1, dy); warpAffine(a, o, M, a.size()); return o; }

void puppet(Mat& f, const Row& r) {
    Mat p = load(r.puppet), ch[4], a, rgb; split(p, ch); ch[3].convertTo(a, CV_32F, 1 / 255.); vector<Mat> v{ch[0], ch[1], ch[2]}; merge(v, rgb); rgb.convertTo(rgb, CV_32F, 1 / 255.);
    // ink: thick where one part ends, thin on hard creases. lines come from blender's part map
    Mat id = load(r.puppet.substr(0, r.puppet.size() - 4) + "_id.png"), big = Mat::zeros(f.size(), CV_8U), thin = big.clone();
    for (int y = 0; y < f.rows - 1; y++) for (int x = 0; x < f.cols - 1; x++) { Vec4b p0 = id.at<Vec4b>(y, x); if (p0[3] < 128) continue; for (Point d : {Point(1, 0), Point(0, 1)}) { Vec4b p1 = id.at<Vec4b>(y + d.y, x + d.x);
        if (p1[3] < 128) continue; if (abs(p0[2] - p1[2]) > 2 && !(p0[2] > 160 && p1[2] > 160)) big.at<uchar>(y, x) = 255; else if (abs(p0[2] - p1[2]) > 2 || abs(p0[0] - p1[0]) + abs(p0[1] - p1[1]) > 62) thin.at<uchar>(y, x) = 255; } }
    float k = r.lw; auto pen = [&](Mat& m, float w) { Mat o; dilate(m, o, getStructuringElement(MORPH_ELLIPSE, Size(2 * cvRound(w) + 1, 2 * cvRound(w) + 1))); o.convertTo(o, CV_32F, 1 / 255.); GaussianBlur(o, o, Size(), 1.0); return o; };
    Mat line = max(pen(big, 2.4f * k), pen(thin, 1.1f * k) * .85); over(rgb, line, Mat(f.size(), CV_32FC3, Scalar(.02, .01, .015)));
    Mat fat; dilate(a, fat, getStructuringElement(MORPH_ELLIPSE, Size(9, 9))); GaussianBlur(fat, fat, Size(), 1.1);
    Mat rm = fat.clone(); if (r.contact > .9f) for (int y = 1030; y < rm.rows; y++) rm.row(y) *= 1 - smooth(1030, 1066, y);
    over(f, shifted(rm, -3, 0), Mat(f.size(), CV_32FC3, Scalar(.35, .12, .95))); over(f, shifted(rm, 3, 0), Mat(f.size(), CV_32FC3, Scalar(.95, .85, .15)));
    over(f, fat, Mat(f.size(), CV_32FC3, Scalar(.02, .01, .015)));
    // rim light inside the shape: warm lamp from the left, cold screen from the right
    Mat inner; erode(a, inner, getStructuringElement(MORPH_ELLIPSE, Size(13, 13))); Mat rl = inner - shifted(inner, 5, 1), rr = inner - shifted(inner, -5, 1);
    for (int y = 0; y < f.rows; y++) for (int x = 0; x < f.cols; x++) { if (a.at<float>(y, x) <= 0) continue; Vec3f& c = rgb.at<Vec3f>(y, x); float l = max(0.f, rl.at<float>(y, x)), q = max(0.f, rr.at<float>(y, x));
        c += l * .8f * Vec3f(.35f, .45f, .95f) + q * .55f * Vec3f(.95f, .80f, .30f); }
    over(f, a, rgb);
}
void puff(Mat& f, Point2f c, float s, int seed) {  // one inked cloud
    RNG g(seed); vector<pair<Point2f, float>> b; for (int i = 0; i < 5; i++) b.push_back({c + Point2f(s * g.uniform(-1.f, 1.f), -s * g.uniform(0.f, .75f)), s * g.uniform(.45f, .8f)});
    for (auto& q : b) circle(f, q.first, q.second + 5, INK, -1, LINE_AA); for (auto& q : b) circle(f, q.first, q.second, CREAM, -1, LINE_AA);
    for (auto& q : b) ellipse(f, q.first, Size2f(q.second * .62f, q.second * .62f), 0, 20, 110, Scalar(150, 178, 205), 3, LINE_AA);
}
void dust(Mat& f, const Row& r) { if (r.dust < 0) return;
    if (r.dust < 0 || r.dust > 11) return; float t = r.dust / 11.f, s = 30 * (t < .3f ? .5f + t * 1.9f : 1.07f * (1 - smooth(.35f, 1.f, t))); if (s < 3) return;
    float run = 175 + 165 * (1 - (1 - t) * (1 - t)); for (int i = -1; i <= 1; i += 2) { puff(f, {r.gx + i * run, 1090 - 14 * t}, s, 7 + i); puff(f, {r.gx + i * (run + 62), 1096 - 26 * t}, s * .5f, 19 + i); }
}
void ticks(Mat& f, const Row& r) {
    if (r.ticks <= 0) return; for (int i = 0; i < 4; i++) { float a = (-122 + 21 * i) * CV_PI / 180, r0 = 185 + 26 * r.ticks, r1 = r0 + 54 * (1 - .4f * r.ticks); Point2f o(r.gx, r.gy + 25), d(cos(a), sin(a)), n(-d.y, d.x);
        auto wedge = [&](float g, Scalar c) { vector<Point> p; for (Point2f q : {o + d * (r0 - g) + n * (5 + g), o + d * (r1 + g) + n * (12 + g), o + d * (r1 + g) - n * (12 + g), o + d * (r0 - g) - n * (5 + g)}) p.push_back(q); fillConvexPoly(f, p, c, LINE_AA); };
        wedge(5, INK); wedge(0, CREAM); }
}
void lens(Mat& f, const Row& r, int seed) {
    Mat g = Mat::zeros(f.size(), CV_32FC3), s, b; for (int y = 0; y < f.rows; y++) for (int x = 0; x < f.cols; x++) { Vec3f p = f.at<Vec3f>(y, x); float k = smooth(.25f, .6f, min(p[1], p[2]) - p[0]) * smooth(.62f, .9f, p[1]) * (p[1] > p[2] ? 1 : 0); g.at<Vec3f>(y, x) = p * k; }
    resize(g, s, Size(), .25, .25, INTER_AREA); GaussianBlur(s, b, Size(), 7); resize(b, b, f.size()); f += b * .9;
    double z = r.zoom; Mat M = (Mat_<double>(2, 3) << z, 0, 1024 * (1 - z) + r.sx, 0, z, 620 * (1 - z) + r.sy); warpAffine(f, f, M, f.size(), INTER_CUBIC, BORDER_REPLICATE);
    Mat n(f.size(), CV_32F); theRNG().state = seed * 7919 + 1; randn(n, 0, .012); Mat n3; merge(vector<Mat>{n, n, n}, n3); f += n3;
}
int main(int, char** v) {
    setNumThreads(4); ifstream in(v[1]); string line; int i = 0;
    while (getline(in, line)) { stringstream s(line); Row r; s >> r.plate >> r.puppet >> r.out >> r.gx >> r.gy >> r.glow >> r.contact >> r.zoom >> r.sx >> r.sy >> r.ticks >> r.dust >> r.lw >> r.planted >> r.act.a >> r.act.b >> r.act.mix >> r.act.ix >> r.act.iy >> r.act.hx >> r.act.hy >> r.act.str;
        Mat p = load(r.plate), f; if (p.channels() == 4) cvtColor(p, p, COLOR_BGRA2BGR); p = p.clone();
        if (r.puppet == "-") { Mat base = load("tex/plate_surprised.png").clone(); if (base.channels() == 4) cvtColor(base, base, COLOR_BGRA2BGR); Mat m = Mat::zeros(p.size(), CV_32F); rectangle(m, Rect(706, 900, 690, 252), 1, -1); GaussianBlur(m, m, Size(), 8);
            for (int y = 0; y < p.rows; y++) for (int x = 0; x < p.cols; x++) { float k = m.at<float>(y, x); p.at<Vec3b>(y, x) = base.at<Vec3b>(y, x) * (1 - k) + p.at<Vec3b>(y, x) * k; } }
        if (r.act.a != "none") act(p, r.act, load); p.convertTo(f, CV_32FC3, 1 / 255.);
        if (r.puppet != "-") { light(f, r); shadow(f, r); puppet(f, r); } { Mat u; f.convertTo(u, CV_8UC3, 255); dust(u, r); ticks(u, r); u.convertTo(f, CV_32FC3, 1 / 255.); } lens(f, r, i++);
        Mat o; f.convertTo(o, CV_8UC3, 255); resize(o, o, Size(1920, 1080), 0, 0, INTER_AREA); imwrite(r.out, o); }
    cout << i << " frames\n";
}
