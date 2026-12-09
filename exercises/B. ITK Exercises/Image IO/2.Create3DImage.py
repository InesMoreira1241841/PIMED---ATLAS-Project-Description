""" Create3DImage.py """

# Create a new 3D ITK image with signed short (SS) pixel type.
# Write ITK Image to VTK format.

import itk

# ITK image type
Dimension = 3
PixelType = itk.SS
ImageType = itk.Image[PixelType, Dimension]

img = ImageType.New()

# index of start pixel
start = itk.Index[Dimension]()
start = [0, 0, 0]

# size of 3D image, [Nx,Ny,Nz]
size = itk.Size[Dimension]()
size = [5, 5, 10]

# 3D region of image
region = itk.ImageRegion[Dimension](start, size)
#region.SetSize( size )
#region.SetIndex( start )

# set region, allocate and fill buffer
img.SetRegions( region )
img.Allocate()
img.FillBuffer( -1024 )

# image origin, mm
origin = itk.Point[itk.F,3]()
origin = (0.0, 0.0, 0.0)

# pixel spacing, mm
spacing = itk.Vector[itk.F,3]()
spacing = (0.50, 0.50, 1.0)

# set image origin and spacing
img.SetOrigin( origin )
img.SetSpacing( spacing )

# Print some ITK Image Info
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
outputFilename = "../output/Create3DImage.vtk"
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( img )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")
