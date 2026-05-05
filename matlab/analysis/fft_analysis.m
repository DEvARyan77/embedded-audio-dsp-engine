function fft_analysis(x, fs)
N = length(x);

X = fft(x);

f = (0:N-1)*(fs/N);

mag = abs(X);

figure;
plot(f(1:floor(N/2)), mag(1:floor(N/2)));
grid on;

xlabel('Frequency (Hz)');
ylabel('Magnitude');
title('FFT Analysis');
end