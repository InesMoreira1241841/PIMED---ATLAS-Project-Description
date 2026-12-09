""" RandomNumbers.py

Generate 2 columns of N random numbers
Store the numbers in numpy array "myarray"
Save array in file "myarray.dat"
Load array from file "myarray.dat"
Generate and save scatter plot of data
Generate and save histogram of data

"""

import numpy as np
import matplotlib.pyplot as plt
import datetime

# ------------------------------------------------
# Generate 2 columns of N random numbers
# ------------------------------------------------
# mu = mean, sigma = standard deviation
# X1 = np.random.normal(mu1, sigma1, N)
# X2 = np.random.normal(mu2, sigma2, N)
N = 50
mu1, sigma1 = 0.2, 0.2
mu2, sigma2 = 0.6, 0.1

# Store the numbers in numpy array "myarray"
# ------------------------------------------------
myarray = np.zeros( (N,2), dtype = float )

tic = datetime.datetime.now()

for n in range(0, N):
    a = mu1 + sigma1*np.random.randn()
    b = mu2 + sigma2*np.random.randn()
    myarray[n,:] = [a, b]
#    myarray[n,0] = a
#    myarray[n,1] = b

toc = datetime.datetime.now()
print ( tic )
print ( toc )
print (toc - tic)
    
print ( myarray.shape )

# ------------------------------------------------
# Save array in file "myarray.dat"
# ------------------------------------------------
outputFilename = './output/myarray.dat'
print ( 'Writing: ' + outputFilename )
np.savetxt( outputFilename, myarray, header=str(N), fmt='%.6f', delimiter=' ')


# ================================================
# Load array from file "myarray.dat"
# ------------------------------------------------
inputFilename = './output/myarray.dat'
print ( 'Loading : ' + inputFilename )
dados = np.loadtxt( inputFilename, dtype=float, delimiter=' ', skiprows=1)

print ( dados )
print ( dados.shape )
print ( str(dados.shape[0]) + ', ' + str(dados.shape[1]) )
print ( ('%i, %i')%(dados.shape[0],dados.shape[1]) )
print ( len(dados) )

# descriptive statistics
print ( 'min  = ' + str(np.min(dados, 0)) )
print ( 'max  = ' + str(np.max(dados, 0)) )
print ( 'mean = ' + str(np.mean(dados, 0)) )
print ( 'std  = ' + str(np.std(dados, 0)) )

X1 = dados[:,0]
X1_med = np.mean( X1 )
X1_std = np.std( X1 )

X2 = dados[:,1]
X2_med = np.mean( X2 )
X2_std = np.std( X2 )


# ------------------------------------------------
# Generate and save histogram of data
# ------------------------------------------------
titulo  = '$X_1 = %0.3f \pm %0.3f$'%(X1_med, X1_std)

fig = plt.figure()
fig.add_subplot(1,1,1)
plt.title(titulo, fontsize=14 )
plt.xlabel('$X_1$', fontsize=14 )
plt.ylabel('Samples', fontsize=14 )
n, bins, patches = plt.hist(X1, 
                            20, 
                            density=0, 
#                            histtype='bar', 
                            rwidth=0.8, 
                            facecolor='green', 
                            alpha=0.75,
#                            range=[-1,1],
)
plt.grid(True)

outputFilename = "./output/histograma.png"
print ( 'Writing: ' + outputFilename )
plt.savefig( outputFilename, bbox_inches='tight')

outputFilename = "./output/histograma.pdf"
print ( 'Writing: ' + outputFilename )
plt.savefig( outputFilename, bbox_inches='tight')

#plt.show()


# Scatter plot of data
# ------------------------------------------------
fig = plt.figure()
fig.add_subplot(1,1,1)
plt.xlabel('$X_1$', fontsize=14 )
plt.ylabel('$X_2$', fontsize=14 )
plt.scatter(X1, X2, 30, c='r', marker='o', alpha=0.9)
plt.axvline(x=np.mean(X1), linewidth=1, linestyle='dashed' )
plt.axhline(y=np.mean(X2), linewidth=1, linestyle='dashed' )
#plt.axis([-1, 1, -1, 1])
plt.grid(True)

outputFilename = "./output/scatter.png"
print ( 'Writing: ' + outputFilename )
plt.savefig( outputFilename, bbox_inches='tight')

plt.show()

# ------------------------------------------------
print ('EOF.')






