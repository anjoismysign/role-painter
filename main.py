from pathlib import Path
from PIL import Image

GREEN = (0, 255, 0, 255)


def process_skin(role_path: Path, default_path: Path, output_path: Path):
    role_img = Image.open(role_path).convert("RGBA")
    default_img = Image.open(default_path).convert("RGBA")

    # Ensure same size
    if role_img.size != default_img.size:
        raise ValueError(f"Size mismatch: {role_path} vs {default_path}")

    role_pixels = role_img.load()
    default_pixels = default_img.load()

    width, height = role_img.size

    # Create a copy so originals stay untouched
    result = role_img.copy()
    result_pixels = result.load()

    for y in range(height):
        for x in range(width):
            if role_pixels[x, y] == GREEN:
                result_pixels[x, y] = default_pixels[x, y]

    # Create output directory if needed
    output_path.parent.mkdir(parents=True, exist_ok=True)

    result.save(output_path)


def main(role_dir: Path, default_dir: Path, output_dir: Path):
    role_files = list(role_dir.glob("*.png"))
    default_files = list(default_dir.glob("*.png"))

    for role_path in role_files:
        role_name = role_path.stem

        for default_path in default_files:
            default_name = default_path.stem

            out_path = output_dir / role_name / f"{default_name}.png"

            print(f"Processing {role_name} + {default_name}...")
            process_skin(role_path, default_path, out_path)

    print("Done 🎉")


if __name__ == "__main__":
    main(
        Path("role_slim"),
        Path("default_skin_slim"),
        Path("output_slim"),
    )
    main(
        Path("role_wide"),
        Path("default_skin_wide"),
        Path("output_wide"),
    )