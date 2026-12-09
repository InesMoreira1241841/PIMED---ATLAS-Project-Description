""" vtkSphereSource """

import vtk

# --------------------------------------------------
# Generate data
# --------------------------------------------------

# Generate polygon data for a sphere
sphere = vtk.vtkSphereSource()
sphere.SetRadius( 0.5 )
sphere.SetCenter( 0.0, 0.0, 0.0 )
sphere.SetStartTheta( 0 )
sphere.SetEndTheta( 360  ) # 360
sphere.SetThetaResolution( 36 )
sphere.SetStartPhi( 0 )
sphere.SetEndPhi( 180 ) # 180
sphere.SetPhiResolution( 18 )
sphere.SetLatLongTessellation( 1 )

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create a mapper for the sphere data
sphereMapper = vtk.vtkPolyDataMapper()
sphereMapper.SetInputConnection( sphere.GetOutputPort() )

# Connect the mapper to an actor
sphereActor = vtk.vtkActor()
sphereActor.SetMapper( sphereMapper )
sphereActor.GetProperty().SetColor(1.0, 1.0, 1.0)

# Create axes actor
axesActor = vtk.vtkAxesActor()

# Create a renderer and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.1, 0.2, 0.4)
ren.AddActor( sphereActor )
ren.AddActor( axesActor )

# Create a render window
renWin = vtk.vtkRenderWindow()
renWin.SetWindowName("VTK Rendering")
renWin.SetSize(512, 512)
renWin.AddRenderer( ren )

# Create an interactor
iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow( renWin )

# --------------------------------------------------
# Screenshot
# --------------------------------------------------
def Screenshot(obj, ev):
    if iren.GetKeyCode() == "s":
        w2if = vtk.vtkWindowToImageFilter()
        w2if.SetInput( renWin )
        w2if.Update()
        writer = vtk.vtkPNGWriter()
        writer.SetFileName( 'SphereSource.png' )
        writer.SetInputData( w2if.GetOutput() )
        writer.Write()

iren.AddObserver( vtk.vtkCommand.KeyPressEvent, Screenshot, 1)
            
# --------------------------------------------------
# Initialize the interactor and start rendering
# --------------------------------------------------
iren.Initialize()
renWin.Render()
iren.Start()

print('EOF.')


