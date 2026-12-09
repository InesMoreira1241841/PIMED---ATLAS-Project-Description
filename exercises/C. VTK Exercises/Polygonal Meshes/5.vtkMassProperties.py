""" vtkMassProperties.py """

# Mass Properties (volume, area and NSI) and Center of Mass of a polydata

import vtk

inputFilename  = '../input/meshC1.vtk'
# inputFilename  = '../input/meshC2.vtk'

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

# Outline
# --------------------------------------------------
outlineFilter = vtk.vtkOutlineFilter()
outlineFilter.SetInputData( polydata )
outlineFilter.Update()

outline = vtk.vtkPolyData()
outline = outlineFilter.GetOutput()

# --------------------------------------------------
# Mass Properties
# --------------------------------------------------
massprops = vtk.vtkMassProperties()
massprops.SetInputData( polydata )
massprops.Update()

volume = massprops.GetVolume()
area   = massprops.GetSurfaceArea()
nsi    = massprops.GetNormalizedShapeIndex()

print ('Mass Properties:')
print ('  volume =', volume )
print ('  area   =', area )
print ('  nsi    =', nsi )
print ('')

# --------------------------------------------------
# Center of mass
# --------------------------------------------------
# Compute the Center of mass
centerOfMassFilter = vtk.vtkCenterOfMass()
centerOfMassFilter.SetInputData( polydata )
centerOfMassFilter.Update()

centerOfMass = centerOfMassFilter.GetCenter()
print ('Center of Mass:')
print( centerOfMass )
print ('')

# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create mappers
outlineMapper = vtk.vtkPolyDataMapper()
outlineMapper.SetInputData( outline )

meshMapper = vtk.vtkPolyDataMapper()
meshMapper.SetInputData( polydata )
# meshMapper.ScalarVisibilityOff()

# Create actors and connect mappers
outlineActor = vtk.vtkActor()
outlineActor.SetMapper( outlineMapper )
outlineActor.GetProperty().SetColor(0.5, 0.5, 0.5)

# Create actors, and connect mappers
meshActor = vtk.vtkActor()
meshActor.SetMapper( meshMapper )
meshActor.GetProperty().SetColor(1,1,0) # RGB
meshActor.GetProperty().SetOpacity( 1.0 )

# Create annotaions
cornerAnnotation = vtk.vtkCornerAnnotation()
cornerAnnotation.SetLinearFontScaleFactor( 2 )
cornerAnnotation.SetNonlinearFontScaleFactor( 1 )
cornerAnnotation.SetMaximumFontSize( 15 )
cornerAnnotation.GetTextProperty().SetColor( 1, 1, 1)
text2  = 'File    : %s' % inputFilename
text2 += '\nPoints = %i' % num_points
text2 += '\nCells  = %i' % num_cells
text2 += '\nVolume (mm3) = %0.1f' % volume
text2 += '\nArea (mm2) = %0.1f' % area
cornerAnnotation.SetText(0, '' )
cornerAnnotation.SetText(1, '' )
cornerAnnotation.SetText(2, text2 )
cornerAnnotation.SetText(3, '' )

# Create a renderer, and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.0, 0.0, 0.0) # RGB
ren.AddActor( outlineActor )
ren.AddActor( meshActor )
ren.AddViewProp( cornerAnnotation )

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
        writer.SetFileName( 'vtkMassProperties.png' )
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
