""" vtkClipperPlane.py """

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
# VTK Clip PolyData (plane)
# --------------------------------------------------

# Create a plane (normal to OX axis)
origin = centerOfOutline
normal = [1.0, 0.0, 0.0] 

plane = vtk.vtkPlane()
plane.SetOrigin( origin )
plane.SetNormal( normal )

# Clip polydata with plane
clipper = vtk.vtkClipPolyData()
clipper.SetInputData( polydata )
clipper.SetClipFunction( plane )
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
# Implicit Plane Widget
# --------------------------------------------------
class IPWCallback:
    def __init__(self, plane):
        self.plane = plane
        
    def __call__(self, caller, ev):
        rep = caller.GetRepresentation()
        rep.GetPlane( self.plane )

# The callback will do the work.
planeCallback = IPWCallback( plane )

rep = vtk.vtkImplicitPlaneRepresentation()
rep.SetNormal( plane.GetNormal() )
rep.SetOrigin( plane.GetOrigin() )
rep.SetPlaceFactor( 1 )
rep.PlaceWidget( outlineActor.GetBounds() )
rep.DrawPlaneOn()
rep.ScaleEnabledOff()
rep.TubingOff()

planeWidget = vtk.vtkImplicitPlaneWidget2()
planeWidget.SetRepresentation( rep )
planeWidget.SetInteractor( iren )
planeWidget.AddObserver( 'InteractionEvent', planeCallback )

# --------------------------------------------------
# Screenshot
# --------------------------------------------------
def Screenshot(obj, ev):
    if iren.GetKeyCode() == "s":
        w2if = vtk.vtkWindowToImageFilter()
        w2if.SetInput( renWin )
        w2if.Update()
        writer = vtk.vtkPNGWriter()
        writer.SetFileName( 'vtkClipperPlane.png' )
        writer.SetInputData( w2if.GetOutput() )
        writer.Write()

iren.AddObserver( vtk.vtkCommand.KeyPressEvent, Screenshot, 1)
            
# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()
renWin.Render()
planeWidget.On()
iren.Start()
      
print('EOF.')
