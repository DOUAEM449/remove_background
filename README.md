# Background Remover Project

A simple Python project that removes the background from an image using the `rembg` library.

## ✨ What this project does

The script in `main.py` opens an image, removes its background, and saves the result as a new image file.

## 📦 Dependencies

This project requires the following Python packages:

- `rembg`
- `Pillow` (`PIL`)

`rembg` will also install its own required runtime dependencies automatically, such as `onnxruntime`.

## 🛠 Installation

Make sure you have Python 3.8+ installed, then run:

```bash
pip install --upgrade pip
pip install rembg pillow
```

## ▶️ How to run

1. Place your image file in the project folder.
2. Rename it to `douaa.png` (or update the filename in `main.py`).
3. Run:

```bash
python main.py
```

The output image will be saved as `output2.png`.

## 💡 Notes

- The project currently expects an input file named `douaa.png`.
- If you want to use a different image, update the filename in `main.py`.
- On some systems, you may need to install additional build tools if `rembg` fails to install.
