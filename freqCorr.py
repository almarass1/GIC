import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import coherence

# Load the data
ctsh = pd.read_csv('CTSH0911.txt', header=None)[0].values
pf = pd.read_csv('PF0911.txt', header=None)[0].values

# Sampling frequency
fs = 1/60.0  # 1/60 Hz (one sample per minute)

# Compute coherence
# nperseg affects the frequency resolution. Given ~4320 points, a nperseg of 512 or 1024 is reasonable.
f, Cxy = coherence(ctsh, pf, fs=fs, nperseg=512)

# Plotting the coherence
plt.figure(figsize=(10, 5))
plt.plot(f, Cxy)
plt.title('Magnitude Squared Coherence between CTSH and PF (fs = 1/60 Hz)')
plt.xlabel('Frequency [Hz]')
plt.ylabel('Coherence')
plt.grid(True, which='both')

# Annotate peaks
peak_idx = np.argmax(Cxy)
plt.annotate('Peak: {Cxy[peak_idx]:.3f} @ {f[peak_idx]:.2e} Hz', 
             xy=(f[peak_idx], Cxy[peak_idx]), 
             xytext=(f[peak_idx], Cxy[peak_idx] + 0.1),
             arrowprops=dict(facecolor='black', shrink=0.05))

plt.tight_layout()
plt.savefig('coherence_plot_fixed_fs.png')

# Calculate statistics
mean_coherence = np.mean(Cxy)
max_coherence = Cxy[peak_idx]
peak_freq = f[peak_idx]
# Period in minutes
peak_period_min = (1/peak_freq) / 60 if peak_freq > 0 else np.inf

print "Mean Coherence: ",mean_coherence
print "Max Coherence: ",max_coherence
print "Peak Frequency: ",peak_freq, "Hz"
print "Peak Period: ",peak_period_min, "minutes"
