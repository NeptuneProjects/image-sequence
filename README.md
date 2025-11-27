# imgseq

A simple Python package for converting image sequences into video files using ffmpeg.

## Features

- Convert sequences of images to MP4 video with H.264 encoding
- Automatic padding to ensure even dimensions (required by yuv420p pixel format)
- Flexible glob pattern matching for input images
- Configurable framerate and output settings

## Prerequisites

This package requires ffmpeg to be installed on your system:

**macOS:**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt-get install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

## Installation

Install from source:

```bash
pip install .
```

Or for development:

```bash
pip install -e .
```

## Usage

```python
from imgseq import build
from pathlib import Path

# Basic usage - convert all PNG files in a directory
build("./images")

# Specify output file and pattern
build(
    img_dir="./frames",
    pattern="frame_*.jpg",
    output="output_video.mp4"
)

# Customize framerate
build(
    img_dir=Path("./screenshots"),
    pattern="*.png",
    output="demo.mp4",
    framerate=10,
    overwrite=True
)
```

## Parameters

- **img_dir** (`str | Path`): Directory containing the image files
- **pattern** (`str`, default: `"*.png"`): Glob pattern for matching image files
- **output** (`str | Path`, default: `"ImageSequence.mp4"`): Path for the output video file
- **framerate** (`int`, default: `5`): Input framerate (frames per second) for the image sequence
- **overwrite** (`bool`, default: `True`): Whether to overwrite the output file if it exists

## Technical Details

The package generates video with the following ffmpeg settings:

- **Video codec:** H.264 (libx264)
- **Output framerate:** 30 fps
- **Pixel format:** yuv420p
- **Video filter:** Automatic padding to even dimensions (`pad=ceil(iw/2)*2:ceil(ih/2)*2`)

This is equivalent to running:

```bash
ffmpeg -framerate 5 -pattern_type glob -i '*.png' \
  -c:v libx264 -r 30 -pix_fmt yuv420p \
  -vf "pad=ceil(iw/2)*2:ceil(ih/2)*2" \
  ImageSequence.mp4
```

## License

MIT

## Author

William F. Jenkins (wfjenkins@ucsd.edu)
