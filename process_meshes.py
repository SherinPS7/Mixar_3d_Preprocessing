# loading meshes
from data_utils.io_helpers import load_meshes
# calculating statistics
from data_utils.mesh_statistics import calculate_vertex_statistics
# visualizing meshes
from data_utils.visualize import show_mesh
import numpy as np


#printing stats in a formatted way
def print_stats(stats):
    print("Axis |    Min    |    Max    |   Mean   |    Std")
    print("------------------------------------------------")
    for axis in ['X', 'Y', 'Z']:
        s = stats[axis]
        print(f" {axis}   | {s['min']:8.4f} | {s['max']:8.4f} | {s['mean']:8.4f} | {s['std']:8.4f}")
 

def main():
    # Load meshes from the specified directory
    mesh_dir = "./8samples"
    meshes = load_meshes(mesh_dir)

    # Calculate and print statistics for each mesh
    for name, mesh in meshes.items():
        print(f"\nMesh: {name}, vertices shape: {mesh.vertices.shape}")
        stats = calculate_vertex_statistics(mesh.vertices)
        print_stats(stats)

    #mesh visualization example
    mesh_to_view = meshes['branch.obj']
    show_mesh(mesh_to_view)
    
if __name__ == "__main__":
    main()