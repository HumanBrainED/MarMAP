![MarMAP](assets/MarMAP.png)

# MarMAP

**MarMAP**: Transformations Across Common Marmoset Brain Templates

---

The **MarMAP** project brings together volumetric transformations between widely used brain templates of the common marmoset (*Callithrix jacchus*). For selected templates with cortical surface files, it also provides surface transformations that approximate the volumetric transformations. These resources can be used to transfer volumetric images, atlas labels, and cortical metrics between templates. Volumetric transformations are packaged as composite HDF5 files for ANTs, and surface transformations are provided as Connectome Workbench–compatible GIFTI deformation spheres. MarMAP is also related to [Neuromaps-PRIME](https://github.com/childmindresearch/neuromaps-prime).

This repository provides the following resources:

- [Deformation spheres](deformation_spheres/)
- [Standard spheres, anatomical surfaces, and consensus medial wall masks](surfaces/)
- [Source template files](templates/) used to construct, evaluate, and demonstrate the transformations
- [Documentation on the volume transform files, their sources, and their use](volume_transforms/README.md)
- [Jupyter notebooks](#jupyter-notebooks) covering surface preparation, registration evaluation, and usage examples, with executable code, Markdown explanations, and figures

The full MarMAP release is available on [Zenodo](https://doi.org/10.5281/zenodo.24698319). The ZIP includes seven anatomical reference volumes that are not included in this repository. The 14 volumetric H5 transforms are available as individual downloads from the same record. [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24698319.svg)](https://doi.org/10.5281/zenodo.24698319)

**Authors**  
[Zi-Xuan Zhou](https://orcid.org/0000-0002-9894-7934), [Ting Xu](https://github.com/TingsterX), and [Thomas Funck](https://github.com/tfunck) (Child Mind Institute)

**Citation**  
Zhou, Z.-X., Xu, T., & Funck, T. (2026). MarMAP: Transformations Across Common Marmoset Brain Templates (1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24698319

---

## Introduction

Marmoset neuroimaging studies use several brain templates. Voxel grids, cortical meshes, and vertex sampling can differ across templates, so comparisons across studies often require transferring data to a common space. MarMAP brings together existing volumetric registrations and provides deformation spheres for commonly used cortical surfaces that correspond to those volumetric transformations.

The surface transformations use the projected-feature approach (**MSM-aprx**) from [RheMAP-Surf](https://github.com/HumanBrainED/RheMAP-Surf) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15642802.svg)](https://doi.org/10.5281/zenodo.15642802). The same three-dimensional patterns of random dots and stripes are sampled on the template midthickness surfaces in BMA2.0 volume space. Features at different scales guide [Multimodal Surface Matching](https://fsl.fmrib.ox.ac.uk/fsl/docs/registration/msm.html) (MSM) so that the resulting deformation spheres approximate the existing volumetric alignment. The [evaluation notebook](notebooks/02_evaluation.ipynb) assesses these surface transformations using geometric distances, area distortion, cortical features, and parcellation agreement.

---

![MarMAP surface and volume transformations](assets/Overview.png)

## Project Overview

Each line in the figure represents a bidirectional connection between two templates.

- **Cortical surface.** The release covers five template pairs across BMA2019, BMA2.0, MBM3.0, Nencki–Monash (NM), and Paxinos, with 14 transformations counted by hemisphere and direction. BMA2019 ↔ BMA2.0 and BMA2.0 ↔ MBM3.0 cover both hemispheres. The other three pairs cover the left hemisphere. BMA2019 and BMA2.0 use an existing vertex-wise correspondence. The remaining ten transformations are based on MSM registrations.
- **Volume.** The release covers seven bidirectional connections, with 14 H5 files. BMA2.0 is connected to BMA2017, BMA2019, MBM2.0, MBM3.0, NM, and STPT. Paxinos is connected via NM. The H5 files package components from upstream registrations, combining them where needed. See the [volume transform README](volume_transforms/README.md) for their sources.

For surface resampling, select the published [deformation sphere](deformation_spheres/) for the relevant hemisphere and direction and the [standard sphere](surfaces/) for the target template. The published NM and Paxinos spheres correspond to capped meshes. [01_preparation.ipynb](notebooks/01_preparation.ipynb) describes the capping procedure, and [03_demo.ipynb](notebooks/03_demo.ipynb) shows how to convert labels between open and capped meshes.

---

## Jupyter Notebooks

1. [01_preparation.ipynb](notebooks/01_preparation.ipynb)  
   Prepares the native meshes, caps the open NM and Paxinos meshes, maps the midthickness surfaces into BMA2.0 space, and generates consensus medial wall masks. Running the notebook from scratch requires the four H5 files listed in the notebook, available from Zenodo.

2. [02_evaluation.ipynb](notebooks/02_evaluation.ipynb)  
   Evaluates the surface transformations using closest-surface, point-to-point, and excess distances, spherical folds, surface area distortion, and agreement in sulcal depth, cortical thickness, and parcellation labels.

3. [03_demo.ipynb](notebooks/03_demo.ipynb)  
   Shows how to transfer the BMA2.0 atlas to the left cortical surface of MBM3.0 and to the MBM3.0 volume grid. It also shows how to convert labels between open and capped meshes. The two atlas transfer examples can be run independently. The volume example requires downloading one H5 file from Zenodo.

The `preparation/`, `evaluation/`, and `demo/` directories contain intermediate outputs and figures from the corresponding notebooks. The notebooks use [helper functions](notebooks/pytools/) copied directly from the [RheMAP-Surf Zenodo archive](https://doi.org/10.5281/zenodo.15642802).

---

If you use MarMAP, please cite the [Zenodo archive](https://doi.org/10.5281/zenodo.24698319) ([![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24698319.svg)](https://doi.org/10.5281/zenodo.24698319)). When using specific templates, atlases, or upstream transformations, also cite the corresponding sources listed in the [template README](templates/README.md) and [volume transform README](volume_transforms/README.md), and follow their license terms.
