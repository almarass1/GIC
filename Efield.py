import numpy as np
import pandas as pd

def compute_efield(file_x, file_y, rho=36.3, fs=1.0/60.0):
    # Load Magnetic Field Data
    hx = np.loadtxt(file_x)
    hy = np.loadtxt(file_y)
    
    # Constants
    mu0 = 4 * np.pi * 1e-7
    n = min(len(hx), len(hy))
    sampling_period = 1.0/float(fs)
    
    # FFT and Frequencies
    Hx_w = np.fft.fft(hx[:n] - np.mean(hx[:n]))
    Hy_w = np.fft.fft(hy[:n] - np.mean(hy[:n]))
    freqs = np.fft.fftfreq(n, d=sampling_period)
    omega = 2 * np.pi * freqs
    
    # Transfer function Z = sqrt(i * omega * mu0 * rho)
    # Factor 1e-3 converts nT to T and keeps results in mV/km
    z_factor = np.sqrt(np.abs(omega) * rho / mu0) * np.exp(1j * np.pi / 4 * np.sign(omega))
    
    # Apply relations: Ex = Z*Hy, Ey = -Z*Hx
    ex = np.fft.ifft(z_factor * Hy_w * 1e-3).real
    ey = np.fft.ifft(-z_factor * Hx_w * 1e-3).real
    
    # Save to CSV
    df = pd.DataFrame({'Ex_mV_km': ex, 'Ey_mV_km': ey})
    df.to_csv('electric_field_components.csv', index=False)
    print "File 'electric_field_components.csv' has been created."

# Run the function
compute_efield('CTSX0911.txt', 'CTSY0911.txt')
