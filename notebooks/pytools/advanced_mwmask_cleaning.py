#!/usr/bin/env python3
import numpy as np
import nibabel as nib
import networkx as nx

def trim_spikes(vertex_set, G, max_deg=2, max_iters=200):
    """Trim fringe nodes from a vertex set based on neighbor degree."""
    current = set(vertex_set)
    for i in range(max_iters):
        fringe = {v for v in current if len([n for n in G.neighbors(v) if n in current]) <= max_deg}
        if not fringe:
            print(f"Trim fringe nodes done: i={i}")
            break
        current -= fringe
    return current

def clean_medial_wall(mask_path, surf_path, hemi='lh', x_thresh=-90, output_path=None):
    """
    Clean MW mask by:
    - Extracting the main MW component
    - Filling internal cortex holes
    - Trimming boundary spikes from MW and cortex regions
    """

    # ==== Load data ====
    mask_img = nib.load(mask_path)
    surf_img = nib.load(surf_path)
    mask_data = mask_img.darrays[0].data
    coords = surf_img.darrays[0].data
    faces = surf_img.darrays[1].data

    print(f"🔍 Initial MWmask count: {np.sum(mask_data == 0)}")

    # ==== Step 1: Threshold filter on x-axis ====
    candidate = (mask_data == 0)
    x_coords = coords[:, 0]

    if hemi == 'lh':
        # Only keep MW candidates with x > x_thresh
        candidate &= x_coords > x_thresh
        # Set other vertices (x <= x_thresh) to 0 (for additonal border)
        mask_data[x_coords <= x_thresh] = 0
    elif hemi == 'rh':
        candidate &= x_coords < -x_thresh
        mask_data[x_coords >= -x_thresh] = 0
    else:
        raise ValueError("Hemisphere must be 'lh' or 'rh'")

    candidate_indices = np.where(candidate)[0]
    print(f"✅ MW candidate count after x-thresh: {len(candidate_indices)}")

    # ==== Step 2: Build surface graph ====
    G = nx.Graph()
    for tri in faces:
        G.add_edges_from([(tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])])

    # ==== Step 3: Extract largest connected component from MW candidates ====
    mw_subgraph = G.subgraph(candidate_indices)
    components = sorted(nx.connected_components(mw_subgraph), key=len, reverse=True)

    if not components:
        raise RuntimeError("❌ No connected component found in MW candidates.")

    mw_set = set(components[0])
    print(f"✅ Main MW component size: {len(mw_set)}")

    # ==== Step 4: Fill holes (cortex components fully enclosed by MW) ====
    cortex_set = set(np.where(mask_data == 1)[0])
    holes_subgraph = G.subgraph(cortex_set)

    for comp in nx.connected_components(holes_subgraph):
        border = {n for v in comp for n in G.neighbors(v) if n not in comp}
        if border <= mw_set:
            mw_set.update(comp)

    # ==== Step 5: Iterative spike trimming ====
    prev_mask = np.ones_like(mask_data)
    prev_mask[list(mw_set)] = 0

    for I in range(100):  # Max iterations
        print(f"🧼 MWmask vertices: {np.sum(prev_mask == 0)}")

        mw_indices = set(np.where(prev_mask == 0)[0])
        trimmed_mw = trim_spikes(mw_indices, G)

        tmp_mask = np.ones_like(prev_mask)
        tmp_mask[list(trimmed_mw)] = 0

        cortex_indices = set(np.where(tmp_mask == 1)[0])
        trimmed_cortex = trim_spikes(cortex_indices, G)

        new_mask = np.zeros_like(prev_mask)
        new_mask[list(trimmed_cortex)] = 1

        if np.array_equal(new_mask, prev_mask):
            print(f"✅ Spike trimming converged: I={I}")
            break

        prev_mask = new_mask.copy()

    cleaned_mask = new_mask
    print(f"🧼 Final cleaned MWmask count: {np.sum(cleaned_mask == 0)}")

    # ==== Step 6: Re-extract largest MW component and fill cortex holes ====
    print("🔁 Re-extracting largest MW component and refilling holes...")

    mw_indices = set(np.where(cleaned_mask == 0)[0])
    mw_subgraph = G.subgraph(mw_indices)
    components = sorted(nx.connected_components(mw_subgraph), key=len, reverse=True)

    if not components:
        raise RuntimeError("❌ No MW component found after trimming.")

    mw_set = set(components[0])
    print(f"✅ Final MW component size: {len(mw_set)}")

    # Set other vertices (x <= x_thresh) to 0 (for additonal border)
    if hemi == 'lh':
        cleaned_mask[x_coords <= x_thresh] = 0
    elif hemi == 'rh':
        cleaned_mask[x_coords >= -x_thresh] = 0

    # Refill holes in cortex enclosed by MW
    cortex_set = set(np.where(cleaned_mask == 1)[0])
    holes_subgraph = G.subgraph(cortex_set)

    for comp in nx.connected_components(holes_subgraph):
        border = {n for v in comp for n in G.neighbors(v) if n not in comp}
        if border <= mw_set:
            mw_set.update(comp)

    cleaned_mask = np.ones_like(mask_data)
    cleaned_mask[list(mw_set)] = 0
    print(f"✅ Final cleaned MWmask after re-extract: {np.sum(cleaned_mask == 0)}")

    # ==== Save result ====
    cleaned_img = nib.gifti.GiftiImage()
    cleaned_data = nib.gifti.GiftiDataArray(data=cleaned_mask.astype(np.float32))
    cleaned_img.add_gifti_data_array(cleaned_data)

    if output_path is None:
        output_path = mask_path
    if not output_path.endswith(".shape.gii"):
        output_path += ".shape.gii"

    nib.save(cleaned_img, output_path)
    print(f"💾 Cleaned MWmask saved to: {output_path}")

# ====================
# CLI wrapper
# ====================
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Advanced MWmask Cleaner")
    parser.add_argument('--mask_path', required=True, help="Path to .shape.gii MWmask")
    parser.add_argument('--surf_path', required=True, help="Path to .surf.gii surface")
    parser.add_argument('--hemi', choices=["lh", "rh"], required=True)
    parser.add_argument('--x_thresh', type=float, default=-90, help="x threshold for MW location")
    parser.add_argument('--output_path', help="Optional output .shape.gii")
    args = parser.parse_args()

    clean_medial_wall(
        mask_path=args.mask_path,
        surf_path=args.surf_path,
        hemi=args.hemi,
        x_thresh=args.x_thresh,
        output_path=args.output_path
    )
