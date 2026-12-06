# Makine Döngüsü ve Akümülatör CPU Simülatörü

**Ders:** Bilgisayar Mühendisliğine Giriş (BMG)  
**Proje:** Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü  
**Hazırlayan:** Selwa Hamid Muhammed

## Projenin amacı

Bu proje, temel bir işlemcinin komutları nasıl çalıştırdığını Python kullanarak modellemektedir. Simülatör, komutları belleğe alır ve `Fetch – Decode – Execute` (Getir – Çöz – Yürüt) döngüsüyle işler.

## Simüle edilen yazmaçlar

- **PC (Program Counter / Program Sayacı):** Bellekte sıradaki komutun adresini tutar. Her komut getirildiğinde bir artırılır.
- **IR (Instruction Register / Komut Yazmacı):** O anda bellekten getirilen komutu temsil eder.
- **ACC (Accumulator / Akümülatör):** Aritmetik işlemlerin sonucunu tutar.

## Desteklenen komutlar

| Komut | Görevi | Akümülatöre etkisi |
|---|---|---|
| `LOAD X` | X değerini yükler | `ACC = X` |
| `ADD X` | X değerini ekler | `ACC = ACC + X` |
| `SUB X` | X değerini çıkarır | `ACC = ACC - X` |
| `MUL X` | X ile çarpar | `ACC = ACC * X` |
| `HALT` | Programı durdurur | Değişmez |

## Programın çalışma adımları

1. **Komutları belleğe alma:** Kullanıcı komutları sırayla girer. `HALT` girilince komut girişi tamamlanır.
2. **Fetch (Getir):** `memory[PC]` ile sıradaki komut bellekten alınır ve PC bir artırılır.
3. **Decode (Çöz):** Komut işlem koduna ve varsa sayısal operandına ayrılır.
4. **Execute (Yürüt):** İşlem koduna göre ACC güncellenir.
5. **Durum raporu:** Her komuttan sonra PC ve ACC değerleri ekrana yazdırılır. `HALT` komutunda döngü sona erer.

## Nasıl çalıştırılır?

Python 3 kurulu bir ortamda terminali açın ve proje klasörüne geçin. Ardından:

```bash
python main.py
```

Program komutları sırayla ister. Örnek giriş:

```text
LOAD 10
ADD 5
SUB 3
HALT
```

Beklenen temel sonuç:

```text
Komut: LOAD 10  → PC: 1 | Akümülatör: 10
Komut: ADD 5    → PC: 2 | Akümülatör: 15
Komut: SUB 3    → PC: 3 | Akümülatör: 12
Komut: HALT     → PC: 4 | Akümülatör: 12 (Durduruldu)
```

## Dosyalar

- `sunum.pdf`: Proje sunumu.
- `main.py`: Python simülatörünün kaynak kodu.
- `README.md`: Projenin açıklaması ve çalıştırma yönergeleri.

## Not

Bu çalışma eğitim amaçlı basitleştirilmiş bir CPU modelidir. Gerçek işlemcilerin tüm donanım ayrıntılarını veya ikili komut kodlamasını modellemez.
