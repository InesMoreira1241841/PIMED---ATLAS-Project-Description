""" vtkContour.py """

# This example illustrates the use of the class vtkContourFilter
# to generate an polygonal mesh (vtkPolyData) from a 3D image based
# on a given isovalue. For CT images, isovalues are Hounsfield Units (HU).

import vtk

dataset = 'leon25'
# dataset = 'tagt'

inputFilename  = '../input/%s.vtk' % dataset
outputFilename = './%s_isosurface.vtk' % dataset

isovalue = -400    # HU, Lungs, Skin, ...
# isovalue = 150   # HU, Bones

# --------------------------------------------------
# Read VTK Image (input)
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
# VTK Contour
# --------------------------------------------------
contourFilter = vtk.vtkContourFilter()
contourFilter.SetInputData( vtkimg )
contourFilter.SetValue(0, isovalue)
contourFilter.Update()

isosurface = vtk.vtkPolyData()
isosurface = contourFilter.GetOutput()

# VTK PolyData Info
# --------------------------------------------------
num_points = isosurface.GetNumberOfPoints()
num_cells  = isosurface.GetNumberOfCells()

print ('VTK polydata info:')
print ('  points =', num_points )
print ('  cells  =', num_cells )
print ('')

# --------------------------------------------------
# Write VTK PolyData
# --------------------------------------------------
print('Writing:', outputFilename)
writer = vtk.vtkPolyDataWriter()
writer.SetInputData( isosurface )
writer.SetFileName( outputFilename )
writer.Update()

# --------------------------------------------------
# VTK visuialization pipeline
# --------------------------------------------------

# Create mappers
outlineMapper = vtk.vtkPolyDataMapper()
outlineMapper.SetInputData( outline )

surfaceMapper = vtk.vtkPolyDataMapper()
surfaceMapper.SetInputData( isosurface )
surfaceMapper.ScalarVisibilityOff()

# Create actors and connect mappers
outlineActor = vtk.vtkActor()
outlineActor.SetMapper( outlineMapper )
outlineActor.GetProperty().SetColor(0.5, 0.5, 0.5)

surfaceActor = vtk.vtkActor()
surfaceActor.SetMapper( surfaceMapper )
surfaceActor.GetProperty().SetColor(1,1,1) # RGB
surfaceActor.GetProperty().SetOpacity( 1.0 )

# Create a renderer, and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.0, 0.0, 0.0) # RGB
ren.AddActor( outlineActor )
ren.AddActor( surfaceActor )

# Create a render window
renWin = vtk.vtkRenderWindow()
renWin.SetWindowName("VTK Rendering")
renWin.SetSize( 512, 512 )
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
        writer.SetFileName( 'vtkContour.png' )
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

