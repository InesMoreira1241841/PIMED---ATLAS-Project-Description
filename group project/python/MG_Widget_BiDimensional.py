""" MG_Widget_BiDimensional.py """

# Based on MG_ImageViewer_v1.py

# See also: 
# https://examples.vtk.org/site/PythonicAPI/Widgets/BiDimensionalWidget/?utm_source=chatgpt.com
    
import vtk

# Incidências
INCIDENCES = {
    "1": ("IM1", "CC Direita"),
    "2": ("IM2", "CC Esquerda"),
    "3": ("IM3", "MLO Direita"),
    "4": ("IM4", "MLO Esquerda"),
}
          
INPUTDIR  = "../mammo_vtk/"      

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
    
    # imageViewer.Render()
        
iren.AddObserver( vtk.vtkCommand.MouseMoveEvent, MouseMove )


# --------------------------------------------------
# BiDimensional Widget
# --------------------------------------------------
bidim_widget = vtk.vtkBiDimensionalWidget()
bidim_widget.SetInteractor(iren)
bidim_widget.SetCurrentRenderer(renderer)

# Create default representation
bidim_widget.CreateDefaultRepresentation()
bidim_rep = bidim_widget.GetBiDimensionalRepresentation()

# Hide measurement text
bidim_rep.GetTextProperty().SetOpacity(0)
bidim_rep.GetLineProperty().SetColor(0, 1, 1)  # Cian

# Configure handle appearance
for handle in [
    bidim_rep.GetPoint1Representation(),
    bidim_rep.GetPoint2Representation(),
    bidim_rep.GetPoint3Representation(),
    bidim_rep.GetPoint4Representation()
]:
    handle.GetProperty().SetColor(1, 0, 0)
    handle.GetProperty().SetLineWidth( 3 )

# Points labels
bidim_labels = []
for i in range(1, 5):
    label = vtk.vtkTextActor()
    label.SetInput(f"P{i}")
    prop = label.GetTextProperty()
    prop.SetColor(1, 1, 0)
    prop.SetFontSize(14)
    prop.SetBold(True)
    prop.SetShadow(True)
    renderer.AddViewProp(label)
    bidim_labels.append(label)


def get_bidim_coordinates():
    points = []
    for n in range(1, 5):
        # pn = [0.0,0.0,0.0]; bidim_rep.GetPoint1WorldPosition(pn);
        pos = [0.0, 0.0, 0.0]
        getattr( bidim_rep, f"GetPoint{n}WorldPosition" )(pos)
        points.append( pos )
        print("Point P%i (mm): x = %.2f, y = %.2f, z = %.2f"
                      % (n, pos[0], pos[1], pos[2]))
    return points
          
def get_bidim_measurements():
    L1 = bidim_rep.GetLength1()
    L2 = bidim_rep.GetLength2()
    print(f"Length 1: {L1:.2f} mm")
    print(f"Length 2: {L2:.2f} mm")
    print("")
    return L1, L2

def update_bidim_labels():
    for i in range(1, 5):
        pos = [0.0, 0.0, 0.0]
        getattr(
            bidim_rep,
            f"GetPoint{i}DisplayPosition"
        )(pos)
        bidim_labels[i-1].SetDisplayPosition(
            int(pos[0] + 10),
            int(pos[1] + 10)
        )
        
def on_bidim_interaction(obj, event):
    get_bidim_coordinates()
    get_bidim_measurements()
    update_bidim_labels()
    
bidim_widget.AddObserver(
    vtk.vtkCommand.InteractionEvent,
    on_bidim_interaction
)

def on_camera_modified(obj, event):
    update_bidim_labels()

camera.AddObserver(
    vtk.vtkCommand.ModifiedEvent,
    on_camera_modified
)

# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()

imageViewer.Render()

# Activate widget
bidim_widget.On()

iren.Start()

print('--------------------------------------------')
get_bidim_coordinates()
get_bidim_measurements()
    
    
print('EOF.')
