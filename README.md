# ComfyUI Setup and Tunnel Automation Scripts

This folder contains automation scripts to provision, run, and expose ComfyUI instances (local or remote) to the AI Studio backend.

## Local Machine Setup

1. **Install ComfyUI & Dependencies**
   Run the following command to clone ComfyUI and set up your python environment:
   ```bash
   python install_comfyui.py
   ```

2. **Download Models**
   Run the model downloader to fetch FLUX.1-schnell, VAE, and CLIP encoders:
   ```bash
   python download_models.py
   ```

3. **Start ComfyUI**
   Launch your ComfyUI server instance:
   ```bash
   python start_comfyui.py
   ```

---

## Remote Machine Setup (Kaggle & Colab)

For remote cloud GPU environments:

### Google Colab
1. Upload and run `install_colab.sh` in your Colab cell:
   ```bash
   !bash install_colab.sh
   ```
2. Copy the public `.trycloudflare.com` URL printed in the output.

### Kaggle Notebook
1. Upload and run `install_kaggle.sh` in your Kaggle cell:
   ```bash
   !bash install_kaggle.sh
   ```
2. Copy the public `.trycloudflare.com` URL printed in the output.

---

## Connecting & Testing

1. **Connect Remote Instance to AI Studio**
   Once your remote instance is running and has a public URL, run `connect_remote.py` on your local host:
   ```bash
   python connect_remote.py --provider KaggleComfy --url "https://your-tunnel-url.trycloudflare.com"
   ```

2. **Verify Instance Health**
   Test if an endpoint is alive and fetch GPU stats:
   ```bash
   python healthcheck.py --url "https://your-tunnel-url.trycloudflare.com"
   ```
