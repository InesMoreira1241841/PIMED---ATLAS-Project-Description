""" vtkSmoothPolydata.py """

# Run the script "vtkDecimatePro.py" to generate "fran_deci.vtk"
# Set the "Number Of Iterations" and "Relaxation Factor"

import vtk

inputFilename  = './fran_deci.vtk'
outputFilename = './fran_smooth.vtk'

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

# --------------------------------------------------
# VTK Smooth PolyData Filter
# --------------------------------------------------

# Smooth PolyData Filter
smooth = vtk.vtkSmoothPolyDataFilter()
smooth.SetInputData( polydata )
smooth.SetNumberOfIterations( 20 )
smooth.SetRelaxationFactor( 0.1 )
smooth.Update()  

# Computes point normals to improve mesh quality
normals = vtk.vtkPolyDataNormals()
normals.SetInputData( smooth.GetOutput() )
normals.Update()  

smoothed = vtk.vtkPolyData()
smoothed = smooth.GetOutput()
# smoothed = normals.GetOutput()

# --------------------------------------------------
# Write VTK PolyData
# --------------------------------------------------
print('Writing:', outputFilename)
writer = vtk.vtkPolyDataWriter()
writer.SetInputData( smoothed )
writer.SetFileName( outputFilename )
writer.Update()


# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create mappers
mapper = vtk.vtkPolyDataMapper()
# mapper.SetInputData( polydata )
mapper.SetInputData( smoothed )
# mapper.ScalarVisibilityOff()

# Create actors and connect mappers
actor = vtk.vtkActor()
actor.SetMapper( mapper )
actor.GetProperty().SetColor(1,1,1)
actor.GetProperty().SetOpacity( 1.0 )

# Create a renderer, and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.0, 0.0, 0.0) # RGB
ren.AddActor( actor )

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
        writer.SetFileName( 'vtkSmoothPolydata.png' )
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