""" MG_ImageViewer_v1.py """

import vtk

# Incidências
INCIDENCES = {
    "1": ("IM1", "CC Direita"),
    "2": ("IM2", "CC Esquerda"),
    "3": ("IM3", "MLO Direita"),
    "4": ("IM4", "MLO Esquerda"),
}
          
INPUTDIR  = "./mammo_vtk/"      

img_id = 4


# --------------------------------------------------
# VTK Image Viewer
# --------------------------------------------------
# Create Interactor
iren = vtk.vtkRenderWindowInteractor()

# Build Image Viewer
imageViewer = vtk.vtkImageViewer2()
imageViewer.SetupInteractor( iren )

# Initial window size
imageViewer.SetSize(600, 800)

# Annotations
cornerAnnotation = vtk.vtkCornerAnnotation()
cornerAnnotation.SetLinearFontScaleFactor( 2 )
cornerAnnotation.SetNonlinearFontScaleFactor( 1 )
cornerAnnotation.SetMaximumFontSize( 15 )
cornerAnnotation.GetTextProperty().SetColor( 1, 1, 1)

imageViewer.GetRenderer().AddViewProp( cornerAnnotation )

# Disable interpolation
imageViewer.GetImageActor().InterpolateOff()


# --------------------------------------------------
# Read input VTK Image
# --------------------------------------------------
filename, incidence = INCIDENCES[str(img_id)]
inputFilename = INPUTDIR + "%s.vtk" % filename

print('Reading:', inputFilename)
reader = vtk.vtkStructuredPointsReader()
reader.SetFileName( inputFilename )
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
    
print('VTK Image Info:')
print('  origin  =', origin )
print('  spacing =', spacing )
print('  size    =', size )
print('  bounds  =', bounds )
print('  extent  =', extent )
print('  vrange  =', vrange )
print('  srange  =', srange )
print('')


# --------------------------------------------------
# Update image viewer
# --------------------------------------------------
# Update Window / Level
window = srange[1] - srange[0]
level  = 0.5 * (srange[1] + srange[0])

# Update annotation
cornerAnnotation.SetText( 2, incidence + " (" + filename + ")" )
cornerAnnotation.SetText( 0, "<window>\n<level>" )

imageViewer.SetInputData(vtkimg)
imageViewer.SetColorWindow( max(window, 1) )
imageViewer.SetColorLevel( level )
imageViewer.GetRenderWindow().SetWindowName(
    "Mammography Viewer - " + incidence
)
    
imageViewer.Render()


# --------------------------------------------------
# Update Camera - FIT IMAGE TO WINDOW
# --------------------------------------------------
renderer = imageViewer.GetRenderer()

# Get image physical dimensions
bounds = vtkimg.GetBounds()

# Center camera on image
centerX = 0.5 * (bounds[0] + bounds[1])
centerY = 0.5 * (bounds[2] + bounds[3])
# Calculate scale
imageHeight = bounds[3] - bounds[2]    
parallelScale = 0.5 * imageHeight

# Enable parallel projection
camera = renderer.GetActiveCamera()    
camera.ParallelProjectionOn()
camera.SetViewUp(0, -1, 0) 
   
camera.SetFocalPoint(centerX, centerY, 0)
camera.SetPosition(centerX, centerY, -1)
camera.SetParallelScale(parallelScale * 1.0)

renderer.ResetCameraClippingRange()

    
# --------------------------------------------------
# Initial camera configuration
# --------------------------------------------------

def MouseMove(obj, event):
    
    x, y = iren.GetEventPosition()

    renderer = imageViewer.GetRenderer()
    renderer.SetDisplayPoint(x, y, 0)
    renderer.DisplayToWorld()

    world = renderer.GetWorldPoint()
    
    if abs(world[3]) < 1e-12:
        cornerAnnotation.SetText(1, "")
        imageViewer.Render()
        return
    
    x = world[0] / world[3]
    y = world[1] / world[3]

    # Image bounds in physical coordinates
    vtkimg = imageViewer.GetInput()
    
    if vtkimg is None:
        return
    
    bounds = vtkimg.GetBounds()

    # Check image limits
    if (bounds[0] <= x <= bounds[1] and bounds[2] <= y <= bounds[3]):
        text = "Position (mm):\nx = %.2f , y = %.2f" % (x, y)
    else:
        text = "Position (mm):\nOut of image!"
        
    cornerAnnotation.SetText( 1, text )
    
    imageViewer.Render()
        
iren.AddObserver( vtk.vtkCommand.MouseMoveEvent, MouseMove )


# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()
imageViewer.Render()
iren.Start()

print('EOF.')
