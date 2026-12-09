''' vtkConnectivity.py '''

# This example illustrates the use of the class vtkPolyDataConnectivityFilter()
# First, run the script "vtkContour.py" to generate the polydata 
# "leon25_isosurface.vtk" and "tagt_isosurface.vtk"
# Set the coordinates of the point P to extract the closest region
# Try P0 = [-10, -75, 700] and P1 = [10, -75, 700] for tagt.vtk

import vtk
import numpy as np # LUT

dataset = 'leon25' 
# dataset = 'tagt'

# inputFilename   = './%s_isosurface.vtk' % dataset

inputFilename = "../input/Sten0001_isotropic_025_polydata_line.vtk"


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

# Extract All Regions
connectivity = vtk.vtkPolyDataConnectivityFilter()
connectivity.SetInputData( polydata )
connectivity.SetExtractionModeToAllRegions()
connectivity.ColorRegionsOn()
connectivity.Update()

numberOfRegions = connectivity.GetNumberOfExtractedRegions()
print('regions:', numberOfRegions)

regions = vtk.vtkPolyData()
regions = connectivity.GetOutput()
  
# --------------------------------------------------
# VTK Rendering
# --------------------------------------------------
# def RandomColors(lut, numberOfRegions)

# Create LUT
lut = vtk.vtkLookupTable()
lut.SetNumberOfTableValues( numberOfRegions )
lut.SetScaleToLinear()
lut.Build()

for n in range( numberOfRegions ):
    R, G, B = np.random.rand( 3 ) 
    lut.SetTableValue(n, R, G, B, 1.0)


# Create mapper with LUT
mapper = vtk.vtkPolyDataMapper()
mapper.SetInputData( regions )
mapper.SetScalarRange( 
  regions.GetPointData().GetArray("RegionId").GetRange()
)
mapper.SetLookupTable( lut )
mapper.Update()
  
# Create actors and connect mappers
actor = vtk.vtkActor()
actor.SetMapper( mapper )
actor.GetProperty().SetOpacity( 1 )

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
        writer.SetFileName( 'vtkConnectivityAll.png' )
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