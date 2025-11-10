# loading meshes
from data_utils.io_helpers import load_meshes

def main():
    mesh_dir = "./8samples"  # Update this if different
    meshes = load_meshes(mesh_dir)
    print(f"Loaded mesh files: {list(meshes.keys())}")

if __name__ == "__main__":
    main()
