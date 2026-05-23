data = fopen('PE.txt'); 
N = 4560;
A = zeros(N,1);
%size(A)
i=1;
%while ~feof(data)
for i=1:N
   tLine = fgetl(data);
    % Process line here (and don't generate an error)
   X = str2double(tLine);
%   if X>10000
   if X ~= NaN
    %if X==0
     % disp(i)
    A(i)= X;
   end
end

data1 = fopen('X0.txt');

N = 4320;
B = zeros(N,1);
%size(A)
i=1;
%while ~feof(data)
for i=1:N
   tLine = fgetl(data1);
    % Process line here (and don't generate an error)
   X = str2double(tLine);
%   if X>10000
   if X ~= NaN
    %if X==0
     % disp(i)
    B(i)= X;
   end
end

[c,lags] = xcorr(A,B);
stem(lags,c)  
