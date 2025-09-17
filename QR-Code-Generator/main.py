import qrcode
from PIL import Image
import os

# Ask user for data
data = input("Enter the data/text/URL for the QR Code: ")

# Create QR code object
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)
qr.add_data(data)
qr.make(fit=True)

# Create image
img = qr.make_image(fill_color="black", back_color="white")

# Save image
filename = "qrcode.png"
img.save(filename)

print(f"QR Code saved as {filename}")

# Open the image automatically (cross-platform)
try:
    if os.name == "nt":  # Windows
        os.startfile(filename)
    elif os.name == "posix":  # macOS/Linux
        os.system(f"open {filename}" if "darwin" in os.sys.platform else f"xdg-open {filename}")
except Exception as e:
    print(f"Could not open the image automatically: {e}")

