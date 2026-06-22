# BackgroundRemover

## Introduction

BackgroundRemover is a Python application that automatically removes backgrounds from images using state-of-the-art AI models. It leverages the `rembg` library powered by ONNX Runtime to detect and isolate subjects from their backgrounds with minimal configuration.

## Table of Contents

- [About](#about)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Security](#security)
- [How to Contribute?](#how-to-contribute)
- [What's Next?](#whats-next)
- [License](#license)
- [Acknowledgements](#acknowledgements)
- [Author](#author)

## About

BackgroundRemover is designed to simplify the process of removing image backgrounds without requiring complex manual editing or machine learning expertise. It handles various image formats and automatically converts output to compatible formats, making it suitable for both individual and batch processing workflows.

## Features

- 🎯 **Automatic Background Detection** - Uses pre-trained AI models to identify and remove backgrounds
- 🖼️ **Format Support** - Handles PNG, JPG, and other common image formats
- 🎨 **Smart RGBA to RGB Conversion** - Automatically converts transparent backgrounds to white for JPEG compatibility
- ⚡ **Fast Processing** - Optimized for both CPU and GPU execution
- 📂 **Simple API** - Easy-to-use interface for quick image processing

## Tech Stack

- **Language:** Python 3.13
- **Core Libraries:**
  - `rembg` - Background removal engine
  - `PIL/Pillow` - Image manipulation and format handling
  - `numpy` - Array operations for image data
  - `onnxruntime` - Inference engine for ML models
- **Optional:** GPU acceleration via CUDA (requires NVIDIA GPU)

## Architecture

The application follows a simple pipeline architecture:

```
Input Image → Load (PIL) → Remove Background (rembg) 
           → Convert Format (RGBA→RGB) → Save Output → Display
```

**Key Components:**
- **Image Loader** - Handles various image formats using PIL
- **Background Remover** - Uses pre-trained ONNX models via rembg
- **Format Converter** - Manages image mode conversions for compatibility
- **Output Handler** - Saves processed images and opens them automatically

## Project Structure

```
BackgroundRemover/
├── run.py                          # Main application script
├── README.md                       # Project documentation
├── SyntronicLabsHeadquarters.png   # Example input image
└── SyntronicLabsHeadquarters.jpg   # Example output image
```

## Getting Started

### Prerequisites

- Python 3.12 or higher (3.13 recommended with workarounds)
- pip package manager
- Optional: NVIDIA GPU with CUDA support for faster processing

### Installation

1. Clone the repository:
```bash
git clone https://github.com/JackSawyerWATX/BackgroundRemover.git
cd BackgroundRemover
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install with GPU support:
```bash
pip install "rembg[gpu]"
```

### Usage

1. Place your input image in the project directory
2. Edit `run.py` to specify input/output filenames:
```python
input_path = "your_image.png"
output_path = "your_image_output.jpg"
```

3. Run the script:
```bash
python run.py
```

The processed image will automatically open in your default image viewer.

## Configuration

### Environment Variables

Suppress CUDA warnings (optional):
```python
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
```

Disable Numba JIT compilation (already set in run.py):
```python
os.environ['NUMBA_DISABLE_JIT'] = '1'
```

### Output Format

- JPEG output automatically converts RGBA (transparent) to RGB with white background
- PNG output preserves transparency
- Adjust the background color in the conversion logic as needed

## Security

- **Input Validation:** Always verify image file paths before processing
- **Resource Limits:** Consider implementing file size limits for production use
- **GPU Memory:** Monitor GPU memory usage when processing large batches
- **Model Integrity:** Downloaded ONNX models are cached; verify their integrity periodically

## How to Contribute?

We welcome contributions! Here's how to get involved:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Areas for Contribution:
- Batch processing support
- Web UI implementation
- Performance optimization
- Additional image format support
- Error handling improvements

## What's Next?

Planned enhancements:

- [ ] Batch processing for multiple images
- [ ] Web interface using Flask/FastAPI
- [ ] CLI with argument parsing
- [ ] Configurable background colors/textures
- [ ] Progress indicators for large images
- [ ] Support for video background removal
- [ ] Docker containerization
- [ ] Performance benchmarking

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgements

- [rembg](https://github.com/danielgatis/rembg) - Background removal library
- [ONNX Runtime](https://onnxruntime.ai/) - ML inference engine
- [Pillow](https://python-pillow.org/) - Image processing library

## Author

**Jack Sawyer**  
GitHub: [@JackSawyerWATX](https://github.com/JackSawyerWATX)  
Email: [Your Email]

---

Made with ❤️ by Jack Sawyer
