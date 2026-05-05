#include "../include/dsp_engine.hpp"
#include "../include/fixed_point.hpp"

#include <cmath>
#include <fstream>
#include <iostream>
#include <vector>

using namespace dsp;

int main()
{
    constexpr int N = 48000;
    constexpr float fs = 48000.0f;
    constexpr float f = 1000.0f;

    std::vector<float> input(N);
    std::vector<float> output(N);

    DSPEngine engine;

    // Generate noisy sine wave
    for (int n = 0; n < N; ++n)
    {
        float t = n / fs;

        float clean =
            0.6f * std::sin(
                2.0f * 3.1415926535f * f * t
            );

        float noise =
            0.08f * std::sin(
                2.0f * 3.1415926535f * 8000.0f * t
            );

        input[n] = clean + noise;
    }

    // Process sample-by-sample
    for (int n = 0; n < N; ++n)
    {
        q15_t q = float_to_q15(input[n]);

        q15_t y = engine.process_sample(q);

        output[n] = q15_to_float(y);
    }

    // Save CSV for plotting
    std::ofstream file("dsp_output.csv");
    file << "input,output\n";

    for (int i = 0; i < N; ++i)
    {
        file
            << input[i]
            << ","
            << output[i]
            << "\n";
    }

    file.close();

    std::cout << "DSP run complete\n";
    std::cout << "Generated: dsp_output.csv\n";

    return 0;
}