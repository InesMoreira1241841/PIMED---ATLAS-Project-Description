''' vtkConnectivity.py '''

# This example illustrates the use of the class vtkPolyDataConnectivityFilter()
# First, run the script "vtkContour.py" to generate the polydata 
# "leon25_isosurface.vtk" and "tagt_isosurface.vtk"
# Set the coordinates of the point P to extract the closest region
# Try P0 = [-10, -75, 700] and P1 = [10, -75, 700] for tagt.vtk

import vtk

# dataset = 'leon25' 
dataset = 'tagt'

inputFilename   = './%s_isosurface.vtk' % dataset
outputFilename1 = './%s_largest.vtk' % dataset
outputFilename2 = './%s_closest.vtk' % dataset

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
# VTK PolyData Connectivity
# --------------------------------------------------

# Extract Largest Region
connectivity1 = vtk.vtkPolyDataConnectivityFilter()
connectivity1.SetInputData( polydata )
connectivity1.SetExtractionModeToLargestRegion()
connectivity1.Update()

largest = vtk.vtkPolyData()
largest = connectivity1.GetOutput()

# Extract Region Closest to Point P
P = [0, -1000, 0] # mm
connectivity2 = vtk.vtkPolyDataConnectivityFilter()
connectivity2.SetInputData( polydata )
connectivity2.SetExtractionModeToClosestPointRegion()
connectivity2.SetClosestPoint ( P )
connectivity2.Update()

closest = vtk.vtkPolyData()
closest = connectivity2.GetOutput()


# --------------------------------------------------
# Write output VTK PolyData
# --------------------------------------------------
print ( 'Writing VTK polydata:', outputFilename1 )
writer = vtk.vtkPolyDataWriter()

writer.SetInputData( largest )    
writer.SetFileName( outputFilename1 )
writer.Write()

writer.SetInputData( closest )    
writer.SetFileName( outputFilename2 )
writer.Write()


# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------

# Create mappers
mapper1 = vtk.vtkPolyDataMapper()
mapper1.SetInputData( largest )
mapper1.ScalarVisibilityOff()

mapper2 = vtk.vtkPolyDataMapper()
mapper2.SetInputData( closest )
mapper2.ScalarVisibilityOff()

# Create actors and connect mappers
actor1 = vtk.vtkActor()
actor1.SetMapper( mapper1 )
actor1.GetProperty().SetColor(1,0,0)
actor1.GetProperty().SetOpacity( 1.0 )

actor2 = vtk.vtkActor()
actor2.SetMapper( mapper2 )
actor2.GetProperty().SetColor(1,1,0)
actor2.GetProperty().SetOpacity( 0.5 )

# Create a renderer, and add actors to it
ren = vtk.vtkRenderer()
ren.SetBackground(0.0, 0.0, 0.0) # RGB
ren.AddActor( actor1 )
ren.AddActor( actor2 )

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
        writer.SetFileName( 'vtkConnectivity.png' )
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