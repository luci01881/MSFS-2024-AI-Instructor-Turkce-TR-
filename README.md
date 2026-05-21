# AI Flight Instructor (Sanal Uçuş Eğitmeni)

Bu proje, Microsoft Flight Simulator (MSFS) entegrasyonu ile çalışan, uçuş telemetri verilerini anlık olarak analiz edip pilota sesli ve zeki geri bildirimler sağlayan yapay zeka destekli bir sanal uçuş eğitmenidir.

Yapay zeka katmanı uçuş esnasındaki kritik durumları, tırmanış/alçalış dengesizliklerini ve prosedür hatalarını tespit ederek bir uçuş öğretmeninin kokpitte vereceği tepkileri simüle eder.

## Proje Yapısı

```text
ai_flight_instructor/
│
├── instructor.py        # SimConnect bağlantısı ve ana uçuş döngüsü
├── ai_brain.py          # OpenAI/Gemini API entegrasyonu ve karar mekanizması
├── voice_engine.py      # Pilot için sesli bildirim ve TTS (Text-to-Speech) modülü
├── requirements.txt     # Gerekli kütüphanelerin listesi
└── README.md            # Proje dokümantasyonu
```

## Kurulum ve Çalıştırma

1. Gerekli bağımlılıkları yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

2. Bilgisayarınızda Microsoft Flight Simulator'ı (MSFS) başlatın ve bir uçuşa geçin.

3. Projeyi çalıştırın:
   ```bash
   python instructor.py
   ```

## Lisans ve Telif Hakkı

Copyright © 2026 Luci01881. Tüm hakları saklıdır.  