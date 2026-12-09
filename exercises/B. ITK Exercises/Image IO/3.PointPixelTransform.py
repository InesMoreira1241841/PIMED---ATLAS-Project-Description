""" PointPixelTransform.py """ 

# ITK coordinate transformation of a point to a pixel
# and check if the pixel is inside a given 3D image, using:
# index = img.TransformPhysicalPointToIndex( point )
# point = img.TransformIndexToPhysicalPoint( index )

import itk

inputFilename  = "../input/leon25.vtk"
outputFilename = "../output/PointPixelTransform.vtk"

# ITK image type
Dimension = 3
PixelType = itk.SS
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

img = ImageType.New()
img = reader.GetOutput()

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


# point coord. (x,y,z) (mm)
# pixel index [i,j,k] (pix)

point1 = itk.Point[itk.F,3]()
point1[0] = 0.0 # mm
point1[1] = 0.0 # mm
point1[2] = 0.0 # mm

# transform: point1 to pixelIndex
pixelIndex = itk.Index[3]
pixelIndex = img.TransformPhysicalPointToIndex( point1 )

# if point1 is inside region, chande value of the pixel:
if ( region.IsInside( pixelIndex ) ):
    print ("point1 is inside region.")
    # pixelValue = img.GetPixel( pixelIndex )
    # newValue = pixelValue + 128
    # img.SetPixel( pixelIndex, newValue )
else:
    print ("point1 is NOT inside region!")
print ("")

# transform: pixelIndex to point2
point2 = itk.Point[itk.F,3]()
point2 = img.TransformIndexToPhysicalPoint( pixelIndex )

print ("pixel index:", pixelIndex)
print ("point1 (mm):", point1)
print ("point2 (mm):", point2)

print ("EOF.")
