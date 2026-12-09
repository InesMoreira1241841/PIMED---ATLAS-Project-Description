""" MG_ImageViewer_v2.py """

import os
import vtk

# Incidências
INCIDENCES = {
    "1": ("IM1", "CC Direita"),
    "2": ("IM2", "CC Esquerda"),
    "3": ("IM3", "MLO Direita"),
    "4": ("IM4", "MLO Esquerda"),
}
          
INPUTDIR  = "./mammo_vtk/"      

current_image = 0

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

imageViewer.GetRenderWindow().SetWindowName('mammo - Image Viewer v2')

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
def LoadImage( img_id ):

    global current_image

    key = str(img_id)

    if key not in INCIDENCES:
        print("Invalid incidence:", img_id)
        return
    
    filename, incidence = INCIDENCES[key]
    inputFilename = INPUTDIR + "%s.vtk" % filename

    # Check file existence
    if not os.path.isfile(inputFilename):
        print("ERROR: File not found:", inputFilename)
        return
    
    print("Reading:", inputFilename)
    reader = vtk.vtkStructuredPointsReader()
    reader.SetFileName(inputFilename)
    try:
        reader.Update()
    except Exception as error:
        print("ERROR reading VTK image:", error)
        return

    vtkimg = vtk.vtkImageData()
    vtkimg = reader.GetOutput()

    # Validate image
    if vtkimg is None or vtkimg.GetNumberOfPoints() == 0:
        print("ERROR: Empty or invalid image")
        return
    
    scalars = vtkimg.GetPointData().GetScalars()
    if scalars is None:
        print("ERROR: Image has no scalar data")
        return
    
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

    # Window / Level
    # --------------------------------------------------
    window = srange[1] - srange[0]
    level  = 0.5 * (srange[1] + srange[0])
    
    # Update Annotations
    # --------------------------------------------------
    cornerAnnotation.SetText( 2, incidence + " (" + filename + ")" )
    cornerAnnotation.SetText( 0, "<window>\n<level>" )
    cornerAnnotation.SetText(1, "")
    
    # Update Image Viewer
    # --------------------------------------------------
    imageViewer.SetInputData(vtkimg)    
    imageViewer.SetColorWindow( max(window, 1) )
    imageViewer.SetColorLevel( level )
    imageViewer.GetRenderWindow().SetWindowName(
        "Mammography Viewer - " + incidence
    )
    
    imageViewer.Render() 
    
    # Update Camera - FIT IMAGE TO WINDOW
    # --------------------------------------------------
    renderer = imageViewer.GetRenderer()
    camera = renderer.GetActiveCamera()  

    # Get image dimensions
    bounds = vtkimg.GetBounds()

    # Center camera on image
    centerX = 0.5 * (bounds[0] + bounds[1])
    centerY = 0.5 * (bounds[2] + bounds[3])
    
    # Preserve current zoom level
    if current_image == 0:
        # Initial image: fit image to window
        imageHeight = bounds[3] - bounds[2]
        parallelScale = 0.5 * imageHeight
    else:
        # Keep previous zoom
        parallelScale = camera.GetParallelScale()

    # Enable parallel projection      
    camera.ParallelProjectionOn()
    camera.SetViewUp(0, -1, 0) 
       
    camera.SetFocalPoint(centerX, centerY, 0)
    camera.SetPosition(centerX, centerY, -1)
    camera.SetParallelScale(parallelScale)

    renderer.ResetCameraClippingRange()

    # Render
    # --------------------------------------------------    
    current_image = int(index)
    print("Loaded:", incidence)

# --------------------------------------------------
# Mouse position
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
# Keyboard Incidence Selection
# --------------------------------------------------
def KeyPress(obj, event):

    key = iren.GetKeySym()

    if key in INCIDENCES:
        LoadImage(int(key))

iren.AddObserver( vtk.vtkCommand.KeyPressEvent, KeyPress )

# --------------------------------------------------
# Initialize
# --------------------------------------------------
iren.Initialize()

# Load first image after initialization
LoadImage(1)

iren.Start()

print("EOF.")
