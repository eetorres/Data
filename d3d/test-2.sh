#!/bin/bash

#neper -T -n 100 -tesrsize 32:32:32 # -periodicity all # -format vtk
#neper -V n100-id1.tess -print img1
#eog img1.png

export OMP_NUM_THREADS=12

#  -transform "scale(1,3,15)" \

neper_omp -T -n 64 \
  -tesrsize 64:64:64 \
  -domain "cube(1,1,1)" \
  -morpho "diameq:lognormal(1,0.18),aspratio(1,4,20)" \
  -periodicity all -format vtk \
  -o Zr25Nb

# Or 

#neper_omp -T -n 800 \
#  -domain "cube(1,1,1)" \
#  -morpho "diameq:lognormal(1,0.15),aspratio(1,3,15)" \
#  -o Zr25Nb

#neper_omp -V Zr25Nb.tess -print img1
#neper_omp -V Zr25Nb.tess -datacellcol id -print Zr25Nb
#eog Zr25Nb.png