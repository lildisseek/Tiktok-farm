// Залипалка для нижней трети кадра: рисует кадры сама, чужого видео в ней нет.
//   gcc -O3 -march=native -ffast-math -fopenmp strip.c -o strip -lm
//   ./strip вид ширина высота кадров_в_секунду секунд зерно digits.pgm > raw rgb24
// Виды: 0 — кольца (шарик выбивает кольца, счётчик к концу ролика приходит к нулю), 1 — дуги (точки качаются с разным шагом),
//       2 — шарики (пересыпаются, пока «вниз» поворачивается). Одно зерно — один и тот же ролик, другое — другой.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define PI 3.14159265358979f
#define CL(x, a, b) ((x) < (a) ? (a) : (x) > (b) ? (b) : (x))
typedef struct { float r, g, b; } V3;
typedef struct { uint64_t s; } Rng;

static uint64_t nxt(Rng *q) { uint64_t z = (q->s += 0x9E3779B97F4A7C15ull); z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull; z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; return z ^ (z >> 31); }
static float u01(Rng *q) { return (nxt(q) >> 40) / 16777216.f; }
static float uni(Rng *q, float a, float b) { return a + (b - a) * u01(q); }

static int W, H, FPS, N;
static float *D;                                  // кадр: W*H*3, цвет 0…1 и выше
static V3 BG, PAL[4], HOT = {1.f, .97f, .90f};
static uint8_t *DG; static int DGW, DGH;          // цифры 0–9 и знак «×» в ряд, одинаковой ширины

static V3 hex(uint32_t c) { V3 v = {((c >> 16) & 255) / 255.f, ((c >> 8) & 255) / 255.f, (c & 255) / 255.f}; return v; }
static V3 mixv(V3 a, V3 b, float t) { V3 v = {a.r + (b.r - a.r) * t, a.g + (b.g - a.g) * t, a.b + (b.b - a.b) * t}; return v; }
static V3 pal(float t) {                          // плавный круг по четырём цветам
    t -= floorf(t); t *= 4; int i = (int)t; float f = t - i; f = f * f * (3 - 2 * f);
    return mixv(PAL[i & 3], PAL[(i + 1) & 3], f);
}
static void palette(int k) {
    static const uint32_t P[6][5] = {
        {0x0b0716, 0xff4d8d, 0xff9a5a, 0xffd166, 0xc65bff}, {0x040d1a, 0x18c5ff, 0x5b7cff, 0xb46bff, 0x3df0d0}, {0x04110d, 0x8dff8a, 0x25d9a3, 0x2aa8ff, 0xd6ff6b},
        {0x120a04, 0xffc145, 0xff7a3c, 0xff4d6d, 0xffe28a}, {0x0a0618, 0x9b5cff, 0xff5fa2, 0x4cc9f0, 0x6c63ff}, {0x04121a, 0x2de2e6, 0xf6f16a, 0xff6f91, 0x5aa9ff}};
    BG = hex(P[k % 6][0]);
    for (int i = 0; i < 4; i++) PAL[i] = hex(P[k % 6][i + 1]);
}
static void add(int x, int y, V3 c, float a) { float *d = D + (y * W + x) * 3; d[0] += c.r * a; d[1] += c.g * a; d[2] += c.b * a; }
static void over(int x, int y, V3 c, float a) { float *d = D + (y * W + x) * 3; d[0] += (c.r - d[0]) * a; d[1] += (c.g - d[1]) * a; d[2] += (c.b - d[2]) * a; }
static void blob(float x, float y, float s, V3 c, float a) {      // мягкое пятно света
    int R = (int)(s * 3) + 1, x0 = CL((int)x - R, 0, W), x1 = CL((int)x + R + 1, 0, W), y0 = CL((int)y - R, 0, H), y1 = CL((int)y + R + 1, 0, H);
    float q = -.5f / (s * s);
    for (int j = y0; j < y1; j++) { float dy = j - y; for (int i = x0; i < x1; i++) { float dx = i - x; add(i, j, c, a * expf((dx * dx + dy * dy) * q)); } }
}
static void disc(float x, float y, float r, V3 c, float a) {
    int R = (int)r + 2, x0 = CL((int)x - R, 0, W), x1 = CL((int)x + R + 1, 0, W), y0 = CL((int)y - R, 0, H), y1 = CL((int)y + R + 1, 0, H);
    for (int j = y0; j < y1; j++) for (int i = x0; i < x1; i++) { float d = hypotf(i - x, j - y), k = CL(r + .5f - d, 0, 1) * a; if (k > 0) over(i, j, c, k); }
}
static void number(int v, float cx, float cy, float h, V3 c, float a, int times) {      // times — со знаком «×» впереди; тысячи отделяем промежутком
    if (!DG) return;
    char s[16]; int n = snprintf(s, sizeof s, times ? ":%d" : "%d", v), g3 = n - times; float k = h / DGH, cw = DGW / 11.f * k, gap = g3 > 3 ? cw * .24f : 0, w = cw * n + gap, x0 = cx - w / 2, y0 = cy - h / 2;
    for (int j = CL((int)y0, 0, H); j < CL((int)(y0 + h) + 1, 0, H); j++) for (int i = CL((int)x0, 0, W); i < CL((int)(x0 + w) + 1, 0, W); i++) {
        float x = i - x0, sp = (n - 3) * cw; if (gap > 0 && x >= sp) { if (x < sp + gap) continue; x -= gap; }
        float fx = x / cw; int g = (int)fx; if (fx < 0 || g >= n) continue;
        float u = (s[g] - '0' + fx - g) * DGW / 11.f - .5f, q = (j - y0) / k - .5f; int iu = (int)floorf(u), iq = (int)floorf(q);
        if (iu < 0 || iq < 0 || iu >= DGW - 1 || iq >= DGH - 1) continue;
        float fu = u - iu, fq = q - iq; uint8_t *p = DG + iq * DGW + iu;
        float m = ((p[0] * (1 - fu) + p[1] * fu) * (1 - fq) + (p[DGW] * (1 - fu) + p[DGW + 1] * fu) * fq) / 255.f;
        if (m > 0) over(i, j, c, m * a);
    }
}
typedef struct { float x, y, vx, vy, t, life; V3 c; } Spark;
#define NSP 2600
static Spark SP[NSP]; static int spi;
static void spark(float x, float y, float vx, float vy, float life, V3 c) { SP[spi] = (Spark){x, y, vx, vy, 0, life, c}; spi = (spi + 1) % NSP; }
static void sparks(float dt, float g) {
    for (int i = 0; i < NSP; i++) if (SP[i].life > 0) {
        Spark *p = SP + i; p->t += dt; if (p->t >= p->life) { p->life = 0; continue; }
        p->vy += g * dt; p->vx *= 1 - 1.3f * dt; p->vy *= 1 - 1.3f * dt; p->x += p->vx * dt; p->y += p->vy * dt;
        float a = 1 - p->t / p->life; blob(p->x, p->y, 1.3f + .7f * a, p->c, 1.15f * a);
    }
}

// ---------- 0. Кольца ----------
// Шарик скачет в кругу, попадает в щель и летит по коридору, выбивая кольца одно за другим. Весь ход придуман заранее (plan):
// где шарик ударится и сколько колец в каждой серии, поэтому счётчик приходит к нулю ровно под конец ролика любой длины.
#define NR 200000
#define SUB 8
static float PHI[NR], HW[NR], OM[NR];
static float *BX, *BY, *POS, *LAG, *HEAT; static uint8_t *HIT; static int *RUN0, TOTAL;      // по кадрам: шарик, сколько колец выбито, жар, удары, начало серии
static float R0, RA, RB, RBALL;
static float rad(float x) { return R0 + RA * x + RB * x * x; }
static float wrap(float a) { return a - 2 * PI * rintf(a / (2 * PI)); }
typedef struct { float x, y, vx, vy; } Ball;
static float edge(float lag) { return rad(lag) - RBALL - 2; }
// Один шаг полёта внутри круга; 1 — удар о кольцо
static int fly(Ball *b, float lag, float h, Rng *g) {
    b->vy += 900 * h * H / 672; b->x += b->vx * h; b->y += b->vy * h; float R = edge(lag), d = hypotf(b->x, b->y); if (d < R) return 0;
    float nx = b->x / d, ny = b->y / d, vn = b->vx * nx + b->vy * ny; b->x = nx * R; b->y = ny * R; if (vn <= 0) return 0;
    b->vx -= 2 * vn * nx; b->vy -= 2 * vn * ny; float a = uni(g, -.2f, .2f), c = cosf(a), s = sinf(a), vx = b->vx * c - b->vy * s; b->vy = b->vx * s + b->vy * c; b->vx = vx;
    float v = hypotf(b->vx, b->vy), w = CL(v, 640 * H / 672.f, 900 * H / 672.f) / v; b->vx *= w; b->vy *= w; return 1;
}
static void plan(Rng *g) {
    int NS = N * SUB, f = 0, k0 = 0; float h = 1.f / FPS / SUB, T = N / (float)FPS, Tend = T - fminf(.7f, T * .06f), lag = 0, heat = 0, a0 = uni(g, 0, 2 * PI);
    Ball b = {0, -R0 * .3f, 640 * cosf(a0), 640 * sinf(a0)}; int st = 0;                          // st — номер шага физики
#define PUT(X, Y, P, H1) do { if (st % SUB == 0 && f < N) { BX[f] = X; BY[f] = Y; POS[f] = P; LAG[f] = lag; HEAT[f] = heat; RUN0[f] = k0; f++; } st++; } while (0)
    while (st < NS) {
        float t0 = st * h, left = Tend - t0, wait = k0 ? uni(g, .55f, 1.7f) : fminf(.7f, T * .08f), len = uni(g, 2.6f, 6.f); if (left < wait + 1) break;
        if (left - wait - len < 4) len = left - wait > 8 ? (left - wait) * .5f : 99;                 // последняя серия — до самого конца
        float om = 0, th = 0, L1 = lag; int n = 0; Ball c = b; static float ht[4096], ha[4096]; int nh; Rng keep = *g;
        for (int tr = 0; tr < 400; tr++) {                                                          // ищем полёт, где ранние удары не попадают в щель
            Rng q = {nxt(g)}; keep = q; c = b; L1 = lag; nh = 0; n = 0; if (k0) { float a = uni(&q, -.8f, .8f), v = 700 * H / 672.f, ca = cosf(a), sa = sinf(a), r = hypotf(b.x, b.y) + 1e-3f, ux = -b.x / r, uy = -b.y / r; c.vx = v * (ux * ca - uy * sa); c.vy = v * (ux * sa + uy * ca); keep = q; b.vx = c.vx; b.vy = c.vy; }
            for (; n < 40 * FPS * SUB; n++) { L1 *= expf(-h * 16); if (fly(&c, L1, h, &q)) { ht[nh & 4095] = t0 + n * h; ha[nh & 4095] = atan2f(c.y, c.x); nh++; if (n * h >= wait) break; } }
            om = uni(g, .25f, .75f) * (u01(g) < .5f ? -1 : 1); th = ha[nh - 1] + uni(g, -.12f, .12f); int ok = nh > 0;
            for (int i = 0; i < nh - 1 && ok; i++) if (fabsf(wrap(ha[i] - th - om * (ht[i] - ht[nh - 1]))) < .60f) ok = 0;
            if (ok) break;
        }
        for (int i = 0; i <= n && st < NS; i++) {                                                    // отскоки: тот же полёт ещё раз, теперь с записью
            lag *= expf(-h * 16); heat *= expf(-h * 5); int hit = fly(&b, lag, h, &keep); if (hit && f < N) HIT[f] = 1; PUT(b.x, b.y, (float)k0, 0);
        }
        float t1 = st * h; if (len > 90) len = Tend - t1; if (len < .4f) break;
        float rmax = uni(g, 95, 175), S = 0; int m = (int)(len / h); for (int i = 0; i < m; i++) { float u = i * h / fminf(1.3f, len * .5f); u = CL(u, 0, 1); S += rmax * (.16f + .84f * u * u * (3 - 2 * u)) * h; }
        int cnt = (int)S; if (k0 + cnt >= NR) cnt = NR - 1 - k0;
        float w1 = uni(g, .010f, .020f), w2 = uni(g, .028f, .05f), p1 = uni(g, 0, 6.28f), p2 = uni(g, 0, 6.28f), A1 = uni(g, .25f, .55f), A2 = uni(g, .06f, .14f), sl = uni(g, -.0035f, .0035f), hw = uni(g, .36f, .46f);
#define DRIFT(k) (A1 * (sinf((k) * w1 + p1) - sinf(p1)) + A2 * (sinf((k) * w2 + p2) - sinf(p2)) + sl * (k))
        for (int k = 0; k < cnt; k++) { PHI[k0 + k] = th - om * t1 + DRIFT(k) + uni(g, -.035f, .035f); HW[k0 + k] = hw * uni(g, .90f, 1.10f); OM[k0 + k] = om; }
        float s = 0, x = 0, y = 0, a = th, wb = uni(g, 3, 5);
        for (int i = 0; i < m && st < NS; i++) {                                                     // серия: шарик держится в щели, кольца рвутся всё быстрее
            float u = i * h / fminf(1.3f, len * .5f); u = CL(u, 0, 1); float r = rmax * (.16f + .84f * u * u * (3 - 2 * u)); s += r * h * cnt / S;
            lag += (r / 42 - lag) * (1 - expf(-h * 9)); heat += (1 - heat) * (1 - expf(-h * 4)); float ks = fminf(s, cnt - 1); a = th + om * (i * h) + DRIFT(ks) + .10f * sinf(i * h * wb) * u;
            float R = rad(lag - (s - floorf(s))) - RBALL * .35f; x = R * cosf(a); y = R * sinf(a); PUT(x, y, k0 + fminf(s, cnt), 0);
        }
        b.x = x; b.y = y; b.vx = -x; b.vy = -y; k0 += cnt; if (f > 0 && f < N) HIT[f] = 2;
    }
    TOTAL = k0; float v = 760 * H / 672.f, a = atan2f(b.y, b.x) + .3f; b.vx = v * cosf(a); b.vy = v * sinf(a);
    while (f < N) { lag *= expf(-h * 3); heat *= expf(-h * 1.6f); b.vy += 900 * h; b.x += b.vx * h; b.y += b.vy * h; PUT(b.x, b.y, (float)TOTAL, 0); }      // колец больше нет: шарик улетает
}
static void rings(uint64_t seed) {
    Rng g = {seed}, gv = {seed ^ 77}; R0 = H * .235f; RA = H * .0118f; RB = H * .00016f; RBALL = H * .0165f;
    BX = calloc(N + 1, 4); BY = calloc(N + 1, 4); POS = calloc(N + 1, 4); LAG = calloc(N + 1, 4); HEAT = calloc(N + 1, 4); HIT = calloc(N + 2, 1); RUN0 = calloc(N + 1, 4); plan(&g);
    float *X = malloc(sizeof(float) * W * H), *T = malloc(sizeof(float) * W * H), *RR = malloc(sizeof(float) * W * H);
    for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) {
        float dx = i + .5f - W / 2.f, dy = j + .5f - H / 2.f, r = hypotf(dx, dy); int p = j * W + i;
        RR[p] = r; T[p] = atan2f(dy, dx); X[p] = r < R0 - RA * 3 ? -99 : (-RA + sqrtf(fmaxf(0, RA * RA + 4 * RB * (r - R0)))) / (2 * RB);
    }
    const int TR = FPS > 45 ? 26 : 13; float pulse = 0, U = H / 672.f; int pb = 0; const float CK = .0016f;
    extern void flush_frame(void);
    for (int f = 0; f < N; f++) {
        float t = f / (float)FPS, view = POS[f] - LAG[f], heat = HEAT[f]; int b = (int)POS[f], left = TOTAL - b; float Rin = left > 0 ? rad(b - view) : 0; pulse *= expf(-7.f / FPS); if (HIT[f]) pulse = fmaxf(pulse, HIT[f] == 2 ? 1 : .4f);
        V3 base = pal(b * CK), cin = mixv(base, HOT, .30f + .70f * heat), gl = pal(b * CK + .06f); int m = b - pb; if (m > 6) m = 6;
        for (int q = 0; q < m; q++) { int k = b - 1 - q; float rr = rad(k - view + .5f); for (int i = 0; i < 5; i++) {      // осколки выбитых колец
            float a = uni(&gv, 0, 2 * PI); if (fabsf(wrap(a - PHI[k] - OM[k] * t)) < HW[k]) continue; float v = uni(&gv, 30, 210) * U * (u01(&gv) < .6f ? -1 : .7f); spark(W / 2.f + rr * cosf(a), H / 2.f + rr * sinf(a), v * cosf(a), v * sinf(a), uni(&gv, .18f, .55f), mixv(base, HOT, uni(&gv, .1f, .7f))); } }
        pb = b; if (HIT[f]) { float th = atan2f(BY[f], BX[f]); int c = left <= 0 ? 260 : HIT[f] == 2 ? 60 : 12; for (int i = 0; i < c; i++) { float an = left <= 0 ? uni(&gv, 0, 6.28f) : th + PI + uni(&gv, -1.1f, 1.1f), sp = uni(&gv, 60, left <= 0 ? 520 : 300) * U; spark(W / 2.f + BX[f], H / 2.f + BY[f], sp * cosf(an), sp * sinf(an), uni(&gv, .2f, left <= 0 ? .8f : .5f), mixv(base, HOT, .6f)); } }
#pragma omp parallel for schedule(static)
        for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) {
            int p = j * W + i; float r = RR[p], *d = D + p * 3, vg = 1 - .36f * CL((r - H * .5f) / (W * .42f), 0, 1);
            float in = r < Rin ? .09f + .20f * heat + .12f * pulse : 0, e = in * expf(-(Rin - r) / (58.f * U)), o = r >= Rin ? (.07f + .34f * heat + .16f * pulse) * expf(-(r - Rin) / (46.f * U)) : 0;
            d[0] = BG.r + gl.r * (e + o); d[1] = BG.g + gl.g * (e + o); d[2] = BG.b + gl.b * (e + o);
            if (X[p] < -90) continue;
            int n = (int)rintf(X[p] + view); if (n < b) n = b; if (n >= TOTAL) continue;
            float x = n - view, R = rad(x), a = (fabsf(wrap(T[p] - PHI[n] - OM[n] * t)) - HW[n]) * R, dd = a >= 0 ? fabsf(r - R) : hypotf(r - R, a), kk = n - b, hw = (1.20f + .034f * kk + (n == b ? .75f + .5f * heat : 0)) * U, mm = CL(hw + .5f - dd, 0, 1);
            if (mm <= 0) continue;
            V3 c = n == b ? cin : pal(n * CK); float br = n == b ? 1.15f + .75f * heat : (.50f + .40f * CL(kk / 26.f, 0, 1)) * (1 + .35f * heat * expf(-kk / 9.f)); br *= vg;
            d[0] += (c.r * br - d[0]) * mm; d[1] += (c.g * br - d[1]) * mm; d[2] += (c.b * br - d[2]) * mm;
        }
        int run = b - RUN0[f], up = run > 4 && heat > .25f;
        number(left < 0 ? 0 : left, W / 2.f, H / 2.f - (up ? H * .012f : 0), H * (left > 9999 ? .078f : left > 999 ? .096f : .118f) * (1 + .10f * pulse), mixv(HOT, base, .10f), .95f, 0);
        if (up) number(run, W / 2.f, H / 2.f + H * .088f, H * .050f, mixv(base, HOT, .35f), .95f * CL((heat - .25f) * 4, 0, 1), 1);
        V3 cb = pal(t * .07f + .5f); float px = W / 2.f + BX[f], py = H / 2.f + BY[f];
        for (int i = TR; i; i--) { int q = f - i; if (q < 0) continue; float x0 = W / 2.f + BX[q], y0 = H / 2.f + BY[q], x1 = W / 2.f + BX[q + 1], y1 = H / 2.f + BY[q + 1]; for (int k = 0; k < 4; k++) { float u = k / 4.f, a = 1 - (i - u) / (TR + 1); blob(x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, RBALL * (.2f + .45f * a), cb, .17f * a * a); } }
        sparks(1.f / FPS, 220 * U);
        blob(px, py, RBALL * 1.6f, cb, .6f + .3f * heat); disc(px, py, RBALL, mixv(cb, HOT, .72f), 1);
        flush_frame();
    }
    free(X); free(T); free(RR);
}

// ---------- 1. Дуги ----------
static void arcs(uint64_t seed) {
    Rng g = {seed}; enum { M = 15 }; float CX = W / 2.f, CY = H - 34, rmin = H * .13f, rmax = fminf(W * .485f, H * .915f), R[M], w[M], gl[M] = {0}, last[M]; int base = 34 + (int)(u01(&g) * 8);
    float cyc = uni(&g, 84, 100), pc = u01(&g), t0 = uni(&g, 1.5f, 5);
    for (int i = 0; i < M; i++) { R[i] = rmin + (rmax - rmin) * i / (M - 1.f); w[i] = (base + (M - 1 - i)) / cyc; last[i] = floorf(t0 * w[i]); }
    float *RR = malloc(sizeof(float) * W * H), *T = malloc(sizeof(float) * W * H);
    for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) { float dx = i + .5f - CX, dy = CY - j - .5f; RR[j * W + i] = hypotf(dx, dy); T[j * W + i] = atan2f(dy, dx); }
    extern void flush_frame(void);
    float gap = (rmax - rmin) / (M - 1.f);
    for (int f = 0; f < N; f++) {
        float t = t0 + f / (float)FPS, th[M], dir[M]; V3 C[M]; float amb = 0;
        for (int i = 0; i < M; i++) {
            float u = t * w[i], fl = floorf(u), fr = u - fl, e = fr; int odd = ((int)fl) & 1;
            if (fl != last[i]) { last[i] = fl; gl[i] = 1; float ex = odd ? CX - R[i] : CX + R[i]; V3 c = pal(pc + i / (float)M * .8f); for (int k = 0; k < 14; k++) { float a = uni(&g, .15f, PI - .15f), v = uni(&g, 50, 240); spark(ex, CY, v * cosf(a), -v * sinf(a), uni(&g, .25f, .6f), mixv(c, HOT, .4f)); } }
            th[i] = odd ? PI * (1 - e) : PI * e; dir[i] = odd ? -1 : 1; gl[i] *= expf(-3.1f / FPS); amb += gl[i]; C[i] = pal(pc + i / (float)M * .8f);
        }
        amb = CL(amb * .05f, 0, .3f); V3 ga = pal(pc + .4f);
#pragma omp parallel for schedule(static)
        for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) {
            int p = j * W + i; float r = RR[p], *d = D + p * 3, b = (.05f + amb) * expf(-r / (H * .55f));
            d[0] = BG.r + ga.r * b; d[1] = BG.g + ga.g * b; d[2] = BG.b + ga.b * b;
            if (j + .5f > CY) continue;
            int k = (int)rintf((r - rmin) / gap); if (k < 0 || k >= M) continue;
            float dd = fabsf(r - R[k]), back = (th[k] - T[p]) * dir[k], tr = back > 0 ? expf(-back / .42f) : 0;      // след за точкой
            float ln = CL(1.7f + .5f - dd, 0, 1) * (.26f + .85f * gl[k]), tl = CL(2.f + 4.6f * tr - dd, 0, 1) * tr * .95f, hz = expf(-dd * dd / 90.f) * (.34f * tr + .30f * gl[k]);
            float m = ln + tl + hz; V3 c = mixv(C[k], HOT, .45f * tr * tr);
            d[0] += c.r * m; d[1] += c.g * m; d[2] += c.b * m;
        }
        for (int i = (int)(CX - rmax - 14); i < CX + rmax + 14; i++) if (i >= 0 && i < W) for (int j = 0; j < 3; j++) over(i, (int)CY + j, HOT, .34f + .5f * amb);
        for (int i = 0; i < M; i++) { float x = CX + R[i] * cosf(th[i]), y = CY - R[i] * sinf(th[i]); blob(x, y, 15, C[i], .55f); disc(x, y, 9.5f, mixv(C[i], HOT, .70f), 1); }
        sparks(1.f / FPS, 420);
        flush_frame();
    }
    free(RR); free(T);
}

// ---------- 2. Шарики ----------
#define NB 1100
static void balls(uint64_t seed) {
    Rng g = {seed}; static float x[NB], y[NB], px[NB], py[NB], r[NB]; static V3 col[NB]; float pc = u01(&g), k = H / 672.f; int n = 0; const float CS = 30 * k; int GW = (int)(W / CS) + 2, GH = (int)(H / CS) + 2;
    int *head = malloc(sizeof(int) * GW * GH), nx[NB]; float area = 0;
    for (float yy = H - 14 * k; n < NB && area < W * (float)H * .50f; yy -= 25 * k) for (float xx = 16 * k + ((int)(yy / (25 * k)) & 1) * 12 * k; xx < W - 14 * k && n < NB; xx += 27 * k) {
        r[n] = uni(&g, 9.5f, 14.f) * k; x[n] = px[n] = xx + uni(&g, -1, 1); y[n] = py[n] = yy; col[n] = pal(pc + .62f * xx / W + uni(&g, -.02f, .02f)); area += PI * r[n] * r[n] * 1.12f; n++;
    }
    float a = 0, om = 0, phase = uni(&g, 0, 6.28f), sg = u01(&g) < .5f ? -1 : 1; enum { SS = 10 }; float h = 1.f / FPS / SS;
    extern void flush_frame(void);
    for (int f = 0; f < N; f++) {
        float t = f / (float)FPS; om = sg * (.34f + .30f * sinf(t * .23f + phase));                                 // «низ» плавно поворачивается, иногда почти замирает
        if (t < 1.2f) om *= t / 1.2f;
        for (int s = 0; s < SS; s++) {
            a += om * h; float gx = sinf(a) * 1500 * k, gy = cosf(a) * 1500 * k;
            for (int i = 0; i < n; i++) { float vx = (x[i] - px[i]) * .9994f, vy = (y[i] - py[i]) * .9994f, lim = 7 * k; vx = CL(vx, -lim, lim); vy = CL(vy, -lim, lim); px[i] = x[i]; py[i] = y[i]; x[i] += vx + gx * h * h; y[i] += vy + gy * h * h; }
            memset(head, -1, sizeof(int) * GW * GH);
            for (int i = 0; i < n; i++) { int c = CL((int)(y[i] / CS), 0, GH - 1) * GW + CL((int)(x[i] / CS), 0, GW - 1); nx[i] = head[c]; head[c] = i; }
            for (int it = 0; it < 2; it++) for (int i = 0; i < n; i++) {
                int cx = CL((int)(x[i] / CS), 0, GW - 1), cy = CL((int)(y[i] / CS), 0, GH - 1);
                for (int q = cy ? cy - 1 : 0; q <= cy + 1 && q < GH; q++) for (int c = cx ? cx - 1 : 0; c <= cx + 1 && c < GW; c++) for (int j = head[q * GW + c]; j >= 0; j = nx[j]) if (j > i) {
                    float dx = x[j] - x[i], dy = y[j] - y[i], m = r[i] + r[j], d2 = dx * dx + dy * dy; if (d2 >= m * m || d2 < 1e-6f) continue;
                    float d = sqrtf(d2), z = (m - d) / d * .46f; dx *= z; dy *= z; x[i] -= dx; y[i] -= dy; x[j] += dx; y[j] += dy;
                }
                x[i] = CL(x[i], r[i], W - r[i]); y[i] = CL(y[i], r[i], H - r[i]);
            }
        }
        float lx = -sinf(a) * .45f - .25f, ly = -cosf(a) * .45f - .35f;
#pragma omp parallel for schedule(static)
        for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) { float *d = D + (j * W + i) * 3, v = 1.25f - .55f * hypotf((i - W * .5f) / W, (j - H * .5f) / H); d[0] = BG.r * v + .012f; d[1] = BG.g * v + .012f; d[2] = BG.b * v + .02f; }
#pragma omp parallel for schedule(dynamic, 32)
        for (int b = 0; b < 8; b++) {                                          // полосами по высоте: два потока не пишут в один ряд
            int ya = H * b / 8, yb = H * (b + 1) / 8;
            for (int i = 0; i < n; i++) {
                int R = (int)r[i] + 2, x0 = CL((int)x[i] - R, 0, W), x1 = CL((int)x[i] + R + 1, 0, W), y0 = CL((int)y[i] - R, ya, yb), y1 = CL((int)y[i] + R + 1, ya, yb);
                for (int j = y0; j < y1; j++) for (int q = x0; q < x1; q++) {
                    float dx = (q + .5f - x[i]) / r[i], dy = (j + .5f - y[i]) / r[i], d2 = dx * dx + dy * dy, al = CL((1 - sqrtf(d2)) * r[i] + .5f, 0, 1); if (al <= 0) continue;
                    float z = sqrtf(fmaxf(0, 1 - d2)), li = CL(dx * lx + dy * ly + z * .80f, 0, 1), hx = dx - lx * .62f, hy = dy - ly * .62f, sp = expf(-(hx * hx + hy * hy) * 15), sh = .34f + .82f * li;
                    float *d = D + (j * W + q) * 3, cr = col[i].r * sh + sp * .60f, cg = col[i].g * sh + sp * .60f, cb = col[i].b * sh + sp * .60f;
                    d[0] += (cr - d[0]) * al; d[1] += (cg - d[1]) * al; d[2] += (cb - d[2]) * al;
                }
            }
        }
        flush_frame();
    }
    free(head);
}

// ---------- вывод: свечение, мягкий предел яркости, дизеринг ----------
void flush_frame(void) {
    static float *B, *C2; static uint8_t *O; static uint32_t fr; const int q = 4; int w = W / q, h = H / q, k = 5; if (!B) { B = malloc(sizeof(float) * w * h * 3); C2 = malloc(sizeof(float) * w * h * 3); O = malloc(W * H * 3); }
#pragma omp parallel for schedule(static)
    for (int j = 0; j < h; j++) for (int i = 0; i < w; i++) for (int c = 0; c < 3; c++) { float s = 0; for (int b = 0; b < q; b++) for (int a = 0; a < q; a++) s += fmaxf(0, D[((j * q + b) * W + i * q + a) * 3 + c] - .42f); B[(j * w + i) * 3 + c] = s / (q * q); }
    for (int ps = 0; ps < 2; ps++) {
#pragma omp parallel for schedule(static)
        for (int j = 0; j < h; j++) for (int c = 0; c < 3; c++) { float s = 0; for (int i = -k; i <= k; i++) s += B[(j * w + CL(i, 0, w - 1)) * 3 + c]; for (int i = 0; i < w; i++) { C2[(j * w + i) * 3 + c] = s / (2 * k + 1); s += B[(j * w + CL(i + k + 1, 0, w - 1)) * 3 + c] - B[(j * w + CL(i - k, 0, w - 1)) * 3 + c]; } }
#pragma omp parallel for schedule(static)
        for (int i = 0; i < w; i++) for (int c = 0; c < 3; c++) { float s = 0; for (int j = -k; j <= k; j++) s += C2[(CL(j, 0, h - 1) * w + i) * 3 + c]; for (int j = 0; j < h; j++) { B[(j * w + i) * 3 + c] = s / (2 * k + 1); s += C2[(CL(j + k + 1, 0, h - 1) * w + i) * 3 + c] - C2[(CL(j - k, 0, h - 1) * w + i) * 3 + c]; } }
    }
    fr++;
#pragma omp parallel for schedule(static)
    for (int j = 0; j < H; j++) {
        uint32_t z = ((j * 2654435761u) ^ (fr * 40503u)) | 1; float fy = (j + .5f) / q - .5f; int y0 = CL((int)floorf(fy), 0, h - 1), y1 = CL(y0 + 1, 0, h - 1); fy = CL(fy - y0, 0, 1);
        for (int i = 0; i < W; i++) {
            float fx = (i + .5f) / q - .5f; int x0 = CL((int)floorf(fx), 0, w - 1), x1 = CL(x0 + 1, 0, w - 1); fx = CL(fx - x0, 0, 1); z ^= z << 13; z ^= z >> 17; z ^= z << 5; float di = (z & 255) / 255.f;
            for (int c = 0; c < 3; c++) {
                float b = (B[(y0 * w + x0) * 3 + c] * (1 - fx) + B[(y0 * w + x1) * 3 + c] * fx) * (1 - fy) + (B[(y1 * w + x0) * 3 + c] * (1 - fx) + B[(y1 * w + x1) * 3 + c] * fx) * fy;
                float v = D[(j * W + i) * 3 + c] + b * .75f; v = v < .8f ? v : .8f + .2f * (1 - expf(-(v - .8f) / .2f)); O[(j * W + i) * 3 + c] = (uint8_t)CL(v * 255 + di, 0, 255);
            }
        }
    }
    if (fwrite(O, 1, W * H * 3, stdout) != (size_t)(W * H * 3)) exit(3);
}

int main(int ac, char **av) {
    if (ac < 7) { fprintf(stderr, "strip вид ширина высота кадров_в_секунду секунд зерно [digits.pgm]\n"); return 2; }
    int kind = atoi(av[1]); W = atoi(av[2]); H = atoi(av[3]); FPS = atoi(av[4]); N = (int)ceil(atof(av[5]) * FPS); uint64_t seed = strtoull(av[6], 0, 10);
    if (ac > 7) { FILE *f = fopen(av[7], "rb"); if (f && fscanf(f, "P5 %d %d 255", &DGW, &DGH) == 2) { fgetc(f); DG = malloc(DGW * DGH); if (fread(DG, 1, DGW * DGH, f) != (size_t)(DGW * DGH)) DG = 0; } if (f) fclose(f); }
    D = malloc(sizeof(float) * W * H * 3); Rng g = {seed * 31 + 7}; palette((int)(nxt(&g) % 6));
    if (kind == 1) arcs(seed * 7919 + 13); else if (kind == 2) balls(seed * 7919 + 13); else rings(seed * 7919 + 13);
    return 0;
}
