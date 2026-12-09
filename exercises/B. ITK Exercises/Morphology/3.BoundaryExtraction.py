""" BoundaryExtraction.py """

import itk

inputFilename  = "../input/cthead1_binary.png"
outputFilename = "../output/cthead1_boundary5.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()


print ("Boundary Extraction")

# Structuring Element
StructuringElementType = itk.FlatStructuringElement[ Dimension ]
radius = 5
structuringElement = StructuringElementType.Ball( radius )

# Binary Erosion
erodeFilter = itk.BinaryErodeImageFilter[ImageType, ImageType, StructuringElementType].New()
erodeFilter.SetKernel( structuringElement )
erodeFilter.SetErodeValue( 255 )
erodeFilter.SetInput( reader.GetOutput() )
#erodeFilter.Update()

# Not
notFilter = itk.NotImageFilter[ImageType, ImageType].New()
notFilter.SetInput( erodeFilter.GetOutput() )
#notFilter.Update()

# And
andFilter = itk.AndImageFilter[ImageType, ImageType, ImageType].New()
andFilter.SetInput1( notFilter.GetOutput() )
andFilter.SetInput2( reader.GetOutput() )
#andFilter.Update()

# Rescale Intensity
rescaler = itk.RescaleIntensityImageFilter[ImageType, ImageType].New()
rescaler.SetOutputMinimum( 0 )
rescaler.SetOutputMaximum( 255 )
rescaler.SetInput( andFilter.GetOutput() )
#rescaler.Update()


# Write ITK Images
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( rescaler.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")