import numpy as np
from scipy.stats import pearsonr
from scipy.signal import detrend

def load_data(file_path):
    with open(file_path, 'r') as f:
        data = [float(line.strip()) for line in f if line.strip()]
    return np.array(data)

# Load data
#x_data = load_data('X00.txt')
#pn_data = load_data('PN.txt')
x_data = load_data('EyAI.txt')
pn_data = load_data('PF0911.txt')

# Align lengths
min_len = min(len(x_data), len(pn_data))
x_sync = x_data[:min_len]
pn_sync = pn_data[:min_len]

# Raw correlation
raw_corr, raw_p = pearsonr(x_sync, pn_sync)

# Detrend data
x_detrended = detrend(x_sync)
pn_detrended = detrend(pn_sync)

# Detrended correlation
detrended_corr, detrended_p = pearsonr(x_detrended, pn_detrended)

print 'Sample size: ',min_len
print 'Raw Pearson Correlation: ',raw_corr, 'p-value: ',raw_p
print 'Detrended Pearson Correlation: ',detrended_corr, 'p-value: ',detrended_p

