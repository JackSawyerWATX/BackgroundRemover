import os
os.environ['NUMBA_DISABLE_JIT'] = '1'

from rembg import remove
from PIL import Image
import io
import numpy as np

input_path = "SyntronicLabsHeadquarters.png"
output_path = "SyntronicLabsHeadquarters.jpg"

inp = Image.open(input_path)

output = remove(inp)

# Convert output to PIL Image if needed
if isinstance(output, Image.Image):
    output_image = output
elif isinstance(output, np.ndarray):
    output_image = Image.fromarray(output)
else:  # bytes
    output_image = Image.open(io.BytesIO(output))

# Convert RGBA to RGB for JPEG (JPEG doesn't support transparency)
if output_image.mode == 'RGBA':
    rgb_image = Image.new('RGB', output_image.size, (255, 255, 255))
    rgb_image.paste(output_image, mask=output_image.split()[3])
    output_image = rgb_image

output_image.save(output_path)
print(f"Saved to {output_path}")
os.startfile(output_path)