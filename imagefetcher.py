"""
In the spirit of Ubuntu, which emphasizes community and sharing, 
this program connects to the global community of the internet, 
respectfully fetches shared resources, and organizes them for 
later appreciation.
"""

import requests
import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path

def get_filename_from_url(url, response):
    """
    Extract filename from URL or generate one based on content type.
    Respects the original filename when available.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    # If no filename in URL, generate one based on content type
    if not filename or '.' not in filename:
        content_type = response.headers.get('content-type', '').lower()
        if 'jpeg' in content_type or 'jpg' in content_type:
            extension = 'jpg'
        elif 'png' in content_type:
            extension = 'png'
        elif 'gif' in content_type:
            extension = 'gif'
        elif 'webp' in content_type:
            extension = 'webp'
        else:
            extension = 'bin'  # binary fallback
        
        # Create a hash-based filename for uniqueness
        url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
        filename = f"image_{url_hash}.{extension}"
    
    return filename

def calculate_file_hash(content):
    """Calculate MD5 hash of file content for duplicate detection."""
    return hashlib.md5(content).hexdigest()

def is_safe_to_download(response, max_size_mb=10):
    """
    Implement safety precautions when downloading from unknown sources.
    Checks file size and content type for basic safety.
    """
    # Check content length
    content_length = response.headers.get('content-length')
    if content_length:
        size_mb = int(content_length) / (1024 * 1024)
        if size_mb > max_size_mb:
            raise ValueError(f"File too large: {size_mb:.1f}MB (max: {max_size_mb}MB)")
    
    # Check content type to ensure it's an image
    content_type = response.headers.get('content-type', '').lower()
    valid_image_types = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'image/webp', 'image/bmp']
    
    if not any(img_type in content_type for img_type in valid_image_types):
        print(f"⚠️  Warning: Content type '{content_type}' may not be a standard image")
        # Ask for confirmation to proceed
        proceed = input("Do you want to proceed with download? (y/N): ").lower().strip()
        if proceed != 'y':
            raise ValueError("Download cancelled by user due to non-image content type")
    
    return True

def check_duplicate_image(content, directory="Fetched_Images"):
    """
    Check if an image with the same content already exists to avoid duplicates.
    """
    if not os.path.exists(directory):
        return False
    
    current_hash = calculate_file_hash(content)
    
    for file in Path(directory).iterdir():
        if file.is_file():
            try:
                with open(file, 'rb') as f:
                    existing_hash = calculate_file_hash(f.read())
                if existing_hash == current_hash:
                    return True, file.name
            except (IOError, OSError):
                continue
    
    return False, None

def download_single_image(url, directory="Fetched_Images"):
    """
    Download a single image with comprehensive error handling and safety checks.
    """
    try:
        print(f"\n🔗 Connecting to: {url}")
        
        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)
        
        # Fetch the image with appropriate headers
        headers = {
            'User-Agent': 'Ubuntu Image Fetcher (Community Tool)',
            'Accept': 'image/jpeg,image/png,image/gif,image/webp,*/*'
        }
        
        response = requests.get(url, timeout=15, headers=headers, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Check HTTP headers before proceeding
        print(f"📊 Response headers: {response.status_code} - {response.headers.get('content-type', 'Unknown type')}")
        
        # Safety checks
        is_safe_to_download(response)
        
        # Read content
        image_content = response.content
        
        # Check for duplicates
        is_duplicate, existing_file = check_duplicate_image(image_content, directory)
        if is_duplicate:
            print(f"♻️  Duplicate detected - identical to existing file: {existing_file}")
            return False, "Duplicate image"
        
        # Get appropriate filename
        filename = get_filename_from_url(url, response)
        filepath = os.path.join(directory, filename)
        
        # Ensure unique filename if file already exists
        counter = 1
        original_filepath = filepath
        while os.path.exists(filepath):
            name, ext = os.path.splitext(original_filepath)
            filepath = f"{name}_{counter}{ext}"
            counter += 1
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(image_content)
            
        print(f"✅ Successfully fetched: {os.path.basename(filepath)}")
        print(f"💾 Image saved to: {filepath}")
        
        file_size_kb = len(image_content) / 1024
        print(f"📏 File size: {file_size_kb:.1f} KB")
        
        return True, filepath
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False, str(e)
    except ValueError as e:
        print(f"⚠️  Safety check failed: {e}")
        return False, str(e)
    except Exception as e:
        print(f"💥 Unexpected error: {e}")
        return False, str(e)

def download_multiple_images(urls, directory="Fetched_Images"):
    """
    Handle multiple URLs with batch processing and summary.
    """
    print(f"\n🔄 Processing {len(urls)} URLs...")
    
    success_count = 0
    failed_urls = []
    
    for i, url in enumerate(urls, 1):
        print(f"\n--- Processing {i}/{len(urls)} ---")
        success, result = download_single_image(url.strip(), directory)
        
        if success:
            success_count += 1
        else:
            failed_urls.append((url, result))
    
    # Print summary
    print(f"\n{'='*50}")
    print("📊 DOWNLOAD SUMMARY")
    print(f"{'='*50}")
    print(f"✅ Successful downloads: {success_count}/{len(urls)}")
    print(f"❌ Failed downloads: {len(failed_urls)}/{len(urls)}")
    
    if failed_urls:
        print("\nFailed URLs:")
        for url, error in failed_urls:
            print(f"  - {url}: {error}")
    
    print(f"\n💫 Connection strengthened.👉😤👉 Community enriched.")
    print(f"🌐 Shared {success_count} new resources.")

def main():
    print("="*60)
    print("    Welcome to the Ubuntu Image Fetcher")
    print("="*60)
    print("A tool for mindfully collecting images from the web")
    print("Embodying Ubuntu principles: Community, Respect, Sharing")
    print("="*60)
    
    while True:
        print("\nChoose an option:")
        print("1. Download a single image")
        print("2. Download multiple images")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            url = input("Please enter the image URL: ").strip()
            if url:
                success, result = download_single_image(url)
                if success:
                    print(f"\n💫 Connection strengthened. Community enriched.")
            else:
                print("❌ No URL provided.")
                
        elif choice == '2':
            print("\nEnter multiple URLs (one per line). Press Enter twice to finish:")
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                urls.append(url)
            
            if urls:
                download_multiple_images(urls)
            else:
                print("❌ No URLs provided.")
                
        elif choice == '3':
            print("\n🙏 Thank you for using Ubuntu Image Fetcher!")
            print("Sharing knowledge strengthens our global community.")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()