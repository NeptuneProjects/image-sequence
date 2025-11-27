from pathlib import Path
import subprocess


def build(
    img_dir: str | Path,
    pattern: str = "*.png",
    output: str | Path = "ImageSequence.mp4",
    framerate: int = 5,
    overwrite: bool = True,
) -> None:
    """Build a video file from a sequence of images using ffmpeg.

    This function uses ffmpeg to convert a sequence of images into an MP4 video
    with H.264 encoding. Images are automatically padded to ensure even dimensions
    (required by the yuv420p pixel format).

    Args:
        img_dir: Directory containing the image files.
        pattern: Glob pattern for matching image files. Defaults to "*.png".
        output: Path for the output video file. Defaults to "ImageSequence.mp4".
        framerate: Input framerate (frames per second) for the image sequence.
            Defaults to 5.
        overwrite: Whether to overwrite the output file if it exists. Defaults to True.

    Raises:
        subprocess.CalledProcessError: If ffmpeg command fails.
        FileNotFoundError: If ffmpeg is not installed or not in PATH.

    Example:
        >>> from pathlib import Path
        >>> build(Path("./images"), pattern="frame_*.jpg", output="video.mp4")
    """
    cmd = [
        "ffmpeg",
        "-framerate",
        str(framerate),
        "-pattern_type",
        "glob",
        "-i",
        pattern,
        "-c:v",
        "libx264",
        "-r",
        "30",
        "-pix_fmt",
        "yuv420p",
        "-vf",
        "pad=ceil(iw/2)*2:ceil(ih/2)*2",
        str(output),
    ]

    if overwrite:
        cmd.insert(1, "-y")

    subprocess.run(cmd, cwd=str(img_dir), check=True)
