""" BinaryThreshold.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_binary2.png"

# ITK Image types
Dimension = 2
InputPixelType  = itk.UC
OutputPixelType = itk.UC
InputImageType  = itk.Image[InputPixelType, Dimension]
OutputImageType = itk.Image[OutputPixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[InputImageType].New()
reader.SetFileName( inputFilename )
reader.Update()


print ("Binary Threshold")

# Binary Threshold
threshold = itk.BinaryThresholdImageFilter[InputImageType, OutputImageType].New()

lower = 200
upper = 255
outsideValue = 0
insideValue  = 255

threshold.SetLowerThreshold( lower )
threshold.SetUpperThreshold( upper )
threshold.SetOutsideValue( outsideValue )
threshold.SetInsideValue( insideValue )
threshold.SetInput( reader.GetOutput() )
threshold.Update()


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[OutputImageType].New()
writer.SetInput( threshold.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")