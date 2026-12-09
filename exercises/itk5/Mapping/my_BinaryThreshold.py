""" BinaryThreshold.py """

import itk

#dataset = "BG0002"

#inputFilename  = '../input/%s_matched.vtk' % ( dataset )
#outputFilename = '../output/%s_mask.vtk' % ( dataset )

dataset = "BG0002"

inputFilename  = '../input/leon25.vtk' % ( dataset )
outputFilename = '../output/leon25_mask.vtk' % ( dataset )

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Binary Threshold")

# Binary Threshold
threshold = itk.BinaryThresholdImageFilter[ImageType, ImageType].New()

lower = 150
#upper = 3000
outsideValue = 0
insideValue  = 1

threshold.SetLowerThreshold( lower )
threshold.SetUpperThreshold( upper )
threshold.SetOutsideValue( outsideValue )
threshold.SetInsideValue( insideValue )
threshold.SetInput( reader.GetOutput() )
threshold.Update()


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( threshold.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")