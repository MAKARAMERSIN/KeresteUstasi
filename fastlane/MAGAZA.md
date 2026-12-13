# App Store sayfası (Türkçe)

- `metadata/tr/` : ad, alt başlık, açıklama, anahtar kelimeler, tanıtım metni, destek ve gizlilik adresleri
- `screenshots/tr/` : 6.7" iPhone (1290×2796) tanıtım kareleri. Yeniden üretmek için: `python3 -I tools/magaza_ekran.py /tmp/magaza` ve kareleri buraya kopyala (`-ham` olanlar hariç).
- Yüklemek için GitHub → Actions → **App Store sayfası** → Run workflow. Uygulama yüklemez, incelemeye göndermez.
- İlk sürümde "Bu sürümdeki yenilikler" alanı yoktur; 1.1 ile `release_notes.txt` eklenecek.
- Yaş derecelendirmesi: 4+ (şiddet, kumar, satın alma, reklam yok). Uygulama gizliliği: "Veri toplanmıyor".
