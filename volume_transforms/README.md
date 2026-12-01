# Volumetric transforms

The [MarMAP Zenodo release](https://doi.org/10.5281/zenodo.24698319) provides 14 individually downloadable ITK HDF5 composite transforms for use with ANTs. They cover seven bidirectional connections. Download the files you need to `volume_transforms/` and use the reference volumes listed in [the template README](../templates/README.md) for image resampling.

## Files and provenance

Transform filenames follow the image-resampling direction.

| Connection | Image transform files | Upstream components |
|---|---|---|
| BMA2019 ↔ BMA2.0 | `BMA2019_to_BMA2.0_Composite.h5` and `BMA2.0_to_BMA2019_Composite.h5` | Affine and nonlinear components from the BMA2.0 v5 release. |
| MBM3.0 ↔ BMA2.0 | `MBM3.0_to_BMA2.0_Composite.h5` and `BMA2.0_to_MBM3.0_Composite.h5` | MBM3.0 ↔ STPT from the RIKEN BMCR dataset (`MBM_2_STPT.h5` and `STPT_2_MBM.h5` under `BMCR_STPT_template/ANTs_trafos/MBM_v3/`), composed with STPT ↔ BMA2.0 from BMA2.0 v5 release. |
| NM ↔ BMA2.0 | `NM_to_BMA2.0_Composite.h5` and `BMA2.0_to_NM_Composite.h5` | NM ↔ BMA2017 from the Nencki–Monash interoperability package (the `results_avg_riken_coreg_*` registration), composed with BMA2017 ↔ BMA2.0 from BMA2.0 v5 release. |
| Paxinos ↔ NM | `Paxinos_to_NM_Composite.h5` and `NM_to_Paxinos_Composite.h5` | Paxinos ↔ NM from the Nencki–Monash interoperability package (the `results_avg_pw_coreg_*` registration). |
| BMA2017 ↔ BMA2.0 | `BMA2017_to_BMA2.0_Composite.h5` and `BMA2.0_to_BMA2017_Composite.h5` | Affine and nonlinear components from the BMA2.0 v5 release. |
| STPT ↔ BMA2.0 | `STPT_to_BMA2.0_Composite.h5` and `BMA2.0_to_STPT_Composite.h5` | Affine and nonlinear components from the BMA2.0 v5 release. |
| MBM2.0 ↔ BMA2.0 | `MBM2.0_to_BMA2.0_Composite.h5` and `BMA2.0_to_MBM2.0_Composite.h5` | Affine and nonlinear components from the BMA2.0 v5 release. The MBM2.0 reference included in MarMAP is the symmetric 80 μm T2 image distributed with the Nencki–Monash interoperability package. The BMA2.0 v5 release does not identify the exact MBM2.0 image used to estimate the registration. |

The upstream transform components listed above are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Sources include [BMA2.0 v5 (Gong et al.)](https://doi.org/10.6084/m9.figshare.29992687.v5), [RIKEN BMCR (Skibbe et al.)](https://doi.org/10.60178/cbs.20230630-001), and the [Nencki–Monash interoperability package (Majka et al.)](https://www.marmosetbrain.org/nencki_monash_template).

The composites retain the component transform sequence and the original displacement-field grids. Displacement samples are stored as float32 with gzip compression and byte shuffling. For Paxinos ↔ BMA2.0, use the two published connections through NM.

## Resample an atlas volume

For `SOURCE_to_TARGET_Composite.h5`, use the source image with `-i`, a target-space reference with `-r`, and the H5 file with `-t`. This example transfers the BMA2.0 volumetric parcellation to the MBM3.0 reference grid. It uses nearest-neighbor interpolation to preserve discrete label IDs. Run this command from the MarMAP root directory.

```bash
antsApplyTransforms -d 3 \
  -i templates/BMA2.0/annotations/BMA2.0_regions_label.nii.gz \
  -r templates/MBM3.0/template_T2w_brain.nii.gz \
  -t volume_transforms/BMA2.0_to_MBM3.0_Composite.h5 \
  -n NearestNeighbor \
  -o BMA2.0_regions_in_MBM3.0.nii.gz
```

For a continuous scalar image, choose an interpolation method appropriate to the signal, such as `Linear`. Use a 3D scalar reference image in the target physical space with `-r`. For NM or Paxinos, use a scalar image on the desired target grid, such as the corresponding label volume when its grid is suitable.

See the complete [MarMAP demonstration](../notebooks/03_demo.ipynb).

## Transform points

With `antsApplyTransformsToPoints`, `SOURCE_to_TARGET_Composite.h5` maps points from **TARGET to SOURCE**. The corresponding file for mapping BMA2.0 points to MBM3.0 is therefore `MBM3.0_to_BMA2.0_Composite.h5`. ANTs point coordinates are LPS in millimeters. Convert RAS surface coordinates by negating x and y before transforming them, then negate x and y again to return to RAS.

| Points needed for [MarMAP surface preparation](../notebooks/01_preparation.ipynb) | H5 files in application order |
|---|---|
| BMA2019 → BMA2.0 | `BMA2.0_to_BMA2019_Composite.h5` |
| MBM3.0 → BMA2.0 (through STPT) | `BMA2.0_to_MBM3.0_Composite.h5` |
| NM → BMA2.0 (through BMA2017) | `BMA2.0_to_NM_Composite.h5` |
| Paxinos → NM → BMA2.0 | `NM_to_Paxinos_Composite.h5`, then `BMA2.0_to_NM_Composite.h5` |
