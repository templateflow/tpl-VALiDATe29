"""Write an image of tpl-VALiDATe29 from the authors' file on NITRC.

The authors' templates (VALiDATe29.zip of their NITRC project,
https://www.nitrc.org/projects/validate29/) are float32 images, brain-masked, with NaN where
they have no data. The copies TemplateFlow took in December 2021 were cast to int16 without
scaling (their integer part, NaN becoming -32768), and the T1w, T2*w, PD and ex vivo
structural templates were then rescaled to round(1e4 * x / P99.9(x)) and wrapped past the
int16 limits: 130 to 245 distinct values and a nonzero background, while FA and MD kept 2 or
3 values.

This script reads the authors' values x, sets NaN to 0, optionally clips x to a valid range,
and stores round(x / slope) in int16, with scl_slope = max(x[x > 0]) / 32767 and scl_inter 0:
the file reads as the (clipped) values within half a step, up to the float32 rounding of the
slope. A value that does not fit in int16 stops the script instead of wrapping. Grid and
affine follow the authors' file; the sform and qform carry code 5 (template).

The authors' FA templates exceed 1 in a few voxels at the edge of the brain (in vivo: 142
voxels, up to 1.194; ex vivo: 1 voxel, 1.014), and their MD template is negative in 4 voxels
(down to -3.6e-05). FA lies between 0 and 1 and MD is not negative by definition, so these
are clipped: --max 1 for FA, --min 0 for MD. The script prints how many voxels it clipped.

Usage: python rescale_images.py NITRC_IMAGE OUT_FILE [--min LOW] [--max HIGH]
e.g.   python rescale_images.py VALiDATe12-t1.nii.gz tpl-VALiDATe29_desc-brain_T1w.nii.gz
       python rescale_images.py VALiDATe7-invivo-fa.nii.gz tpl-VALiDATe29_desc-brain_FA.nii.gz --max 1
       python rescale_images.py VALiDATe7-invivo-md.nii.gz tpl-VALiDATe29_desc-brain_MD.nii.gz --min 0
"""

import argparse

import nibabel as nb
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument('src')
parser.add_argument('out')
parser.add_argument('--min', type=float, dest='low')
parser.add_argument('--max', type=float, dest='high')
args = parser.parse_args()
src, out = args.src, args.out
im = nb.load(src)
x = np.nan_to_num(im.get_fdata(dtype=np.float64), nan=0.0)
if not np.isfinite(x).all():
    raise SystemExit(f'{src}: infinite values')
if args.low is not None or args.high is not None:
    low = -np.inf if args.low is None else args.low
    high = np.inf if args.high is None else args.high
    clipped = (x < low) | (x > high)
    print(f'{src}: {clipped.sum()} voxels clipped to [{low:g}, {high:g}]')
    x = np.clip(x, low, high)
slope = x[x > 0].max() / np.iinfo(np.int16).max
data = np.round(x / slope)
if data.min() < np.iinfo(np.int16).min:
    raise SystemExit(f'{src}: {x.min():g} does not fit in int16 with scl_slope {slope:g}')
hdr = im.header.copy()
hdr.set_data_dtype(np.int16)
nii = nb.Nifti1Image(data.astype(np.int16), im.affine, hdr)
nii.header.set_slope_inter(slope, 0.0)
nii.header.set_sform(im.affine, 5)
nii.header.set_qform(im.affine, 5)
nii.header.set_xyzt_units(xyz='mm')
nii.to_filename(out)
