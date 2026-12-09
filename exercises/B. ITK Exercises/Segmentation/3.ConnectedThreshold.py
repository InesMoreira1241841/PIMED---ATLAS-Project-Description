""" ConnectedThreshold.py """

import itk

inputFilename  = "../input/tagt.vtk"
outputFilename = "../output/tagt_connected.vtk"

# ITK Image type
Dimension = 3
PixelType = itk.SS
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

# ITK Image Info
origin  = reader.GetOutput().GetOrigin()
spacing = reader.GetOutput().GetSpacing()
region  = reader.GetOutput().GetRequestedRegion()
size    = region.GetSize()

print ("ITK Input Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("")


print ("Median")
# MedianImageFilter
median = itk.MedianImageFilter[ImageType, ImageType].New()
median.SetRadius( 1 )
median.SetInput( reader.GetOutput() )
median.Update()

print ("Connected Threshold")
# ConnectedThresholdImageFilter
connectedThreshold = itk.ConnectedThresholdImageFilter[ImageType, ImageType].New()
connectedThreshold.SetReplaceValue( 255 )
connectedThreshold.SetLower( -3096 ) 
connectedThreshold.SetUpper(  -400 )
index = itk.Index[Dimension]()
index[0] = 0
index[1] = 0
index[2] = 0
connectedThreshold.SetSeed( index )
connectedThreshold.SetInput( median.GetOutput() )
connectedThreshold.Update()  

print ("Not Filter")
# NotImageFilter
notFilter = itk.NotImageFilter[ImageType, ImageType].New()
notFilter.SetInput( connectedThreshold.GetOutput() )
notFilter.Update()  

# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( notFilter.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")