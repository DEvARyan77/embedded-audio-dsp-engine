function out = snr_eval(signal, noise)
ps = mean(signal.^2);
pn = mean(noise.^2);

out = 10*log10(ps/pn);

fprintf('SNR = %.2f dB\n', out);
end