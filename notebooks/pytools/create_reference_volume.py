#!/usr/bin/env python3
import os
import math
import argparse
import numpy as np
import nibabel as nib

parser = argparse.ArgumentParser(description="Create empty reference NIfTI volume from bounding box")
parser.add_argument('--xmin', type=float, required=True)
parser.add_argument('--xmax', type=float, required=True)
parser.add_argument('--ymin', type=float, required=True)
parser.add_argument('--ymax', type=float, required=True)
parser.add_argument('--zmin', type=float, required=True)
parser.add_argument('--zmax', type=float, required=True)
parser.add_argument('--voxel_size', type=float, required=True)
parser.add_argument('--margin', type=int, default=2)
parser.add_argument('--output', type=str, required=True)
args = parser.parse_args()

# Extract bounding box and parameters
vs = args.voxel_size
margin = args.margin

# Compute shape with margin (in voxel units)
nx = math.ceil((args.xmax - args.xmin) / vs) + 2 * margin
ny = math.ceil((args.ymax - args.ymin) / vs) + 2 * margin
nz = math.ceil((args.zmax - args.zmin) / vs) + 2 * margin

# Shift origin to include margin
ox = args.xmin - margin * vs
oy = args.ymin - margin * vs
oz = args.zmin - margin * vs

# Create affine
affine = np.array([
    [vs, 0,  0,  ox],
    [0,  vs, 0,  oy],
    [0,  0,  vs, oz],
    [0,  0,  0,  1 ]
])

# Create zero-filled data array
data = np.zeros((nx, ny, nz), dtype=np.uint8)
img = nib.Nifti1Image(data, affine)

# Ensure output folder exists
outdir = os.path.dirname(args.output)
if outdir:
    os.makedirs(outdir, exist_ok=True)
nib.save(img, args.output)
print(f"Saved reference volume: {args.output} (shape={data.shape}, vs={vs}mm)")