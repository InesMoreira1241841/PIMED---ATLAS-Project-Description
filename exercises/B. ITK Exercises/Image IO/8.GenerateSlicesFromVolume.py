""" GenerateSlicesFromVolume.py """

import itk

inputFilename  = "../input/tagt.vtk"
outputPrefix   = "tagt_slice_"
extension      = ".png"
fileNameFormat = "../output/" + outputPrefix + "%d" + extension


# ITK Image types
InputImageType  = itk.Image[itk.SS, 3]
OutputImageType = itk.Image[itk.UC, 2]

# Read input ITK Image
print ("Reading:", inputFilename)
ReaderType = itk.ImageFileReader[InputImageType]
reader = ReaderType.New()
reader.SetFileName( inputFilename )
reader.Update()

# Rescale Intensity
RescaleFilterType = itk.RescaleIntensityImageFilter[InputImageType, OutputImageType]
rescaler = RescaleFilterType.New()
rescaler.SetInput( reader.GetOutput() )
rescaler.SetOutputMinimum( 0 )
rescaler.SetOutputMaximum( 255 )
rescaler.UpdateLargestPossibleRegion()

region = reader.GetOutput().GetLargestPossibleRegion()
size = region.GetSize()

fnames = itk.NumericSeriesFileNames.New()
fnames.SetStartIndex( 0 )
fnames.SetEndIndex( size[2] - 1 )
fnames.SetIncrementIndex( 1 ) 
fnames.SetSeriesFormat( fileNameFormat )

# Write ITK output Images
print ("Writing ITK images...")
WriterType = itk.ImageSeriesWriter[OutputImageType, OutputImageType]
writer = WriterType.New()
writer.SetInput( rescaler.GetOutput() )
writer.SetFileNames( fnames.GetFileNames() )
writer.Update()

print ("EOF.")