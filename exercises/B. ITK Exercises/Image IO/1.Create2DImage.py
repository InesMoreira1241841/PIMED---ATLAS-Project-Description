""" Create2DImage.py """

# Create a new 2D ITK image with unsigned char (UC) pixel type.
# Write ITK Image to VTK format.

import itk

# ITK image type
Dimension = 2
PixelType = itk.UC
ImageType = itk.Image[PixelType, Dimension]

img = ImageType.New()

# index of start pixel
start = itk.Index[Dimension]()
start.Fill(0)

# size of 2D image, [Nx,Ny]
size = itk.Size[Dimension]()
#size.Fill(5)
size = [5, 4]

# 2D region of image
region = itk.ImageRegion[Dimension]()
region.SetSize( size )
region.SetIndex( start )

# set region, allocate and fill buffer
img.SetRegions( region )
img.Allocate()
img.FillBuffer( 0 )

# image origin, mm
origin = itk.Point[itk.F, 2]()
origin = (3.0, 0.0)

# pixel spacing, mm
spacing = itk.Vector[itk.F, 2]()
spacing = (0.70, 0.50)

# set image origin and spacing
img.SetOrigin( origin )
img.SetSpacing( spacing )

# print (some ITK Image Info
origin  = img.GetOrigin()
spacing = img.GetSpacing()
region  = img.GetRequestedRegion()
size    = region.GetSize()
print ("ITK Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("")


# Write ITK Image to VTK format
outputFilename = "../output/Create2DImage.vtk"
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( img )
writer.SetFileName( outputFilename )
writer.Update()

# Write ITK Image to PNG format
outputFilename = "../output/Create2DImage.png"
print ("Writing:", outputFilename)
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")