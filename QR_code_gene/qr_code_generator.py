import qrcode

data = input("Enter the data to encode in QR code: ")
filename = input("Enter the file name (with .png or .jpg): ")

qr = qrcode.QRCode(
    version=None,         
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4
)

qr.add_data(data)
qr.make(fit=True)  

image = qr.make_image(fill_color="black", back_color="white")
image.save(filename)

print(f"QR code saved as {filename}")
