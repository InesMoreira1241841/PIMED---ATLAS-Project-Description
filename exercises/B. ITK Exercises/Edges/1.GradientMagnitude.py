""" GradientMagnitude.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_grad_magnitude.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
InputImageType  = itk.Image[PixelType, Dimension]
OutputImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[InputImageType].New()
reader.SetFileName( inputFilename )
reader.Update()


print ("Gradient Magnitude")
# GradientMagnitudeImageFilter
gradientMagnitude = itk.GradientMagnitudeImageFilter[InputImageType, InputImageType].New()
gradientMagnitude.SetInput( reader.GetOutput() )
gradientMagnitude.Update()

# Rescale Intensity
rescaler = itk.RescaleIntensityImageFilter[InputImageType, OutputImageType].New()
rescaler.SetOutputMinimum( 0 )
rescaler.SetOutputMaximum( 255 )
rescaler.SetInput( gradientMagnitude.GetOutput() )
rescaler.Update()


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[OutputImageType].New()
writer.SetInput( rescaler.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")