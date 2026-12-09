""" ConnectedComponent.py """

import itk

inputFilename   = "../input/tagt.vtk"
outputFilename1 = "../output/mask.vtk"
outputFilename2 = "../output/labels.vtk"

# ITK Image type
Dimension = 3

PixelType = itk.SS
ImageType = itk.Image[PixelType, Dimension]

LabelPixelType = itk.US
LabelImageType = itk.Image[LabelPixelType, Dimension]


# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

# ITK Image Info
origin  = reader.GetOutput().GetOrigin()
spacing = reader.GetOutput().GetSpacing()
region  = reader.GetOutput().GetRequestedRegion()
size    = region.GetSize()

print ("ITK Input Image Info:")
print ("  origin  =", origin)
print ("  spacing =", spacing)
print ("  size    =", size)
print ("")

print ("Median")
# MedianImageFilter
median = itk.MedianImageFilter[ImageType, ImageType].New()
median.SetRadius( 1 )
median.SetInput( reader.GetOutput() )
median.Update()

print ("Connected Threshold")
# ConnectedThresholdImageFilter
connectedThreshold = itk.ConnectedThresholdImageFilter[ImageType, ImageType].New()
connectedThreshold.SetReplaceValue( 255 )
connectedThreshold.SetLower( -3096 ) 
connectedThreshold.SetUpper(  -400 )
index = itk.Index[Dimension]()
index[0] = 0
index[1] = 0
index[2] = 0
connectedThreshold.SetSeed( index )
connectedThreshold.SetInput( median.GetOutput() )
connectedThreshold.Update()  

print ("Not Filter")
# NotImageFilter
notFilter = itk.NotImageFilter[ImageType, ImageType].New()
notFilter.SetInput( connectedThreshold.GetOutput() )
notFilter.Update()  


print ("Connected Components")
labeller = itk.ConnectedComponentImageFilter[ImageType, LabelImageType].New()
labeller.SetInput( notFilter.GetOutput() )
labeller.Update()

print ("Relabel Components")
relabel = itk.RelabelComponentImageFilter[LabelImageType, LabelImageType].New()
relabel.SetInput( labeller.GetOutput() )
relabel.SetMinimumObjectSize( 10 )
relabel.Update()

#num_objects = labeller.GetObjectCount()
num_objects = relabel.GetNumberOfObjects()
print ("Number of objects : ", num_objects)
print ("")

# Extract the region(s) with labels (pixel values) 2 and 3
#print ("Threshold")
#threshold = itk.ThresholdImageFilter[ImageType].New()
#lower = 2
#upper = 3
#threshold.ThresholdOutside( lower, upper )
#threshold.SetOutsideValue( 0 )
#threshold.SetInput( relabel.GetOutput() )
#threshold.Update()


# Write ITK Images:
# mask
print ("Writing:", outputFilename1)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( notFilter.GetOutput() )
writer.SetFileName( outputFilename1 )
writer.Update()

# labels
print ("Writing:", outputFilename2)
writer2 = itk.ImageFileWriter[LabelImageType].New()
#writer2.SetInput( labeller.GetOutput() )
writer2.SetInput( relabel.GetOutput() )
writer2.SetFileName( outputFilename2 )
writer2.Update()

print ("EOF.")