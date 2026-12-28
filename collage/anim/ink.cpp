// draws the ink on a toon.py render.  ./ink a.png [b.png ...] [-t]   reads a.png + a_id.png, writes a_ink.png (-t keeps it transparent, -w.5 = thinner lines for wide shots). part 255 never gets inner creases
#include <opencv2/opencv.hpp>
#include <iostream>
using namespace cv; using namespace std;
Mat pen(const Mat& m, float w) { Mat o; int k = 2 * cvRound(w) + 1; dilate(m, o, getStructuringElement(MORPH_ELLIPSE, Size(k, k))); o.convertTo(o, CV_32F, 1 / 255.); GaussianBlur(o, o, Size(), max(.45f, min(.9f, .5f + w * .25f))); return o; }
int main(int n, char** v) {
    bool clear = false; float weight = 1; for (int i = 1; i < n; i++) { string a = v[i]; if (a == "-t") clear = true; if (a.rfind("-w", 0) == 0) weight = stof(a.substr(2)); }
    for (int i = 1; i < n; i++) { string p = v[i]; if (p[0] == '-') continue; string b = p.substr(0, p.size() - 4);
        Mat c = imread(p, IMREAD_UNCHANGED), id = imread(b + "_id.png", IMREAD_UNCHANGED); if (c.empty() || id.empty()) { cerr << "missing " << p << "\n"; return 1; }
        Mat part = Mat::zeros(c.size(), CV_8U), crease = part.clone(), solid; vector<Mat> ch; split(c, ch); ch[3].convertTo(solid, CV_32F, 1 / 255.);
        for (int y = 0; y < c.rows - 1; y++) for (int x = 0; x < c.cols - 1; x++) { Vec4b a = id.at<Vec4b>(y, x); if (a[3] < 128) continue;
            for (Point d : {Point(1, 0), Point(0, 1)}) { Vec4b q = id.at<Vec4b>(y + d.y, x + d.x); if (q[3] < 128) continue;
                if (a[2] != q[2]) part.at<uchar>(y, x) = 255; else if (a[2] != 255 && abs(a[0] - q[0]) + abs(a[1] - q[1]) > 62) crease.at<uchar>(y, x) = 255; } }
        float k = c.cols / 2048.f * weight; Mat line = max(pen(part, 1.6f * k), pen(crease, .7f * k) * .85f), fat; dilate(solid, fat, getStructuringElement(MORPH_ELLIPSE, Size(2 * cvRound(3 * k) + 1, 2 * cvRound(3 * k) + 1))); GaussianBlur(fat, fat, Size(), .9);
        Mat o(c.size(), CV_8UC4); const float ink[3] = {4, 3, 5}, bg[3] = {226, 232, 238};
        for (int y = 0; y < c.rows; y++) for (int x = 0; x < c.cols; x++) { float s = solid.at<float>(y, x), l = line.at<float>(y, x), f = fat.at<float>(y, x); Vec4b q = c.at<Vec4b>(y, x), r;
            for (int j = 0; j < 3; j++) { float t = (q[j] * (1 - l) + ink[j] * l) * s + ink[j] * (1 - s); r[j] = saturate_cast<uchar>(clear ? t : t * f + bg[j] * (1 - f)); } r[3] = clear ? saturate_cast<uchar>(255 * f) : 255; o.at<Vec4b>(y, x) = r; }
        imwrite(b + "_ink.png", o); } }
