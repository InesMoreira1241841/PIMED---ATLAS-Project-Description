""" vtkImageViewer2.py """

import vtk

inputFilename = "../input/leon25.vtk"

# --------------------------------------------------
# Read input VTK Image
# --------------------------------------------------
print('Reading:', inputFilename)
reader = vtk.vtkStructuredPointsReader()
reader.SetFileName( inputFilename )
reader.Update()

vtkimg = vtk.vtkImageData()
vtkimg = reader.GetOutput()

# --------------------------------------------------
# VTK Image Viewer 2
# --------------------------------------------------

# Create an interactor
iren = vtk.vtkRenderWindowInteractor()

# Build image viewer and connect to image viewer
imageViewer = vtk.vtkImageViewer2()
imageViewer.SetInputData( vtkimg )

srange = vtkimg.GetScalarRange()
imageViewer.SetColorWindow( (srange[1] - srange[0]) )
imageViewer.SetColorLevel( 0.5 * (srange[1] + srange[0]) )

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

# disable interpolation, so we can see each pixel
imageActor = imageViewer.GetImageActor()
imageActor.InterpolateOff()


orientation = 2
midslice = int( imageViewer.GetSliceMax()/2 )

imageViewer.SetSliceOrientation ( orientation )
# imageViewer.SetSliceOrientationToXY()
# imageViewer.SetSliceOrientationToYZ()
# imageViewer.SetSliceOrientationToXZ()

imageViewer.SetSlice( midslice )
cornerAnnotation.SetText(0, "Slice: %d" % imageViewer.GetSlice())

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
        writer.SetFileName( 'vtkImageViewer2.png' )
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
