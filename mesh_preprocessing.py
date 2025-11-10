import os
import numpy as np
import pandas as pd
from data_utils.io_helpers import load_meshes
from data_utils.normalize_quantize import (
    center_and_unit_sphere_normalize,
    minmax_normalize,
    quantize_vertices,
    dequantize_vertices,
    denormalize_center_and_unit_sphere,
    denormalize_minmax
)
import trimesh

def save_mesh(vertices, faces, file_path):
    mesh = trimesh.Trimesh(vertices=vertices, faces=faces)
    mesh.export(file_path)

def compute_vertex_error(original, reconstructed):
    error = np.linalg.norm(original - reconstructed, axis=1)
    mse = np.mean(error ** 2)
    maxerr = np.max(error)
    return mse, maxerr

def main():
    mesh_dir = "./8samples"
    output_dir = "./processed_meshes"
    os.makedirs(output_dir, exist_ok=True)

    meshes = load_meshes(mesh_dir)
    error_results = []

    for name, mesh in meshes.items():
        print(f"Processing mesh: {name}")
        faces = mesh.faces
        original_vertices = mesh.vertices.copy()

        # 1. Unit Sphere Normalization
        us_normed, centroid, scale = center_and_unit_sphere_normalize(original_vertices)
        us_norm_path = os.path.join(output_dir, f"{name}_unit_sphere_normalized.obj")
        save_mesh(us_normed, faces, us_norm_path)
        print(f" - Saved unit sphere normalized mesh to {us_norm_path}")

        us_quant = quantize_vertices(us_normed, bits=10)
        us_dequant = dequantize_vertices(us_quant, bits=10)
        us_reconstructed = denormalize_center_and_unit_sphere(us_dequant, centroid, scale)
        us_quant_path = os.path.join(output_dir, f"{name}_unit_sphere_quantized.obj")
        save_mesh(us_reconstructed, faces, us_quant_path)
        print(f" - Saved unit sphere quantized mesh to {us_quant_path}")

        mse_us, maxerr_us = compute_vertex_error(original_vertices, us_reconstructed)
        print(f" - Unit Sphere Errors: MSE={mse_us:.6f}, Max error={maxerr_us:.6f}")

        # 2. Min-Max Normalization
        mm_normed, min_vals, max_vals = minmax_normalize(original_vertices)
        mm_norm_path = os.path.join(output_dir, f"{name}_minmax_normalized.obj")
        save_mesh(mm_normed, faces, mm_norm_path)
        print(f" - Saved min-max normalized mesh to {mm_norm_path}")

        mm_quant = quantize_vertices(mm_normed, bits=10)
        mm_dequant = dequantize_vertices(mm_quant, bits=10)
        mm_reconstructed = denormalize_minmax(mm_dequant, min_vals, max_vals)
        mm_quant_path = os.path.join(output_dir, f"{name}_minmax_quantized.obj")
        save_mesh(mm_reconstructed, faces, mm_quant_path)
        print(f" - Saved min-max quantized mesh to {mm_quant_path}")

        mse_mm, maxerr_mm = compute_vertex_error(original_vertices, mm_reconstructed)
        print(f" - Min-Max Errors:    MSE={mse_mm:.6f}, Max error={maxerr_mm:.6f}")

        # Collect errors for table and csv
        error_results.append({
            "Mesh": name,
            "Unit Sphere MSE": mse_us,
            "Unit Sphere Max Error": maxerr_us,
            "Min-Max MSE": mse_mm,
            "Min-Max Max Error": maxerr_mm
        })

        print()

    # Save error results as CSV
    error_df = pd.DataFrame(error_results)
    csv_path = os.path.join(output_dir, "quantization_errors.csv")
    error_df.to_csv(csv_path, index=False)
    print(f"Saved quantization error results to {csv_path}")

    # Print markdown table for report
    print("\nQuantization Error Table (Markdown):\n")
    print(error_df.to_markdown(index=False))

if __name__ == "__main__":
    main()
