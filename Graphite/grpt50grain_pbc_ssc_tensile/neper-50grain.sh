#!/bin/bash

export OMP_NUM_THREADS=12

# Step-1 Create microstructure 
neper-7.0_omp -T -n 50 -reg 1 -morpho gg -periodicity all -o simulation
# Print image
neper-7.0_omp -V simulation.tess -datacellcol id -print Image_Polycrystal

# Step-2 Create mesh
#neper_omp -M simulation.tess -order 2 -part 4 -T 1
neper-7.0_omp -M simulation.tess -part 12 -order 2
# Print image
neper-7.0_omp -V simulation.tess,simulation.msh -dataelsetcol id -print Image_Mesh

