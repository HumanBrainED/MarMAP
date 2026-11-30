# Template inputs

This directory contains the upstream files used by the MarMAP project. Filenames and file contents follow the downloaded inputs. Standardized surfaces, capped and uncapped meshes, masks, deformation spheres, and vertex-wise features are kept in the corresponding MarMAP output directories.

In the lists below, `{h}` expands to `lh` and `rh`. Paths are relative to this directory. The Zenodo archive contains the full input set. Use the [Zenodo record](https://doi.org/10.5281/zenodo.24698319) for template volumes absent from the GitHub repository.

## BMA2019

| Path | Files | Role |
|---|---:|---|
| `BMA2019/sp2_avg_mri_exvivo_t2wi_v1.0.0.nii.gz` | 1 | Population-average ex vivo T2-weighted reference. |
| `BMA2019/bma_sp2.{h}.graymid.surf.gii` | 2 | Source midthickness surfaces. |
| `BMA2019/bma_sp2.{h}.cortex.label.gii` | 2 | Native cortex definition. The corresponding BMA2.0 mesh uses the same vertex indexing and inherits this native cortex mask. |

Sources [Brain/MINDS BMA 2019](https://datasets.brainminds.jp/brainminds/BMA-2019).

## BMA2.0

| Path | Files | Role |
|---|---:|---|
| `BMA2.0/BMA2.0_avg_exvivo_T2WI.nii.gz` | 1 | Population-average ex vivo T2-weighted anatomical reference for the BMA2.0 common space. |
| `BMA2.0/BMA2.0.{h}.graymid.surf.gii` | 2 | Source midthickness surfaces. |
| `BMA2.0/BMA2.0.{h}.white.surf.gii` | 2 | Source gray–white matter boundary surfaces. |
| `BMA2.0/BMA2.0.{h}.pial.surf.gii` | 2 | Source pial surfaces. |
| `BMA2.0/BMA2.0.{h}.regions.label.gii` | 2 | Surface parcellations used to identify the 117 cortical region IDs per hemisphere for evaluation. The left-hemisphere file is also used in the surface atlas example. |
| `BMA2.0/annotations/BMA2.0_regions_label.nii.gz` | 1 | Volumetric parcellation used to sample cortical support for the consensus medial wall, generate common-space cortical labels, and demonstrate volume atlas transfer. |
| `BMA2.0/annotations/BMA2.0_regions_list.ctbl` | 1 | Label IDs, names, and colors for the volumetric parcellation. |

Sources [Brain/MINDS BMA2.0 dataset, version 5](https://doi.org/10.6084/m9.figshare.29992687.v5) and [Gong et al., Scientific Data](https://doi.org/10.1038/s41597-026-06601-z).

## MBM3.0

| Path | Files | Role |
|---|---:|---|
| `MBM3.0/template_T2w_brain.nii.gz` | 1 | T2-weighted reference and target grid for the volume example. |
| `MBM3.0/surfFS.{h}.graymid.surf.gii` | 2 | Source midthickness surfaces. |
| `MBM3.0/surfFS.{h}.white.surf.gii` | 2 | Source gray–white matter boundary surfaces. |
| `MBM3.0/surfFS.{h}.pial.surf.gii` | 2 | Source pial surfaces. |
| `MBM3.0/surfFS.{h}.MBM_cortex_vPaxinos.label.gii` | 2 | MBM3.0 surface parcellations in the Paxinos labeling convention, used here to establish the native MBM3.0 cortex mask. |
| `MBM3.0/surfFS.{h}.sphere.surf.gii` | 2 | Source spheres used to derive the MarMAP standard spheres. |

MarMAP derives `../surfaces/{h}.MBM3.0.sphere.surf.gii` from the source spheres using Connectome Workbench, which recenters each sphere using its bounding box and normalizes its radius to 100. Use the normalized spheres with the MarMAP deformation spheres.

Sources [Marmoset Brain Mapping Project V3](https://marmosetbrainmapping.org/v3.html), [Marmoset Brain Mapping Public Data](https://doi.org/10.57760/sciencedb.07943), and [Liu et al., NeuroImage](https://doi.org/10.1016/j.neuroimage.2020.117620).

## NM and Paxinos

| Path | Files | Role |
|---|---:|---|
| `NM/average_template_rgb.nii.gz` | 1 | Nencki–Monash RGB histology reference. |
| `NM/midthickness.lh.surf.gii` | 1 | Original open left cortical sheet used for cap construction. |
| `NM/annotations/maximum_probability_segmentation_streamlines.nii.gz` | 1 | Maximum-probability cortical parcellation sampled on the NM midthickness surface. |
| `NM/annotations/atlas_labels.txt` | 1 | NM parcellation label IDs, names, and colors. |
| `NM/annotations/full_thickness.nii.gz` | 1 | Upstream Laplace-method cortical thickness in millimeters, sampled on the NM midthickness surface. |
| `Paxinos/atlas.nii.gz` | 1 | RGB reference for the Paxinos template. |
| `Paxinos/brain_midthickness.vtk` | 1 | Original open left cortical sheet. [Preparation](../notebooks/01_preparation.ipynb) converts the VTK coordinates from LPS to RAS before cap construction. |
| `Paxinos/annotations/atlas_segmentation.nii.gz` | 1 | Paxinos parcellation sampled on the Paxinos midthickness surface. |
| `Paxinos/annotations/atlas_labels.txt` | 1 | Paxinos parcellation label IDs, names, and colors. |

The NM thickness volume is the `full_thickness.nii.gz` member of the Nencki–Monash main template ZIP. The native atlas agreement analysis uses the 116 region IDs shared by the NM and Paxinos label volumes.

Sources [Nencki–Monash template and interoperability resources](https://www.marmosetbrain.org/nencki_monash_template), [Majka et al., NeuroImage](https://doi.org/10.1016/j.neuroimage.2020.117625), and the [Marmoset Brain Connectivity Atlas - Paxinos template package](https://r.marmosetbrain.org/marmoset_brain_template.zip).

## Additional volumetric references

| Path | Files | Role and source |
|---|---:|---|
| `BMA2017/bma-1-mri.nii.gz` | 1 | Ex vivo MRI reference for the intermediate space in the NM–BMA2.0 transform. [Brain/MINDS BMA 2017](https://datasets.brainminds.jp/brainminds/BMA-2017) · [Woodward et al., Scientific Data](https://doi.org/10.1038/sdata.2018.9) |
| `STPT/STPT_template.nii.gz` | 1 | Serial two-photon tomography (STPT) reference for the intermediate space in the MBM3.0–BMA2.0 transform. [RIKEN BMCR dataset](https://doi.org/10.60178/cbs.20230630-001) |
| `MBM2.0/Liu_et_al_template_sym_T2_80um.nii.gz` | 1 | Symmetric 80 μm T2 reference supplied for [NM–MBM2.0](https://www.marmosetbrain.org/nencki_monash_template). BMCR also used a symmetric 80 μm T2 reference for [STPT–MBM2.0](https://doi.org/10.1371/journal.pbio.3002158). |
