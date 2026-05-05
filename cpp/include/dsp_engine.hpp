#pragma once

#include "fixed_point.hpp"
#include "filters.hpp"
#include <cstdint>

namespace dsp {

class DSPEngine
{
public:
    DSPEngine();

    void reset();

    q15_t process_sample(q15_t x);

private:
    FIR64 fir_;

    q15_t prev_input_;

    // AGC coefficient in Q15
    // ~0.8 gain
    q15_t agc_gain_;
};

}