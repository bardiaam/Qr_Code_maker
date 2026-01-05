import qrcode

# Data to encode in the QR code
data = input("Uplaod URL")

# Generate QR code
qr = qrcode.make(data)

# Save the QR code image to a file
qr.save("Your_Qr_Code.png")

print("Done :)")
