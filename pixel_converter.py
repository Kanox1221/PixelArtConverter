from PIL import Image
import argparse
from pathlib import Path


def pixelate_image(
    input_path: str,
    output_path: str | None = None,
    pixel_size: int = 16,
    colors: int = 16,
):
    # Open Image
    img = Image.open(input_path).convert("RGBA")
    w, h = img.size

    # In case we got 0 or negative number for pixel_size
    if pixel_size <= 0:
        raise ValueError("pixel_size must be >= 1")
    if colors <= 1:
        raise ValueError("colors must be >= 2")

    # 1) Downscale
    small_w = max(1, w // pixel_size)
    small_h = max(1, h // pixel_size)
    img_small = img.resize((small_w, small_h), Image.NEAREST)

    # 2) Limit the number of colors
    img_small = img_small.convert("P", palette=Image.ADAPTIVE, colors=colors)

    # 3) Get back to the original size
    # img_pixel = img_small.resize((w, h), Image.NEAREST)

    # Convert to RGBA
    img_pixel = img_small.convert("RGBA")

    # 4) Output Path
    input_path = Path(input_path)

    if output_path is None:
        # Default is to put pixel at the back of original file
        output_path = input_path.with_name(
            f"{input_path.stem}_pixel{input_path.suffix}"
        )

    img_pixel.save(output_path)
    print(f"Saved pixel art image to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Simple Pixel Art Converter")
    parser.add_argument("input", help="Input image file path")
    parser.add_argument(
        "-o",
        "--output",
        help="Output image file path (optional)",
        default=None,
    )
    parser.add_argument(
        "--pixel",
        type=int,
        default=16,
        help="Pixel size (larger = Rough Pixel, default=16)",
    )
    parser.add_argument(
        "--colors",
        type=int,
        default=16,
        help="Color count (Get smaller, more, default=16)",
    )

    args = parser.parse_args()

    pixelate_image(
        input_path=args.input,
        output_path=args.output,
        pixel_size=args.pixel,
        colors=args.colors,
    )


if __name__ == "__main__":
    main()
