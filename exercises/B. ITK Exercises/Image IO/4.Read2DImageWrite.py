""" Read2DImageWrite.py """

import itk

inputFilename  = "../input/cthead1.png"
outputFilename = "../output/cthead1_out.png"

# ITK Image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

img = ImageType.New()
img = reader.GetOutput()

# Get some ITK Image Info
origin  = img.GetOrigin()
spacing = img.GetSpacing()
region  = img.GetRequestedRegion()
size    = region.GetSize()
start   = region.GetIndex()

print ("ITK Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("  start   =", start)
print ("")

# filtering
# ...

# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
#writer.SetInput( reader.GetOutput() )
writer.SetInput( img )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")
