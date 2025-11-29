# Ubuntu Image Fetcher

A Python-based image download tool that embodies the Ubuntu philosophy of community, respect, and sharing. This tool mindfully collects images from the web while implementing robust safety features and duplicate prevention.

## 🌟 Features
### Core Functionality
- Single & Batch Downloads: Download one image or multiple images at once
- Smart File Naming: Automatically extracts filenames from URLs or generates meaningful names
- Duplicate Prevention: Uses MD5 hashing to avoid storing identical images multiple times
- Safety First: Implements multiple security checks before downloading files

### Safety & Security
- **Content Validation**: Verifies file types before downloading
- **Size Limits**: Configurable maximum file size protection (default: 10MB)
- **User Confirmation**: Prompts for non-standard image types
- **Header Inspection**: Analyzes HTTP headers for safety checks

## User Experience
- Progress Tracking: Real-time progress for batch downloads
- Comprehensive Summary: Detailed report after processing
- Error Handling: Graceful handling of network issues and invalid URLs
- Organized Storage: Automatically creates and manages the "Fetched_Images" directory

## 🛠 Installation
### Prerequisites
- Python 3.6+
- pip package manager

### Setup
1. Clone or download the script
```
git clone git@github.com:Steph-K10/Ubuntu_Requests.git
cd Ubuntu_Requests
```

2. Create a virtual environment
```
python -m venv venv
```

3. pip install requests
```
pip install requests
```

## 📖 Usage
### Basic Usage
```
python image_fetcher.py
```

### Interactive Menu
The program presents a user-friendly menu:
```
1. Download a single image
2. Download multiple images  
3. Exit
```

### Single Image Download
1. Choose option `1`
2. Enter the full image URL when prompted
3. The program handles the rest automatically

### Batch Download
1. Choose option `2`
2. Enter multiple URLs, one per line
3. Press Enter twice to start processing

## 🔧 Advanced Features
### Duplicate Detection
The tool calculates MD5 hashes of image content to prevent storing identical files. If a duplicate is detected:
- Download is skipped
- User is notified which existing file matches
- No storage space is wasted

### Safety Protocols
- **File Size Checking**: Automatically rejects files larger than 10MB
- **Content Type Validation**: Confirms files are valid image types
- **User Confirmation**: Asks before downloading suspicious content types

## Smart Filename Handling
- Extracts original filenames from URLs when available
- Generates meaningful names based on content type
- Ensures unique filenames with automatic counter suffixes

## 🎯 Use Cases
### For Developers
- Collect training data for machine learning
- Gather reference images for projects
- Download asset libraries

### For Content Creators
-Build organized image collections
- Curate visual content responsibly
- Manage digital assets efficiently

### For Researchers
- Collect research materials
- Archive web images systematically
- Maintain organized digital libraries

## ⚙️ Configuration
### Modifying Default Settings
Edit these values in the script:

```python
# Change maximum file size (in MB)
max_size_mb = 10

# Modify download directory
directory = "Fetched_Images"

# Adjust timeout settings (in seconds)
timeout = 15
```

## Supported Image Formats
- JPEG/JPG
- PNG
- GIF
- WebP
- BMP

## 🐛 Troubleshooting
### Common Issues
**"Connection error"**
- Check your internet connection
- Verify the URL is accessible
- Ensure the URL points directly to an image

**"Safety check failed"**
- File may be too large
- Content type may not be recognized
- Use option 2 to bypass for trusted sources

**"Duplicate detected"**
- Image already exists in your collection
- Check the Fetched_Images directory
- No action needed - file is preserved

### Error Messages
- ❌ Connection error: Network or URL issues
- ⚠️ Safety check failed: File doesn't meet safety criteria
- 💥 Unexpected error: General processing error
- ♻️ Duplicate detected: Image already exists

## 🤝 Contributing
This project embraces Ubuntu principles:

- Community: Share improvements and suggestions
- Respect: Handle errors gracefully and respect web resources
- Sharing: Organize content for community benefit


> **Remember**: Always respect copyright and terms of service when downloading web content. Use this tool responsibly and ethically.
>"A person is a person through other persons." - Ubuntu philosophy.
