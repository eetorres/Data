#!/bin/bash

export OMP_NUM_THREADS=12

rm *.vti

python3 prep-dmsk-from-d3d.py > dmsk.log


# END