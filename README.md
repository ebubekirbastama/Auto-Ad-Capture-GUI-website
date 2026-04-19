# 📸 AdSnap Forensic: FB Ads Library Capturer

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg?style=for-the-badge&logo=python)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Selenium](https://img.shields.io/badge/Selenium-Automation-red.svg?style=for-the-badge&logo=selenium)](https://www.selenium.dev/)

**AdSnap Forensic**, Facebook Reklam Kütüphanesi (Ads Library) verilerini analiz etmek isteyen dijital pazarlamacılar, rakip analizi uzmanları ve araştırmacılar için geliştirilmiş profesyonel bir otomasyon aracıdır. Listedeki reklam linklerini otomatik olarak tarar ve tam sayfa (Full Page) ekran görüntülerini alır.

---

## ✨ Özellikler

* **🖥️ Modern GUI:** Kullanıcı dostu Tkinter arayüzü ile dosya seçimi ve süreç takibi.
* **📊 Toplu İşleme:** Bir `.txt` dosyasındaki sınırsız sayıda linki otomatik sıraya alma.
* **📸 Full-Page Capture:** Dinamik JavaScript içeriklerini bekler ve tüm sayfa yüksekliğini hesaplayarak yakalar.
* **🔄 Anlık Önizleme:** İşlem devam ederken alınan ekran görüntüsünü uygulama penceresinde canlı olarak görme.
* **🕵️ Headless Çalışma:** Arka planda sessizce çalışma (Headless mode) özelliği ile sistem kaynaklarını yormaz.

---

## 🛠️ Kurulum Rehberi

### 1. Gereksinimler
Uygulamanın çalışması için sisteminizde şunların yüklü olması gerekir:
* **Python 3.8+**
* **Google Chrome** (Güncel sürüm)

### 2. Bağımlılıkların Yüklenmesi
Önce projeyi bilgisayarınıza indirin ve proje klasörüne gidin. Ardından terminal/komut satırı üzerinden gerekli kütüphaneleri yükleyin:

```bash
pip install selenium webdriver-manager Pillow
