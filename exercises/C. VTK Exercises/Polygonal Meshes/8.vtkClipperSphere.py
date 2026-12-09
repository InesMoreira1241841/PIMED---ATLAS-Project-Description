""" vtkClipperSphere.py """

# This example shows how to use the second generation ImplicitPlaneWidget2
# to interactively define the clipping plane for a polydata.
# Based on VTK example:
# https://examples.vtk.org/site/Python/Widgets/ImplicitPlaneWidget2/

import vtk

inputFilename = '../input/meshC1.vtk'

# --------------------------------------------------
# Read VTK polydata
# --------------------------------------------------
print ( 'Reading:', inputFilename )
reader = vtk.vtkPolyDataReader()
reader.SetFileName( inputFilename )
reader.Update()

polydata = vtk.vtkPolyData()
polydata = reader.GetOutput()

# VTK PolyData Info
# --------------------------------------------------
num_points = polydata.GetNumberOfPoints()
num_cells  = polydata.GetNumberOfCells()

print ('VTK polydata info:')
print ('  points =', num_points )
print ('  cells  =', num_cells )
print ('')

# VTK PolyData Outline
# --------------------------------------------------
outlineFilter = vtk.vtkOutlineFilter()
outlineFilter.SetInputData( polydata )
outlineFilter.Update()

outline = vtk.vtkPolyData()
outline = outlineFilter.GetOutput()

# Compute the center of Outline
centerOfMassFilter = vtk.vtkCenterOfMass()
centerOfMassFilter.SetInputData( outline )
centerOfMassFilter.Update()

centerOfOutline = centerOfMassFilter.GetCenter()

# --------------------------------------------------
# VTK Clip PolyData (sphere)
# --------------------------------------------------

# Create a sphere
center = centerOfOutline
radius = 10

# Sphere
sphere = vtk.vtkSphere()
sphere.SetCenter( center )
sphere.SetRadius( radius )
    
# Clip polydata with sphere
clipper = vtk.vtkClipPolyData()
clipper.SetInputData( polydata )
clipper.SetClipFunction( sphere )
clipper.InsideOutOn()
clipper.GenerateClippedOutputOn()
clipper.Update()

# clip1 = vtk.vtkPolyData()
# clip1 = clipper.GetOutput()

# clip2 = vtk.vtkPolyData()
# clip2 = clipper.GetClippedOutput()

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create mappers
outlineMapper = vtk.vtkPolyDataMapper()
outlineMapper.SetInputData( outline )

mapper1 = vtk.vtkPolyDataMapper()
mapper1.SetInputConnection( clipper.GetOutputPort() )

mapper2 = vtk.vtkPolyDataMapper()
mapper2.SetInputConnection( clipper.GetClippedOutputPort() )

# Create actors and connect mappers
outlineActor = vtk.vtkActor()
outlineActor.SetMapper( outlineMapper )
outlineActor.GetProperty().SetColor(0.5, 0.5, 0.5)

actor1 = vtk.vtkActor()
actor1.SetMapper( mapper1 )
actor1.GetProperty().SetColor( 1.0, 0.0, 0.0 )
actor1.GetProperty().SetOpacity( 1.0 )

actor2 = vtk.vtkActor()
actor2.SetMapper( mapper2 )
actor2.GetProperty().SetColor(0,1,0)
actor2.GetProperty().SetOpacity( 1.0 )

# Create a renderer, and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.0, 0.2, 0.4)
ren.AddActor( outlineActor )
ren.AddActor( actor1 )
ren.AddActor( actor2 )

# Create a render window
renWin = vtk.vtkRenderWindow()
renWin.SetWindowName("VTK Rendering")
renWin.SetSize( 512, 512 )
renWin.AddRenderer( ren )

# Create an interactor
iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow( renWin )

# --------------------------------------------------
# Sphere widget
# --------------------------------------------------
class SWCallback:
    def __init__(self, sphere):
        self.sphere = sphere
        
    def __call__(self, caller, ev):
        # rep = caller.GetRepresentation()
        self.sphere.SetRadius( caller.GetRadius() )
        self.sphere.SetCenter( caller.GetCenter() )

# The callback will do the work.
sphereCallback = SWCallback( sphere )

sphereWidget = vtk.vtkSphereWidget()
sphereWidget.SetCenter( sphere.GetCenter() )
sphereWidget.SetRadius( sphere.GetRadius() )
sphereWidget.SetRepresentationToWireframe()
# sphereWidget.SetRepresentationToSurface()
sphereWidget.GetSphereProperty().SetOpacity( 0.5 )
sphereWidget.SetInteractor( iren )
sphereWidget.AddObserver( 'InteractionEvent', sphereCallback )

# --------------------------------------------------
# Screenshot
# --------------------------------------------------
def Screenshot(obj, ev):
    if iren.GetKeyCode() == "s":
        w2if = vtk.vtkWindowToImageFilter()
        w2if.SetInput( renWin )
        w2if.Update()
        writer = vtk.vtkPNGWriter()
        writer.SetFileName( 'vtkClipperSphere.png' )
        writer.SetInputData( w2if.GetOutput() )
        writer.Write()

iren.AddObserver( 'KeyPressEvent', Screenshot, 1)
            
# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()
renWin.Render()
sphereWidget.On()
iren.Start()
      
print('EOF.')
