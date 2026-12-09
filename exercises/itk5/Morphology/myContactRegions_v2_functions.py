import itk

# ITK Image type
Dimension = 3
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

def ReadImage( inputFilename ):
    # Read ITK Image
    print ("Reading:", inputFilename)
    reader = itk.ImageFileReader[ImageType].New()
    reader.SetFileName( inputFilename )
    reader.Update()
    return reader.GetOutput()

def WriteImage( output, outputFilename ):
    # Write ITK Image
    print ("Writing:", outputFilename)
    writer = itk.ImageFileWriter[ImageType].New()
    writer.SetInput( output )
    writer.SetFileName( outputFilename )
    writer.Update()
    
def GetDilatedMask( img, label, radius ):
    
    print( "label = ", label)
    
    print ("Binary Threshold")
    threshold = itk.BinaryThresholdImageFilter[ImageType, ImageType].New()
    threshold.SetLowerThreshold( label )
    threshold.SetUpperThreshold( label )
    threshold.SetOutsideValue( 0 )
    threshold.SetInsideValue( 1 )
    threshold.SetInput( img )
    threshold.Update()

    # Structuring Element
    StructuringElementType = itk.FlatStructuringElement[ Dimension ]
    structuringElement = StructuringElementType.Ball( radius )

    print ("Binary Dilation")
    dilateFilter = itk.BinaryDilateImageFilter[ImageType, ImageType, StructuringElementType].New()
    dilateFilter.SetKernel( structuringElement )
    dilateFilter.SetDilateValue( 1 )
    dilateFilter.SetInput( threshold.GetOutput() )
    dilateFilter.Update()
    return dilateFilter.GetOutput()

def AndFilter( mask1, mask2 ):
    # Filtro AND
    print ("Filtro AND")
    andFilter = itk.AndImageFilter[ImageType, ImageType, ImageType].New()
    andFilter.SetInput1( mask1 )
    andFilter.SetInput2( mask2 )
    andFilter.Update()
    return andFilter.GetOutput()

def GetContactRegion( img, label1, label2, radius ):
    dilated_mask1 = GetDilatedMask( img, label1, radius )
    dilated_mask2 = GetDilatedMask( img, label2, radius )
    contact_regions = AndFilter( dilated_mask1, dilated_mask2 )
    return contact_regions