import os
import trimesh

def visualize_mesh(mesh_file_path):
    mesh = trimesh.load(mesh_file_path)
    mesh.show()

if __name__ == "__main__":
    output_dir = "./processed_meshes"
    mesh_name = "branch.obj_unit_sphere_quantized.obj"  # Change as needed
    mesh_path = os.path.join(output_dir, mesh_name)

    if os.path.exists(mesh_path):
        print(f"Visualizing {mesh_name}...")
        visualize_mesh(mesh_path)
    else:
        print(f"Mesh file not found: {mesh_path}")
