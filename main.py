import qrcode
from qrcode.constants import ERROR_CORRECT_H


def generate_qr(link, filename, fill_color="black", back_color="white"):
    """
    Generates a QR code for the given link and saves it as an image file.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=ERROR_CORRECT_H,
        box_size=12,
        border=4
    )

    qr.add_data(link)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(f"{filename}.png")

    print(f"✅ QR Code saved as {filename}.png")


def main():
    print("====== QR Code Generator ======")
    print("1. Generate LinkedIn QR")
    print("2. Generate Custom URL QR")

    choice = input("Select an option (1/2): ")

    if choice == "1":
        link = "https://www.linkedin.com/in/kunal-bhagat-902b15384/"
        filename = "kunal_linkedin_qr"
        generate_qr(link, filename, fill_color="white", back_color="pink")

    elif choice == "2":
        link = input("Enter the URL: ")
        filename = input("Enter file name: ")
        generate_qr(link, filename,fill_color="white", back_color="red")

    else:
        print("❌ Invalid choice. Please run again.")


if __name__ == "__main__":
    main()