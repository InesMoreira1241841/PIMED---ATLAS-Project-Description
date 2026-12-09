""" RotationalExtrusion.py """

import vtk

# --------------------------------------------------
# Generate data
# --------------------------------------------------

# Generate polygon data for a disk
source = vtk.vtkDiskSource()
source.SetInnerRadius( 0.0 )
source.SetOuterRadius( 1.0 )
source.SetRadialResolution( 10 )
source.SetCircumferentialResolution( 6 )
source.Update()

# Rotational Extrusion
rotExtrusion = vtk.vtkRotationalExtrusionFilter()
rotExtrusion.SetInputData( source.GetOutput() )
rotExtrusion.SetResolution( 200 )   # 10
rotExtrusion.SetAngle( 90 )         # 240
rotExtrusion.SetTranslation( 3 )
rotExtrusion.Update()

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create a mapper for the output of the extrusion filter
mapper = vtk.vtkPolyDataMapper()
mapper.SetInputData( rotExtrusion.GetOutput() )

# Connect the mapper to an actor
actor = vtk.vtkActor()
actor.SetMapper( mapper )
actor.GetProperty().SetColor(1.0, 1.0, 1.0)

# Create axes actor
axesActor = vtk.vtkAxesActor()

# Create a renderer and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.1, 0.2, 0.4)
ren.AddActor( actor )
# ren.AddActor( axesActor )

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
        writer.SetFileName( 'RotationalExtrusion.png' )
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

