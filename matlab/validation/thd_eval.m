function ratio = thd_eval(x, fs, f0)

X = abs(fft(x));
N = length(x);

f = (0:N-1)*(fs/N);

[~, idx] = min(abs(f-f0));
fund = X(idx);

harm = 0;

for k = 2:5
    fk = k*f0;

    [~, i] = min(abs(f-fk));
    harm = harm + X(i)^2;
end

ratio = sqrt(harm)/fund;

fprintf('THD = %.6f\n', ratio);
end