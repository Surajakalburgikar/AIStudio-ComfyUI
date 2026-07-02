import os
import subprocess
import sys


def run_command(command, cwd=None):
    print(f"Running: {' '.join(command)}")
    result = subprocess.run(command, cwd=cwd, shell=True)
    if result.returncode != 0:
        print(f"Error executing command: {' '.join(command)}")
        sys.exit(result.returncode)


def main():
    print("=== ComfyUI Installation Script ===")
    
    # 1. Clone ComfyUI repository
    repo_dir = "ComfyUI"
    if not os.path.exists(repo_dir):
        print(f"Cloning ComfyUI into {repo_dir}...")
        run_command(["git", "clone", "https://github.com/comfyanonymous/ComfyUI.git", repo_dir])
    else:
        print("ComfyUI folder already exists. Skipping clone.")

    # 2. Check for CUDA/PyTorch
    print("Checking system GPU / PyTorch status...")
    try:
        import torch
        print(f"PyTorch version: {torch.__version__}")
        print(f"CUDA available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"GPU device: {torch.cuda.get_device_name(0)}")
    except ImportError:
        print("PyTorch is not installed in the current environment. Installing PyTorch...")
        # Default CUDA installation
        run_command([sys.executable, "-m", "pip", "install", "torch", "torchvision", "torchaudio", "--extra-index-url", "https://download.pytorch.org/whl/cu121"])

    # 3. Install ComfyUI requirements
    req_file = os.path.join(repo_dir, "requirements.txt")
    if os.path.exists(req_file):
        print("Installing ComfyUI dependencies...")
        run_command([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], cwd=repo_dir)

    # 4. Create model folders
    print("Ensuring model folders are created...")
    model_paths = [
        "models/checkpoints",
        "models/vae",
        "models/clip",
        "models/loras",
        "models/controlnet"
    ]
    for path in model_paths:
        full_path = os.path.join(repo_dir, path)
        os.makedirs(full_path, exist_ok=True)

    print("\n=== ComfyUI Installation Completed Successfully ===")


if __name__ == "__main__":
    main()
