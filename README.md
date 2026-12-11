# Lufot Türkiye Terapi Açık Verisi (CC BY 4.0)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25095008.svg)](https://doi.org/10.5281/zenodo.25095008)


[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Canlı Rapor](https://img.shields.io/badge/Canl%C4%B1%20Rapor-lufot.com%2Fterapi%2Fveriler-0f766e)](https://lufot.com/terapi/veriler)
[![JSON API](https://img.shields.io/badge/Canl%C4%B1%20JSON-veri.json-1d4ed8)](https://lufot.com/terapi/veriler/veri.json)

**[Lufot](https://lufot.com)** tarafından **CC BY 4.0** açık veri lisansıyla yayımlanan. Türkiye'deki doğrulanmış psikolog ve terapistlerin ilan ettiği seans ücreti dağılımı. şehir kapsamı. katmanlı diploma/kimlik doğrulama istatistikleri ve anonim destek talebi/teklif göstergelerini içeren makine-okunur açık veri seti.

- **Resmî Rapor Sayfası:** [https://lufot.com/terapi/veriler](https://lufot.com/terapi/veriler)
- **Canlı Makine-Okunur JSON API:** [https://lufot.com/terapi/veriler/veri.json](https://lufot.com/terapi/veriler/veri.json) *(CORS açık. kimlik doğrulama gerektirmez)*
- **Psikolog Seans Ücretleri Rehberi ve Bütçe Aracı:** [https://lufot.com/terapi/psikolog-seans-ucretleri](https://lufot.com/terapi/psikolog-seans-ucretleri)
- **Katmanlı Uzman Doğrulama Süreci:** [https://lufot.com/terapi/dogrulama](https://lufot.com/terapi/dogrulama)
- **Lufot Ana Sayfa (Terapi & Eğitim):** [https://lufot.com](https://lufot.com) · [Lufot Terapi](https://lufot.com/terapi) · [Lufot Eğitim](https://lufot.com/egitim)

---

### Arşiv & Çapraz Kaynaklar / Archives
- **Zenodo (CERN DOI):** [10.5281/zenodo.25095008](https://doi.org/10.5281/zenodo.25095008) ([zenodo.org/records/25095008](https://zenodo.org/records/25095008))
- **Kaggle Open Dataset:** [kaggle.com/datasets/lufotcom/trkiye-terapi-seans-cretleri-lufot-2026](https://www.kaggle.com/datasets/lufotcom/trkiye-terapi-seans-cretleri-lufot-2026)

## Özet Anlık Görüntü (2026-12-11)

| Gösterge | Değer |
|---|---:|
| Doğrulanmış uzman sayısı | 240 |
| Online seans veren uzman | 238 |
| Yüz yüze seçenek bulunan şehir sayısı | 24 |
| Ücret paylaşan uzman örneklemi | 225 |
| Medyan seans ücreti | 1.800 TL |
| En düşük – en yüksek ücret aralığı | 700 – 6.000 TL |
| Reddedilen başvuru oranı | %3 |

### Şehir Bazında Seans Ücreti Medyanları (İlk 10 Şehir, 2026-12-11)

| Şehir | Uzman Sayısı | Medyan Ücret | Aralık |
|---|---:|---:|---:|
| İstanbul | 56 | 2.000 TL | 1.000 – 4.000 TL |
| Ankara | 37 | 1.500 TL | 1.000 – 3.500 TL |
| İzmir | 13 | 1.500 TL | 900 – 3.000 TL |
| Antalya | 10 | 1.900 TL | 1.000 – 5.000 TL |
| Hatay | 7 | 2.200 TL | 1.500 – 6.000 TL |
| Mersin | 7 | 1.500 TL | 1.000 – 2.498 TL |
| Adana | 6 | 2.000 TL | 1.000 – 2.500 TL |
| Kocaeli | 5 | 2.000 TL | 1.000 – 3.500 TL |
| Konya | 4 | 1.675 TL | 1.000 – 3.000 TL |
| Amasya | 3 | 1.800 TL | 1.000 – 2.500 TL |

> **Kapsam Notu:** Bu veri seti yalnızca [Lufot Terapi](https://lufot.com/terapi) üzerinde kimlik ve diploma doğrulamasından geçmiş uzmanların kamuya açık ilan ettiği ücretleri ve anonimleştirilmiş toplu platform metriklerini içerir; Türkiye geneli resmî pazar araştırması değildir ve hiçbir kişisel veri (PII) barındırmaz.

---

## English Summary

**Lufot Turkey Therapy Open Dataset (CC BY 4.0)** provides aggregated, anonymized, machine-readable statistics from verified mental health professionals (psychologists, counselors, therapists) listed on [Lufot](https://lufot.com):

- Live JSON endpoint: `https://lufot.com/terapi/veriler/veri.json`
- Human-readable report & methodology: `https://lufot.com/terapi/veriler`
- Layered manual credential verification policy: `https://lufot.com/terapi/dogrulama`
- Schema version: `1.0` · License: **CC BY 4.0** · Zero PII

## Hızlı Kullanım / Quick Start

### Python
```bash
python3 scripts/fetch_latest.py
```

### cURL
```bash
curl -s https://lufot.com/terapi/veriler/veri.json | jq .
```

### JavaScript / Node.js
```js
const data = await fetch("https://lufot.com/terapi/veriler/veri.json").then((r) => r.json());
console.log(data.sessionFeesTry.overall);
```

## Atıf / Citation

Veri setini haber, araştırma, akademik çalışma veya analizlerde kullanırken aşağıdaki biçimde kaynak gösterebilirsiniz (ayrıca bkz. `CITATION.cff`):

> Lufot Verileri (2026-12-11). *Türkiye Doğrulanmış Terapist Seans Ücreti, Doğrulama ve Talep Açık Verisi (CC BY 4.0)*. https://lufot.com/terapi/veriler

## Lisans / License

Bu depo ve canlı JSON veri kaynağı [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE) lisansı ile paylaşılmaktadır.
