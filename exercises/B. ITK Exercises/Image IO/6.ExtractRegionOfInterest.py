""" ExtractRegionOfInterest.py """

# this examples demonstrates how to extract a region of interest (ROI)
# from a 3D volume. User input parameters: a seed or pixel index
# (the center of ROI and) and the width of ROI (D, in mm)

import itk

dataset = "leon25"

inputFilename  = "../input/%s.vtk" % dataset
outputFilename = "../output/%s_roi.vtk" % dataset

# ITK Image type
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

# ITK Image Info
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


# Define Region of Interest (ROI)

seed = itk.Index[3]()
seed = [220, 242, 77]

D = 10.0 # mm

nx = int(D/spacing[0])
ny = int(D/spacing[1])
nz = int(D/spacing[2])

i0 = seed[0] - int(nx/2)
j0 = seed[1] - int(ny/2)
k0 = seed[2] - int(nz/2)

i1 = seed[0] + int(nx/2)
j1 = seed[1] + int(ny/2)
k1 = seed[2] + int(nz/2)

start = itk.Index[3]()
start = [i0, j0, k0]

end = itk.Index[3]()
end = [i1, j1, k1]

# Desired ROI
desiredRegion = itk.ImageRegion[3]()
desiredRegion.SetIndex( start )
desiredRegion.SetUpperIndex( end )

# Extract ROI 
extract = itk.RegionOfInterestImageFilter[ImageType,ImageType].New()
extract.SetRegionOfInterest( desiredRegion )
extract.SetInput( img )
extract.Update()

# ROI Info
origin  = extract.GetOutput().GetOrigin()
spacing = extract.GetOutput().GetSpacing()
region  = extract.GetOutput().GetRequestedRegion()
size    = region.GetSize()
start   = region.GetIndex()

print ("ROI Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("  start   =", start)
print ("")

# Write ROI to VTK format
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( extract.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")
