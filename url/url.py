import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Prompt the user for a URL containing an image
    url = input("Please enter the image URL: ")

    try:
        # Create Fetched_Images directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Downloads the image from the provided URL
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Raise exception for bad status code

        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:
            filename = "Downloaded_image.jpg"

        # Save image
        filepath = os.path.join("Fetched_Images", filename)

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except requests.exceptions.Timeout:
        print("Request timed out")
    except requests.exceptions.HTTPError as e:
        print(f"✗ Connection error: {e}")
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ Connection error: {e}")

if __name__ == "__main__":
    main()

