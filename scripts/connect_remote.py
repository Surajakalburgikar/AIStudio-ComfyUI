import argparse
import urllib.request
import urllib.parse
import json
import sys


def main():
    parser = argparse.ArgumentParser(description="Register a remote ComfyUI session with AI Studio.")
    parser.add_argument("--provider", required=True, choices=["KaggleComfy", "ColabComfy"], help="Remote compute target type")
    parser.add_argument("--url", required=True, help="Public tunnel endpoint URL (e.g. ngrok, cloudflare)")
    parser.add_argument("--token", default=None, help="Optional authentication security token")
    parser.add_argument("--api-url", default="http://127.0.0.1:8000", help="AI Studio local API base URL (default: http://127.0.0.1:8000)")

    args = parser.parse_args()

    # Build payload
    payload = {
        "provider": args.provider,
        "endpoint_url": args.url,
        "auth_token": args.token
    }
    
    url = f"{args.api_url}/compute/remote/connect"
    data = json.dumps(payload).encode("utf-8")
    
    print(f"Registering remote session with AI Studio API at {url}...")
    
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as res:
            res_data = json.loads(res.read().decode("utf-8"))
            if res_data.get("status") == "success":
                session = res_data.get("session", {})
                print("\n=== Connection Succeeded! ===")
                print(f"Session ID: {session.get('session_id')}")
                print(f"Provider:   {session.get('provider')}")
                print(f"GPU Type:   {session.get('gpu_type')}")
                print(f"VRAM Free:  {session.get('available_vram')} GB")
                print(f"Endpoint:   {session.get('endpoint_url')}")
            else:
                print(f"Failed: {res_data}")
    except Exception as e:
        print(f"Error connecting to AI Studio server: {e}")
        print("Please verify that AI Studio backend is running.")
        sys.exit(1)


if __name__ == "__main__":
    main()
