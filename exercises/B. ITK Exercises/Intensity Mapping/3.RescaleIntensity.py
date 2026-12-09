""" RescaleIntensity.py """

import itk

inputFilename  = "../input/tagt.vtk"
outputFilename = "../output/tagt_rescaled.vtk"

# ITK Image types
Dimension = 3
InputPixelType  = itk.SS
OutputPixelType = itk.UC
InputImageType  = itk.Image[InputPixelType, Dimension]
OutputImageType = itk.Image[OutputPixelType, Dimension]

# Read ITK Image
print ("Reading:", inputFilename)
reader = itk.ImageFileReader[InputImageType].New()
reader.SetFileName( inputFilename )
reader.Update()

print ("Rescale Intensity")

# Rescale Intensity
rescaler = itk.RescaleIntensityImageFilter[InputImageType, OutputImageType].New()
rescaler.SetOutputMinimum( 0 )
rescaler.SetOutputMaximum( 255 )
rescaler.SetInput( reader.GetOutput() )  
rescaler.Update() 


# Write ITK Image
print ("Writing:", outputFilename)
writer = itk.ImageFileWriter[OutputImageType].New()
writer.SetInput( rescaler.GetOutput() )
writer.SetFileName( outputFilename )
writer.Update()

print ("EOF.")