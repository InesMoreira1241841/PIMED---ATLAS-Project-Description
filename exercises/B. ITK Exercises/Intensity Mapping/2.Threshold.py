""" Threshold.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_threshold2.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Threshold")

# ThresholdImageFilter
threshold = itk.ThresholdImageFilter[ImageType].New()

lower = 100
upper = 200
outsideValue = 0

# Choose one of the following thresholding methods:
#threshold.ThresholdBelow( lower )
#threshold.ThresholdAbove( upper )
threshold.ThresholdOutside( lower, upper )

threshold.SetOutsideValue( outsideValue )
threshold.SetInput( reader.GetOutput() )
threshold.Update()


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( threshold.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")