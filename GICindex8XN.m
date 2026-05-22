%data = fopen('CTSH061012_151012.txt'); %GICIndex
data = fopen('XN.txt'); %GICyIndex
%data = fopen('CTSHN.txt'); %GICxIndex
%A = textscan(data,'%5.2f','Delimiter','\n');
%A = textscan(data,'%f%*[^\n]');
N = 4320;
A = zeros(N,1);
%size(A)
i=1;
%while ~feof(data)
for i=1:N
   tLine = fgetl(data);
    % Process line here (and don't generate an error)
   X = str2double(tLine);
%   if X>10000
   %if X ~= NaN
   if X==0
      disp(i)
   end
   A(i)= X;
 %  else
  %    A(i) = A(i-1);
   %end
   %i=i+1;
 end
%A = textscan(data,'%f8.2');
fclose(data);
%size(A)

Fs = 1/60              % Sampling frequency                    
T = 1/Fs               % Sampling period       
L = 4320;             % Length of signal
%L = 1440;             % Length of signal
t = (0:L-1)*T;         % Time vector
%disp('T = ')
%disp(T)

%S = 0.8 + 0.7*sin(2*pi*50*t) %+ sin(2*pi*120*t);
S = 0.7*sin(2*pi*5*t) + sin(2*pi*12*t);
%S = A
S = A(1:L);
fprintf('S, t:\n');
disp(size(S))
disp(size(t))
plot(t,S)
title('Signal')
xlabel('t (s)')
ylabel('X(t)')

Y = fft(S);
Y1 = fftshift(Y);
%L1 = 100;
figure;
%plot(1000*t,X)
%plot(Fs/L*(0:L-1),abs(Y),'LineWidth',3)
plot(Fs/L*(-L/2:L/2-1),abs(Y1),'LineWidth',3)
title('Complex Magnitude of fft Spectrum')
xlabel('f (Hz)')
ylabel('|fft(X)|')

%Fs = 1/60             % Sampling frequency                    
%T = 1/Fs              % Sampling period       
%L = 12960;            % Length of signal

%N = Fs;
N = L
fn = 0.0083
%omega = 2*pi/T = 2*pi*Fs = n*2*pi/NT = n*2*pi/(L/Fs)

Z = zeros(N,1);

size(Fs/L*(-L/2:L/2-1))
size(Z)
%ff = (0:Fs-1)*T;
%ff = (0:N-1)/(N*T);
ff = (-N/2:N/2-1)/(N*T);
size(ff)

%for n = -N/2:N/2-1
for n = 0:N-1
    %delt*delf = 1/N
    f = (-N/2+n)/(L*T);
    %f = n/(L*T);
    Z(n+1) = sqrt(f/fn)*exp(j*pi/4);
end
ZZ = fftshift(Z);
figure;
plot(ff,abs(Z),'LineWidth',1)
title('Z Spectrum')
xlabel('f (Hz)')
ylabel('|Z|')

%Z2 = Y.'*Z;
Z2 = Y.*Z;
%Z2 = conv(Y,Z);

Z3 = fftshift(Z2);
figure;
plot(Fs/L*(-L/2:L/2-1),abs(Z3),'LineWidth',3)
%plot(Fs/L*(0:L-1),abs(Z3),'LineWidth',3)
title('Z3 Spectrum')
xlabel('f (Hz)')
ylabel('|Z|')
size(Z2)
X1 = ifft (Y);
X2 = ifft (Z2);

figure;
plot(t,abs(X2))
%plot(t,real(X2))
%axis([0 86400 -8.025 -8.026])
%hold on
%plot(t,X1)
%plot(f,P1,'LineWidth',3) 
title('IFFT S(t)')
xlabel('t (s)')
ylabel('X1(t)')

%csvwrite('pi4CTSHN.csv',abs(X2)) %GICxIndex
csvwrite('pi4YN.csv',abs(X2)) %GICyIndex