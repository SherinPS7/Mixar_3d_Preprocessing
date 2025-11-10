import numpy as np

def calculate_vertex_statistics(vertices):
    """
    Calculate min, max, mean, std for X, Y, and Z coordinates of vertices.

    Args:
      vertices (np.ndarray): Array of shape (N,3) with vertex positions.

    Returns:
      dict: A dictionary with stats for each axis, e.g.,
            {'X': {'min': ..., 'max': ..., 'mean': ..., 'std': ...}, ...}
    """
    stats = {}
    for i, axis in enumerate(['X', 'Y', 'Z']):
        stats[axis] = {
            'min': float(np.min(vertices[:, i])),
            'max': float(np.max(vertices[:, i])),
            'mean': float(np.mean(vertices[:, i])),
            'std': float(np.std(vertices[:, i]))
        }
    return stats
