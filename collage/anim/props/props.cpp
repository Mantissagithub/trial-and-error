// his desk things as real 3d models, all made here.  ./props > set.obj
// metres, z up, fronts face -y. every "o group.part" is one inked piece, "#pivot group x y z" is where that group turns or stands
#include <cmath>
#include <cstdio>
#include <functional>
#include <map>
#include <string>
#include <vector>
using namespace std;
const double PI = M_PI;
struct V { double x = 0, y = 0, z = 0; };
V operator+(V a, V b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; }
V operator-(V a, V b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; }
V operator*(V a, double k) { return {a.x * k, a.y * k, a.z * k}; }
double dot(V a, V b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
V cross(V a, V b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
V unit(V a) { double l = sqrt(dot(a, a)); return l > 1e-12 ? a * (1 / l) : V{0, 0, 1}; }
using Ring = vector<V>; using Move = function<V(V)>;

// ---------- output ----------
int nv = 0, nt = 0; string group; Move place = [](V p) { return p; };
void pivot(const string& g, V p = {}) { group = g; printf("#pivot %s %g %g %g\n", g.c_str(), p.x, p.y, p.z); }
void part(const string& name, const string& mat) { printf("o %s.%s\nusemtl %s\n", group.c_str(), name.c_str(), mat.c_str()); }
int put(const Ring& r) { for (V p : r) { p = place(p); printf("v %.6f %.6f %.6f\n", p.x, p.y, p.z); } nv += r.size(); return nv - r.size() + 1; }
void with(Move m, function<void()> f) { Move old = place; place = [=](V p) { return old(m(p)); }; f(); place = old; }
Move at(V o) { return [=](V p) { return p + o; }; }
Move turn(char ax, double deg, V o = {}) { double c = cos(deg * PI / 180), s = sin(deg * PI / 180); return [=](V p) { p = p - o;
    V q = ax == 'x' ? V{p.x, p.y * c - p.z * s, p.y * s + p.z * c} : ax == 'y' ? V{p.x * c + p.z * s, p.y, -p.x * s + p.z * c} : V{p.x * c - p.y * s, p.x * s + p.y * c, p.z}; return q + o; }; }

// ---------- shapes ----------
void loft(const vector<Ring>& R, bool cap0 = true, bool cap1 = true, bool loop = false) {
    int n = R[0].size(), m = R.size(), b = 0; for (int i = 0; i < m; i++) { int k = put(R[i]); if (!i) b = k; }
    for (int i = 0; i < m - !loop; i++) for (int j = 0; j < n; j++) { int a = b + i * n, c = b + (i + 1) % m * n, k = (j + 1) % n; printf("f %d %d %d %d\n", a + j, a + k, c + k, c + j); }
    if (cap0 && !loop) { printf("f"); for (int j = n - 1; j >= 0; j--) printf(" %d", b + j); puts(""); }
    if (cap1 && !loop) { printf("f"); for (int j = 0; j < n; j++) printf(" %d", b + (m - 1) * n + j); puts(""); }
}
Ring rrect(double w, double d, double r, int n = 5) {  // rounded rectangle, counterclockwise in xy
    Ring o; double c[4][2] = {{1, 1}, {-1, 1}, {-1, -1}, {1, -1}};
    for (int i = 0; i < 4; i++) for (int k = 0; k <= n; k++) { double t = (i + double(k) / n) * PI / 2; o.push_back({c[i][0] * (w / 2 - r) + r * cos(t), c[i][1] * (d / 2 - r) + r * sin(t), 0}); }
    return o; }
Ring inset(const Ring& p, double d) {  // works on concave outlines too when d is small
    int n = p.size(); Ring o; for (int i = 0; i < n; i++) { V a = unit(p[i] - p[(i + n - 1) % n]), b = unit(p[(i + 1) % n] - p[i]), u{-a.y, a.x, 0}, w{-b.y, b.x, 0}, m = unit(u + w); o.push_back(p[i] + m * (d / max(.4, dot(m, u)))); }
    return o; }
void slab(const Ring& outline, double z0, double z1, double bev = .001, int seg = 3) {  // extruded outline with rounded edges
    vector<Ring> R; auto ring = [&](double in, double z) { Ring r = inset(outline, in); for (V& p : r) p.z = z; R.push_back(r); };
    for (int i = 0; i <= seg; i++) { double t = i * PI / 2 / seg; ring(bev * (1 - sin(t)), z0 + bev * (1 - cos(t))); } for (int i = 0; i <= seg; i++) { double t = i * PI / 2 / seg; ring(bev * (1 - cos(t)), z1 - bev * (1 - sin(t))); }
    loft(R); }
void box(V c, double w, double d, double h, double bev = .001) { with(at(c), [=] { slab(rrect(w, d, bev, 2), -h / 2, h / 2, bev * .98); }); }
void lathe(const vector<pair<double, double>>& prof, int n = 40, bool c0 = true, bool c1 = true) {
    vector<Ring> R; for (auto [r, z] : prof) { Ring q; for (int i = 0; i < n; i++) q.push_back({r * cos(2 * PI * i / n), r * sin(2 * PI * i / n), z}); R.push_back(q); } loft(R, c0, c1); }
Ring curve(const Ring& p, int k = 8, bool loop = false) {  // smooth line through the points
    Ring o; int n = p.size(), m = loop ? n : n - 1; auto g = [&](int i) { return loop ? p[(i + n) % n] : p[min(max(i, 0), n - 1)]; };
    for (int i = 0; i < m; i++) for (int s = 0; s < k; s++) { double t = double(s) / k; V a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2);
        o.push_back((b * 2 + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * (t * t) + (b * 3 - a - c * 3 + d) * (t * t * t)) * .5); }
    if (!loop) o.push_back(p.back()); return o; }
void sweep(const Ring& path, const Ring& sec, V up, bool loop = false) {  // section x goes sideways, section y goes along up
    vector<Ring> R; int n = path.size(); for (int i = 0; i < n; i++) { V t = unit((loop ? path[(i + 1) % n] : path[min(i + 1, n - 1)]) - (loop ? path[(i + n - 1) % n] : path[max(i - 1, 0)])), b = unit(up - t * dot(up, t)), s = cross(b, t);
        Ring r; for (V q : sec) r.push_back(path[i] + s * q.x + b * q.y); R.push_back(r); } loft(R, true, true, loop); }
vector<pair<double, double>> soft(const vector<pair<double, double>>& p, int k = 5) { Ring q; for (auto [r, z] : p) q.push_back({r, 0, z}); vector<pair<double, double>> o; for (V v : curve(q, k)) o.push_back({max(.0002, v.x), v.z}); return o; }
Ring circle(double r, int n = 12) { Ring o; for (int i = 0; i < n; i++) o.push_back({r * cos(2 * PI * i / n), r * sin(2 * PI * i / n), 0}); return o; }
void tube(const Ring& path, double r, V up = {0, 1, 0}, bool loop = false) { sweep(path, circle(r), up, loop); }

// ---------- materials: name, srgb, glow ----------
void materials(const char* file) {
    struct M { const char* n; int r, g, b, glow; }; FILE* f = fopen(file, "w");
    for (M m : initializer_list<M>{{"shell", 58, 56, 63, 0}, {"facet", 78, 75, 83, 0}, {"hole", 17, 16, 21, 0}, {"key", 36, 35, 41, 0}, {"keylight", 222, 230, 255, 1}, {"screen", 158, 200, 255, 1}, {"rubber", 32, 31, 36, 0},
        {"brass", 222, 160, 62, 0}, {"shade", 246, 218, 166, 0}, {"bulb", 255, 244, 205, 1}, {"frame", 44, 43, 50, 0}, {"mesh", 27, 26, 32, 0}, {"weave", 62, 60, 70, 0}, {"seat", 50, 48, 56, 0}, {"chrome", 176, 180, 194, 0},
        {"bag", 54, 53, 62, 0}, {"bagdark", 38, 37, 44, 0}, {"zip", 24, 23, 28, 0}, {"metal", 150, 150, 160, 0}, {"mug", 238, 232, 234, 0}, {"coffee", 74, 42, 28, 0}, {"penbody", 38, 38, 46, 0}, {"silver", 190, 193, 202, 0},
        {"wood", 140, 86, 54, 0}, {"light", 238, 214, 178, 0}, {"dark", 116, 74, 54, 0}, {"white", 244, 229, 200, 0}, {"black", 52, 48, 54, 0}})
        fprintf(f, "newmtl %s\nKd %g %g %g\nKe %d 0 0\n", m.n, m.r / 255., m.g / 255., m.b / 255., m.glow);
    fclose(f); }

// ---------- laptop, 16 inch, lid modelled standing straight up so the hinge angle is free ----------
void laptop() {
    const double W = .369, D = .259, Z0 = .004, Z1 = .026, B = D / 2, F = -D / 2; pivot("laptop");
    Ring o{{W / 2 - .02, F}, {W / 2, F + .024}, {W / 2, B - .012}, {W / 2 - .012, B}, {-W / 2 + .012, B}, {-W / 2, B - .012}, {-W / 2, F + .024}, {-W / 2 + .02, F}};
    part("base", "shell"); slab(o, Z0, Z1, .0035);
    part("feet", "rubber"); for (int s : {-1, 1}) { box({0, s * (B - .022), .0025}, .30, .012, .005); }
    // keyboard: a lit tile under every key leaves the glowing outline from the sheet
    const double U = .01705, X0 = -.1655, Y0 = .092; struct K { double x, y, w, h; }; vector<K> keys; double y = Y0; int r = 0;
    vector<vector<double>> rows{{1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2}, {1.5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1.5}, {1.75, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2.25}, {2.25, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2.75}, {1.25, 1, 1.25, 1.25, 5.25, 1, 1, 1, 1, 1}};
    for (auto& row : rows) { double h = r ? U : U * .62, x = X0; for (double w : row) { keys.push_back({x, y, w * U, h}); x += w * U; }
        for (int c = 0; c < 4; c++) { bool tall = c == 3 && (r == 2 || r == 4); if (c == 3 && (r == 3 || r == 5)) continue; if (r == 5 && c == 1) continue; keys.push_back({X0 + (15.4 + c) * U, y, (r == 5 && c == 0 ? 2 : 1) * U, tall ? 2 * U : h}); }
        y -= h; r++; }
    auto tiles = [&](double gap, double z0, double z1) { for (K k : keys) with(at({k.x + k.w / 2, k.y - k.h / 2, 0}), [=] { slab(rrect(k.w - gap, k.h - gap, .0016, 2), z0, z1, .00004, 1); }); };
    part("keylight", "keylight"); tiles(.0006, Z1 - .001, Z1 + .0006); part("keys", "key"); tiles(.0040, Z1 - .001, Z1 + .0011);
    part("padedge", "hole"); with(at({-.018, -.075, 0}), [=] { slab(rrect(.132, .076, .004), Z1 - .001, Z1 + .0004, .0002, 1); }); part("pad", "shell"); with(at({-.018, -.075, 0}), [=] { slab(rrect(.1305, .0745, .0035), Z1 - .001, Z1 + .0007, .0002, 1); });
    // slanted vents on both sides and the two rear corners, ports on his left
    auto slats = [&](int n, double step, double h, double w) { for (int i = 0; i < n; i++) with([=](V p) { return V{p.x + i * step + (p.y) * .55, p.y, p.z}; }, [=] { slab(rrect(w, h, .0006, 2), -.0004, .0006, .0002, 1); }); };
    auto side = [&](int s) { return [=](V p) { return V{s * (W / 2 + p.z), .108 - p.x, .015 + p.y}; }; }; auto rear = [&](int s) { return [=](V p) { return V{s * (.158 - p.x), B + p.z, .015 + p.y}; }; };
    part("ventframe", "facet"); for (int s : {-1, 1}) with(rear(s), [=] { with(at({.030, 0, 0}), [=] { slab(rrect(.082, .0165, .002), -.0006, .0003, .0002, 1); }); });
    part("vents", "hole"); for (int s : {-1, 1}) { with(side(s), [&] { slats(11, .0066, .0098, .0036); }); with(rear(s), [&] { slats(11, .0066, .0105, .0036); }); }
    part("portrim", "facet"); with(side(-1), [&] { with(at({.092, 0, 0}), [] { slab(rrect(.0165, .0085, .001, 2), -.001, .0004, .0002, 1); }); with(at({.115, 0, 0}), [] { slab(rrect(.0115, .0050, .0024, 4), -.001, .0004, .0002, 1); }); with(at({.131, 0, 0}), [] { slab(circle(.0036, 20), -.001, .0004, .0002, 1); }); });
    part("ports", "hole"); with(side(-1), [&] { with(at({.092, 0, 0}), [] { slab(rrect(.0138, .0058, .0006, 2), -.001, .0007, .0002, 1); }); with(at({.115, 0, 0}), [] { slab(rrect(.0090, .0026, .0012, 4), -.001, .0007, .0002, 1); }); with(at({.131, 0, 0}), [] { slab(circle(.0020, 20), -.001, .0007, .0002, 1); }); });
    part("hinges", "facet"); for (int s : {-1, 1}) box({s * .118, B - .017, Z1 + .003}, .036, .014, .009, .002);
    // lid
    const double H = .232, T = .0075; V hinge{0, B - .015, Z1 + .004}; pivot("laptop_lid", hinge);
    auto up = [=](V p) { return V{p.x, -p.z, p.y} + hinge; };  // outline drawn in x,height; +z of the slab looks at him
    Ring l{{-W / 2 + .004, .002}, {W / 2 - .004, .002}, {W / 2, .010}, {W / 2, H - .012}, {W / 2 - .012, H}, {-W / 2 + .012, H}, {-W / 2, H - .012}, {-W / 2, .010}};
    with(up, [&] {
        part("lid", "shell"); slab(l, -T, 0, .0015); part("camera", "hole"); with(at({0, H - .0055, 0}), [] { slab(circle(.0018, 16), -.001, .0004, .0001, 1); });
        part("glassedge", "hole"); with(at({0, .122, 0}), [] { slab(rrect(.350, .200, .002, 2), -.001, .0003, .0001, 1); });
        // back of the lid: two angled corner facets and one plain diamond, no logo
        part("facets", "facet"); for (int s : {-1, 1}) { Ring f{{W / 2 - .001, H - .013}, {W / 2 - .013, H - .001}, {W / 2 - .075, H - .001}, {W / 2 - .030, H * .62}, {W / 2 - .034, H * .36}, {W / 2 - .070, .004}, {W / 2 - .005, .004}, {W / 2 - .001, .011}}; if (s < 0) { for (V& p : f) p.x = -p.x; f = Ring(f.rbegin(), f.rend()); } f = Ring(f.rbegin(), f.rend()); slab(f, -T - .0005, -T + .001, .0002, 1); }
        part("diamond", "facet"); slab(Ring{{0, .100}, {.015, .118}, {0, .136}, {-.015, .118}}, -T - .0009, -T + .001, .0003, 1);
    });
    part("screen", "screen"); double x = .1725, z0 = .0245, z1 = .2195; int k = put(Ring{up({-x, z0, .0006}), up({x, z0, .0006}), up({x, z1, .0006}), up({-x, z1, .0006})}); puts("vt 0 0\nvt 1 0\nvt 1 1\nvt 0 1"); printf("f %d/1 %d/2 %d/3 %d/4\n", k, k + 1, k + 2, k + 3);
}

void lamp() {
    pivot("lamp"); part("foot", "brass"); lathe({{.062, 0}, {.066, .002}, {.066, .010}, {.062, .014}, {.030, .018}, {.016, .022}, {.012, .030}}, 48);
    part("stem", "brass"); lathe({{.0095, .024}, {.0095, .205}}, 24); part("collar", "brass"); lathe({{.0095, .170}, {.0140, .1715}, {.0145, .175}, {.0140, .1785}, {.0100, .180}}, 32); lathe(soft({{.0100, .180}, {.0150, .187}, {.0175, .197}, {.0150, .207}, {.0105, .214}, {.0105, .224}}), 32);
    part("neck", "brass"); lathe({{.006, .220}, {.006, .262}}, 16); part("bulb", "bulb"); lathe(soft({{.008, .250}, {.013, .262}, {.024, .285}, {.026, .300}, {.020, .318}, {.004, .327}}), 32);
    part("shade", "shade"); lathe({{.100, .232}, {.0615, .372}, {.0600, .372}, {.0985, .232}, {.100, .232}}, 64, false, false);
    part("rims", "shade"); auto hoop = [](double r, double z) { Ring p; for (int i = 0; i < 64; i++) p.push_back({r * cos(2 * PI * i / 64), r * sin(2 * PI * i / 64), z}); sweep(p, rrect(.003, .006, .001, 2), {0, 0, 1}, true); }; hoop(.0995, .235); hoop(.0612, .370);
}

// black mesh back on chrome legs, seat front faces -y. seat top at .46
void chair() {
    pivot("chair"); part("seat", "seat"); { vector<Ring> R; auto lay = [&](double g, double z) { Ring r = rrect(.48 - g, .46 - g, max(.012, .09 - g * .19), 7); for (V& p : r) { double e = 1 - max(pow(p.x / .24, 4), pow(p.y / .23, 4)); p.z = z + .0 * e - (p.y < -.12 ? (p.y + .12) * (p.y + .12) * 1.4 : 0); } R.push_back(r); };
        lay(.05, .395); lay(.012, .400); lay(0, .412); lay(0, .436); lay(.014, .450); lay(.05, .458); lay(.12, .4615); lay(.22, .463); lay(.32, .4635); lay(.42, .4637); loft(R); }
    // back rest: x across, h up the back, leaning and gently curved round him
    auto back = [](double x, double h) { double t = h / .50; return V{x, .235 + .115 * t + .03 * sin(PI * t) - .9 * x * x * (.6 + .4 * t), .50 + h}; };
    auto half = [](double h) { double t = h / .50; return .185 + .055 * t; };
    Ring rim; auto edge = [&](double x, double h) { rim.push_back(back(x, h)); }; edge(-.10, 0); edge(.10, 0); edge(.165, .012); edge(half(.06), .06); edge(half(.2), .2); edge(half(.36), .36); edge(half(.44) - .002, .445); edge(.19, .492); edge(.10, .505); edge(-.10, .505); edge(-.19, .492); edge(-half(.44) + .002, .445); edge(-half(.36), .36); edge(-half(.2), .2); edge(-half(.06), .06); edge(-.165, .012);
    part("rim", "frame"); sweep(curve(rim, 6, true), rrect(.026, .040, .011, 4), {0, 1, .2}, true);
    auto inside = [&](double x, double h) { double w = half(h) - .008, r = .07; if (h < .006 || h > .499 || fabs(x) > w) return false; double cx = fabs(x) - (w - r), cy = h > .25 ? h - (.499 - r) : (.006 + r) - h; return cx < 0 || cy < 0 || cx * cx + cy * cy < r * r; };
    part("mesh", "mesh"); { const int N = 24; vector<Ring> R; for (int i = 0; i <= N; i++) { double h = .006 + .493 * i / N, w = half(h) - .006, c = h < .076 ? .076 - h : h > .429 ? h - .429 : 0; w -= .07 - sqrt(max(0., .0049 - c * c)); Ring r; for (int j = 0; j <= 16; j++) r.push_back(back(w * (j / 8. - 1), h) + V{0, .002, 0}); for (int j = 16; j >= 0; j--) r.push_back(back(w * (j / 8. - 1), h) + V{0, .006, 0}); R.push_back(r); } loft(R); }
    // the weave: diagonal threads on both faces, same ink number as the mesh so they stay soft
    part("weave", "weave"); for (int s : {-1, 1}) for (double c = -.55; c < 1.05; c += .036) { Ring run; auto flush = [&] { if (run.size() > 2) for (double off : {.0005, .0075}) { Ring q = run; for (V& p : q) p.y += off; sweep(q, rrect(.0060, .0008, .0003, 1), {0, 1, 0}); } run.clear(); };
        for (double h = 0; h <= .5; h += .006) { double x = s * (h - c * .5) * .8; if (inside(x, h)) run.push_back(back(x, h)); else flush(); } flush(); }
    part("legs", "chrome"); for (int s : {-1, 1}) { tube(curve({back(s * .186, .30) + V{0, .018, 0}, back(s * .182, .10) + V{0, .020, 0}, {s * .215, .235, .47}, {s * .225, .200, .40}, {s * .235, .235, .22}, {s * .245, .275, .035}}, 8), .0115, {1, 0, 0}); tube(curve({{s * .225, .200, .40}, {s * .228, -.06, .392}, {s * .232, -.175, .372}, {s * .240, -.215, .22}, {s * .245, -.245, .035}}, 8), .0115, {1, 0, 0}); }
    part("bar", "chrome"); tube({{-.228, -.03, .392}, {.228, -.03, .392}}, .009, {0, 0, 1}); tube({{-.226, .17, .396}, {.226, .17, .396}}, .009, {0, 0, 1});
    part("caps", "rubber"); for (int s : {-1, 1}) for (double y : {.278, -.248}) with(at({s * .2455, y, 0}), [] { lathe({{.019, 0}, {.020, .004}, {.0165, .045}, {.0125, .050}}, 20); });
    part("arms", "frame"); for (int s : {-1, 1}) { with(at({s * .268, -.01, .655}), [] { slab(rrect(.052, .27, .024, 6), -.013, .013, .010); }); }
    part("armposts", "chrome"); for (int s : {-1, 1}) tube(curve({{s * .232, .02, .392}, {s * .262, .03, .43}, {s * .268, .02, .55}, {s * .268, .00, .645}}, 8), .010, {0, 1, 0});
}

// his backpack, front at -y, straps at the back
void bag() {
    const double H = .46; auto fall = [&](double z) { double t = z / H; return pow(max(0., 1 - pow(max(0., (t - .50) / .50), 2.6)), 1 / 2.4); };
    auto hw = [=](double z) { double t = z / H; return max(.02, (.158 - .018 * t) * (.30 + .70 * fall(z)) * (t < .06 ? .93 + .07 * sin(t / .06 * PI / 2) : 1)); }; auto hd = [=](double z) { double t = z / H; return max(.012, (.082 - .016 * t) * (.22 + .78 * fall(z)) * (t < .06 ? .88 + .12 * sin(t / .06 * PI / 2) : 1)); };
    const double E = 3.6, back = .07; auto cy = [=](double z) { return back - hd(z); };
    auto face = [=](double x, double z, double out = 0) { double u = min(.999, fabs(x) / hw(z)); return V{x, cy(z) - hd(z) * pow(1 - pow(u, E), 1 / E) - out, z}; };
    pivot("bag"); part("body", "bag"); { vector<Ring> R; for (int i = 0; i <= 44; i++) { double z = H * (1 - pow(1 - i / 44., 1.5)); Ring r; for (int j = 0; j < 56; j++) { double a = 2 * PI * j / 56, c = cos(a), s = sin(a); r.push_back({copysign(pow(fabs(c), 2 / E), c) * hw(z), cy(z) + copysign(pow(fabs(s), 2 / E), s) * hd(z), z}); } R.push_back(r); } loft(R); }
    auto pocket = [&](const string& n, double w, double z0, double z1, double r0, double thick) {  // stuffed panel sitting on the front
        Ring o = rrect(w, z1 - z0, r0, 8); double mz = (z0 + z1) / 2; vector<Ring> R; for (auto [g, d] : vector<pair<double, double>>{{0, -.004}, {0, thick * .55}, {.004, thick * .85}, {.012, thick}, {.024, thick * 1.10}, {.4, thick * 1.16}, {.6, thick * 1.18}, {.8, thick * 1.19}, {.97, thick * 1.19}}) { Ring r = g < .1 ? inset(o, g) : o; if (g > .1) for (V& p : r) p = p * (1 - g); Ring q; for (V p : r) q.push_back(face(p.x, mz + p.y, d)); R.push_back(q); } part(n, "bag"); loft(R);
        part(n + "zip", "zip"); Ring z; for (int i = 0; i <= 24; i++) { double x = (w / 2 - .022) * (i / 12. - 1); z.push_back(face(x, z1 - .016, thick * 1.0)); } sweep(z, rrect(.006, .0035, .0012, 2), {0, -1, .15});
        part(n + "pull", "metal"); V p = face(-(w / 2 - .030), z1 - .020, thick + .005); box(p + V{0, 0, -.010}, .0065, .003, .024, .0012); };
    pocket("low", .238, .035, .172, .026, .024); pocket("mid", .222, .196, .372, .045, .012);
    part("patch", "bagdark"); with([&](V p) { V q = face(.074 + p.x, .070 + p.y, .027); return q + V{0, -p.z, 0}; }, [] { slab(circle(.013, 28), -.002, .0012, .0006, 1); });
    part("piping", "bagdark"); for (int s : {-1, 1}) { Ring p; for (int i = 0; i <= 30; i++) { double z = .02 + .405 * i / 30; p.push_back(face(s * hw(z) * .955, z, .001)); } tube(p, .0032, {0, -1, 0}); }
    part("mainzip", "zip"); for (double o : {-.005, .005}) { Ring p; for (int i = -30; i <= 30; i++) { double a = i / 30., z = a < 0 ? .20 + (H - .20) * (1 - pow(-a, 2.2)) : .20 + (H - .20) * (1 - pow(a, 2.2)); z = min(z, H - .0005); p.push_back({(a < 0 ? -1 : 1) * hw(z) * (fabs(a) < .22 ? fabs(a) / .22 : 1) * 1.003, cy(z) + o, z + .0012}); } tube(p, .0020, {0, 1, 0}); }
    part("sidepocket", "bagdark"); for (int s : {-1, 1}) { vector<Ring> R; for (int i = 0; i <= 10; i++) { double z = .03 + .13 * i / 10, g = .006 + .006 * sin(PI * i / 10.); Ring r; for (int j = 0; j <= 10; j++) { double y = cy(z) + (j / 5. - 1) * .045; r.push_back({s * (hw(z) + g * (1 - pow(j / 5. - 1, 4))), y, z}); } for (int j = 10; j >= 0; j--) r.push_back({s * (hw(z) - .006), cy(z) + (j / 5. - 1) * .045, z}); R.push_back(r); } loft(R); }
    part("handle", "bagdark"); sweep(curve({{-.052, .040, H - .030}, {-.046, .036, H + .006}, {-.020, .034, H + .028}, {.020, .034, H + .028}, {.046, .036, H + .006}, {.052, .040, H - .030}}, 8), rrect(.009, .022, .004, 3), {0, 1, 0});
    part("straps", "bagdark"); for (int s : {-1, 1}) { Ring p = curve({{s * .040, .058, .432}, {s * .050, .092, .424}, {s * .066, .118, .37}, {s * .082, .124, .27}, {s * .094, .108, .16}, {s * .102, .080, .07}, {s * .104, .062, .045}}, 8); vector<Ring> R; int n = p.size();
        for (int i = 0; i < n; i++) { V t = unit(p[min(i + 1, n - 1)] - p[max(i - 1, 0)]), b = unit(cross(V{1, 0, 0}, t)); double w = i > n * .66 ? 1 - .5 * (i - n * .66) / (n * .34) : 1; Ring r; for (V q : rrect(.054, .013, .006, 3)) r.push_back(p[i] + V{q.x * w, 0, 0} + b * q.y); R.push_back(r); } loft(R); }
}

void mug() {
    pivot("mug"); part("cup", "mug"); lathe({{.036, 0}, {.0395, .0015}, {.041, .005}, {.041, .092}, {.0402, .0945}, {.0385, .0945}, {.0375, .092}, {.0375, .010}, {.034, .007}}, 56);
    part("coffee", "coffee"); lathe({{.0374, .081}, {.0374, .0825}}, 40); part("handle", "mug"); sweep(curve({{.0385, 0, .080}, {.052, 0, .083}, {.068, 0, .074}, {.0735, 0, .052}, {.066, 0, .031}, {.052, 0, .021}, {.0385, 0, .022}}, 8), rrect(.0085, .013, .0038, 4), {0, 1, 0});
}

void pen() {  // lies along x, tip at -x
    pivot("pen"); with([](V p) { return V{p.z - .072, p.x, p.y + .0056}; }, [] {
        part("tip", "silver"); lathe({{.0006, 0}, {.0010, .004}, {.0022, .006}, {.0046, .024}, {.0050, .026}}, 24); part("barrel", "penbody"); lathe({{.0050, .026}, {.0056, .030}, {.0056, .078}}, 24); part("ring", "silver"); lathe({{.0058, .078}, {.0060, .079}, {.0060, .081}, {.0058, .082}}, 24);
        part("cap", "penbody"); lathe({{.0056, .082}, {.0056, .124}, {.0048, .130}}, 24); part("click", "silver"); lathe({{.0042, .130}, {.0034, .132}, {.0034, .141}, {.0026, .144}}, 20);
        part("clip", "silver"); sweep(curve({{0, .0045, .126}, {0, .0092, .125}, {0, .0094, .118}, {0, .0078, .094}, {0, .0070, .088}, {0, .0082, .085}}, 6), rrect(.0036, .0012, .0005, 2), {0, 1, 0}); });
}

// ---------- chess: every piece is its own group standing on its own square, so moves are just moving a group ----------
using Prof = vector<pair<double, double>>;
void piece(char k, const string& mat) {
    auto body = [&](double top, double r, double waist) { part("body", mat); lathe({{r * .97, 0}, {r, .0008}, {r, .0035}, {r * .94, .0050}, {r * .80, .0062}, {r * .82, .0080}, {r * .60, .0110}, {waist * 1.45, top * .36}, {waist * 1.15, top * .50}, {waist, top * .70}, {waist * 1.05, top * .84}, {waist * 1.2, top * .92}, {waist * 1.7, top * .95}, {waist * 1.75, top}, {waist * 1.1, top * 1.03}}, 36); };
    if (k == 'P') { body(.021, .0115, .0040); part("head", mat); Prof p; for (int i = 0; i <= 20; i++) { double a = -PI / 2 + PI * i / 20; p.push_back({max(.0003, .0068 * cos(a)), .0272 + .0068 * sin(a)}); } lathe(p, 36); }
    if (k == 'R') { body(.028, .0130, .0062); part("tower", mat); lathe({{.0085, .028}, {.0100, .031}, {.0100, .0375}, {.0072, .0375}, {.0072, .034}}, 28); part("teeth", mat); for (int i = 0; i < 6; i++) { vector<Ring> R; for (int j = 0; j <= 6; j++) { double a = (i * 60 + 7 + j * 46 / 6.) * PI / 180, c = cos(a), q = sin(a); R.push_back({{.0072 * c, .0072 * q, .0374}, {.0100 * c, .0100 * q, .0374}, {.0100 * c, .0100 * q, .0408}, {.0072 * c, .0072 * q, .0408}}); } loft(R); } }
    if (k == 'B') { body(.033, .0128, .0046); part("mitre", mat); lathe(soft({{.0045, .034}, {.0072, .038}, {.0076, .042}, {.0058, .048}, {.0026, .053}, {.0015, .0545}}), 32); part("ball", mat); with(at({0, 0, .0560}), [] { lathe({{.0004, -.0024}, {.0018, -.0017}, {.0025, 0}, {.0018, .0017}, {.0004, .0024}}, 14); }); part("slit", "hole"); with(turn('y', 35, {0, 0, .046}), [] { box({.0035, 0, .046}, .0010, .0100, .0075, .0002); }); }
    if (k == 'Q') { body(.040, .0140, .0052); part("crown", mat); lathe({{.0058, .041}, {.0074, .046}, {.0104, .0535}, {.0086, .0535}, {.0060, .0515}}, 32); part("points", mat); for (int i = 0; i < 8; i++) with(turn('z', i * 45), [] { with(at({.0096, 0, .0545}), [] { lathe({{.0004, -.0018}, {.0016, -.0008}, {.0018, .0003}, {.0004, .0020}}, 10); }); }); part("orb", mat); with(at({0, 0, .0556}), [] { lathe({{.0045, -.004}, {.0034, -.001}, {.0026, .0012}, {.0004, .0030}}, 14); }); }
    if (k == 'K') { body(.044, .0145, .0056); part("crown", mat); lathe({{.0060, .045}, {.0078, .049}, {.0100, .0565}, {.0092, .0580}, {.0030, .0605}}, 28); part("cross", mat); with([](V p) { return V{p.x, -p.z, p.y + .0590}; }, [] { slab(Ring{{.0013, 0}, {.0011, .0038}, {.0044, .0034}, {.0044, .0070}, {.0011, .0064}, {.0015, .0108}, {-.0015, .0108}, {-.0011, .0064}, {-.0044, .0070}, {-.0044, .0034}, {-.0011, .0038}, {-.0013, 0}}, -.0014, .0014, .0004, 1); }); }
    if (k == 'N') { part("body", mat); lathe({{.0130, 0}, {.0134, .0008}, {.0134, .0035}, {.0125, .0050}, {.0107, .0062}, {.0109, .0080}, {.0108, .0105}, {.0104, .0120}}, 36);
        // outline is x forward, y up. thickness changes along it: neck fat, nose slim
        Ring o = curve({{-.0088, .0100}, {-.0106, .0180}, {-.0104, .0260}, {-.0080, .0340}, {-.0036, .0396}, {.0008, .0414}, {.0042, .0396}, {.0086, .0342}, {.0128, .0288}, {.0146, .0260}, {.0140, .0234}, {.0114, .0224}, {.0088, .0242}, {.0056, .0260}, {.0020, .0258}, {-.0006, .0236}, {.0000, .0202}, {.0036, .0166}, {.0076, .0135}, {.0084, .0100}}, 4); o.pop_back();
        auto stand = [](V p) { double a = min(1., max(0., (p.x - .001) / .012)), b = min(1., max(0., (p.y - .019) / .005)); return V{p.x * .95, p.z * (1 - .42 * a * b), p.y}; };
        part("horse", mat); with(stand, [&] { slab(o, -.0056, .0056, .0013, 4); });
        part("ears", mat); for (int s : {-1, 1}) with(at({-.0002, s * .0030, .0395}), [] { lathe({{.0019, 0}, {.0017, .0022}, {.0003, .0066}}, 10); });
        part("eye", "hole"); for (int s : {-1, 1}) box({.0040, s * .0050, .0340}, .0020, .0012, .0013, .0003); part("nostril", "hole"); for (int s : {-1, 1}) box({.0122, s * .0036, .0262}, .0010, .0008, .0009, .0002);
        part("mane", mat); vector<Ring> M; for (int i = 0; i <= 28; i++) { double t = i / 28.; V p = curve({{-.0096, .0140}, {-.0108, .0200}, {-.0104, .0270}, {-.0074, .0352}, {-.0014, .0412}}, 7)[i]; double b = .0008 + .0016 * fabs(sin(t * PI * 5)); V c{p.x * .95 - b * .8, 0, p.y + b * .5}; M.push_back({c + V{.003, .0020, -.001}, c + V{0, .0016, 0}, c + V{0, -.0016, 0}, c + V{.003, -.0020, -.001}}); } loft(M); }
}
void chess() {
    const double S = .040, T = .020; pivot("chess"); part("frame", "wood"); slab(rrect(S * 8 + .044, S * 8 + .044, .004, 3), 0, T - .0015, .002);
    for (int c : {0, 1}) { part(c ? "light" : "dark", c ? "light" : "dark"); for (int i = 0; i < 64; i++) if ((i % 8 + i / 8) % 2 == c) box({(i % 8 - 3.5) * S, (i / 8 - 3.5) * S, T - .0015}, S, S, .003, .0002); }
    const string back = "RNBQKBNR"; for (int w : {1, 0}) for (int i = 0; i < 16; i++) { char k = i < 8 ? back[i] : 'P'; int f = i % 8, r = w ? (i < 8 ? 0 : 1) : (i < 8 ? 7 : 6); V p{(f - 3.5) * S, (r - 3.5) * S, T};
        pivot(string("chess_") + (w ? "w" : "b") + char('a' + f) + char('1' + r) + k, p); with(at(p), [&] { with([](V q) { return q * 1.28; }, [&] { if (k == 'N' && f > 4) { with(turn('z', 180), [&] { piece(k, w ? "white" : "black"); }); return; } piece(k, w ? "white" : "black"); }); }); }
}
int main() { materials("set.mtl"); puts("mtllib set.mtl"); laptop(); lamp(); chair(); bag(); mug(); pen(); chess(); }
