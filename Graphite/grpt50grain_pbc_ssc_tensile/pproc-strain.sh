#!/bin/bash

NEPER=neper-7.0_omp

# 1. Convert FEPX output
# Process raw FEPX output into a simulation directory
$NEPER -S simulation.sim

# 2. (Optional) Compute additional results
$NEPER -S simulation.sim -reselset stress -reselt "strain_eq"

# 3. Generate the mesh-averaged results (run once):
# FEPX 3.0.0 + Neper 2.1.0 is to compute the volume-averaged values and then plot them.
$NEPER -S simulation.sim -resmesh strain_eq,stress_eq
#This creates:
#simulation.sim/results/mesh/strain_eq/
#simulation.sim/results/mesh/stress_eq/

# 4. Plots

# Visualize initial mesh colored by id
$NEPER -V simulation.msh \
       -showelt1d all \
       -dataelt1drad 0.004 \
       -dataelt3dedgerad 0.0015 \
       -dataelt3dedgecol 32:32:32 \
       -cameraangle 13.5 -imagesize 800:800 -dataelsetcol id \
       -print initial_mesh

# Visualize deformed mesh colored by equivalent strain
$NEPER -V simulation.sim \
    -step final \
    -datanodecoo coo \
    -datanodecoofact 8 \
    -dataeltcol real:strain_eq \
    -dataeltcolscheme viridis \
    -showelt1d all \
    -imagesize 1800:1350 \
    -print final_strain33

# Plot stress-strain
python3 gen-scc-plot.py plot periodic_rve . simulation.sim