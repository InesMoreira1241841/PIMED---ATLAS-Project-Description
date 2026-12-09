""" LabelImageToShape.py """

import itk

inputFilename1   = "../input/tagt.vtk"
inputFilename2  = "../output/labels.vtk"

# ITK Image types
Dimension = 3

PixelType = itk.SS
ImageType = itk.Image[PixelType, Dimension]

LabelPixelType = itk.US
LabelImageType = itk.Image[LabelPixelType, Dimension]

## Input grayscale image
#print ("Reading Image :", inputFilename1)
#reader1 = itk.ImageFileReader[ImageType].New()
#reader1.SetFileName( inputFilename1 )
#reader1.Update()

# Input Segmentation (label) image 
print ("Reading Labels:", inputFilename2)
reader2 = itk.ImageFileReader[LabelImageType].New()
reader2.SetFileName( inputFilename2 )
reader2.Update()
print ("")


# Label map
LabelObjectType = itk.StatisticsLabelObject[itk.UL, Dimension]
LabelMapType = itk.LabelMap[LabelObjectType]

myfilter = itk.LabelImageToShapeLabelMapFilter[LabelImageType, LabelMapType].New()
myfilter.SetInput( reader2.GetOutput() )
myfilter.SetBackgroundValue( 0 )
#myfilter.SetComputePerimeter( True )
myfilter.Update()
  
labelMap = LabelMapType.New()
labelMap = myfilter.GetOutput()

num_objects = labelMap.GetNumberOfLabelObjects()
print ("Number of label objects = ", num_objects)
print ("(background is NOT included!)")
print ("")

for objectId in range(0, num_objects):
    
    labelObject = labelMap.GetNthLabelObject( objectId )

    print ("object ID:", objectId)
    print ("--------------------------- ")
    print ("Pixel Count  : ", labelObject.GetNumberOfPixels() )
    print ("Volume (mm3) : ", labelObject.GetPhysicalSize() )
    print ("Centroid     : ", labelObject.GetCentroid() )
    print ("BoundingBox  : ", labelObject.GetBoundingBox() )
    print ("Elongation   : ", labelObject.GetElongation() )
    print ("Perimeter    : ", labelObject.GetPerimeter() )
    print ("Roundness    : ", labelObject.GetRoundness() )
    print ("Flatness     : ", labelObject.GetFlatness() )

    print ("NumberOfPixelsOnBorder : ", labelObject.GetNumberOfPixelsOnBorder() )
    print ("PerimeterOnBorder      : ", labelObject.GetPerimeterOnBorder() )
    print ("FeretDiameter          : ", labelObject.GetFeretDiameter() )
    print ("PrincipalMoments       : ", labelObject.GetPrincipalMoments() )
#    print ("PrincipalAxes: ", labelObject.GetPrincipalAxes() )
    print ("Eq Spherical Radius    : ", labelObject.GetEquivalentSphericalRadius() )
    print ("Eq Spherical Perimeter : ", labelObject.GetEquivalentSphericalPerimeter() )
    print ("Eq Ellipsoid Diameter  : ", labelObject.GetEquivalentEllipsoidDiameter() )
    print ("PerimeterOnBorderRatio : ", labelObject.GetPerimeterOnBorderRatio() )
    print ("")

print ("EOF.")