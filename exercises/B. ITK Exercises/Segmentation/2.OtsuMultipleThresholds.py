""" OtsuMultipleThresholds.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_otsu_multiple.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()


print ("Multiple Otsu Threshold")

# OtsuMultipleThresholdsImageFilter
thresholdFilter = itk.OtsuMultipleThresholdsImageFilter[
        ImageType, ImageType].New()
numberOfHistogramBins = 255
numberOfThresholds    = 2
labelOffset           = 0

thresholdFilter.SetNumberOfHistogramBins( numberOfHistogramBins )
thresholdFilter.SetNumberOfThresholds( numberOfThresholds )
thresholdFilter.SetLabelOffset( labelOffset )
thresholdFilter.SetInput( reader.GetOutput() )
thresholdFilter.Update()

optimalThresholds = thresholdFilter.GetThresholds()
print ("Optimal Thresholds:")
for t in range(0, numberOfThresholds):
    print ( optimalThresholds[t] )


# rescaler intensity
rescaler = itk.RescaleIntensityImageFilter[ImageType, ImageType].New()
rescaler.SetInput( thresholdFilter.GetOutput() )
rescaler.SetOutputMinimum( 0 )
rescaler.SetOutputMaximum( 255 )

# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( rescaler.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")