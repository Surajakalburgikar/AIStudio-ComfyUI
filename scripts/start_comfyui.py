import os
import sys
import subprocess
import argparse


def main():
    parser = argparse.ArgumentParser(description="Start ComfyUI local/remote instance.")
    parser.add_argument("--port", type=int, default=8188, help="ComfyUI server port (default: 8188)")
    parser.add_argument("--listen", action="store_true", help="Listen on all network interfaces (needed for tunnels)")
    parser.add_argument("--highvram", action="store_true", help="Enable high VRAM mode for large GPUs")
    parser.add_argument("--lowvram", action="store_true", help="Enable low VRAM mode for smaller GPUs")
    
    args = parser.parse_args()

    repo_dir = "ComfyUI"
    if not os.path.exists(repo_dir):
        print("Error: 'ComfyUI' folder not found. Please run install_comfyui.py first.")
        sys.exit(1)

    cmd = [sys.executable, "main.py", "--port", str(args.port)]
    if args.listen:
        cmd.append("--listen")
    if args.highvram:
        cmd.append("--highvram")
    if args.lowvram:
        cmd.append("--lowvram")

    print(f"Starting ComfyUI server: {' '.join(cmd)}")
    
    try:
        # Launch process and stream stdout/stderr
        process = subprocess.Popen(
            cmd,
            cwd=repo_dir,
            stdout=sys.stdout,
            stderr=sys.stderr
        )
        # Wait for interrupt
        process.wait()
    except KeyboardInterrupt:
        print("\nStopping ComfyUI server...")
        process.terminate()
        process.wait()
    except Exception as e:
        print(f"Error starting ComfyUI: {e}")


if __name__ == "__main__":
    main()
