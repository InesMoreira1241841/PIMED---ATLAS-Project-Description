""" BinaryDilate.py """

import itk

inputFilename  = "../input/cthead1_binary.png"
outputFilename = "../output/cthead1_binary_dilate.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()


print ("Binary Dilation")

# Structuring Element
StructuringElementType = itk.FlatStructuringElement[ Dimension ]
radius = 1
structuringElement = StructuringElementType.Ball( radius )

# Binary Dilation
dilateFilter = itk.BinaryDilateImageFilter[ImageType, ImageType, StructuringElementType].New()
dilateFilter.SetKernel( structuringElement )
dilateFilter.SetDilateValue( 255 )
dilateFilter.SetInput( reader.GetOutput() )
#dilateFilter.Update()

# Write ITK Images
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( dilateFilter.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")