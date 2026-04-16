import qrcode

print("QR Code Generator")

print("1. Text to Image QR")
print("2. Auto Pay QR")
print("3. QR to Open Website")

choice = input("Enter your choice: ")

# Text to Image
if choice == "1":
    text = input("Enter text: ")
    img = qrcode.make(text)
    img.save("text_qr.png")
    print("Text QR generated!")

# Auto Pay QR
elif choice == "2":
    upi_id = input("Enter UPI ID: ")
    name = input("Enter Name: ")
    amount = input("Enter Amount: ")

    data = f"upi://pay?pa={upi_id}&pn={name}&am={amount}&cu=INR"
    img = qrcode.make(data)
    img.save("payment_qr.png")
    print("Payment QR generated!")

# Website QR
elif choice == "3":
    url = input("Enter website URL: ")
    img = qrcode.make(url)
    img.save("website_qr.png")
    print("Website QR generated!")

else:
    print("Invalid choice!")