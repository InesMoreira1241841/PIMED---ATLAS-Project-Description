""" LabelImageToStatistics.py """

import itk

inputFilename1   = "../input/tagt.vtk"
inputFilename2  = "../output/labels.vtk"

# ITK Image types
Dimension = 3

PixelType = itk.SS
ImageType = itk.Image[PixelType, Dimension]

LabelPixelType = itk.US
LabelImageType = itk.Image[LabelPixelType, Dimension]

# Input grayscale image
print ("Reading Image :", inputFilename1)
reader1 = itk.ImageFileReader[ImageType].New()
reader1.SetFileName( inputFilename1 )
reader1.Update()

# Input Segmentation (label) image 
print ("Reading Labels:", inputFilename2)
reader2 = itk.ImageFileReader[LabelImageType].New()
reader2.SetFileName( inputFilename2 )
reader2.Update()
print ("")


# Label map
LabelObjectType = itk.StatisticsLabelObject[itk.UL, Dimension]
LabelMapType = itk.LabelMap[LabelObjectType]

myfilter = itk.LabelImageToStatisticsLabelMapFilter[LabelImageType, ImageType, LabelMapType].New()
myfilter.SetFeatureImage( reader1.GetOutput() )
myfilter.SetInput( reader2.GetOutput() )
myfilter.SetBackgroundValue( 0 )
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
    print ("Mean     :", labelObject.GetMean() )
    print ("Median   :", labelObject.GetMedian() )
    print ("Maximum  :", labelObject.GetMaximum() )
    print ("Minimum  :", labelObject.GetMinimum() )
    print ("StdDev   :", labelObject.GetStandardDeviation() )
    print ("Variance :", labelObject.GetVariance() )
    print ("Skewness :", labelObject.GetSkewness() )
    print ("Kurtosis :", labelObject.GetKurtosis() )
#    print ("Sum      :", labelObject.GetSum() )    
    print ("")
    
#    print ("Pixel Count  : ", labelObject.GetNumberOfPixels() )
#    print ("Volume (mm3) : ", labelObject.GetPhysicalSize() )
#    print ("Centroid     : ", labelObject.GetCentroid() )
#    print ("BoundingBox  : ", labelObject.GetBoundingBox() )
#    print ("Elongation   : ", labelObject.GetElongation() )
#    print ("Perimeter    : ", labelObject.GetPerimeter() )
#    print ("Roundness    : ", labelObject.GetRoundness() )
#    print ("Flatness     : ", labelObject.GetFlatness() )
#    print ("")

print ("EOF.")
