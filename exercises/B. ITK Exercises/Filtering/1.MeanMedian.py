""" MeanMedian.py """

import itk

inputFilename   = "../input/cthead1.png"
outputFilename1 = "../output/cthead1_mean2.png"
outputFilename2 = "../output/cthead1_median2.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

# size of filter, in pixel
indexRadius = itk.Size[2]
indexRadius = [5, 5]

print ("Mean")
# MeanImageFilter
mean = itk.MeanImageFilter[ImageType, ImageType].New()
mean.SetRadius( indexRadius )
mean.SetInput( reader.GetOutput() )
mean.Update()

print ("Median")
# MedianImageFilter
median = itk.MedianImageFilter[ImageType, ImageType].New()
median.SetRadius( indexRadius )
median.SetInput( reader.GetOutput() )
median.Update()


# Write ITK Images
writer = itk.ImageFileWriter[ImageType].New()

print ("Writing:", outputFilename1)
writer.SetInput( mean.GetOutput() )
writer.SetFileName( outputFilename1 )
writer.Update()

print ("Writing:", outputFilename2)
writer.SetInput( median.GetOutput() )
writer.SetFileName( outputFilename2 )
writer.Update()

print ("EOF.")