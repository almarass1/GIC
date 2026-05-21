import pandas as pd
import numpy as np
from sklearn.feature_selection import mutual_info_regression

# Load the data
ctsh_data = pd.read_csv('CTSH0911.txt', header=None, names=['value'])
pf_data = pd.read_csv('PF0911.txt', header=None, names=['value'])

# Check heads and shapes
print"CTSH Head:"
print ctsh_data.head()
print "\nPF Head:"
print(pf_data.head())

print "\nCTSH shape: ", ctsh_data.shape
print "PF shape:", pf_data.shape

from sklearn.feature_selection import mutual_info_regression

# Reshape data
X = ctsh_data['value'].values.reshape(-1, 1)
y = pf_data['value'].values

# Compute mutual information
mi_estimate = mutual_info_regression(X, y, random_state=42)[0]

print "Mutual Information:", mi_estimate

# Check for NaNs
print "CTSH NaNs:", ctsh_data.isna().sum().sum()
print "PF NaNs:", pf_data.isna().sum().sum()

# Describe the data
print "\nCTSH description:"
print ctsh_data.describe()

print "\nPF description:"
print pf_data.describe()
