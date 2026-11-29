import argparse
from pathlib import Path
from urllib.parse import urlparse


def read_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a online recipe to a markdown file."
    )

    parser.add_argument("-u", "--url", type=url_type, required=True)
    parser.add_argument(
        "-o",
        "--output",
        type=path_type,
        required=True,
    )

    return parser.parse_args()


def url_type(arg: str) -> str:
    url = urlparse(arg)
    if all([url.scheme, url.netloc]):
        return arg
    raise argparse.ArgumentTypeError(f"Invalid URL: {url}")


def path_type(arg: str) -> Path:
    filename = Path(arg)

    if filename.suffix != ".md":
        raise argparse.ArgumentTypeError(f"File type must be .md: {filename}")
    if filename.exists():
        raise argparse.ArgumentTypeError(f"File already exists: {filename}")
    if not filename.parent.exists():
        raise argparse.ArgumentTypeError(f"Directory does not exist: {filename.parent}")
    if filename.is_dir():
        raise argparse.ArgumentTypeError(f"File is a directory: {filename}")

    return filename
