#include "../include/fixed_point.hpp"

#include <cmath>

namespace dsp {

static inline float clampf(float x, float lo, float hi)
{
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

q15_t float_to_q15(float x)
{
    x = clampf(
        x,
        -1.0f,
        0.999969f
    );

    return static_cast<q15_t>(
        std::round(x * 32768.0f)
    );
}

float q15_to_float(q15_t x)
{
    return static_cast<float>(x) / 32768.0f;
}

static inline q15_t saturate(q31_t x)
{
    if (x > Q15_MAX) return Q15_MAX;
    if (x < Q15_MIN) return Q15_MIN;
    return static_cast<q15_t>(x);
}

q15_t sat_add(q15_t a, q15_t b)
{
    q31_t tmp =
        static_cast<q31_t>(a) +
        static_cast<q31_t>(b);

    return saturate(tmp);
}

q15_t sat_sub(q15_t a, q15_t b)
{
    q31_t tmp =
        static_cast<q31_t>(a) -
        static_cast<q31_t>(b);

    return saturate(tmp);
}

q15_t sat_mul(q15_t a, q15_t b)
{
    q31_t prod =
        static_cast<q31_t>(a) *
        static_cast<q31_t>(b);

    prod >>= 15;

    return saturate(prod);
}

}