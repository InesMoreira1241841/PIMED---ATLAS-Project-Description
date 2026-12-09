""" 4.Sigmoid.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_sigmoid1.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Sigmoid Image Filter")

# Parameters
alpha = 30
beta  = 128
outputMinimum = 0
outputMaximum = 255

# Sigmoid filter
sigmoid = itk.SigmoidImageFilter[ImageType, ImageType].New()
sigmoid.SetAlpha( alpha )
sigmoid.SetBeta( beta )
sigmoid.SetOutputMinimum( outputMinimum )
sigmoid.SetOutputMaximum( outputMaximum )

sigmoid.SetInput( reader.GetOutput() )
sigmoid.Update()


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( sigmoid.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")