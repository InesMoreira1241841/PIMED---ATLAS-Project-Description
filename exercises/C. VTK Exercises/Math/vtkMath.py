''' vtkMath.py '''

'''
Illustration of the class vtkMath()
https://vtk.org/doc/nightly/html/classvtkMath.html

Distance2BetweenPoints
Subtract
AngleBetweenVectors
DegreesFromRadians
Cross
Solve3PointCircle

'''

import vtk
import numpy as np

math = vtk.vtkMath()

# Distance between 2 points
# -------------------------------------------
def DistanceBetweenPoints( A, B ):
    dd = math.Distance2BetweenPoints( A, B )
    distance = np.sqrt( dd )
    return distance

# Angle between between vectors
# -------------------------------------------
def AngleBetweenPoints( A, B, C ):
    # Computes the angle at point B
    vect_AB = [0,0,0]
    vect_AC = [0,0,0]
    math.Subtract( B, A, vect_AB) # vector AB = B - A
    math.Subtract( C, A, vect_AC) # vector AC = C - A
    alpha_rad = math.AngleBetweenVectors( vect_AB, vect_AC )
    alpha_deg = math.DegreesFromRadians( alpha_rad )
    return alpha_deg

# Versor normal to plane defined by 3 points
# -------------------------------------------
def VersorNormal( A, B, C ):
    vect_AB = [0,0,0]
    vect_AC = [0,0,0]
    math.Subtract( B, A, vect_AB) # vector AB = B - A
    math.Subtract( C, A, vect_AC) # vector AC = C - A
    normal = [0,0,0]
    math.Cross( vect_AB, vect_AC, normal )
    return normal
    # versor = [0,0,0]
    # versor = math.Normalize( normal )
    # versor = math.Norm( normal )
    # print( 'versor = ', versor )
    # return versor

# Circle passing through 3 non-collinear points
# -------------------------------------------
def Solve3PointCircle( P0, P1, P2 ):
    center = [0,0,0]
    radius = math.Solve3PointCircle (P0, P1, P2, center)
    return center, radius




P0 = [0,0,0]
P1 = [4,0,0]
P2 = [0,3,0]
print( 'P0 =', P0 )
print( 'P1 =', P1 )
print( 'P1 =', P2 )

distance = DistanceBetweenPoints( P0, P1 )
print( 'distance = %0.3f' % distance )

alpha_deg = AngleBetweenPoints( P0, P1, P2 )
print( 'alpha_deg = %0.3f' % alpha_deg )

versor = VersorNormal( P0, P1, P2 )
print( 'versor =', versor )

center, radius = Solve3PointCircle( P0, P1, P2 )
print( 'center = ', center )
print( 'radius = ', radius )

distance0 = DistanceBetweenPoints( P0, center )
distance1 = DistanceBetweenPoints( P1, center )
distance2 = DistanceBetweenPoints( P2, center )
print( 'distance0 = %0.5f' % distance0 )
print( 'distance1 = %0.5f' % distance1 )
print( 'distance2 = %0.5f' % distance2 )


print('EOF.')




