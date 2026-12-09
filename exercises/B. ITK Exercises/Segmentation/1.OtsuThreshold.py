""" OtsuThreshold.py """

import itk

inputFilename   = "../input/cthead1.png"
outputFilename1 = "../output/cthead1_otsu1.png"
outputFilename2 = "../output/cthead1_otsu2.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Otsu Threshold")
# OtsuThresholdImageFilter
thresholdFilter = itk.OtsuThresholdImageFilter[
        ImageType, ImageType].New()
numberOfHistogramBins = 255

thresholdFilter.SetNumberOfHistogramBins( numberOfHistogramBins )
thresholdFilter.SetInput( reader.GetOutput() )
thresholdFilter.Update()

optimalThreshold = thresholdFilter.GetThreshold()
print ("Optimal Threshold = ", optimalThreshold)

# NotImageFilter
notFilter = itk.NotImageFilter[ImageType, ImageType].New()
notFilter.SetInput( thresholdFilter.GetOutput() )
notFilter.Update()  

# rescaler intensity
rescaler1 = itk.RescaleIntensityImageFilter[ImageType, ImageType].New()
rescaler1.SetInput( thresholdFilter.GetOutput() )
rescaler1.SetOutputMinimum( 0 )
rescaler1.SetOutputMaximum( 255 )

# rescaler intensity
rescaler2 = itk.RescaleIntensityImageFilter[ImageType, ImageType].New()
rescaler2.SetInput( notFilter.GetOutput() )
rescaler2.SetOutputMinimum( 0 )
rescaler2.SetOutputMaximum( 255 )


# Write ITK Images
writer = itk.ImageFileWriter[ImageType].New()

print ("Writing:", outputFilename1)
writer.SetInput( rescaler1.GetOutput() )
writer.SetFileName( outputFilename1 )
writer.Update()

print ("Writing:", outputFilename2)
writer.SetInput( rescaler2.GetOutput() )
writer.SetFileName( outputFilename2 )
writer.Update()

print ("EOF.")