from PIL import Image
from pathlib import Path

INPUT_DIR  = Path("input_images")
OUTPUT_DIR = Path("output_images")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

for img_path in sorted(INPUT_DIR.glob("*.jpg")):
    with Image.open(img_path) as img:
        img = img.resize((1280, 720), Image.LANCZOS)
        out = OUTPUT_DIR / img_path.name
        img.save(out, "JPEG", quality=80)
        print(f"저장: {out}")
