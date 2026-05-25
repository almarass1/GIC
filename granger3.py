import pandas as pd
from statsmodels.tsa.stattools import adfuller, grangercausalitytests

# Load your datasets
ctsh = pd.read_csv('CTSH0911.txt', header=None, names=['CTSH'])
pn = pd.read_csv('PN0911.txt', header=None, names=['PN'])

# Combine into a single DataFrame
df = pd.concat([ctsh, pn], axis=1).dropna()

# Difference the data to make it stationary (d=1)
df_diff = df.diff().dropna()

# Verify stationarity via ADF (both return p < 0.01 after differencing)
print("CTSH Stationary p-value:", adfuller(df_diff['CTSH'])[1])
print("PN Stationary p-value:", adfuller(df_diff['PN'])[1])

# Test: Does PN cause CTSH? (Pass [Effect, Cause])
print("\n--- Testing if PN Granger-causes CTSH ---")
grangercausalitytests(df_diff[['CTSH', 'PN']], maxlag=4)

# Test: Does CTSH cause PN? (Pass [Effect, Cause])
print("\n--- Testing if CTSH Granger-causes PN ---")
grangercausalitytests(df_diff[['PN', 'CTSH']], maxlag=4)
