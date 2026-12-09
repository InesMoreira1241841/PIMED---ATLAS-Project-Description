""" vtkDICOMImageReader.py """

# This example illustrates the use of the class vtkDICOMImageReader
# First, unzip the file pablo-dcm.zip

import vtk

dicomdir = '../input/pablo1_dcm'

# --------------------------------------------------
# Read VTK DICOM Serie
# --------------------------------------------------
reader = vtk.vtkDICOMImageReader()
reader.SetDirectoryName( dicomdir )
reader.Update()

vtkimg = vtk.vtkImageData()
vtkimg = reader.GetOutput()

# VTK Image Info
# --------------------------------------------------
origin  = vtkimg.GetOrigin()
spacing = vtkimg.GetSpacing()
size    = vtkimg.GetDimensions()
bounds  = vtkimg.GetBounds()
extent  = vtkimg.GetExtent()
vrange  = vtkimg.GetPointData().GetScalars().GetValueRange()
srange  = vtkimg.GetScalarRange()

print ('VTK Image Info:')
print ('  origin  =', origin )
print ('  spacing =', spacing )
print ('  size    =', size )
print ('  bounds  =', bounds )
print ('  extent  =', extent )
print ('  vrange  =', vrange )
print ('  srange  =', srange )
print ('')

# --------------------------------------------------
# VTK Image Viewer 2
# --------------------------------------------------

# Create an interactor
iren = vtk.vtkRenderWindowInteractor()

# Build image viewer and connect to image viewer
imageViewer = vtk.vtkImageViewer2()
imageViewer.SetInputData( vtkimg )
# imageViewer.SetInterpolationOff()

srange = vtkimg.GetScalarRange()
imageViewer.SetColorWindow( (srange[1] - srange[0]) )
imageViewer.SetColorLevel( 0.5 * (srange[1] + srange[0]) )

# disable interpolation, so we can see each pixel
imageActor = imageViewer.GetImageActor()
imageActor.InterpolateOff()

# Annotate the image with window/level and mouse over pixel information
cornerAnnotation = vtk.vtkCornerAnnotation()
cornerAnnotation.SetLinearFontScaleFactor( 2 )
cornerAnnotation.SetNonlinearFontScaleFactor( 1 )
cornerAnnotation.SetMaximumFontSize( 15 )
cornerAnnotation.SetText( 2, "<window>\n<level>" )
cornerAnnotation.GetTextProperty().SetColor( 1, 1, 1)

# Setup image viewer
imageViewer.SetupInteractor( iren )
imageViewer.SetSize(512, 512)
imageViewer.GetRenderer().AddViewProp( cornerAnnotation )
imageViewer.GetRenderWindow().SetWindowName( 'vtkImageViewer2' )

orientation = 2
imageViewer.SetSliceOrientation ( orientation )
# imageViewer.SetSliceOrientationToXY()
# imageViewer.SetSliceOrientationToYZ()
# imageViewer.SetSliceOrientationToXZ()

midslice = int( imageViewer.GetSliceMax()/2 )
imageViewer.SetSlice( midslice )

imageViewer.GetRenderer().ResetCamera()

# --------------------------------------------------
# Screenshot
# --------------------------------------------------
def Screenshot(obj, ev):
    if iren.GetKeyCode() == "s":
        w2if = vtk.vtkWindowToImageFilter()
        w2if.SetInput( imageViewer.GetRenderWindow() )
        w2if.Update()
        writer = vtk.vtkPNGWriter()
        writer.SetFileName( 'vtkDICOMImageReader.png' )
        writer.SetInputData( w2if.GetOutput() )
        writer.Write()

iren.AddObserver( vtk.vtkCommand.KeyPressEvent, Screenshot, 1)

# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()
imageViewer.Render()
iren.Start()

print('EOF.')

