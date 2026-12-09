''' vtkVolumeRayCastIntensity.py '''

import vtk

inputFilename = "../input/leon25.vtk"

# --------------------------------------------------
# Read input VTK Image
# --------------------------------------------------
print('Reading:', inputFilename)
reader = vtk.vtkStructuredPointsReader()
reader.SetFileName( inputFilename )
reader.Update()

vtkimg = vtk.vtkImageData()
vtkimg = reader.GetOutput()

# VTK Image Outline
# --------------------------------------------------
outlineFilter = vtk.vtkOutlineFilter()
outlineFilter.SetInputData( vtkimg )
outlineFilter.Update()

outline = vtk.vtkPolyData()
outline = outlineFilter.GetOutput()

# --------------------------------------------------
# Volume Ray-Cast
# --------------------------------------------------
# The mapper/ray-cast function knows how to render the data.
# Select the VolumeRayCastMapper and blend mode. 
# Only Composite, MIP, MinIP and additive modes are supported 
# by the fixed point implementation.

# volumeMapper = vtk.vtkFixedPointVolumeRayCastMapper()
volumeMapper = vtk.vtkGPUVolumeRayCastMapper()
volumeMapper.SetInputData( vtkimg )
volumeMapper.SetBlendModeToMaximumIntensity()
# volumeMapper.SetBlendModeToAverageIntensity()

# The volume is a vtkProp3D and holds the mapper and the property.
# It can be used to position/orient the volume in world coordinates.

volume = vtk.vtkVolume()
volume.SetMapper( volumeMapper )

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create mappers
outlineMapper = vtk.vtkPolyDataMapper()
outlineMapper.SetInputData( outline )

# Create actors and connect mappers
outlineActor = vtk.vtkActor()
outlineActor.SetMapper( outlineMapper )
outlineActor.GetProperty().SetColor(0.5, 0.5, 0.5)

# Create a renderer and add actors to it
ren = vtk.vtkRenderer()
# ren.SetBackground( 0.1, 0.2, 0.4 )
ren.AddActor( outlineActor )
ren.AddViewProp( volume )

# Create a render window and add renderers to it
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
        writer.SetFileName( 'vtkVolumeRayCastIntensity.png' )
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
