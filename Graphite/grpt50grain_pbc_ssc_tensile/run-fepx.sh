#!/bin/bash

export OMP_NUM_THREADS=12

rm -rf ./simulation.sim *.png

mpirun -np 12 fepx

source pproc-strain.sh

# Open with eog
eog stress-strain.png

