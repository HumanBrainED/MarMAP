#!/usr/bin/env python3
import os
import nibabel as nib
import numpy as np
import random
from scipy.ndimage import gaussian_filter

def generate_random_pattern(shape, pattern_type='dots', freq_param=0.3, sharp=6):
    """
    Generate a 3D random pattern.

    Parameters:
        shape (tuple): Shape of the 3D image.
        pattern_type (str): 'dots' or 'stripes'.
        freq_param (float): Controls smoothness. For 'dots': gaussian sigma; for 'stripes': frequency falloff.
        sharp (float): Control directionality sharpness for 'stripes'.

    Returns:
        np.ndarray: Normalized 3D pattern (0-255).
    """
    if pattern_type == 'dots':
        # Generate random noise
        noise = np.random.rand(*shape)

        # Smooth it with Gaussian filter to form soft blobs
        sigma = 1 / freq_param  # Spread range, i.e., smoothing radius (controls blob size); Convert frequency to smoothing sigma for 'dots' mode
        pattern = gaussian_filter(noise, sigma=sigma)
        pattern = (pattern - pattern.min()) / (pattern.max() - pattern.min())
        return pattern * 255

    elif pattern_type == 'stripes':
        # Create frequency domain grid
        z, y, x = np.meshgrid(
            np.fft.fftfreq(shape[0]),
            np.fft.fftfreq(shape[1]),
            np.fft.fftfreq(shape[2]),
            indexing='ij'
        )

        # Compute radius and direction vectors
        radius = np.sqrt(x**2 + y**2 + z**2)
        direction = np.random.randn(3)
        direction /= np.linalg.norm(direction)  # Normalize to unit vector

        # Compute projection of each frequency vector onto chosen direction
        proj = x * direction[0] + y * direction[1] + z * direction[2]
        sigma = freq_param  # Frequency falloff (controls smoothness)
        epsilon = np.min(radius[radius > 0]) / 2.0
        safe_radius = np.where(radius == 0, epsilon, radius)
        weight = np.exp(-(radius / sigma)**2)  # low-pass filter
        weight *= np.exp(- ((proj / safe_radius)**2 - 1)**2 * sharp)  # directionality filter
        phase = np.random.rand(*shape) * 2 * np.pi  # Apply random phase
        freq_domain = weight * (np.cos(phase) + 1j * np.sin(phase))  # Construct full spectrum
        spatial = np.fft.ifftn(freq_domain).real
        spatial -= spatial.min()
        spatial /= spatial.max()
        return spatial * 255
    else:
        raise ValueError("pattern_type must be 'dots' or 'stripes'")

def main(
    input_path,
    output_dir,
    pattern_type='dots',
    freq_param=0.3,
    sharp=6,
    num_samples=5,
    output_prefix='rand',
    random_seed=42
):
    random.seed(random_seed)
    np.random.seed(random_seed)

    os.makedirs(output_dir, exist_ok=True)

    img = nib.load(input_path)
    shape = img.shape
    affine = img.affine
    header = img.header.copy()
    header.set_data_dtype(np.float32)

    for i in range(1, num_samples + 1):
        pattern = generate_random_pattern(shape, pattern_type=pattern_type, freq_param=freq_param, sharp=sharp)
        # sigma = random.uniform(0.5, 1.5)
        # pattern = gaussian_filter(pattern, sigma=0.5)

        output_path = os.path.join(output_dir, f"{output_prefix}{i}.nii.gz")
        nib.save(nib.Nifti1Image(pattern.astype(np.float32), affine, header), output_path)
        print(f"Saved: {output_path}")

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description="Generate structured random 3D volumes.")
    parser.add_argument('--input', required=True, help='Path to input reference NIfTI')
    parser.add_argument('--outdir', required=True, help='Output directory')
    parser.add_argument('--pattern', choices=['dots', 'stripes'], default='dots')
    parser.add_argument('--freq', type=float, default=0.3, help='Smoothness / frequency param')
    parser.add_argument('--sharp', type=float, default=6, help='Directionality sharpness param for \'stripes\'')
    parser.add_argument('--num', type=int, default=5, help='Number of samples to generate')
    parser.add_argument('--prefix', type=str, default='rand', help='Output file prefix')
    parser.add_argument('--seed', type=int, default=42, help='Random seed')
    args = parser.parse_args()

    main(
        input_path=args.input,
        output_dir=args.outdir,
        pattern_type=args.pattern,
        freq_param=args.freq,
        sharp=args.sharp,
        num_samples=args.num,
        output_prefix=args.prefix,
        random_seed=args.seed
    )
