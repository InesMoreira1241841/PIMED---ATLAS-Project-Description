""" ExtractSliceFromVolume.py """

import itk

dataset = "tagt"

inputFilename  = "../input/%s.vtk" % dataset
outputFilename = "../output/%s_slice.vtk" % dataset

# ITK Image type
PixelType = itk.SS
InputImageType  = itk.Image[PixelType, 3]
OutputImageType = itk.Image[PixelType, 2]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[InputImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

img = InputImageType.New()
img = reader.GetOutput()

# Get some ITK Image Info
origin  = img.GetOrigin()
spacing = img.GetSpacing()
region  = img.GetRequestedRegion()
size    = region.GetSize()
start   = region.GetIndex()

print ("ITK Input Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("  start   =", start)
print ("")

# desired region (slice) of image
sliceNumber = 6
size[2]  = 0
start[2] = sliceNumber

desiredRegion = itk.ImageRegion[3]()
desiredRegion.SetIndex( start )
desiredRegion.SetSize( size )

# Extract slice
extract = itk.ExtractImageFilter[InputImageType, OutputImageType].New()
extract.SetExtractionRegion( desiredRegion )
extract.SetDirectionCollapseToIdentity()
extract.SetInput( img )
extract.Update()

# Write ITK slice
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[OutputImageType].New()
writer.SetInput( extract.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")
