import os

LINE = "UDAH MAKAN BELUM?? Itu lauk di meja jangan cuma dilihatin — Ibu masak dari subuh bukan buat pajangan, Dek!"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
