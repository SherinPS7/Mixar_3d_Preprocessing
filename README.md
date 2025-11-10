
# Mixar 3D Mesh Preprocessing

## 1. Project Title and Description

**Mixar 3D Mesh Preprocessing**

This project performs normalization and quantization of 3D meshes to enable standardized representation and compression while preserving geometric details. Two normalization methods—Unit Sphere and Min-Max—are implemented and quantitatively compared. The pipeline includes mesh loading, normalization, quantization, reconstruction, visualization, and error analysis.

---

## 2. Prerequisites and Installation

- Python 3.8 or higher
- Required Python packages:
  - numpy
  - pandas
  - trimesh
  - tabulate

Install dependencies with:
```
pip install numpy pandas trimesh tabulate
```
- Input mesh files should be placed in the `8samples/` directory.

---

## 3. Usage Instructions
### Data Analysis:
To run analysis step
```
python process_meshes.py
```
 This script will:
     -  give you information about Number of vertices.
     - render Minimum, maximum, mean, and standard deviation per axis  as output
     - An example for the loaded obj from `8samples/`
     
### Run preprocessing:
```
python mesh_preprocessing.py
```
This script will:
- Load all `.obj` meshes in `8samples/`
- Normalize with both Unit Sphere and Min-Max methods
- Quantize vertex coordinates with 1024 bins
- Reconstruct and save normalized and quantized meshes to `processed_meshes/`
- Calculate and output error metrics for each mesh and method

### Visualize reconstructed meshes:
```
python visualize_reconstructed.py
```
Set `mesh_name` in the script to the desired `.obj` filename located in `processed_meshes/`.

---

## 4. Output Explanation

- **processed_meshes/** folder will contain:
  - Normalized mesh files: `*_unit_sphere_normalized.obj` and `*_minmax_normalized.obj`
  - Quantized mesh files: `*_unit_sphere_quantized.obj` and `*_minmax_quantized.obj`
  - An error report CSV: `quantization_errors.csv` with MSE and max error per mesh and method

---

## 5. Observations and Results Summary

- Both normalization techniques preserve mesh detail very well at 1024 quantization bins.
- Reconstruction errors (MSE and max error) are extremely low, indicating high fidelity.
- Unit Sphere normalization shows marginally better mean squared error for most meshes, suggesting improved isotropic shape preservation.
- Min-Max normalization performs comparably well and may suit cases where axis alignment is preferred.
- Visual inspection confirms negligible difference in reconstructed meshes for both methods.

---

## 6. Extending or Troubleshooting

- To run on new meshes, place `.obj` files in the `8samples/` directory.
- Adjust quantization precision by changing bits in `mesh_preprocessing.py`.
- Install missing Python dependencies if needed.
- For errors with `tabulate`, install it with pip: `pip install tabulate`.
- Extend visualization to batch view multiple meshes by editing `visualize_reconstructed.py`.

---

## 7. References

- [Trimesh - Python library for mesh operations](https://trimsh.org/)
- [Quantization in computer graphics and mesh compression literature]
```
