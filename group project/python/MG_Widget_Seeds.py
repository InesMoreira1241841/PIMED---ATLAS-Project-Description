""" MG_Widget_Seeds.py """

# Based on MG_ImageViewer_v1.py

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

MAX_NUM_SEEDS = 3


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

    
# # --------------------------------------------------
# # Initial camera configuration
# # --------------------------------------------------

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
# Seed Widget
# --------------------------------------------------

# Handle representation (2D)
handle_rep = vtk.vtkPointHandleRepresentation2D()
handle_rep.GetProperty().SetColor(1, 0, 0)
handle_rep.GetProperty().SetLineWidth( 2 )

# Seed representation
seed_rep = vtk.vtkSeedRepresentation()
seed_rep.SetHandleRepresentation( handle_rep )

# Seed widget
seed_widget = vtk.vtkSeedWidget()
seed_widget.SetInteractor(iren)
seed_widget.SetCurrentRenderer(renderer)
seed_widget.SetRepresentation(seed_rep)

# Seed labels
seed_labels = []
for i in range(MAX_NUM_SEEDS):
    label = vtk.vtkTextActor()
    label.SetInput(f"S{i}")
    prop = label.GetTextProperty()
    prop.SetColor(1, 1, 0)
    prop.SetFontSize(14)
    prop.SetBold(True)
    prop.SetShadow(True)
    renderer.AddViewProp(label)
    seed_labels.append(label)
    
def get_seed_coordinates():
    N = seed_rep.GetNumberOfSeeds()
    points = []
    if N == 0:
        return None
    for n in range(N):
        handle = seed_rep.GetHandleRepresentation( n )
        pos = handle.GetWorldPosition()
        points.append( pos[:3] )
        print("Seed %d (mm): x = %.2f, y = %.2f, z = %.2f"
              % (n, pos[0], pos[1], pos[2]))
    print("")
    return points


def update_seed_labels():

    N = seed_rep.GetNumberOfSeeds()

    # Update label positions
    for n in range(N):
        handle = seed_rep.GetHandleRepresentation( n )
        i, j = handle.GetDisplayPosition()
        seed_labels[n].SetDisplayPosition(
            int(i + 10),
            int(j + 10)
        )

# Called after a seed is placed
def on_place_point(obj, event):
    update_seed_labels()
    if seed_rep.GetNumberOfSeeds() >= MAX_NUM_SEEDS:
        seed_widget.CompleteInteraction()

seed_widget.AddObserver(
    vtk.vtkCommand.PlacePointEvent,
    on_place_point
)

def on_seed_interaction(obj, event):
    get_seed_coordinates()
    update_seed_labels()

seed_widget.AddObserver(
    vtk.vtkCommand.InteractionEvent,
    on_seed_interaction
)


def on_camera_modified(obj, event):
    update_seed_labels()

camera.AddObserver(
    vtk.vtkCommand.ModifiedEvent,
    on_camera_modified
)


def on_mouse_interaction(obj, event):
    update_seed_labels()
    
iren.AddObserver(
    vtk.vtkCommand.MouseMoveEvent,
    on_mouse_interaction
)


# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()

imageViewer.Render()

# Activate widget
seed_widget.On()

iren.Start()

print('--------------------------------------------')
get_seed_coordinates()

print('EOF.')
