#include "../include/dsp_engine.hpp"

namespace dsp {

DSPEngine::DSPEngine()
{
    reset();
}

void DSPEngine::reset()
{
    fir_.reset();
    prev_input_ = 0;
    agc_gain_ = 26214; // 0.8 in Q15
}

q15_t DSPEngine::process_sample(q15_t x)
{
    // --------------------------------
    // Pre-emphasis:
    // y[n] = x[n] - 0.95*x[n-1]
    // --------------------------------
    constexpr q15_t alpha = 31130; // 0.95 Q15

    q15_t emphasized =
        sat_sub(
            x,
            sat_mul(alpha, prev_input_)
        );

    prev_input_ = x;

    // --------------------------------
    // FIR smoothing
    // --------------------------------
    q15_t filtered = fir_.process(emphasized);

    // --------------------------------
    // Light AGC
    // --------------------------------
    q15_t out = sat_mul(filtered, agc_gain_);

    return out;
}

}