import os
import trimesh

def load_meshes(directory_path):
    """
    Load all .obj mesh files from the given directory.

    Args:
        directory_path (str): Path to the folder containing .obj files.

    Returns:
        dict: Mapping from filename to trimesh.Trimesh object.
    """
    mesh_files = [f for f in os.listdir(directory_path) if f.endswith('.obj')]
    meshes = {}
    for file in mesh_files:
        path = os.path.join(directory_path, file)
        mesh = trimesh.load(path)
        meshes[file] = mesh
    return meshes
