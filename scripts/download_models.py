import os
import sys
import urllib.request

# Model sources on HuggingFace
MODELS = {
    "checkpoints/flux1-schnell.safetensors": "https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/flux1-schnell.safetensors",
    "vae/ae.safetensors": "https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/ae.safetensors",
    "clip/clip_l.safetensors": "https://huggingface.co/comfyanonymous/flux_support_repo/resolve/main/clip_l.safetensors",
    "clip/t5xxl_fp8_e4m3fn.safetensors": "https://huggingface.co/comfyanonymous/flux_support_repo/resolve/main/t5xxl_fp8_e4m3fn.safetensors"
}


def download_file(url, destination):
    print(f"Downloading {url} to {destination}...")
    
    # Check if huggingface_hub is available (preferred)
    try:
        from huggingface_hub import hf_hub_download
        if "black-forest-labs/FLUX.1-schnell" in url:
            repo = "black-forest-labs/FLUX.1-schnell"
            filename = os.path.basename(destination)
            print(f"Using huggingface_hub to download {filename} from {repo}")
            local_path = hf_hub_download(repo_id=repo, filename=filename)
            # Copy to destination
            import shutil
            shutil.copy(local_path, destination)
            print(f"Download complete: {destination}")
            return
        elif "comfyanonymous/flux_support_repo" in url:
            repo = "comfyanonymous/flux_support_repo"
            filename = os.path.basename(destination)
            print(f"Using huggingface_hub to download {filename} from {repo}")
            local_path = hf_hub_download(repo_id=repo, filename=filename)
            import shutil
            shutil.copy(local_path, destination)
            print(f"Download complete: {destination}")
            return
    except Exception as e:
        print(f"huggingface_hub download failed or not installed: {e}. Falling back to direct URL download.")

    # Fallback to urllib download with progress reporting
    def progress_callback(block_num, block_size, total_size):
        downloaded = block_num * block_size
        percent = min(100, (downloaded / total_size) * 100)
        sys.stdout.write(f"\rProgress: {percent:.1f}% ({downloaded / 1024 / 1024:.1f} MB of {total_size / 1024 / 1024:.1f} MB)")
        sys.stdout.flush()

    try:
        urllib.request.urlretrieve(url, destination, progress_callback)
        print(f"\nDownload complete: {destination}")
    except Exception as ex:
        print(f"\nFailed to download {url}: {ex}")


def main():
    print("=== Downloading FLUX.1 Model Suite ===")
    
    base_dir = "ComfyUI/models"
    if not os.path.exists(base_dir):
        print("Error: 'ComfyUI/models' folder not found. Please run install_comfyui.py first.")
        sys.exit(1)

    for target_path, url in MODELS.items():
        destination = os.path.join(base_dir, target_path)
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        
        if os.path.exists(destination):
            print(f"{target_path} already exists. Skipping download.")
        else:
            download_file(url, destination)

    print("\n=== Model Downloads Complete! ===")


if __name__ == "__main__":
    main()
