""" Sinusoidal_txt.py

Generate sinusoidal functions with N points
Save values in file "mydata.txt" (text file)
Load data from file "mydata.txt" (text file)
Generate and save plot of data

"""

import numpy as np
import matplotlib.pyplot as plt

pi = np.pi

# Generate sinusoidal functions with N points
# ------------------------------------------------
f1 = 0.1
step = 0.02
X1 = np.arange(-10, 10, step )
Y1 = 0.5*np.cos(2*pi*f1*X1)
N1 = len(X1) 

N = 1000
X2 = np.linspace(-10, 10, N, endpoint=True)
Y2 = np.sin(pi*X2)/(pi*X2)
N2 = len(X2)

print ( X1[0] )
print ( X1[0:5] )
print ( X1[-2:] )

print ( 'N1 = ' + str(N1) )
print ( 'N2 = %i' % N2 )
if ( N1 == N2 ):
    print ('N1 is equal to N2.\n' )
else:
    print ('N1 is not equal to N2!\n' )

# ------------------------------------------------
# Save values in file "mydata.txt" (text file)
# ------------------------------------------------
outputFilename = "./output/mydata.txt"
print ( 'Writing: ' + outputFilename )

f = open( outputFilename, 'w' )
f.write( str(N1) + '\n' )
for n in range(0, N1):
    f.write('%0.6f %0.6f\n'%(X1[n], Y1[n]))
f.close()

f = open( outputFilename, 'a' )
f.write( str(N2) + '\n' )
for n in range(N2):
    f.write('%0.6f %0.6f\n'%(X2[n], Y2[n]))
f.close()

# ================================================
# Load data from file "mydata.txt" (text file)
# ------------------------------------------------
inputFilename = './output/mydata.txt'
print ( 'Loading : ' + inputFilename )

#dados = np.loadtxt( inputFilename, dtype=float, delimiter=' ', skiprows=0)
#A = dados[0:N1,:]
#B = dados[N1:,:]

listA = []   
listB = [] 

f = open( outputFilename, 'r' )

N1 = int( f.readline() )
for n in range( N1 ):
    row = f.readline().strip().split(' ')
    x = float( row[0] )
    y = float( row[1] )
    listA.append( [x, y] )
  

N2 = int( f.readline() )
for n in range( N2 ):
    row = f.readline().strip().split(' ')
    x = float( row[0] )
    y = float( row[1] )
    listB.append( [x, y] )

f.close()

A = np.asarray( listA ) 
B = np.asarray( listB )

print ( A )
print ( len(A) )

print ( B )
print ( len(B) )

# ------------------------------------------------
# Generate and save plot of data
# ------------------------------------------------
x1 = A[:,0]
y1 = A[:,1]
x2 = B[:,0]
y2 = B[:,1]

titulo = 'N1 = %i, N2 = %i' % (N1, N2)
legendas = ['cos','sin #']

fig = plt.figure()
fig.add_subplot(1,1,1)
plt.title( titulo, fontsize=14 )
plt.xlabel('abcissa, X (SI)', fontsize=14 )
plt.ylabel('ordenada, Y (SI)', fontsize=14 )
plt.plot(x1, y1, marker='', linestyle='--', label=legendas[0])
plt.plot(x2, y2, marker='', linestyle='-', label=legendas[1])
#plt.axvline(x=0, linewidth=1, linestyle='-.', color='r')
#plt.axhline(y=0, linewidth=1, linestyle='-', color='k')
#plt.axis([-10, 10, -2, 2])
plt.legend()
plt.grid(True)

outputFilename = "./output/plot2.png"
print ( 'Writing: ' + outputFilename )
plt.savefig( outputFilename, bbox_inches='tight')

plt.show()

# ------------------------------------------------
print ('EOF.')
