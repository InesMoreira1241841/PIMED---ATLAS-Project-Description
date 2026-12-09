""" my_IterateAllPixels.py """

import itk
import numpy as np
import datetime
import matplotlib.pyplot as plt

dataset = "BG0002"

inputFilename  = '../input/%s_matched.vtk' % ( dataset )
outputFilename = '../output/%s_iterated.vtk' % ( dataset )

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

img = ImageType.New()
img = reader.GetOutput()

# Get some ITK Image Info
origin  = img.GetOrigin()
spacing = img.GetSpacing()
region  = img.GetRequestedRegion()
size    = region.GetSize()
start   = region.GetIndex()

print ("ITK Input Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("  start   =", start)
print ("")

# iteration

Nx = size[0]
Ny = size [1]
Nz = size [2]

N=1000
counts = np.zeros( 1000) #histograma
x = np.linspace( 0, 999, 1000)

print ("Iterating ...")
tic = datetime.datetime.now()

for k in range(0, Nz):
    for j in range(0, Ny):
        for i in range(0, Nx):
            
            pixelIndex = [i,j,k]
            pixelValue = img.GetPixel(pixelIndex)
        
        # update Histograma
        counts[ pixelValue ] += 1
        
        # # Binary Thresholding - Binarização
        # if pixelValue > 180:
        #    img.SetPixel( pixelIndex, 1)
        # else:
        #  img.SetPixel( pixelIndex, 0)
            
toc = datetime.datetime.now()
print ("elapsed :", toc - tic)

print (counts)

fig = plt.figure()
fig.add_subplot(1,1,1)
plt.xlabel('Pixel Intensity', fontsize=14 )
plt.ylabel('pixels, Y (SI)', fontsize=14 )
plt.plot(x, counts)
#plt.axvline(x=0, linewidth=1, linestyle='-.', color='r')
#plt.axhline(y=0, linewidth=1, linestyle='-', color='k')
#plt.axis([-10, 10, -2, 2])
plt.legend()
plt.grid(True)

print ("Writing: " + outputFilename2)
plt.savefig(outputFilename2, bbox_index)



# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
#writer.SetInput( reader.GetOutput() )
writer.SetInput( img )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")