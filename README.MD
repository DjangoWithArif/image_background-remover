# Background Remover

This Python script removes the background from an image using rembg and saves the result as a new image.

## 1. Install Requirements

Make sure Python is installed, then run:

```bash
python -m pip install rembg
python -m pip install pillow
python -m pip install onnxruntime
```

## 2. Prepare Your Image

- Place your image in the same folder as the script.
- Update the file names in the script if needed:

```python
input_path = "before.jpg"
output_path = "after.png"
```

## 3. Run the Script

```bash
python your_script_name.py # I used bg_remove.py
```

## 4. What It Does

- Loads the input image
- Removes the background
- Saves the new image
- Opens the new image automatically

## 5. Notes

- For JPEG, uncomment this line to avoid errors: `output = output.convert("RGB")` # Convert RGBA to RGB for JPEG
- For PNG, this is not needed.

## 6. Supported Formats

- Input: .jpg, .jpeg, .png
- Output: .jpg or .png

## 7. Troubleshooting

- If you get cannot write mode RGBA as JPEG, use the convert("RGB") line.
- Make sure Python 3.10+ is installed.

### Contact (Optional)

If someone wants to contact me:
[LinkedIn](https://www.linkedin.com/in/journeyofturtle/) | Email: [arif@thevowtech.com](mailto:arif@thevowtech.com)

#### Thanks for using Background Remover!
