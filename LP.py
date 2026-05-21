import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt

# 1. Load your data from X0.txt
# Assuming X0.txt contains one value per line
data = np.loadtxt('X0.txt')

# 2. Define Filter Parameters
#fs = 1.0       # Sampling frequency (1 Hz)
fs = 1.0/60       # Sampling frequency (1/60 Hz)
fc = 0.001     # Cutoff frequency (8 mHz = 0.008 Hz)
order = 2     # Filter order (2nd order is common for smooth transitions)

# 3. Design the Butterworth Lowpass Filter
# Wn is the normalized cutoff frequency: fc / (fs / 2)
nyquist = 0.5 * fs
Wn = fc / nyquist
b, a = butter(order, Wn, btype='low')

# 4. Apply the Filter
# filtfilt applies the filter forward and backward to ensure zero phase shift
filtered_data = filtfilt(b, a, data)

# 5. Plotting the Results
time = np.arange(len(data))
plt.figure(figsize=(12, 6))
plt.plot(time, data, label='Original Signal (1 Hz)', alpha=0.5, color='blue')
plt.plot(time, filtered_data, label='Lowpass Filtered (8 mHz)', linewidth=2, color='orange')
plt.title('Time Series Filtering: Original vs. 8 mHz Lowpass')
plt.xlabel('Time (seconds)')
plt.ylabel('Value')
plt.legend()
plt.grid(True)
plt.show()

# 6. Save the results to X1.txt if needed
np.savetxt('X1.txt', filtered_data)
