#!/usr/bin/env python3
import os
import subprocess
import nibabel as nib

# ------------------------------
# Mappings for structure types
# ------------------------------
hemi_structure = {
    "lh.": "CORTEX_LEFT",
    "rh.": "CORTEX_RIGHT"
}

surface_type = {
    "wm.": "ANATOMICAL",
    "pial.": "ANATOMICAL",
    "mid.": "ANATOMICAL",
    "inflated.": "VERY_INFLATED",
    "sphere.": "SPHERICAL"
}

secondary_type = {
    "wm.": "GRAY_WHITE",
    "pial.": "PIAL",
    "mid.": "MIDTHICKNESS",
    "inflated.": "INVALID",
    "sphere.": "INVALID"
}

# ------------------------------
# Utility Functions
# ------------------------------
def is_cifti(filepath):
    """Check if a NIfTI file is a CIFTI file."""
    try:
        img = nib.load(filepath)
        return isinstance(img, nib.Cifti2Image)
    except Exception:
        return False

def run_wb_command_set_structure(filepath):
    """Set Workbench structure and surface-type metadata using filename hints."""
    fname = os.path.basename(filepath)

    # Determine hemisphere structure
    structure = next((v for k, v in hemi_structure.items() if k in fname), None)
    if not structure:
        print(f"⚠️  Skipping structure set (no hemi info found): {fname}")
        return

    cmd = ["wb_command", "-set-structure", filepath, structure]

    # If a surface file, also add surface-type and secondary-type
    if fname.endswith(".surf.gii"):
        surf_key = next((k for k in surface_type if k in fname), None)
        if surf_key:
            cmd += [
                "-surface-type", surface_type[surf_key],
                "-surface-secondary-type", secondary_type[surf_key]
            ]

    try:
        subprocess.run(cmd, check=True)
        print(f"🔧 Structure info set for: {fname}")
    except subprocess.CalledProcessError as e:
        print(f"❌ wb_command failed for {fname}: {e}")

def clean_gifti_metadata(filepath):
    """Clear GIFTI metadata and re-save the file."""
    try:
        gifti = nib.load(filepath)
        for darray in gifti.darrays:
            darray.meta.clear()
        gifti.meta.clear()
        nib.save(gifti, filepath)
        print(f"✅ Cleaned GIFTI metadata: {filepath}")
        run_wb_command_set_structure(filepath)
    except Exception as e:
        print(f"❌ Failed to clean GIFTI file {filepath}: {e}")

def clean_cifti_metadata(filepath):
    """Clear CIFTI metadata and re-save the file."""
    try:
        cifti = nib.load(filepath)
        header = cifti.header
        new_img = nib.Cifti2Image(cifti.get_fdata(), header=header, nifti_header=cifti.nifti_header)
        nib.save(new_img, filepath)
        print(f"✅ Cleaned CIFTI metadata: {filepath}")
    except Exception as e:
        print(f"❌ Failed to clean CIFTI file {filepath}: {e}")

# ------------------------------
# Main directory-walking function
# ------------------------------
def clean_all_files_in_directory(root_folder):
    """Recursively process all GIFTI and CIFTI files in a folder tree."""
    for dirpath, _, filenames in os.walk(root_folder):
        for fname in filenames:
            fpath = os.path.join(dirpath, fname)
            if fname.endswith(".gii"):
                clean_gifti_metadata(fpath)
            elif fname.endswith((".nii", ".nii.gz")) and is_cifti(fpath):
                clean_cifti_metadata(fpath)

# ------------------------------
# Main
# ------------------------------
if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2 or not os.path.isdir(sys.argv[1]):
        print("Usage: python clean_surface_metadata.py /path/to/folder")
        sys.exit(1)

    target_dir = sys.argv[1]
    print(f"🚿 Recursively cleaning and annotating files in: {target_dir}")
    clean_all_files_in_directory(target_dir)
    print("✅ All done.")