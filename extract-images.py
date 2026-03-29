import re
import os
import base64

BASE = os.path.join(os.path.dirname(__file__), '..')

def extract_images(md_file, out_dir, prefix):
    print(f"Extracting from {os.path.basename(md_file)}...")
    os.makedirs(out_dir, exist_ok=True)

    with open(md_file, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Match [imageN]: <data:image/TYPE;base64,DATA> or without angle brackets
    pattern = re.compile(
        r'\[image(\d+)\]:\s*<?data:image/(png|jpeg|jpg|webp);base64,([A-Za-z0-9+/=\r\n\s]+?)(?:>|\n\n|\Z)',
        re.DOTALL
    )

    count = 0
    for match in pattern.finditer(content):
        idx = match.group(1)
        fmt = match.group(2)
        ext = 'jpg' if fmt in ('jpeg', 'jpg') else fmt
        b64_data = re.sub(r'\s+', '', match.group(3))

        try:
            img_bytes = base64.b64decode(b64_data)
        except Exception as e:
            print(f"  Skipping image{idx}: {e}")
            continue

        out_path = os.path.join(out_dir, f"{prefix}-{idx}.{ext}")
        with open(out_path, 'wb') as f:
            f.write(img_bytes)
        count += 1
        if count % 5 == 0:
            print(f"  {count} images extracted...", end='\r')

    print(f"\n  Done: {count} images saved to {out_dir}")
    return count

script_dir = os.path.dirname(os.path.abspath(__file__))
models_out = os.path.join(script_dir, 'images', 'models')
flatlay_out = os.path.join(script_dir, 'images', 'flatlay')

extract_images(os.path.join(BASE, 'modelimages.md'), models_out, 'model')
extract_images(os.path.join(BASE, '1of1 flat lays.md'), flatlay_out, 'flat')

print('\nAll done.')
