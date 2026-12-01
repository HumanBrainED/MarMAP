# Template inputs

This directory contains the upstream files used by the MarMAP project. Filenames and file contents follow the downloaded inputs. Standardized surfaces, capped and uncapped meshes, masks, deformation spheres, and vertex-wise features are kept in the corresponding MarMAP output directories.

The tables below list the full MarMAP template input set. `{h}` expands to `lh` and `rh`. Paths are relative to this directory. Files marked **Zenodo only** are available in `MarMAP.zip` on [Zenodo](https://doi.org/10.5281/zenodo.24698319). In MarMAP file names, `MBM2.0` and `MBM3.0` refer to Marmoset Brain Mapping V2 and V3, respectively.

## BMA2019

| Path | Files | Role |
|---|---:|---|
| `BMA2019/sp2_avg_mri_exvivo_t2wi_v1.0.0.nii.gz` | 1 | **Zenodo only.** Population-average ex vivo T2-weighted reference. |
| `BMA2019/bma_sp2.{h}.graymid.surf.gii` | 2 | Source midthickness surfaces. |
| `BMA2019/bma_sp2.{h}.cortex.label.gii` | 2 | Native cortex definition. The corresponding BMA2.0 mesh uses the same vertex indexing and inherits this native cortex mask. |

Sources [Brain/MINDS BMA 2019](https://datasets.brainminds.jp/brainminds/BMA-2019) and [BMA2019 dataset DOI](https://doi.org/10.24475/bma.4520).

## BMA2.0

| Path | Files | Role |
|---|---:|---|
| `BMA2.0/BMA2.0_avg_exvivo_T2WI.nii.gz` | 1 | **Zenodo only.** Population-average ex vivo T2-weighted anatomical reference for the BMA2.0 common space. |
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
| `NM/average_template_rgb.nii.gz` | 1 | **Zenodo only.** Nencki–Monash RGB histology reference. |
| `NM/midthickness.lh.surf.gii` | 1 | Original open left cortical sheet used for cap construction. |
| `NM/annotations/maximum_probability_segmentation_streamlines.nii.gz` | 1 | Maximum-probability cortical parcellation sampled on the NM midthickness surface. |
| `NM/annotations/atlas_labels.txt` | 1 | NM parcellation label IDs, names, and colors. |
| `NM/annotations/full_thickness.nii.gz` | 1 | Upstream Laplace-method cortical thickness in millimeters, sampled on the NM midthickness surface. |
| `Paxinos/atlas.nii.gz` | 1 | **Zenodo only.** RGB reference for the Paxinos template. |
| `Paxinos/brain_midthickness.vtk` | 1 | Original open left cortical sheet. [Preparation](../notebooks/01_preparation.ipynb) converts the VTK coordinates from LPS to RAS before cap construction. |
| `Paxinos/annotations/atlas_segmentation.nii.gz` | 1 | Paxinos parcellation sampled on the Paxinos midthickness surface. |
| `Paxinos/annotations/atlas_labels.txt` | 1 | Paxinos parcellation label IDs, names, and colors. |

The NM thickness volume is the `full_thickness.nii.gz` member of the Nencki–Monash main template ZIP. The native atlas agreement analysis uses the 116 region IDs shared by the NM and Paxinos label volumes.

Sources [Nencki–Monash template and interoperability resources](https://www.marmosetbrain.org/nencki_monash_template), [Majka et al., NeuroImage](https://doi.org/10.1016/j.neuroimage.2020.117625), and the [Marmoset Brain Connectivity Atlas - Paxinos template package](https://r.marmosetbrain.org/marmoset_brain_template.zip) · [Companion paper (Majka et al., 2016)](https://doi.org/10.1002/cne.24023).

## Additional volumetric references (Zenodo only)

| Path | Files | Role and source |
|---|---:|---|
| `BMA2017/bma-1-mri.nii.gz` | 1 | Ex vivo MRI reference for the intermediate space in the NM–BMA2.0 transform. [Brain/MINDS BMA 2017](https://datasets.brainminds.jp/brainminds/BMA-2017) · [Woodward et al., Scientific Data](https://doi.org/10.1038/sdata.2018.9) · [BMA2017 dataset DOI](https://doi.org/10.24475/bma.2799) |
| `STPT/STPT_template.nii.gz` | 1 | Serial two-photon tomography (STPT) reference for the intermediate space in the MBM3.0–BMA2.0 transform. [RIKEN BMCR dataset](https://doi.org/10.60178/cbs.20230630-001) |
| `MBM2.0/Liu_et_al_template_sym_T2_80um.nii.gz` | 1 | Symmetric 80 μm T2 reference supplied for [NM–MBM2.0](https://www.marmosetbrain.org/nencki_monash_template). BMCR also used a symmetric 80 μm T2 reference for [STPT–MBM2.0](https://doi.org/10.1371/journal.pbio.3002158). [MBM2.0 project paper (Liu et al., 2020)](https://doi.org/10.1038/s41593-019-0575-0) |

## Source licenses

| Material | Credit | Upstream license |
|---|---|---|
| BMA2017 and BMA2019 template inputs | Woodward et al., Brain/MINDS | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| BMA2.0 v5 template inputs | Gong et al., Brain/MINDS | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| MBM2.0 and MBM3.0 template inputs, including the 80 μm T2 reference for MBM2.0 | Liu et al., Marmoset Brain Mapping Project | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| Nencki–Monash template inputs | Majka et al., Marmoset Brain Connectivity Atlas | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Digital Paxinos template inputs | Majka et al., based on Paxinos et al. (2012) | [CC BY-NC 3.0 Unported](https://creativecommons.org/licenses/by-nc/3.0/), as stated in the [package README](https://r.marmosetbrain.org/marmoset_brain_template_readme.txt) |
| BMCR STPT reference volume | Skibbe et al., RIKEN BMCR | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

The normalized MBM3.0 spheres in `surfaces/` are distributed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
