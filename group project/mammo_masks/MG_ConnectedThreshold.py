""" MG_ConnectedThreshold.py """
                
import itk
import vtk
import numpy as np

# Incidências
INCIDENCES = {
    "1": ("IM1", "CC Direita"),
    "2": ("IM2", "CC Esquerda"),
    "3": ("IM3", "MLO Direita"),
    "4": ("IM4", "MLO Esquerda"),
}
          
INPUTDIR  = "./mammo_vtk/"
OUTPUTDIR = "./mammo_masks/"

radius = 2
margin = 250
upper  = 30


# ITK Image type
Dimension = 2
PixelType = itk.US
ImageType = itk.Image[PixelType, Dimension]

for img_id in [1,2,3,4]:

    filename, incidence = INCIDENCES[str(img_id)]
    
    inputFilename  = INPUTDIR + "%s.vtk" % filename
    outputFilename = OUTPUTDIR + "%s_mask.vtk" % filename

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
    median.SetRadius( radius )
    median.SetInput( reader.GetOutput() )
    median.Update()

    print ("Connected Threshold")
    # ConnectedThresholdImageFilter
    connectedThreshold = itk.ConnectedThresholdImageFilter[ImageType, ImageType].New()
    connectedThreshold.SetReplaceValue( 1 )
    connectedThreshold.SetLower( 0 ) 
    connectedThreshold.SetUpper( upper )
    
    index = itk.Index[Dimension]()
    if img_id in [1,3]:
        index[0] = margin
        index[1] = margin
    else:
        index[0] = size[0] - margin
        index[1] = margin
        
    connectedThreshold.SetSeed( index )
    connectedThreshold.SetInput( median.GetOutput() )
    connectedThreshold.Update() 
    
    print ("Not Filter")
    # NotImageFilter
    notFilter = itk.NotImageFilter[ImageType, ImageType].New()
    notFilter.SetInput( connectedThreshold.GetOutput() )
    notFilter.Update()  
    
    # Write ITK Image
    print ("Writing:", outputFilename)
    writer = itk.ImageFileWriter[ImageType].New()
    writer.SetInput( notFilter.GetOutput() )
    writer.SetFileName( outputFilename )
    writer.Update()

print('EOF.')
