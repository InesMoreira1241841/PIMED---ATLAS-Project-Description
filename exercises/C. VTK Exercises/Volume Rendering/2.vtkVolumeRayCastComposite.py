''' vtkVolumeRayCastComposite.py '''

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
# Volume Ray-Cast - CT (Bone)
# --------------------------------------------------
# The mapper / ray cast function know how to render the data.
# volumeMapper = vtk.vtkFixedPointVolumeRayCastMapper()
volumeMapper = vtk.vtkGPUVolumeRayCastMapper()
volumeMapper.SetInputData( vtkimg )
volumeMapper.SetBlendModeToComposite()

# Color Transfer Function (scalar value to color)
volumeColor = vtk.vtkColorTransferFunction()
volumeColor.AddRGBPoint( -3024, 0, 0, 0, 0.5, 0.0 )
volumeColor.AddRGBPoint(   -16, 0.73, 0.25, 0.30, 0.49, .6 )
volumeColor.AddRGBPoint(   641, 0.90, .82, .56, .5, 0.0 )
volumeColor.AddRGBPoint(  3071, 1, 1, 1, .5, 0.0 )

# Scalar Opacity (scalar value to opacity)
volumeScalarOpacity = vtk.vtkPiecewiseFunction()
volumeScalarOpacity.AddPoint( -3024,   0, 0.50, 0.0 )
volumeScalarOpacity.AddPoint(     0,   0, 0.50, 0.5 )
volumeScalarOpacity.AddPoint(   600, .72, 0.50, 0.0 )
volumeScalarOpacity.AddPoint(  3071, .71, 0.50, 0.0 )

# Volume Ray-Cast - CT (Skin)
# --------------------------------------------------
# volumeColor = vtk.vtkColorTransferFunction()
# volumeColor.AddRGBPoint( -3024, 0, 0, 0, 0.5, 0.0 )
# volumeColor.AddRGBPoint( -1000, .62, .36, .18, 0.5, 0.0 )
# volumeColor.AddRGBPoint( -500, .88, .60, .29, 0.33, 0.45 )
# volumeColor.AddRGBPoint( 3071, .83, .66, 1, 0.5, 0.0 )

# volumeScalarOpacity = vtk.vtkPiecewiseFunction()
# volumeScalarOpacity.AddPoint(-3024, 0, 0.5, 0.0 )
# volumeScalarOpacity.AddPoint(-1000, 0, 0.5, 0.0 )
# volumeScalarOpacity.AddPoint(-200, 1.0, 0.33, 0.45 )
# volumeScalarOpacity.AddPoint(3071, 1.0, 0.5, 0.0)

# Volume Ray-Cast - CT (Muscle)
# --------------------------------------------------
# volumeColor = vtk.vtkColorTransferFunction()
# volumeColor.AddRGBPoint( -3024, 0, 0, 0, 0.5, 0.0 )
# volumeColor.AddRGBPoint( -155, .55, .25, .15, 0.5, .92 )
# volumeColor.AddRGBPoint( 217, .88, .60, .29, 0.33, 0.45 )
# volumeColor.AddRGBPoint( 420, 1, .94, .95, 0.5, 0.0 )
# volumeColor.AddRGBPoint( 3071, .83, .66, 1, 0.5, 0.0 )

# volumeScalarOpacity = vtk.vtkPiecewiseFunction()
# volumeScalarOpacity.AddPoint(-3024, 0, 0.5, 0.0 )
# volumeScalarOpacity.AddPoint(-155, 0, 0.5, 0.92 )
# volumeScalarOpacity.AddPoint(217, .68, 0.33, 0.45 )
# volumeScalarOpacity.AddPoint(420,.83, 0.5, 0.0)
# volumeScalarOpacity.AddPoint(3071, .80, 0.5, 0.0)

# --------------------------------------------------

# The VolumeProperty attaches the color and opacity functions to the
# volume, and sets other volume properties.  The interpolation should
# be set to linear to do a high-quality rendering.  The ShadeOn option
# turns on directional lighting, which will usually enhance the
# appearance of the volume and make it look more "3D".  However,
# the quality of the shading depends on how accurately the gradient
# of the volume can be calculated, and for noisy data the gradient
# estimation will be very poor.  The impact of the shading can be
# decreased by increasing the Ambient coefficient while decreasing
# the Diffuse and Specular coefficient.  To increase the impact
# of shading, decrease the Ambient and increase the Diffuse and Specular.

volumeProperty = vtk.vtkVolumeProperty()
volumeProperty.SetColor( volumeColor )
volumeProperty.SetScalarOpacity( volumeScalarOpacity )
volumeProperty.SetInterpolationTypeToLinear()
volumeProperty.ShadeOn()
volumeProperty.SetAmbient( 0.1 )
volumeProperty.SetDiffuse( 0.9 )
volumeProperty.SetSpecular( 0.2 )
volumeProperty.SetSpecularPower( 10.0 )
volumeProperty.SetScalarOpacityUnitDistance( 0.5 )


# The volume holds the mapper and the property and
# can be used to position/orient the volume.
volume = vtk.vtkVolume()
volume.SetMapper( volumeMapper )
volume.SetProperty( volumeProperty )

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
        writer.SetFileName( 'vtkVolumeRayCastComposite.png' )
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