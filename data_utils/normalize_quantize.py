import numpy as np

def center_and_unit_sphere_normalize(vertices):
    centroid = np.mean(vertices, axis=0)
    centered = vertices - centroid
    scale = np.max(np.linalg.norm(centered, axis=1))
    normalized_vertices = centered / scale
    return normalized_vertices, centroid, scale

def denormalize_center_and_unit_sphere(normalized_vertices, centroid, scale):
    return normalized_vertices * scale + centroid

def minmax_normalize(vertices):
    min_vals = np.min(vertices, axis=0)
    max_vals = np.max(vertices, axis=0)
    normalized_vertices = (vertices - min_vals) / (max_vals - min_vals)
    return normalized_vertices, min_vals, max_vals

def denormalize_minmax(normalized_vertices, min_vals, max_vals):
    return normalized_vertices * (max_vals - min_vals) + min_vals

def quantize_vertices(normalized_vertices, bits=10):
    """
    Assumes input normalized_vertices in [-1, 1] range.
    Shifts to [0,1] then quantizes.
    """
    levels = 2 ** bits - 1
    shifted = (normalized_vertices + 1.0) / 2.0
    quantized = np.round(shifted * levels).astype(np.uint16)
    return quantized

def dequantize_vertices(quantized_vertices, bits=10):
    levels = 2 ** bits - 1
    dequantized_shifted = quantized_vertices.astype(np.float32) / levels
    dequantized = dequantized_shifted * 2.0 - 1.0
    return dequantized
