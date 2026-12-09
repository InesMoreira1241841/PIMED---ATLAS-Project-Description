""" myContactRegions.py """

import itk

dataset = "BG0002"
label1 = 8
label2 = 17
radius = 1

inputFilename  = '../input/%s_MAN_labels.vtk' % ( dataset )
outputFilename = '../output/%s_ContactRegions_%i_%i.vtk' % ( dataset, label1, label2 )

# print( inputFilename )
# print( outputFilename )

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

# Structuring Element
StructuringElementType = itk.FlatStructuringElement[ Dimension ]
structuringElement = StructuringElementType.Ball( radius )

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Binary Threshold 1")
threshold1 = itk.BinaryThresholdImageFilter[ImageType, ImageType].New()

threshold1.SetLowerThreshold( label1 )
threshold1.SetUpperThreshold( label1 )
threshold1.SetOutsideValue( 0 )
threshold1.SetInsideValue( 1 )
threshold1.SetInput( reader.GetOutput() )
threshold1.Update()

print ("Binary Threshold 2")
threshold2 = itk.BinaryThresholdImageFilter[ImageType, ImageType].New()

threshold2.SetLowerThreshold( label2 )
threshold2.SetUpperThreshold( label2 )
threshold2.SetOutsideValue( 0 )
threshold2.SetInsideValue( 1 )
threshold2.SetInput( reader.GetOutput() )
threshold2.Update()

# ver ex no moodle

print ("Binary Dilation 1")
dilateFilter1 = itk.BinaryDilateImageFilter[ImageType, ImageType, StructuringElementType].New()
dilateFilter1.SetKernel( structuringElement )
dilateFilter1.SetDilateValue( 1 )
dilateFilter1.SetInput( threshold1.GetOutput() )
dilateFilter1.Update()

print ("Binary Dilate 2")
dilateFilter2 = itk.BinaryDilateImageFilter[ImageType, ImageType, StructuringElementType].New()
dilateFilter2.SetKernel( structuringElement )
dilateFilter2.SetDilateValue( 1 )
dilateFilter2.SetInput( threshold2.GetOutput() )
dilateFilter2.Update()

# Filtro AND
print ("Filtro AND")
andFilter = itk.AndImageFilter[ImageType, ImageType, ImageType].New()
andFilter.SetInput1( dilateFilter1.GetOutput() )
andFilter.SetInput2( dilateFilter2.GetOutput() )
andFilter.Update()

# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( andFilter.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")