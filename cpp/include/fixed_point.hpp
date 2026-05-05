#pragma once

#include <cstdint>

namespace dsp {

using q15_t = int16_t;
using q31_t = int32_t;

constexpr q15_t Q15_MAX = 32767;
constexpr q15_t Q15_MIN = -32768;

q15_t float_to_q15(float x);
float q15_to_float(q15_t x);

q15_t sat_add(q15_t a, q15_t b);
q15_t sat_sub(q15_t a, q15_t b);
q15_t sat_mul(q15_t a, q15_t b);

}