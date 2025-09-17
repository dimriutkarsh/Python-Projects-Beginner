import barcode
from barcode.writer import ImageWriter
from PIL import Image as PILImage
import os

def generate_barcode(data):
    BarcodeClass = barcode.get_barcode_class('code128')
    my_barcode = BarcodeClass(data, writer=ImageWriter())
    filename = my_barcode.save('barcode')

    print(f"Barcode generated and saved as {filename}")

    # Open image automatically
    if os.name == 'nt':  # Windows
        os.startfile(filename)
    elif os.name == 'posix':  # macOS/Linux
        os.system(f"open {filename}" if "darwin" in os.sys.platform else f"xdg-open {filename}")

data = '1234-5678-9201'
generate_barcode(data)
