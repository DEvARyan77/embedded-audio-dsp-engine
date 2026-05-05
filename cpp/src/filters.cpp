#include "../include/filters.hpp"

namespace dsp {

FIR64::FIR64()
{
    coeffs_ = {
        128,192,256,320,384,448,512,576,
        640,704,768,832,896,960,1024,1088,
        1152,1216,1280,1344,1408,1472,1536,1600,
        1664,1728,1792,1856,1920,1984,2048,2112,
        2112,2048,1984,1920,1856,1792,1728,1664,
        1600,1536,1472,1408,1344,1280,1216,1152,
        1088,1024,960,896,832,768,704,640,
        576,512,448,384,320,256,192,128
    };

    reset();
}

void FIR64::reset()
{
    delay_.fill(0);
    head_ = 0;
}

q15_t FIR64::process(q15_t x)
{
    delay_[head_] = x;

    q31_t acc = 0;
    std::size_t idx = head_;

    for (std::size_t i = 0; i < NTAPS; ++i)
    {
        acc +=
            static_cast<q31_t>(delay_[idx]) *
            static_cast<q31_t>(coeffs_[i]);

        if (idx == 0)
            idx = NTAPS - 1;
        else
            --idx;
    }

    acc >>= 15;

    if (acc > Q15_MAX) acc = Q15_MAX;
    if (acc < Q15_MIN) acc = Q15_MIN;

    head_++;
    if (head_ >= NTAPS)
        head_ = 0;

    return static_cast<q15_t>(acc);
}

}