print("Merhaba")
print("Dünya")
print('merhaba')

import random


def sayi_al(mesaj):
    """Geçerli bir sayı girilene kadar sorar."""
    while True:
        try:
            return float(input(mesaj).strip().replace(",", "."))
        except ValueError:
            print("Lütfen bir sayı yaz.")


def hesap_makinesi():
    print("\n--- Hesap Makinesi ---")
    a = sayi_al("Birinci sayı: ")

    islem = input("İşlem (+ - * /): ").strip()
    while islem not in ("+", "-", "*", "/"):
        islem = input("Sadece + - * / yazabilirsin: ").strip()

    b = sayi_al("İkinci sayı: ")

    if islem == "/" and b == 0:
        print("Sıfıra bölünemez!")
        return

    if islem == "+":
        sonuc = a + b
    elif islem == "-":
        sonuc = a - b
    elif islem == "*":
        sonuc = a * b
    else:
        sonuc = a / b

    print(f"Sonuç: {sonuc:.10g}")


def tahmin_oyunu():
    print("\n--- Sayı Tahmin Oyunu ---")
    print("1 ile 100 arasında bir sayı tuttum.")
    hedef = random.randint(1, 100)
    deneme = 0

    while True:
        tahmin = sayi_al("Tahminin: ")
        deneme += 1

        if tahmin < hedef:
            print("Daha büyük bir sayı söyle.")
        elif tahmin > hedef:
            print("Daha küçük bir sayı söyle.")
        else:
            print(f"Bildin! {deneme} denemede buldun.")
            return


def main():
    while True:
        print("\n=== MENÜ ===")
        print("1) Sayı tahmin oyunu")
        print("2) Hesap makinesi")
        print("3) Çıkış")
        secim = input("Seçimin: ").strip()

        if secim == "1":
            tahmin_oyunu()
        elif secim == "2":
            hesap_makinesi()
        elif secim == "3":
            print("Görüşürüz!")
            break
        else:
            print("1, 2 veya 3 yaz.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGörüşürüz!")
