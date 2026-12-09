""" myConnectedComponent.py """

import itk

dataset = "BG0002"

label = 1 # OpticEyes
num_expected_objects = 2

inputFilename  = "../input/%s_MAN_labels.vtk" % dataset
outputFilename = "../output/%s_components_%i.vtk" % (dataset, label)

# ITK Image type
Dimension = 3
PixelType = itk.US # MRA with MAN labels
ImageType = itk.Image[PixelType, Dimension]


LabelPixelType = itk.US # MRA with MAN labels
LabelImageType = itk.Image[LabelPixelType, Dimension]


# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Binary Threshold")
binaryThreshold = itk.BinaryThresholdImageFilter[ImageType, ImageType].New()
binaryThreshold.SetLowerThreshold( label )
binaryThreshold.SetUpperThreshold( label )
binaryThreshold.SetOutsideValue( 0 )
binaryThreshold.SetInsideValue( 1 )
binaryThreshold.SetInput( reader.GetOutput() )
binaryThreshold.Update()

mask = ImageType.New()
mask = binaryThreshold.GetOutput()

print ("Connected Components")
labeller = itk.ConnectedComponentImageFilter[ImageType, LabelImageType].New()
labeller.SetInput( mask )
labeller.Update()

print ("Relabel Components")
relabel = itk.RelabelComponentImageFilter[LabelImageType, LabelImageType].New()
relabel.SetInput( labeller.GetOutput() )
#relabel.SetMinimumObjectSize( 10 )
relabel.Update()

#num_objects = labeller.GetObjectCount()
num_objects = relabel.GetNumberOfObjects()
print ("Number of objects : ", num_objects)
print ("")

print ("Threshold")
threshold = itk.ThresholdImageFilter[LabelImageType].New()
lower = 1
upper = num_expected_objects
threshold.ThresholdOutside( lower, upper )
threshold.SetOutsideValue( 0 )
threshold.SetInput( relabel.GetOutput() )
threshold.Update()

# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[LabelImageType].New()
writer.SetInput( threshold.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")