""" vtkImagePlaneWidget.py """

# This example illustrates the use of VTK class vtkImagePlaneWidget

import vtk

inputFilename = "../input/leon25.vtk"

# --------------------------------------------------
# Read VTK Image
# --------------------------------------------------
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

print ('VTK Image Info:')
print ('  origin  =', origin )
print ('  spacing =', spacing )
print ('  size    =', size )
print ('  bounds  =', bounds )
print ('  extent  =', extent )
print ('  vrange  =', vrange )
print ('')

# VTK Image Outline
# --------------------------------------------------
outlineFilter = vtk.vtkOutlineFilter()
outlineFilter.SetInputData( vtkimg )
outlineFilter.Update()

outline = vtk.vtkPolyData()
outline = outlineFilter.GetOutput()

# --------------------------------------------------
# VTK Image Plane Widgets
# --------------------------------------------------
window = 3000
level  = 0

picker = vtk.vtkCellPicker()
picker.SetTolerance(0.005)

planeWidgetX = vtk.vtkImagePlaneWidget()
planeWidgetX.DisplayTextOn()
planeWidgetX.SetInputData( vtkimg )
planeWidgetX.SetPlaneOrientationToXAxes()
planeWidgetX.SetResliceInterpolateToCubic()
planeWidgetX.SetKeyPressActivationValue("x")
planeWidgetX.SetSliceIndex( int(size[0]/2) )
planeWidgetX.SetWindowLevel( window, level )
# planeWidgetX.TextureInterpolateOff()
planeWidgetX.SetPicker(picker)
planeWidgetX.GetPlaneProperty().SetColor(1, 0, 0)

planeWidgetY = vtk.vtkImagePlaneWidget()
planeWidgetY.DisplayTextOn()
planeWidgetY.SetInputData( vtkimg )
planeWidgetY.SetPlaneOrientationToYAxes()
planeWidgetY.SetResliceInterpolateToCubic()
planeWidgetY.SetKeyPressActivationValue("y")
planeWidgetY.SetSliceIndex( int(size[1]/2) )
planeWidgetY.SetWindowLevel( window, level )
planeWidgetY.SetPicker(picker)
planeWidgetY.GetPlaneProperty().SetColor(0, 1, 0)

planeWidgetZ = vtk.vtkImagePlaneWidget()
planeWidgetZ.DisplayTextOn()
planeWidgetZ.SetInputData( vtkimg )
planeWidgetZ.SetPlaneOrientationToZAxes()
planeWidgetZ.SetResliceInterpolateToCubic()
planeWidgetZ.SetKeyPressActivationValue("z")
planeWidgetZ.SetSliceIndex( int(size[2]/2) )
planeWidgetZ.SetWindowLevel( window, level )
planeWidgetZ.SetPicker(picker)
planeWidgetZ.GetPlaneProperty().SetColor(0, 0, 1)

# --------------------------------------------------
# VTK visuialization pipeline
# --------------------------------------------------

# Create mappers
outlineMapper = vtk.vtkPolyDataMapper()
outlineMapper.SetInputData( outline )
outlineMapper.ScalarVisibilityOff()

# Create actors and connect mappers
outlineActor = vtk.vtkActor()
outlineActor.SetMapper( outlineMapper )
outlineActor.GetProperty().SetColor(1,1,1) # RGB
outlineActor.GetProperty().SetColor(0.5,0.5,0.5) # RGB

# Create axes actor
axesActor = vtk.vtkAxesActor()
axesActor.SetTotalLength(20.0, 20.0, 20.0)
axesActor.AxisLabelsOff()

# Create a renderer, and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0,0,0) # RGB
ren.AddActor( outlineActor )
ren.AddActor( axesActor )

# Create a render window and add renderers to it
renWin = vtk.vtkRenderWindow()
renWin.SetWindowName("VTK Rendering")
renWin.SetSize( 512, 512 )
renWin.AddRenderer( ren )

# Create an interactor
iren = vtk.vtkRenderWindowInteractor()
iren.SetRenderWindow( renWin )

planeWidgetX.SetInteractor( iren )
planeWidgetY.SetInteractor( iren )
planeWidgetZ.SetInteractor( iren )

planeWidgetX.On()
planeWidgetY.On()
planeWidgetZ.On()

# --------------------------------------------------
# Screenshot
# --------------------------------------------------
def Screenshot(obj, ev):
    if iren.GetKeyCode() == "s":
        w2if = vtk.vtkWindowToImageFilter()
        w2if.SetInput( renWin )
        w2if.Update()
        writer = vtk.vtkPNGWriter()
        writer.SetFileName( 'vtkImagePlaneWidget.png' )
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






