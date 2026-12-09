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


def OpticEyeOrdering( landmarks_eyes ):
    
    P0 = landmarks_eyes[0]
    P1 = landmarks_eyes[1]
    
    x0 = P0[0]
    x1 = P1[0]
    
    ordered_eyes = []
    
    if x0 < x1:
        # P0 is left
        ordered_eyes.append( P0 ) # Left
        ordered_eyes.append( P1 ) # Right
    else:
        # P0 is right
        ordered_eyes.append( P1 ) # Left
        ordered_eyes.append( P0 ) # Right
        
    return ordered_eyes


def BifurcationOrdering( landmarks_bifs ):
    
    centroids = landmarks_bifs
    
    if len( centroids < 4 ):
        centroids.append( [0,0,-30000] )
        
    N = len( centroids )
    print( 'Number of Bifs to order = ', N )
    
    lista_indices_visitados = []

    idx_B1 = -1
    idx_B2 = -1
    idx_B3 = -1
    idx_B4 = -1
    
    # B4 - mais INF, ou seja, z -> min
    zmin = 100000
    for n in range( N ):
        z = centroids[n][2]
        if ( z < zmin ):
            zmin = z
            idx_B4 = n
    print( 'B4:', zmin, idx_B4 )
    lista_indices_visitados.append( idx_B4 )
    
    # B3 - mais POST, ou seja, y -> min
    ymin = 100000
    for n in range( N ):
        if ( n not in lista_indices_visitados ):
            y = centroids[n][1]
            if ( y < ymin ):
                ymin = y
                idx_B3 = n
    print( 'B3:', ymin, idx_B3 )
    lista_indices_visitados.append( idx_B3 )
    
    # B2 - mais RIGHT, ou seja, x -> max
    xmax = -100000
    for n in range( N ):
        if ( n not in lista_indices_visitados ):
            x = centroids[n][0]
            if ( x > xmax ):
                xmax = x
                idx_B2 = n
    print( 'B2:', xmax, idx_B2 )
    lista_indices_visitados.append( idx_B2 )
    
    # B1 - mais LEFT, ou seja, x -> min
    xmin = 100000
    for n in range( N ):
        if ( n not in lista_indices_visitados ):
            x = centroids[n][0]
            if ( x > xmin ):
                xmin = x
                idx_B1 = n
    print( 'B1:', xmin, idx_B1 )
    lista_indices_visitados.append( idx_B1 )

    B1 = centroids[idx_B1]
    B2 = centroids[idx_B2]
    B3 = centroids[idx_B3]
    B4 = centroids[idx_B4]
    
    ordered_bifs = []
    ordered_bifs.append( B1 ) # Left
    ordered_bifs.append( B2 ) # Right
    ordered_bifs.append( B3 ) # Central
    ordered_bifs.append( B4 ) # Inferior
    return ordered_bifs











