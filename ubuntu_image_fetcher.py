

import os
import requests
from urllib.parse import urlparse

def fetch_image():
    # Step 1: Prompt user for the image URL
    image_url = input("🌍 Enter the image URL: ").strip()
    
    # Step 2: Create directory 'Fetched_Images' if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)
    
    try:
        # Step 3: Request the image from the URL
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses

        # Step 4: Extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # If no filename found, generate one
        if not filename:
            filename = "ubuntu_image.jpg"

        # Full file path
        file_path = os.path.join(save_dir, filename)

        # Step 5: Save image in binary mode
        with open(file_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image successfully fetched and saved at: {file_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please make sure you include 'http://' or 'https://'.")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("⏰ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as http_err:
        print(f"⚠️ HTTP error occurred: {http_err}")
    except Exception as e:
        print(f"❗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    print("✨ Ubuntu Image Fetcher: 'I am because we are.' ✨")
    fetch_image()
