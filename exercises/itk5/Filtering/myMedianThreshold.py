""" myMedianThreshold.py """

import itk

dataset = "BH0011"
flag = 1 # trocar conforme

inputFilename   = '../input/%s_matched.vtk' % ( dataset )
outputFilename0 = '../output/%s_mask0.vtk' % ( dataset )
outputFilename1 = '../output/%s_mask1.vtk' % ( dataset )

# size of filter, in pixel
indexRadius = itk.Size[3]
indexRadius = [1, 1, 1] # tamanho dos filtros: 3x3x3

# Binary Threshold
lower = 180

print ("Executing for:")
print ("flag:", flag)
print ("indexRadius:", indexRadius)
print ("lower:", lower)

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[ImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

#print ("Mean")
# MeanImageFilter
#mean = itk.MeanImageFilter[ImageType, ImageType].New()
#mean.SetRadius( indexRadius )

#print ("Median")
# MedianImageFilter
median = itk.MedianImageFilter[ImageType, ImageType].New()
median.SetRadius( indexRadius )
median.SetInput( reader.GetOutput() )
median.Update()

#print ("Binary Threshold")
# Binary Threshold
threshold = itk.BinaryThresholdImageFilter[ImageType, ImageType].New()
threshold.SetLowerThreshold( lower )
#threshold.SetUpperThreshold( upper )
threshold.SetOutsideValue( 0 )
threshold.SetInsideValue( 1 )



if flag == 0:
    
    print ("Binary Threshold")
    threshold.SetInput( reader.GetOutput() )
    outputFilename = outputFilename0

else:

    print ("Median")
    median.SetInput( reader.GetOutput() )
    median.Update()
    
    print ("Binary Threshold")
    threshold.SetInput( median.GetOutput() )
    threshold.Update()
    
    outputFilename = outputFilename1


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[ImageType].New()
writer.SetInput( threshold.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")

#mean.SetInput( reader.GetOutput() )
#mean.Update()