"""Generate a QR code image from text or a URL."""
from pathlib import Path
import qrcode

def main() -> None:
    data = input("Text or URL for the QR code: ").strip()
    if not data:
        print("Nothing entered; no QR code created.")
        return

    output = Path(input("Output filename [qr_code.png]: ").strip() or "qr_code.png")
    try:
        qr = qrcode.QRCode(
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)
        image = qr.make_image(fill_color="black", back_color="white")
        image.save(output)
        print(f"QR code saved to: {output.resolve()}")
    except (OSError, ValueError) as error:
        print(f"Could not create QR code: {error}")

if __name__ == "__main__":
    main()
