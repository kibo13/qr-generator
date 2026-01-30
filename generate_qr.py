import qrcode
from urllib.parse import quote

# --- Параметры письма ---
EMAIL = "youremail@example.com"
SUBJECT = "KOD.R"
BODY = "Hello, I would like to know more about KOD.R"

# --- Параметры QR-кода ---
OUTPUT_FILE = "KODR_Email_QR.png"
QR_VERSION = 1
QR_BOX_SIZE = 10
QR_BORDER = 4

# --- Сборка ссылки и генерация QR ---
mailto_link = f"mailto:{EMAIL}?subject={quote(SUBJECT)}&body={quote(BODY)}"

qr = qrcode.QRCode(version=QR_VERSION, box_size=QR_BOX_SIZE, border=QR_BORDER)
qr.add_data(mailto_link)
qr.make(fit=True)

img = qr.make_image(fill="black", back_color="white")
img.save(OUTPUT_FILE)

print(f"QR-код сохранён: {OUTPUT_FILE}")
