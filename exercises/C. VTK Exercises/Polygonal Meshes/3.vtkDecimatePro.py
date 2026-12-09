""" vtkDecimatePro.py """

# Based on VTK example:
# https://examples.vtk.org/site/Python/VisualizationAlgorithms/DecimateFran/
# Set the "Target Reduction" and "Maximum Error"

import vtk

inputFilename  = '../input/fran_cut.vtk'
outputFilename = './fran_deci.vtk'

# --------------------------------------------------
# Read VTK polydata
# --------------------------------------------------
print ( 'Reading:', inputFilename )
reader = vtk.vtkPolyDataReader()
reader.SetFileName( inputFilename )
reader.Update()

polydata = vtk.vtkPolyData()
polydata = reader.GetOutput()

# VTK PolyData Info (input)
# --------------------------------------------------
num_points = polydata.GetNumberOfPoints()
num_cells  = polydata.GetNumberOfCells()

print ('VTK polydata info (input):')
print ('  points =', num_points )
print ('  cells  =', num_cells )
print ('')

# --------------------------------------------------
# VTK DecimatePro - mesh Decimation
# --------------------------------------------------
decimatePro = vtk.vtkDecimatePro()
decimatePro.SetInputData( polydata )
decimatePro.SetTargetReduction( 0.9 )
decimatePro.PreserveTopologyOn()
decimatePro.SetMaximumError( 0.0002 )
decimatePro.Update()                  

decimated = vtk.vtkPolyData()
decimated = decimatePro.GetOutput()

# VTK PolyData Info
# --------------------------------------------------
num_points = decimated.GetNumberOfPoints()
num_cells  = decimated.GetNumberOfCells()

print ('VTK polydata info (decimated):')
print ('  points =', num_points )
print ('  cells  =', num_cells )
print ('')

# --------------------------------------------------
# Write VTK PolyData
# --------------------------------------------------
print('Writing:', outputFilename)
writer = vtk.vtkPolyDataWriter()
writer.SetInputData( decimated )
writer.SetFileName( outputFilename )
writer.Update()


# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create mappers
mapper = vtk.vtkPolyDataMapper()
# mapper.SetInputData( polydata )
mapper.SetInputData( decimated )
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
        writer.SetFileName( 'vtkDecimatePro.png' )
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