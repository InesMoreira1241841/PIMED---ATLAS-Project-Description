""" Sinusoidal_peaks.py

Generate sinusoidal function with N points
Find peaks (maxima). Try to find the minima!
Generate and save plot of data with peaks

"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
import peakutils

pi = np.pi

# ------------------------------------------------
# Generate data = sinusoidal function with N points
# ------------------------------------------------
N = 2000
X = np.linspace(-10, 10, N, endpoint=True)
Y = np.sin(pi*X)/(pi*X)
#Y = Y**2

# ------------------------------------------------
# Find peaks
# ------------------------------------------------
def FindPeaks1(X,Y):
    peakidxs = signal.find_peaks_cwt(Y, np.arange(1,70))
    xp = X[peakidxs]
    yp = Y[peakidxs]
    return xp, yp

def FindPeaks2(X,Y):
    peakidxs = peakutils.indexes(Y, thres=0.0005, min_dist=1)
    xp = X[peakidxs]
    yp = Y[peakidxs]
    return xp, yp    

# Peaks
#xp, yp = FindPeaks1(X, Y)  # using: scipy.signal
xp, yp = FindPeaks2(X, Y)   # using: peakutils

num_peaks = len(xp)
print ( 'number of peaks =', num_peaks )

# ------------------------------------------------
# Generate and save plot of data
# ------------------------------------------------
titulo = 'peaks = %i' % (num_peaks)
legendas = ['data', 'peaks']

fig = plt.figure()
fig.add_subplot(1,1,1)
plt.title( titulo, fontsize=14 )
plt.xlabel('abcissa, X (SI)', fontsize=14 )
plt.ylabel('ordenada, Y (SI)', fontsize=14 )
plt.plot(X, Y, marker='', linestyle='-', label=legendas[0])
plt.scatter(xp, yp, 20, c='r', marker='o', label=legendas[1])
plt.axvline(x=0, linewidth=1, linestyle='-.', color='r')
plt.axhline(y=0, linewidth=1, linestyle='-', color='k')
#plt.axis([-10, 10, -1, 1])
plt.legend()
plt.grid(True)

outputFilename = "./output/peaks.png"
print ( 'Writing: ' + outputFilename )
plt.savefig( outputFilename, bbox_inches='tight')

plt.show()

# ------------------------------------------------
print ('EOF.')




