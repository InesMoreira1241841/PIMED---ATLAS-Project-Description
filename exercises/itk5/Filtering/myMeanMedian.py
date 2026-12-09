""" MeanMedian.py """

import itk

dataset = "BH0011"

inputFilename   = "../input/%s_matched.vtk" % ( dataset )
outputFilename1 = "../output/%s_mean.vtk" % ( dataset )
outputFilename2 = "../output/%s_median.vtk" % ( dataset )

# ITK Image type
Dimension = 3
PixelType = itk.US # MRA TOF
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

# size of filter, in pixel
indexRadius = itk.Size[3]
indexRadius = [1, 1, 1] # tamanho dos filtros: 3x3x3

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