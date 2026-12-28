// candle smoke. hot air on a 3d grid, millions of specks carried along by it.
//   smoke thread pan.txt out_dir from_frame        the thread from the wick
//   smoke cloud  -       out_dir frames            a cloud that rolls up and lifts off
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
using namespace std; typedef vector<float> V;
int nx, ny, nz; size_t N;
inline size_t I(int x, int y, int z) { return x + (size_t)nx * (y + (size_t)ny * z); }
inline float smp(const V& f, float x, float y, float z) {
    x = min(max(x, 0.f), nx - 1.001f); y = min(max(y, 0.f), ny - 1.001f); z = min(max(z, 0.f), nz - 1.001f); int i = x, j = y, k = z; float a = x - i, b = y - j, c = z - k; const float* p = &f[I(i, j, k)]; size_t Y = nx, Z = (size_t)nx * ny;
    return (1 - c) * ((1 - b) * ((1 - a) * p[0] + a * p[1]) + b * ((1 - a) * p[Y] + a * p[Y + 1])) + c * ((1 - b) * ((1 - a) * p[Z] + a * p[Z + 1]) + b * ((1 - a) * p[Z + Y] + a * p[Z + Y + 1]));
}
#define ALL _Pragma("omp parallel for schedule(static)") for (int z = 1; z < nz - 1; z++) for (int y = 1; y < ny - 1; y++) for (int x = 1; x < nx - 1; x++)
V u, v, w, T, D, p, t1, t2, dv, ox, oy, oz, om;
void adv(V& f, const V& U, const V& Vv, const V& W, float dt) {  // maccormack, so that the curls stay sharp
    ALL { size_t i = I(x, y, z); t1[i] = smp(f, x - dt * U[i], y - dt * Vv[i], z - dt * W[i]); }
    ALL { size_t i = I(x, y, z); float X = x - dt * U[i], Y = y - dt * Vv[i], Z = z - dt * W[i], b = smp(t1, x + dt * U[i], y + dt * Vv[i], z + dt * W[i]), r = t1[i] + .5f * (f[i] - b);
        int a = min(max((int)X, 0), nx - 2), c = min(max((int)Y, 0), ny - 2), d = min(max((int)Z, 0), nz - 2); float lo = 1e9, hi = -1e9; for (int q = 0; q < 8; q++) { float g = f[I(a + (q & 1), c + (q >> 1 & 1), d + (q >> 2))]; lo = min(lo, g); hi = max(hi, g); } t2[i] = min(max(r, lo), hi); }
    f.swap(t2);
}
void project(int it) {
    ALL { size_t i = I(x, y, z); dv[i] = .5f * (u[i + 1] - u[i - 1] + v[i + nx] - v[i - nx] + w[i + nx * ny] - w[i - nx * ny]); }
    size_t Z = (size_t)nx * ny;
    for (int q = 0; q < it; q++) for (int c = 0; c < 2; c++) {
        #pragma omp parallel for schedule(static)
        for (int z = 1; z < nz - 1; z++) for (int y = 1; y < ny - 1; y++) for (int x = 1 + ((y + z + c) & 1); x < nx - 1; x += 2) { size_t i = I(x, y, z); float s = p[i - 1] + p[i + 1] + p[i - nx] + p[i + nx] + p[i - Z] + p[i + Z]; p[i] += 1.75f * ((s - dv[i]) / 6 - p[i]); }
    }
    ALL { size_t i = I(x, y, z); u[i] -= .5f * (p[i + 1] - p[i - 1]); v[i] -= .5f * (p[i + nx] - p[i - nx]); w[i] -= .5f * (p[i + Z] - p[i - Z]); }
}
void thick(V& f, float k) { size_t Z = (size_t)nx * ny; ALL { size_t i = I(x, y, z); t1[i] = f[i] + k * (f[i - 1] + f[i + 1] + f[i - nx] + f[i + nx] + f[i - Z] + f[i + Z] - 6 * f[i]); } ALL { size_t i = I(x, y, z); f[i] = t1[i]; } }  // small slow smoke moves through syrup
void curl(float e, float dt) {  // gives the small swirls back that the grid eats
    size_t Z = (size_t)nx * ny;
    ALL { size_t i = I(x, y, z); ox[i] = .5f * (w[i + nx] - w[i - nx] - v[i + Z] + v[i - Z]); oy[i] = .5f * (u[i + Z] - u[i - Z] - w[i + 1] + w[i - 1]); oz[i] = .5f * (v[i + 1] - v[i - 1] - u[i + nx] + u[i - nx]); om[i] = sqrtf(ox[i] * ox[i] + oy[i] * oy[i] + oz[i] * oz[i]); }
    ALL { size_t i = I(x, y, z); float a = om[i + 1] - om[i - 1], b = om[i + nx] - om[i - nx], c = om[i + Z] - om[i - Z], l = 1 / (sqrtf(a * a + b * b + c * c) + 1e-4f); a *= l; b *= l; c *= l; u[i] += dt * e * (b * oz[i] - c * oy[i]); v[i] += dt * e * (c * ox[i] - a * oz[i]); w[i] += dt * e * (a * oy[i] - b * ox[i]); }
}
struct Wave { float kx, ky, kz, f, a, b, c, w; }; vector<Wave> WV;
void waves(int n, float lo, float hi, unsigned s) { mt19937 r(s); normal_distribution<float> g; uniform_real_distribution<float> U(0, 1); for (int i = 0; i < n; i++) { float k = 6.2832f / (lo + (hi - lo) * U(r)), a = g(r), b = g(r), c = g(r), l = k / sqrtf(a * a + b * b + c * c); a *= l; b *= l; c *= l; float d = g(r), e = g(r), f = g(r); WV.push_back({a, b, c, U(r) * 6.28f, (b * f - c * e) / k, (c * d - a * f) / k, (a * e - b * d) / k, g(r) * .12f}); } }
void air(float amt, float t) { float s = amt / sqrtf(WV.size()); ALL { size_t i = I(x, y, z); float a = 0, b = 0, c = 0; for (auto& q : WV) { float m = sinf(q.kx * x + q.ky * y + q.kz * z + q.f + q.w * t); a += q.a * m; b += q.b * m; c += q.c * m; } u[i] += s * a; v[i] += s * b; w[i] += s * c; } }
void init(int a, int b, int c) { nx = a; ny = b; nz = c; N = (size_t)a * b * c; for (V* q : {&u, &v, &w, &T, &D, &p, &t1, &t2, &dv, &ox, &oy, &oz, &om}) q->assign(N, 0.f); }
void dump(const string& o, int f, const V& im) { char n[600]; snprintf(n, 600, "%s_%03d.raw", o.c_str(), f); vector<unsigned short> q(im.size()); for (size_t i = 0; i < im.size(); i++) q[i] = (unsigned short)min(65535.f, max(0.f, im[i] * 65535 + .5f)); FILE* h = fopen(n, "wb"); fwrite(q.data(), 2, q.size(), h); fclose(h); }
float env(const char* n, float d) { const char* s = getenv(n); return s ? atof(s) : d; }

float env(const char* n, float d);
void thread(const char* pf, string out, int t0) {
    const float H = 6; const int SUB = 3; const float dt = 1.f / SUB; init(168, 350, 72); const int Y0 = 10; const float X0 = 84, Z0 = 36; const int W = 1920, HH = 1080; const float CX = 774.5, CY = env("CY", 844);
    vector<float> pan; { FILE* h = fopen(pf, "r"); float a; while (fscanf(h, "%f", &a) == 1) pan.push_back(a); fclose(h); }
    float B = env("BUOY", .9), RISE = env("RISE", 6), AIR = env("AIR", .12), CF = env("CURL", 0); float NU = env("NU", .4); float HR = env("HR", 9); int PER = env("PER", 90000);
    waves(10, 45, 130, 3); air(AIR, 0); project(60); vector<float> P; vector<float> Q; mt19937 r(7); normal_distribution<float> g; uniform_real_distribution<float> U(0, 1);
    int PRE = env("PRE", 45);
    for (int f = t0 - PRE; f < (int)pan.size(); f++) {  // the flame was burning before, so the air above it is already on its way up
        Q = P; size_t old = P.size() / 3; float em = f < t0 ? 0.f : f - t0 < 3 ? 1.5f : max(.35f, 1.f - (f - t0) / 90.f); 
        for (int s = 0; s < SUB; s++) {
            float t = f + s * dt, sway = .5f * sinf(t * .43f) + .35f * sinf(t * .97f + 1);
            ALL { if (y > Y0 + 5 || y < Y0 - 3 || fabsf(x - X0) > 8 || fabsf(z - Z0) > 8) continue; float dx = x - X0 - .3f * sway, dz = z - Z0 - .25f * cosf(t * .6f), m = expf(-(dx * dx + dz * dz) / HR - (y - Y0) * (y - Y0) / 6.f); size_t i = I(x, y, z); T[i] = max(T[i], m); v[i] += (RISE - v[i]) * m * .6f; u[i] += .10f * sway * m; }
            ALL { size_t i = I(x, y, z); v[i] += dt * B * T[i]; T[i] *= .994f; }
            if (CF > 0) curl(CF, dt); air(AIR * .035f, t); for (V* q : {&u, &v, &w}) thick(*q, NU * dt); project(16); ox = u; oy = v; oz = w; adv(u, ox, oy, oz, dt); adv(v, ox, oy, oz, dt); adv(w, ox, oy, oz, dt); adv(T, ox, oy, oz, dt); project(16);
            int n = PER * em / SUB; size_t a0 = P.size(); P.resize(a0 + 3 * n); for (int q = 0; q < n; q++) { float a = 6.2832f * U(r), R = .42f * sqrtf(U(r)); P[a0 + 3 * q] = X0 + R * cosf(a) + .3f * sway * 0; P[a0 + 3 * q + 1] = Y0 + U(r) * 1.2f; P[a0 + 3 * q + 2] = Z0 + R * sinf(a); }
            #pragma omp parallel
            { mt19937 rr((f + 99) * 1000 + s * 77 + 13 + 0);
              #pragma omp for schedule(static)
              for (size_t q = 0; q < P.size() / 3; q++) { float *c = &P[3 * q], h = q >= a0 / 3 ? dt * ((q * 2654435761u) % 1000) / 1000.f : dt; float a = smp(u, c[0], c[1], c[2]), b = smp(v, c[0], c[1], c[2]), d = smp(w, c[0], c[1], c[2]); float X = c[0] + .5f * h * a, Y = c[1] + .5f * h * b, Z = c[2] + .5f * h * d; c[0] += h * smp(u, X, Y, Z); c[1] += h * smp(v, X, Y, Z); c[2] += h * smp(w, X, Y, Z); float j = .018f; c[0] += j * ((rr() % 2001) / 1000.f - 1); c[1] += j * ((rr() % 2001) / 1000.f - 1); }
            }
        }
        if (f < t0) continue;
        vector<V> L(8); 
        #pragma omp parallel for schedule(static) num_threads(8)
        for (int k = 0; k < 8; k++) { V& im = L[k]; im.assign((size_t)W * HH, 0.f); size_t n = P.size() / 3; for (size_t q = n * k / 8; q < n * (k + 1) / 8; q++) { float *c = &P[3 * q], X = c[0], Y = c[1], Z = c[2], sh = ((q * 40503u) % 997) / 997.f * .6f; if (Y > ny - 3 || X < 2 || X > nx - 3) continue; float pn = pan[f]; if (q < old) { float* o = &Q[3 * q]; X += (o[0] - X) * sh; Y += (o[1] - Y) * sh; Z += (o[2] - Z) * sh; if (f) pn += (pan[f - 1] - pn) * sh; }
            float ps = 1 + (Z - Z0) * H / 2600.f, sx = CX + (X - X0) * H * ps, sy = CY + pn - (Y - Y0) * H; int i = floorf(sx), j = floorf(sy); if (i < 0 || j < 0 || i >= W - 1 || j >= HH - 1) continue; float a = sx - i, b = sy - j; float* o = &im[i + (size_t)W * j]; o[0] += (1 - a) * (1 - b); o[1] += a * (1 - b); o[W] += (1 - a) * b; o[W + 1] += a * b; } }
        V im((size_t)W * HH); float G = env("GAIN", 1.) * 90000.f / PER / 400.f; 
        #pragma omp parallel for
        for (size_t i = 0; i < im.size(); i++) { float s = 0; for (auto& l : L) s += l[i]; im[i] = min(1.f, s * G); }
        dump(out + "/thread", f, im); float mv = 0; for (float a : v) mv = max(mv, a); printf("%d specks %zu top speed %.1f px\n", f, P.size() / 3, mv * H); fflush(stdout);
    }
}

void cloud(string out, int F) {
    const float H = 10; const int SUB = 4; const float dt = 1.f / SUB; init(216, 150, 44); const int W = 480, HH = 270;
    float PUSH = env("PUSH", 9), B = env("CBUOY", 1.6), CF = env("CCURL", .5); int STOP = env("STOP", 12); waves(26, 12, 60, 5); air(1.4, 0); project(60);
    for (int f = 0; f < F; f++) {
        for (int s = 0; s < SUB; s++) {
            float t = f + s * dt;
            if (f < STOP) ALL { if (y > 14) continue; float m = 0; for (int q = 0; q < 12; q++) { auto& k = WV[q]; m += sinf(k.kx * 1.5f * x + k.kz * z * 1.5f + k.f + (k.w * 6 + .4f) * t); } m = min(1.f, max(0.f, .62f + m * .22f)); float e = min(1.f, max(0.f, (14 - y) / 5.f)) * min(1.f, t / 3.f); size_t i = I(x, y, z); D[i] = max(D[i], m * e); T[i] = max(T[i], m * e); v[i] += (PUSH * (.35f + m) - v[i]) * e * .35f; }
            else ALL { if (y > 6) continue; size_t i = I(x, y, z); D[i] *= .5f; v[i] += (PUSH * .9f - v[i]) * .3f; }
            ALL { size_t i = I(x, y, z); v[i] += dt * B * T[i]; T[i] *= .985f; }
            curl(CF, dt); air(.10, t); project(20); ox = u; oy = v; oz = w; adv(u, ox, oy, oz, dt); adv(v, ox, oy, oz, dt); adv(w, ox, oy, oz, dt); adv(T, ox, oy, oz, dt); adv(D, ox, oy, oz, dt); project(20);
        }
        // light from the upper left and a little from the front, then what the eye sees
        const float K = env("DENS", .16); V L(N, 1.f); for (int y = ny - 2; y > 0; y--) {
            #pragma omp parallel for
            for (int z = 1; z < nz - 1; z++) for (int x = 1; x < nx - 1; x++) { float a = smp(L, x - .55f, y + 1.f, z - .35f); L[I(x, y, z)] = a * expf(-K * .8f * D[I(x, y, z)]); } }
        V A((size_t)W * HH), S((size_t)W * HH);
        #pragma omp parallel for
        for (int j = 0; j < HH; j++) for (int i = 0; i < W; i++) { float tr = 1, c = 0, X = nx / 2.f + (i - W / 2.f) * 4 / H, Y = 14 + (HH - j) * 4 / H; for (int z = 1; z < nz - 1; z++) { float ps = 1 + (z - 22) * .004f, xx = nx / 2.f + (X - nx / 2.f) * ps, yy = 14 + 54 + (Y - 68) * ps, d = smp(D, xx, yy, z), a = 1 - expf(-K * d); c += tr * a * (.25f + .75f * smp(L, xx, yy, z)); tr *= 1 - a; } A[i + W * j] = 1 - tr; S[i + W * j] = c / max(1e-3f, 1 - tr); }
        dump(out + "/cloudA", f, A); dump(out + "/cloudS", f, S); float m = 0; for (float a : A) m += a; float mn = 1; for (float a : A) mn = min(mn, a); printf("%d cover %.2f least %.2f\n", f, m / A.size(), mn); fflush(stdout);
    }
}
int main(int c, char** a) { string m = a[1]; if (m == "thread") thread(a[2], a[3], atoi(a[4])); else cloud(a[3], atoi(a[4])); }
