""" itk2vtk.py """

# This example illustrates how to connect ITK to VTK

import itk
import vtk

inputFilename = "../input/leon25.vtk"

# ITK Image Types
# --------------------------------------------------
Dimension = 3
PixelType = itk.SS      # CT: itk.SS, MR: itk.US
ImageType = itk.Image[PixelType, Dimension]

# --------------------------------------------------
# Read ITK Image
# --------------------------------------------------
print ( 'Reading:', inputFilename )
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

itkimg = ImageType.New()
itkimg = reader.GetOutput()

# ITK Image Info
# --------------------------------------------------
origin  = itkimg.GetOrigin()
spacing = itkimg.GetSpacing()
region  = itkimg.GetRequestedRegion()
start   = region.GetIndex()
size    = region.GetSize()

print ('ITK Image Info:')
print ('  origin  =', origin )
print ('  spacing =', spacing )
print ('  size    =', size )
print ('  start   =', start )
print ('')

# Process ITK Image
# --------------------------------------------------
# ...


# --------------------------------------------------
# Connect ITK and VTK
# --------------------------------------------------
vtkimg = vtk.vtkImageData()
vtkimg = itk.vtk_image_from_image( itkimg )

# VTK Image Info
# --------------------------------------------------
origin  = vtkimg.GetOrigin()
spacing = vtkimg.GetSpacing()
size    = vtkimg.GetDimensions()
bounds  = vtkimg.GetBounds()
extent  = vtkimg.GetExtent()
vrange  = vtkimg.GetPointData().GetScalars().GetValueRange()
srange  = vtkimg.GetScalarRange()

print ('VTK Image Info:')
print ('  origin  =', origin )
print ('  spacing =', spacing )
print ('  size    =', size )
print ('  bounds  =', bounds )
print ('  extent  =', extent )
print ('  vrange  =', vrange )
print ('  srange  =', srange )
print ('')

# Process VTK Image
# --------------------------------------------------
# ...


print('EOF.')

