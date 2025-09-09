import os
import requests
from urllib.parse import urlparse
import hashlib

def download_image(url, save_dir="Fetched_Images"):
    try:
        # Make request with timeout + stream
        response = requests.get(url, stream=True, timeout=10)
        response.raise_for_status()  # raise HTTPError if status != 200

        # Check if it's actually an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"❌ Skipping: {url} (Not an image)")
            return

        # Create directory if not exists
        os.makedirs(save_dir, exist_ok=True)

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate a fallback name if no filename found
        if not filename:
            filename = "image_" + hashlib.md5(url.encode()).hexdigest() + ".jpg"

        filepath = os.path.join(save_dir, filename)

        # Prevent duplicates by checking existing files
        if os.path.exists(filepath):
            print(f"⚠️ Skipping duplicate: {filename}")
            return

        # Save image
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✅ Downloaded: {filename}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching {url}: {e}")


def main():
    urls = input("Enter image URLs (comma separated): ").split(",")
    for url in [u.strip() for u in urls if u.strip()]:
        download_image(url)


if __name__ == "__main__":
    main()
