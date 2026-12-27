# Automated Certificate Generator

A Python script that automatically detects the name underline on a certificate template using OpenCV, centers each participant's name dynamically, and generates personalized certificate images in bulk from a CSV file.

## Features
- **Automatic Line Detection:** Uses OpenCV thresholding and contour detection to locate the widest horizontal line (`name` field) on `template.png`.
- **Dynamic Centering:** Aligns every name horizontally to the exact midpoint of the detected underline (`anchor="mb"`).
- **Auto-Scaling Typography:** Starts with Georgia serif (`georgia.ttf`) at size `100` and scales down automatically in a loop so long names stay neatly within the line width (`line_w - 60`).
- **Batch Generation:** Reads participant names from `participants.csv` and saves each certificate into the `output/` folder.

## Requirements
- Python 3.x
- `pillow`
- `opencv-python`

> **Note:** The script currently uses the Windows font path `C:/Windows/Fonts/georgia.ttf`. If you run it on macOS or Linux, update the font path inside `main.py` to a `.ttf` font available on your system.
## If you like the project Please [Buy Me a Coffee](https://buymeacoffee.com/ashhar996ar)
## Project Structure
```text
Certificate_Automation/
├── main.py              # Main certificate generation script
├── template.png         # Certificate background template
├── requirements.txt     # Python dependencies
├── participants.csv     # Input CSV (ignored by Git)
└── output/              # Generated certificates (ignored by Git)
