# Brain ATLAS Project
# 
#   Willis.py
#   Template file
#
#   ./python/Willis.py

import itk
import vtk
import numpy as np

import Willis_Analysis as myfuncs

print ("Welcome to the Brain ATLAS Project!")

observer  = "1234567"
dataset   = "BH0011"
algoritmo = "Willis"
labelset  = [1, 17]

# LUT: label, structure, num_expected_objects
LUT = {
       1 : ("OpticEye", 2),
       2 : ("OpticNerve", 2),
       3 : ("OpticChiasm", 1)
       }

inputFilename0 = "../brain/%s_matched.vtk" % ( dataset )
inputFilename1 = "../itksnap/%s_MAN_labels.vtk" % ( dataset )

outputFilename0 = "../results/%s_Landmarks.dat" % ( algoritmo )
outputFilename1 = "../results/%s_Features.dat" % ( algoritmo )
outputFilename2 = "../results/%s_Measures.dat" % ( algoritmo )

# Landmarks
header0 = '# observer dataset structure objeto landmark x(mm) y(mm) z(mm)'
outFile0 = open( outputFilename0, 'w' )
outFile0.write ( header0 )
outFile0.close()

# Features
header1 = '# observer dataset structure objeto feature value'
outFile1 = open( outputFilename1, 'w' )
outFile1.write ( header1 )
outFile1.close()

# Measures
header2 = '# observer dataset algorithm  measure value'
outFile2 = open( outputFilename2, 'w' )
outFile2.write ( header2 )
outFile2.close()

# ITK Image type
Dimension = 3

PixelType = itk.US # MRA and MAN labels
ImageType = itk.Image[PixelType, Dimension]

LabelPixelType = itk.US
LabelImageType = itk.Image[LabelPixelType, Dimension]

# Read ITK image (gray)
print ("Reading:", inputFilename0)
reader0 = itk.ImageFileReader[ImageType].New()
reader0.SetFileName( inputFilename0 )
reader0.Update()

# Read ITK MAN labels
print ("Reading:", inputFilename1)
reader1 = itk.ImageFileReader[LabelImageType].New()
reader1.SetFileName( inputFilename1 )
reader1.Update()

# Abrir ficheiros para acrescentar resultados
outFile0 = open( outputFilename0, 'a' ) # Landmarks
outFile1 = open( outputFilename1, 'a' ) # Features
    
print ("MAIN LOOP...")
for label in labelset:
    
    structure = LUT[label][0]
    num_expected_objects = LUT[label][1]
    
    print ("Processing:", label, structure, num_expected_objects )
    print ("--------------------")

    print ("Binary Threshold")
    binaryThreshold = itk.BinaryThresholdImageFilter[LabelImageType, ImageType].New()
    binaryThreshold.SetLowerThreshold( label )
    binaryThreshold.SetUpperThreshold( label )
    binaryThreshold.SetOutsideValue( 0 )
    binaryThreshold.SetInsideValue( 1 )
    binaryThreshold.SetInput( reader1.GetOutput() )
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
    
    num_objects = relabel.GetNumberOfObjects()
    print ("Number of objects : ", num_objects)
    print ("")
    
    print ("Threshold")
    threshold = itk.ThresholdImageFilter[LabelImageType].New()
    lower = 1 # biggest object
    upper = num_expected_objects
    threshold.ThresholdOutside( lower, upper )
    threshold.SetOutsideValue( 0 )
    threshold.SetInput( relabel.GetOutput() )
    threshold.Update()
    
    # Write ITK Image
    print ("Writing:", "temp.vtk")
    writer = itk.ImageFileWriter[LabelImageType].New()
    writer.SetInput( threshold.GetOutput() )
    writer.SetFileName( "../results/regions/regions_%s.vtk" % structure )
    writer.Update()
    
    # Label map
    LabelObjectType = itk.StatisticsLabelObject[itk.UL, Dimension]
    LabelMapType = itk.LabelMap[LabelObjectType]
    
    myfilter = itk.LabelImageToStatisticsLabelMapFilter[LabelImageType, ImageType, LabelMapType].New()
    myfilter.SetFeatureImage( reader0.GetOutput() ) # imagem gray
    myfilter.SetInput( threshold.GetOutput() ) # Etiquetas a analisar
    myfilter.SetBackgroundValue( 0 )
    myfilter.ComputeFeretDiameterOn()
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
        
        prefix = '%s %s %s objecto%i' % (observer, dataset, structure, objectId)
    
        # Centroid
        Centroid = labelObject.GetCentroid()
        x = Centroid[0]
        y = Centroid[1]
        z = Centroid[2]
        
        mystr0 = '\n%s Centroid %0.3f %0.3f %0.3f' % (prefix, x, y, z)
        outFile0.write( mystr0 )
        
        # Intensity Features
        Mean     = labelObject.GetMean()
        Sigma    = labelObject.GetStandardDeviation()
        Skewness = labelObject.GetSkewness()
        Kurtosis = labelObject.GetKurtosis()
        
        # Geometric Features
        Volume     = labelObject.GetPhysicalSize()
        Elongation = labelObject.GetElongation()
        Roundness  = labelObject.GetRoundness()
        Flatness   = labelObject.GetFlatness()
        Feret      = labelObject.GetFeretDiameter()
    
        EllipsoidDiameter = labelObject.GetEquivalentEllipsoidDiameter()
        Diameter0         = EllipsoidDiameter[0]
        Diameter1         = EllipsoidDiameter[1]
        Diameter2         = EllipsoidDiameter[2]
    
        SphericalRadius = labelObject.GetEquivalentSphericalRadius()
        DiamEquiv = 2*SphericalRadius
        
        outFile1.write( '\n%s Mean %0.2f' % (prefix, Mean) )
        outFile1.write( '\n%s Sigma %0.2f' % (prefix, Sigma) )
        outFile1.write( '\n%s Skewness %0.2f' % (prefix, Skewness) )
        outFile1.write( '\n%s Kurtosis %0.2f' % (prefix, Kurtosis) )
        
        outFile1.write( '\n%s Volume %0.2f' % (prefix, Volume) )
        outFile1.write( '\n%s Elongation %0.2f' % (prefix, Elongation) )
        outFile1.write( '\n%s Roundness %0.2f' % (prefix, Roundness) )
        outFile1.write( '\n%s Flatness %0.2f' % (prefix, Flatness) )
        outFile1.write( '\n%s Feret %0.2f' % (prefix, Feret) )
        outFile1.write( '\n%s Diameter0 %0.2f' % (prefix, Diameter0) )
        outFile1.write( '\n%s Diameter1 %0.2f' % (prefix, Diameter1) )
        outFile1.write( '\n%s Diameter2 %0.2f' % (prefix, Diameter2) )
        outFile1.write( '\n%s DiamEquiv %0.2f' % (prefix, DiamEquiv) )
        
        print ("")

outFile0.close()
outFile1.close()

# MEASURES
landmarks_eyes = myfuncs.GetLandmarksFromFile( outputFilename0, 'OpticEye' )
landmarks_bifs = myfuncs.GetLandmarksFromFile( outputFilename0, 'Bifurcation' )

print( 'landmarks_eyes', landmarks_eyes )
print( 'landmarks_bifs', landmarks_bifs )

ordered_eyes = myfuncs.OpticEyeOrdering( landmarks_eyes )
E1 = ordered_eyes[0] # Left
E2 = ordered_eyes[1] # Right

ordered_bifs = myfuncs.BifurcationOrdering( landmarks_bifs )
B1 = ordered_eyes[0] # Left
B2 = ordered_eyes[1] # Right
B3 = ordered_eyes[2] # Central
B4 = ordered_eyes[3] # Inferior

print( 'ordered_eyes', ordered_eyes )
print( 'ordered_bifs', ordered_bifs )

# distance1
distance1 = myfuncs.DistanceBetweenPoints( B1, B2 )
print( 'distance1', distance1 )

alpha1_deg = myfuncs.AngleBetweenPoints( B3, B1, B2 ) 
print( 'alpha1_deg', alpha1_deg )

alpha2_deg = myfuncs.AngleBetweenPoints( B3, E1, B2 ) 
print( 'alpha2_deg', alpha2_deg )

print ("EOF")