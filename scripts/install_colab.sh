#!/bin/bash
# install_colab.sh
# Automation setup script for running ComfyUI with FLUX.1 models in Google Colab.

echo "=== Google Colab ComfyUI Automator ==="

# 1. Update system dependencies
echo "Updating package manager..."
sudo apt-get update
sudo apt-get install -y git python3-pip python3-venv curl wget

# 2. Clone ComfyUI repository
if [ ! -d "ComfyUI" ]; then
    echo "Cloning ComfyUI..."
    git clone https://github.com/comfyanonymous/ComfyUI.git
else
    echo "ComfyUI directory already exists."
fi

# 3. Install requirements
echo "Installing python packages..."
pip install torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu121
pip install -r ComfyUI/requirements.txt
pip install huggingface_hub

# 4. Download models (using download_models.py script)
if [ -f "download_models.py" ]; then
    echo "Running model download script..."
    python3 download_models.py
else
    echo "download_models.py not found locally. Fetching FLUX.1 models directly..."
    mkdir -p ComfyUI/models/checkpoints
    mkdir -p ComfyUI/models/vae
    mkdir -p ComfyUI/models/clip

    wget -c https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/flux1-schnell.safetensors -P ComfyUI/models/checkpoints/
    wget -c https://huggingface.co/black-forest-labs/FLUX.1-schnell/resolve/main/ae.safetensors -P ComfyUI/models/vae/
    wget -c https://huggingface.co/comfyanonymous/flux_support_repo/resolve/main/clip_l.safetensors -P ComfyUI/models/clip/
    wget -c https://huggingface.co/comfyanonymous/flux_support_repo/resolve/main/t5xxl_fp8_e4m3fn.safetensors -P ComfyUI/models/clip/
fi

# 5. Install Cloudflare tunnel for exposure
echo "Installing Cloudflare tunnel (cloudflared)..."
wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb
sudo dpkg -i cloudflared-linux-amd64.deb
rm cloudflared-linux-amd64.deb

# 6. Start ComfyUI in the background and cloudflared tunnel
echo "Starting ComfyUI..."
python3 ComfyUI/main.py --listen --port 8188 &

sleep 5

echo "Exposing port 8188 via Cloudflare Tunnel..."
cloudflared tunnel --url http://127.0.0.1:8188
