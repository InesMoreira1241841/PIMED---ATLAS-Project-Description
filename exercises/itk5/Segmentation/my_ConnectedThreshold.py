""" myConnectedThreshold.py """

import itk

dataset = "BG0002"

lower= 170
upper = 6556
seed1 = [144, 158, 41] # pixeLs da BA

inputFilename  = '../input/%s_matched.vtk' % ( dataset )
outputFilename = '../output/%s_mask_SRG.vtk' % ( dataset )

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

# print ("Median")
# MedianImageFilter
# median = itk.MedianImageFilter[ImageType, ImageType].New()
# median.SetRadius( 1 )
# median.SetInput( reader.GetOutput() )
# median.Update()

print ("Connected Threshold")
# ConnectedThresholdImageFilter
connectedThreshold = itk.ConnectedThresholdImageFilter[ImageType, ImageType].New()
connectedThreshold.SetReplaceValue( 1 )
connectedThreshold.SetLower( lower ) 
connectedThreshold.SetUpper( upper )
connectedThreshold.SetSeed( seed1 )
connectedThreshold.SetInput( reader.GetOutput() )
connectedThreshold.Update()  

# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( connectedThreshold.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")