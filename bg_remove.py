from rembg import remove
from PIL import Image

print("Starting...")

input_path = "before.jpg"
output_path = "before.png"

inp = Image.open(input_path)
print("Image loaded...")

output = remove(inp)
print("Background removed...")


#output = output.convert("RGB") # Convert from RGBA to RGB for JPEG. Not needed if saving as PNG.

output.save(output_path)
print("Saved!")

Image.open(output_path)
print("Done.")