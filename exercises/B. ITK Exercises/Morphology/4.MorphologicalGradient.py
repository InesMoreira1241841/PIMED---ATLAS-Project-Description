""" MorphologicalGradient.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_grad_morpho5.png"

# ITK Image type
Dimension = 2
PixelType  = itk.UC
ImageType  = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()


print ("Morphological Gradient")

# Structuring Element
StructuringElementType = itk.FlatStructuringElement[ Dimension ]
radius = 5
structuringElement = StructuringElementType.Ball( radius )

# Binary Dilation
dilateFilter = itk.GrayscaleDilateImageFilter[ImageType, ImageType, StructuringElementType].New()
dilateFilter.SetKernel( structuringElement )
dilateFilter.SetInput( reader.GetOutput() )
#dilateFilter.Update()

# Binary Erosion
erodeFilter = itk.GrayscaleErodeImageFilter[ImageType, ImageType, StructuringElementType].New()
erodeFilter.SetKernel( structuringElement )
erodeFilter.SetInput( reader.GetOutput() )
#erodeFilter.Update()

# Subtract
subtractFilter = itk.SubtractImageFilter[ImageType, ImageType, ImageType].New()
subtractFilter.SetInput1( dilateFilter.GetOutput() )
subtractFilter.SetInput2( erodeFilter.GetOutput() )
subtractFilter.Update()


# Write ITK Images
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( subtractFilter.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")
