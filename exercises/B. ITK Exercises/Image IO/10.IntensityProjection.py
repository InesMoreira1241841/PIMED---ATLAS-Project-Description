""" IntensityProjection.py """

# This examples demonstrates the MIP - maximum intensity projection
# with the itk.MaximumProjectionImageFilter.
#
# See Also:
#   itk.ProjectionImageFilter 
#   itk.MedianProjectionImageFilter 
#   itk.MeanProjectionImageFilter 
#   itk.MinimumProjectionImageFilter 
#   itk.StandardDeviationProjectionImageFilter 
#   itk.SumProjectionImageFilter 
#   itk.BinaryProjectionImageFilter
#   itk.AccumulateImageFilter
#   itk.GetAverageSliceImageFilter

import itk

dataset = "BG0003"

inputFilename  = '../input/%s_matched.vtk' % ( dataset )

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

itkimg = ImageType.New()
itkimg = reader.GetOutput()

# ITK Image Info
origin  = itkimg.GetOrigin()
spacing = itkimg.GetSpacing()
region  = itkimg.GetRequestedRegion()
size    = region.GetSize()
start   = region.GetIndex()

print ("MAIN ITK Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("  start   =", start)
print ("")


# Projection Dimension:
# projdim = 0 # projection along X axis -> YZ plane (sagittal)
# projdim = 1 # projection along Y axis -> XZ plane (coronal)
# projdim = 2 # projection along Z axis -> XY plane (axial)

for projdim in [0,1,2]:

    # MIP projector
    projector = itk.MaximumProjectionImageFilter[ImageType,ImageType].New()
    projector.SetProjectionDimension( projdim )         
    projector.SetInput( itkimg ) 
    projector.Update()
    
    # ITK Projection Image
    projection = ImageType.New()
    projection = projector.GetOutput()
    
    # Set the origin and spacing of ITK Projection Image
    # as the origin and spacing of ITK input Image:
    projection.SetOrigin( origin )
    projection.SetSpacing( spacing )
    
    # ITK Projection Image Info
    proj_origin  = projection.GetOrigin()
    proj_spacing = projection.GetSpacing()
    proj_region  = projection.GetRequestedRegion()
    proj_size    = proj_region.GetSize()
    proj_start   = proj_region.GetIndex()

    print ("PROJECTION ITK Image Info:")
    print ("  proj_origin  =", proj_origin)
    print ("  proj_spacing =", proj_spacing)
    print ("  proj_size    =", proj_size)
    print ("  proj_start   =", proj_start)
    print ("")
        
    # Write ITK Image projection 
    outputFilename = "../output/%s_MIP_%i.vtk" % ( dataset, projdim )
    print ("Writing:", outputFilename)
    writer = itk.ImageFileWriter[ImageType].New()
    writer.SetInput( projection )
    writer.SetFileName( outputFilename )
    writer.Update()

print ("EOF.")



