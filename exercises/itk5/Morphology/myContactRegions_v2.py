""" myContactRegions.py """

import myContactRegions_v2_functions as myfuncs

dataset = "BG0002"
label1 = 8
label2 = 17
radius = 1

inputFilename  = '../input/%s_MAN_labels.vtk' % ( dataset )
outputFilename = '../output/%s_ContactRegions_%i_%i.vtk' % ( dataset, label1, label2 )

# print( inputFilename )
# print( outputFilename )

img = myfuncs.ReadImage( inputFilename )

contact_regions = myfuncs.GetContactRegion( img, label1, label2, radius )

myfuncs.WriteImage( contact_regions, outputFilename )

print ("EOF.")