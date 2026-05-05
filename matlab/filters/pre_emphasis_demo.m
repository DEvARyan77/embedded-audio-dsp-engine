function y = pre_emphasis_demo(x)
alpha = 0.97;

y = filter( ...
    [1 -alpha], ...
    1, ...
    x);

figure;
plot(y);
grid on;

title('Pre Emphasis Output');
end