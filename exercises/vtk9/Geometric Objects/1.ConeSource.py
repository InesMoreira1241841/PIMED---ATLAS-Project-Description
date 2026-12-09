""" vtkConeSource.py """

import vtk

# --------------------------------------------------
# Generate data
# --------------------------------------------------

# Generate polygon data for a cone
cone = vtk.vtkConeSource()
cone.SetHeight( 2.0 )
cone.SetRadius( 1.0 )
cone.SetResolution( 20 )
cone.SetCenter( 0.0, 0.0, 0.0)
cone.SetDirection( 0, 1, 0)
# cone.SetAngle( 90 )
cone.SetCapping( 1 )

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create a mapper for the cone data
coneMapper = vtk.vtkPolyDataMapper()
coneMapper.SetInputConnection( cone.GetOutputPort() )

# Connect the mapper to an actor
coneActor = vtk.vtkActor()
coneActor.SetMapper( coneMapper )
coneActor.GetProperty().SetColor(1.0, 0, 0)
#coneActor.RotateX(30.0)
#coneActor.RotateY(-45.0)

# Create axes actor
axesActor = vtk.vtkAxesActor()

# Create a renderer and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0, 0, 0)
ren.AddActor( coneActor )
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
contador = 0

def Screenshot(obj, ev):
    
    global contador 
    
    if iren.GetKeyCode() == "s":
        w2if = vtk.vtkWindowToImageFilter()
        w2if.SetInput( renWin )
        w2if.Update()
        
        contador += 1
        
        writer = vtk.vtkPNGWriter()
        writer.SetFileName( 'ConeSource_%i.png' % contador )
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