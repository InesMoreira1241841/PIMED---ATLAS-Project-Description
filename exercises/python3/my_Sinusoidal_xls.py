""" Sinusoidal_xls.py

Generate sinusoidal functions with N points
Save values in file "mydata.xlsx" (workbook)
Load data from file "mydata.xlsx" (workbook)
Generate and save plot of data

"""

import numpy as np
import openpyxl as px
import matplotlib.pyplot as plt

pi = np.pi

# ------------------------------------------------
# Generate sinusoidal functions with N points
# ------------------------------------------------
f1 = 0.1
step = 0.02
X1 = np.arange(-10, 10, step )
Y1 = 0.5*np.cos(2*pi*f1*X1)
N1 = len(X1) 

N = 2000
X2 = np.linspace(-10, 10, N, endpoint=True)
Y2 = np.sin(pi*X2)/(pi*X2)
N2 = len(X2) 

# ------------------------------------------------
# Save values in file "mydata.xlsx" (xls workbook)
# ------------------------------------------------
W = px.Workbook()
W.create_sheet('A', 0)
W.create_sheet('B', 1)

#ws = W.get_active_sheet()

ws = W['A']
ws.cell(row=1, column=1).value = N1
offset = 2
for n in range(N1):
    ws.cell(row = n + offset, column = 1).value = X1[n]
    ws.cell(row = n + offset, column = 2).value = Y1[n]

ws = W['B']
ws.cell(row=1, column=1).value = N2
offset = 2
for n in range(N2):
    ws.cell(row = n + offset, column = 1).value = X2[n]
    ws.cell(row = n + offset, column = 2).value = Y2[n]
    
outputFilename = "./output/mydata.xlsx"
print ( 'Writing: ' + outputFilename )
W.save( outputFilename )


# ================================================
# Load data from file "mydata.xlsx" (xls workbook)
# ------------------------------------------------
listA = []   
listB = []   

inputFilename = './output/mydata.xlsx'
print ( 'Loading : ' + inputFilename )
W = px.load_workbook( inputFilename )

ws = W['A']
N1 = ws.cell(row=1, column=1).value
for n in range( N1 ):
    x = ws.cell(row = n + offset, column=1).value
    y = ws.cell(row = n + offset, column=2).value
    listA.append( [x, y] )

ws = W['B']
N2 = ws.cell(row=1, column=1).value
for n in range( N2 ):
    x = ws.cell(row = n + offset, column=1).value
    y = ws.cell(row = n + offset, column=2).value
    listB.append( [x, y] )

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
plt.axvline(x=0, linewidth=1, linestyle='-.', color='r')
plt.axhline(y=0, linewidth=1, linestyle='-', color='k')
#plt.axis([-10, 10, -2, 2])
plt.legend()
plt.grid(True)

outputFilename = "./output/plot3.png"
print ( 'Writing: ' + outputFilename )
plt.savefig( outputFilename, bbox_inches='tight')

plt.show()

# ------------------------------------------------
print ('EOF.')
