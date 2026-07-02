#!/bin/bash
# install_kaggle.sh
# Automation setup script for running ComfyUI with FLUX.1 models in Kaggle Notebooks.

echo "=== Kaggle Notebook ComfyUI Automator ==="

# Kaggle usually has write access in /kaggle/working directory.
# Let's clone and run ComfyUI from there.
cd /kaggle/working

# 1. Install system utilities
echo "Installing utilities..."
apt-get update && apt-get install -y git curl wget

# 2. Clone ComfyUI repository
if [ ! -d "ComfyUI" ]; then
    echo "Cloning ComfyUI..."
    git clone https://github.com/comfyanonymous/ComfyUI.git
fi

# 3. Install requirements
echo "Installing requirements..."
pip install torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu121
pip install -r ComfyUI/requirements.txt
pip install huggingface_hub

# 4. Download models (using download_models.py script if present, else wget)
if [ -f "download_models.py" ]; then
    echo "Running model download script..."
    python3 download_models.py
else
    echo "download_models.py not found. Fetching FLUX.1 models directly..."
    mkdir -p ComfyUI/models/checkpoints
    mkdir -p ComfyUI/models/vae
    mkdir -p ComfyUI/models/clip

    wget -c https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/flux1-schnell.safetensors -P ComfyUI/models/checkpoints/
    wget -c https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/ae.safetensors -P ComfyUI/models/vae/
    wget -c https://huggingface.co/comfyanonymous/flux_support_repo/resolve/main/clip_l.safetensors -P ComfyUI/models/clip/
    wget -c https://huggingface.co/comfyanonymous/flux_support_repo/resolve/main/t5xxl_fp8_e4m3fn.safetensors -P ComfyUI/models/clip/
fi

# 5. Fetch and install cloudflared
echo "Installing cloudflared tunnel..."
wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -O cloudflared
chmod +x cloudflared

# 6. Launch ComfyUI in the background and establish Cloudflare tunnel
echo "Starting ComfyUI..."
python3 ComfyUI/main.py --listen --port 8188 &

sleep 5

echo "Starting Cloudflare Tunnel proxy..."
./cloudflared tunnel --url http://127.0.0.1:8188
