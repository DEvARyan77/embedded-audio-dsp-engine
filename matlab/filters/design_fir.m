function h = design_fir()
N = 64;
fc = 0.12;

h = fir1(N-1, fc);

figure;
freqz(h,1,1024);

title('64 Tap FIR');
end