"""
Mini CPU Simülatörü
Proje: Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

Desteklenen komutlar:
    LOAD X : Akümülatöre X değerini yükler.
    ADD X  : Akümülatöre X ekler.
    SUB X  : Akümülatörden X çıkarır.
    MUL X  : Akümülatörü X ile çarpar.
    HALT   : Programı durdurur.

Komutlar önce belleğe alınır, ardından Fetch-Decode-Execute
(döngüde getir-çöz-yürüt) adımlarıyla çalıştırılır.
"""


def mini_cpu():
    # 1. FETCH öncesi komutları belleğe al.
    memory = []

    print("Mini CPU Simülatörüne hoş geldiniz.")
    print("Komutları sırayla girin. Programı bitirmek için HALT yazın.")
    print("Örnek: LOAD 10, ADD 5, SUB 3, HALT")

    while True:
        satir = input(f"Bellek[{len(memory)}]: ").strip().upper()

        # Boş girişleri belleğe ekleme.
        if not satir:
            continue

        memory.append(satir)

        # HALT komutu da belleğe kaydedilir.
        if satir == "HALT":
            break

    # Yazmaçların başlangıç değerleri.
    pc = 0       # Program Counter: sıradaki komutun adresi
    acc = 0      # Accumulator: işlem sonuçlarının tutulduğu yazmaç

    # 2. FETCH-DECODE-EXECUTE döngüsü.
    while pc < len(memory):
        # FETCH: Komutu bellekten getir.
        ir = memory[pc]
        pc += 1

        # DECODE: Komutu işlem kodu ve sayı olarak ayır.
        parca = ir.split()
        opcode = parca[0]

        if opcode == "HALT":
            if len(parca) != 1:
                print(f"Hatalı komut: {ir}")
                break

            print(f"Komut: {ir:<8} → PC: {pc} | Akümülatör: {acc} (Durduruldu)")
            break

        if opcode not in ("LOAD", "ADD", "SUB", "MUL"):
            print(f"Hatalı komut: {ir}")
            break

        if len(parca) != 2:
            print(f"Hatalı komut biçimi: {ir}")
            break

        try:
            deger = int(parca[1])
        except ValueError:
            print(f"Geçersiz sayı: {ir}")
            break

        # EXECUTE: Komuta göre akümülatörü güncelle.
        if opcode == "LOAD":
            acc = deger
        elif opcode == "ADD":
            acc += deger
        elif opcode == "SUB":
            acc -= deger
        elif opcode == "MUL":
            acc *= deger

        # Her komuttan sonra yazmaçların durumunu göster.
        print(f"Komut: {ir:<8} → PC: {pc} | Akümülatör: {acc}")

    print("\nProgram tamamlandı.")
    print(f"Son PC değeri: {pc}")
    print(f"Son akümülatör değeri: {acc}")


if __name__ == "__main__":
    mini_cpu()
