// his performance: swap drawn faces, paint irises that follow roku, nod, swing the hoodie strings. arms are never touched
#pragma once
#include <opencv2/opencv.hpp>
using namespace cv; using namespace std;
struct Act { string a, b; float mix, ix, iy, hx, hy, str; };
inline float sm(float a, float b, float x) { x = min(max((x - a) / (b - a), 0.f), 1.f); return x * x * (3 - 2 * x); }
struct Eyes { Mat mask[2]; Point2f c[2]; };

inline Eyes findEyes(const Mat& im) {  // eye whites inside the glasses, hull closes the hole the drawn iris leaves
    Eyes e; Rect box[2] = {Rect(866, 282, 102, 92), Rect(1010, 318, 112, 90)};
    for (int i = 0; i < 2; i++) { Mat roi = im(box[i]), m(roi.size(), CV_8U, Scalar(0)); for (int y = 0; y < roi.rows; y++) for (int x = 0; x < roi.cols; x++) { Vec3b p = roi.at<Vec3b>(y, x); m.at<uchar>(y, x) = min(p[0], min(p[1], p[2])) > 178 ? 255 : 0; }
        morphologyEx(m, m, MORPH_OPEN, Mat::ones(3, 3, CV_8U)); Mat l, st, ce; int n = connectedComponentsWithStats(m, l, st, ce), k = 1; if (n < 2) { cerr << "no eye found\n"; exit(1); } for (int j = 1; j < n; j++) if (st.at<int>(j, 4) > st.at<int>(k, 4)) k = j;
        vector<Point> pts, h; findNonZero(l == k, pts); convexHull(pts, h); Mat big = Mat::zeros(im.size(), CV_8U), z = Mat::zeros(m.size(), CV_8U); fillConvexPoly(z, h, 255, LINE_AA); z.copyTo(big(box[i])); big.convertTo(e.mask[i], CV_32F, 1 / 255.);
        Moments mo = moments(h); e.c[i] = Point2f(box[i].x + mo.m10 / mo.m00, box[i].y + mo.m01 / mo.m00); }
    return e;
}
inline void iris(Mat& im, const Eyes& e, float ix, float iy, bool repaint) {
    for (int i = 0; i < 2; i++) { Mat lay = im.clone(); if (repaint) lay.setTo(Scalar(240, 241, 247), e.mask[i] > .02);
        if (repaint) { Mat up; Mat M = (Mat_<double>(2, 3) << 1, 0, 0, 0, 1, 7); warpAffine(e.mask[i], up, M, up.size()); Mat sh = (e.mask[i] > .02) & (up < .5); lay.setTo(Scalar(196, 190, 208), sh); }  // lid shadow
        const int S = 8; Point2f c = e.c[i] + Point2f(ix, iy + ix * .18f); auto dot = [&](Point2f o, float r, Scalar k) { circle(lay, Point((c + o) * float(1 << 3)), int(r * (1 << 3)), k, -1, LINE_AA, 3); }; (void)S;
        dot({0, 0}, 18.5f, Scalar(12, 10, 22)); dot({0, 0}, 16, Scalar(22, 44, 92)); dot({0, 4}, 11.5f, Scalar(34, 66, 128)); dot({0, 0}, 8, Scalar(10, 8, 16)); dot({-6, -7}, 5, Scalar(255, 255, 255));
        for (int y = 290; y < 410; y++) for (int x = 860; x < 1130; x++) { float k = e.mask[i].at<float>(y, x); if (k > 0) im.at<Vec3b>(y, x) = im.at<Vec3b>(y, x) * (1 - k) + lay.at<Vec3b>(y, x) * k; } }
}
inline Mat faceMask() { static Mat m; if (m.empty()) { m = Mat::zeros(1152, 2048, CV_8U); vector<Point> p{{838, 262}, {870, 212}, {1000, 200}, {1120, 214}, {1186, 268}, {1180, 372}, {1126, 420}, {1062, 474}, {985, 534}, {905, 540}, {862, 500}, {838, 420}}; fillPoly(m, vector<vector<Point>>{p}, 255); m.convertTo(m, CV_32F, 1 / 255.); GaussianBlur(m, m, Size(), 5); } return m; }

template <class L> void act(Mat& plate, const Act& r, L load) {
    static map<string, Eyes> eyes; auto get = [&](const string& n) { Mat f = load("tex/" + n + ".png"), g; if (f.channels() == 4) cvtColor(f, g, COLOR_BGRA2BGR); else g = f.clone();
        if (n == "face_blank" || n == "face_wow") { if (!eyes.count(n)) eyes[n] = findEyes(g); iris(g, eyes[n], r.ix, r.iy + (n == "face_wow" ? 3 : 0), n == "face_wow"); } return g; };
    Mat f = get(r.a); if (r.mix > 0) {  // bend one drawing into the next along optical flow, no plain crossfade
        Mat g = get(r.b), a, b, fl, bk; Rect R(780, 170, 420, 400); Mat fa = f(R).clone(), fb = g(R).clone(); cvtColor(fa, a, COLOR_BGR2GRAY); cvtColor(fb, b, COLOR_BGR2GRAY); auto d = DISOpticalFlow::create(DISOpticalFlow::PRESET_MEDIUM); d->calc(a, b, fl); d->calc(b, a, bk);
        Mat ma(a.size(), CV_32FC2), mb = ma.clone(), wa, wb; for (int y = 0; y < a.rows; y++) for (int x = 0; x < a.cols; x++) { Point2f p(x, y); ma.at<Point2f>(y, x) = p - fl.at<Point2f>(y, x) * r.mix; mb.at<Point2f>(y, x) = p - bk.at<Point2f>(y, x) * (1 - r.mix); }
        remap(fa, wa, ma, noArray(), INTER_CUBIC, BORDER_REPLICATE); remap(fb, wb, mb, noArray(), INTER_CUBIC, BORDER_REPLICATE); float k = sm(.25f, .75f, r.mix); addWeighted(wa, 1 - k, wb, k, 0, wa); wa.copyTo(f(R)); }
    Mat m = faceMask(); for (int y = 180; y < 570; y++) for (int x = 800; x < 1190; x++) { float k = m.at<float>(y, x); if (k > 0) plate.at<Vec3b>(y, x) = plate.at<Vec3b>(y, x) * (1 - k) + f.at<Vec3b>(y, x) * k; }
    if (r.hx == 0 && r.hy == 0 && r.str == 0) return; Mat mp(plate.size(), CV_32FC2), o; parallel_for_(Range(0, plate.rows), [&](const Range& R) { for (int y = R.start; y < R.end; y++) for (int x = 0; x < plate.cols; x++) {
        float d = hypot((x - 985) / 340.f, (y - 320) / 330.f), w = 1 - sm(.62f, 1.f, d), dx = r.hx * w, dy = r.hy * w; float t = sm(600, 850, y) * (y < 870 ? 1 : 1 - sm(870, 900, y)); for (float sx : {828.f, 951.f}) dx += r.str * t * (1 - sm(12, 40, abs(x - sx))); mp.at<Point2f>(y, x) = Point2f(x - dx, y - dy); } });
    remap(plate, o, mp, noArray(), INTER_CUBIC, BORDER_REPLICATE); plate = o;
}
