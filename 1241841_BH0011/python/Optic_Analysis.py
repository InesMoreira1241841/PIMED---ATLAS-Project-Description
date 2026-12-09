import vtk
import numpy as np

math = vtk.vtkMath()

def GetLandmarksFromFile( inputFilename, structure ):

    # Read file "Landmarks.dat"
    datafile = open( inputFilename, 'r' )
    txtlines = datafile.readlines()
    datafile.close()
    
    landmarks = []
    for n in range( 1, len(txtlines) ):
        line = txtlines[n].strip().split(' ')
        
        if line[2] == structure:
            x = float( line[5] )
            y = float( line[6] )
            z = float( line[7] )
            centroid = [x,y,z]
            landmarks.append( centroid )
            
    return( landmarks )

# Distance between 2 points
# -------------------------------------------
def DistanceBetweenPoints( A, B ):
    dd = math.Distance2BetweenPoints( A, B )
    distance = np.sqrt( dd )
    return distance

# Angle between between vectors
# -------------------------------------------
def AngleBetweenPoints( A, B, C ):
    # Computes the angle at point A
    vect_AB = [0,0,0]
    vect_AC = [0,0,0]
    math.Subtract( B, A, vect_AB) # vector AB = B - A
    math.Subtract( C, A, vect_AC) # vector AC = C - A
    alpha_rad = math.AngleBetweenVectors( vect_AB, vect_AC )
    alpha_deg = math.DegreesFromRadians( alpha_rad )
    return alpha_deg



