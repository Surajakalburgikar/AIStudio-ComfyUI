import argparse
import urllib.request
import json
import time
import sys


def main():
    parser = argparse.ArgumentParser(description="ComfyUI Endpoint Health Checker.")
    parser.add_argument("--url", default="http://127.0.0.1:8188", help="Target ComfyUI URL (default: http://127.0.0.1:8188)")
    parser.add_argument("--token", default=None, help="Optional authentication security token")

    args = parser.parse_args()

    url = f"{args.url}/system_stats"
    print(f"Checking health of ComfyUI instance at {url}...")

    headers = {}
    if args.token:
        headers["Authorization"] = f"Bearer {args.token}"

    req = urllib.request.Request(url, headers=headers)
    
    start_time = time.time()
    try:
        with urllib.request.urlopen(req, timeout=5.0) as res:
            latency = (time.time() - start_time) * 1000
            if res.status_code == 200 or res.getcode() == 200:
                stats = json.loads(res.read().decode("utf-8"))
                sys_info = stats.get("system", {})
                
                print("\n=== ComfyUI Health Check: OK ===")
                print(f"Latency:        {latency:.1f} ms")
                print(f"OS:             {sys_info.get('os')}")
                print(f"Python Version: {sys_info.get('python_version')}")
                print(f"Device:         {sys_info.get('device_name', 'Unknown')}")
                print(f"VRAM Total:     {float(sys_info.get('vram_total', 0)) / (1024**3):.2f} GB")
                print(f"VRAM Free:      {float(sys_info.get('vram_free', 0)) / (1024**3):.2f} GB")
                print(f"Queue Remaining: {stats.get('queue_remaining', 0)}")
            else:
                print(f"\nEndpoint returned non-200 status code: {res.status_code}")
                sys.exit(1)
    except Exception as e:
        print(f"\nHealth check failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
