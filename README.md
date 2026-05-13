# 🔐 Basit Şifreli Mesajlaşma Uygulaması

Bu proje, **Sezar Şifresi** algoritması kullanarak iki kullanıcının ağ üzerinden güvenli şekilde mesajlaşmasını sağlayan bir Python uygulamasıdır.

## 📚 Hakkında

- **Geliştirici:** Berat Dişci
- **Ders:** Yazılım Geliştirme Teknolojisi
- **Üniversite:** Ostim Teknik Üniveristesi
- **Sınıf:** 1. Sınıf
- **Dönem:** Final Projesi

## ✨ Özellikler

- 🔐 Sezar şifrelemesi ile mesaj güvenliği
- 🇹🇷 Tam Türkçe karakter desteği (29 harfli alfabe)
- 🌐 Socket programlama ile ağ iletişimi
- ⚡ Threading ile eşzamanlı mesaj alışverişi
- 🚪 Düzgün çıkış protokolü

## 🛠️ Kullanılan Teknolojiler

- **Python 3.x**
- **socket** — Ağ iletişimi
- **threading** — Eşzamanlı işlem
- **os** — Sistem komutları

## 🚀 Nasıl Çalıştırılır?

### Gereksinimler
- Python 3.6 veya üzeri

### Çalıştırma Adımları

1. Bu repoyu indir: git clone https://github.com/beratdsc/sifreli-mesajlasma.git
cd sifreli-mesajlasma
2.2. İki ayrı terminal aç.

3. **Birinci terminalde** sunucuyu başlat:python sunucu.py
4. **İkinci terminalde** istemciyi başlat:python istemci.py
5. Artık mesajlaşabilirsiniz! Çıkmak için `cikis` yazın.

## 🔐 Şifreleme Mantığı

Sezar Şifresi, alfabedeki her harfi belirlenen bir sayı kadar **ileriye kaydırarak** şifreler. Örneğin anahtar 3 ise:

- A → D
- B → E
- C → F

Bu projede Türk alfabesindeki 29 harf için modulo 29 işlemiyle dairesel kaydırma yapılır.

## 📝 Lisans

Bu proje eğitim amaçlıdır.
