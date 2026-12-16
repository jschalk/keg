# HOW TO USE:
# Open up CMD, change directory to repo
# $env:PYTHONPATH = "src"
# python -m ch97_utility.image_converter_script

from pathlib import Path
from PIL import Image

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".gif", ".webp"}
MAX_SIZE_BYTES = 95 * 1024


METADATA_KEYS = {"exif", "icc_profile", "comment", "description", "copyright"}


def open_image(image_path: Path) -> Image.Image:
    return Image.open(image_path)


def has_metadata(img: Image.Image) -> bool:
    if any(key in img.info for key in METADATA_KEYS):
        return True
    exif = img.getexif()
    return bool(exif)


def strip_metadata_and_save(
    image_path: Path, output_path: Path, temp_path: Path
) -> None:
    with open_image(image_path) as img:
        img = img.convert("RGB")
        clean_img = Image.new("RGB", img.size)
        clean_img.putdata(list(img.getdata()))
        clean_img.save(temp_path, format="WEBP", quality=85, method=6)

    temp_path.replace(output_path)


def convert_images_to_700px_webp(directory: str) -> None:
    directory_path = Path(directory)
    skipped_count = 0

    for image_path in directory_path.rglob("*"):
        if (
            not image_path.is_file()
            or image_path.suffix.lower() not in IMAGE_EXTENSIONS
        ):
            continue

        output_path = image_path.with_suffix(".webp")
        same_file = output_path == image_path
        temp_path = output_path.with_suffix(".webp.tmp")

        if image_path.stat().st_size <= MAX_SIZE_BYTES:
            try:
                with open_image(image_path) as img:
                    needs_clean = has_metadata(img)

                if not needs_clean:
                    skipped_count += 1
                    # print(f"Skipped (already under 100kb, no metadata): {image_path}")
                    continue

                strip_metadata_and_save(image_path, output_path, temp_path)
                print(f"Resaved (stripped metadata): {output_path}")

                if not same_file:
                    image_path.unlink()
                    print(f"Deleted: {image_path}")

            except Exception as exc:
                temp_path.unlink(missing_ok=True)
                print(f"Failed: {image_path} ({exc})")

            continue

        try:
            with open_image(image_path) as img:
                # Convert to RGB (required for many formats)
                img = img.convert("RGB")

                width, height = img.size

                if width > 700:
                    new_height = int(height * 700 / width)
                    img = img.resize(
                        (700, new_height),
                        Image.Resampling.LANCZOS,
                    )

                # Create a fresh image object with no metadata
                clean_img = Image.new("RGB", img.size)
                clean_img.putdata(list(img.getdata()))

                quality = 85
                clean_img.save(
                    temp_path,
                    format="WEBP",
                    quality=quality,
                    method=6,
                )

                # Shrink quality until under the size limit
                while temp_path.stat().st_size > MAX_SIZE_BYTES and quality > 10:
                    quality -= 10
                    clean_img.save(
                        temp_path,
                        format="WEBP",
                        quality=quality,
                        method=6,
                    )

                if temp_path.stat().st_size > MAX_SIZE_BYTES:
                    print(
                        f"Warning: {output_path} still over 100kb at quality={quality}"
                    )

            # img is closed now, safe to replace the original file
            temp_path.replace(output_path)
            print(
                f"Created: {output_path} ({output_path.stat().st_size // 1024}kb, quality={quality})"
            )

            if not same_file:
                image_path.unlink()
                print(f"Deleted: {image_path}")

        except Exception as exc:
            temp_path.unlink(missing_ok=True)
            print(f"Failed: {image_path} ({exc})")

    print(f"No changes made to {skipped_count} files")


if __name__ == "__main__":
    directory = input("Enter directory to convert: ")
    convert_images_to_700px_webp(directory)
