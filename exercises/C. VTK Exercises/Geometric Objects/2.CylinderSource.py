""" vtkCylinderSource.py """

import vtk

# --------------------------------------------------
# Generate data
# --------------------------------------------------

# Generate polygon data for a cylinder
cylinder = vtk.vtkCylinderSource()
cylinder.SetHeight( 1 )
cylinder.SetRadius( 0.5 )
cylinder.SetCenter(0.0, 0.0, 0.0)
cylinder.SetResolution( 36 )
cylinder.SetCapping( 0 )

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create a mapper for the cylinder data
cylinderMapper = vtk.vtkPolyDataMapper()
cylinderMapper.SetInputConnection( cylinder.GetOutputPort() )

# Here we set its color and rotate it -22.5 degrees.
cylinderActor = vtk.vtkActor()
cylinderActor.SetMapper(cylinderMapper)
cylinderActor.GetProperty().SetColor(1.0, 1.0, 1.0)
#cylinderActor.RotateX(30.0)
#cylinderActor.RotateY(-45.0)

# Create axes actor
axesActor = vtk.vtkAxesActor()

# Create a renderer and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.1, 0.2, 0.4)
ren.AddActor( cylinderActor )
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
        writer.SetFileName( 'CylinderSource.png' )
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