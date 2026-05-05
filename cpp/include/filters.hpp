#pragma once

#include "fixed_point.hpp"
#include <array>
#include <cstddef>

namespace dsp {

class FIR64
{
public:
    FIR64();

    void reset();

    q15_t process(q15_t x);

private:
    static constexpr std::size_t NTAPS = 64;

    std::array<q15_t, NTAPS> coeffs_;
    std::array<q15_t, NTAPS> delay_;

    std::size_t head_;
};

}