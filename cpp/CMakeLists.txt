cmake_minimum_required(VERSION 3.15)

project(EmbeddedAudioDSP)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include_directories(include)

add_executable(
    embedded_dsp

    src/main.cpp
    src/fixed_point.cpp
    src/filters.cpp
    src/dsp_engine.cpp
)