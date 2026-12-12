# 🌌 Orion AI


Orion, terminalde çalışan, **tamamen yerel** bir yapay zekâ sohbet asistanıdır. Sorularınızı bilgisayarınızda çalışan bir [Ollama](https://ollama.com) modeline (`orion-agent`) gönderir ve cevabı doğrudan terminale yazar. İnternete veya ücretli bir API anahtarına ihtiyaç duymaz; tüm veriler kendi makinenizde kalır.

---

## 📑 İçindekiler

- [Özellikler](#-özellikler)
- [Nasıl Çalışır?](#-nasıl-çalışır)
- [Gereksinimler](#-gereksinimler)
- [Kurulum](#-kurulum)
- [Kullanım](#-kullanım)
- [Yapılandırma](#-yapılandırma)
- [macOS Derlemesi (GitHub Actions)](#-macos-derlemesi-github-actions)
- [Proje Yapısı](#-proje-yapısı)
- [Bilinen Sınırlamalar](#-bilinen-sınırlamalar)
- [Sorun Giderme](#-sorun-giderme)
- [Lisans](#-lisans)

---

## ✨ Özellikler

- 💬 **Terminal tabanlı sohbet:** Basit ve hızlı bir `Ask orion>` istemi
- 🧠 **Sohbet hafızası:** Orion, oturum boyunca önceki soruları ve kendi cevaplarını hatırlar
- 🔒 **Yerel çalışma:** Model, Ollama üzerinden kendi bilgisayarınızda çalışır
- 🔌 **OpenAI uyumlu API:** Resmî `openai` Python kütüphanesi, Ollama'nın OpenAI uyumlu uç noktasına bağlanır
- 📦 **Tek dosyalık macOS sürümü:** GitHub Actions ile PyInstaller kullanılarak derlenebilir

---

## ⚙️ Nasıl Çalışır?

```
┌──────────────┐   soru    ┌──────────────────────┐   istek   ┌──────────────────┐
│  Kullanıcı   │ ────────▶ │  main.py (Orion)     │ ────────▶ │  Ollama sunucusu │
│  (terminal)  │ ◀──────── │  openai istemcisi    │ ◀──────── │  orion-agent     │
└──────────────┘   cevap   └──────────────────────┘   cevap   └──────────────────┘
                                                      localhost:11434/v1
```

1. Program açılınca `HELLO WELCOME TO ORION` karşılama mesajını yazar.
2. `Ask orion>` istemiyle sizden bir soru alır.
3. Soru, `gecmis` listesine `{"role": "user", ...}` olarak eklenir.
4. `OpenAI` istemcisi, `base_url` olarak `http://localhost:11434/v1` adresini kullanıp Ollama'ya bağlanır. Ollama gerçek bir anahtar istemediği için `api_key` olarak `"ollama"` yazılır.
5. Geçmişin son 20 mesajı, `chat.completions.create` çağrısıyla `orion-agent` modeline gönderilir. Model böylece konuşmanın tamamını görür.
6. Modelin cevabı `{"role": "assistant", ...}` olarak geçmişe eklenir ve sonuna *"Orion is a AI and can make mistakes"* uyarısı eklenerek ekrana yazılır.
7. Döngü baştan başlar ve yeni bir soru beklenir.

---

## 📋 Gereksinimler

| Gereksinim | Açıklama |
|---|---|
| **Python** | 3.8 veya üzeri (CI'da 3.12 kullanılıyor) |
| **Ollama** | Yerel model sunucusu: [ollama.com/download](https://ollama.com/download) |
| **`orion-agent` modeli** | Ollama'da bu isimle kayıtlı bir model |
| **`openai` paketi** | Python için OpenAI istemci kütüphanesi |

---

## 🚀 Kurulum

### 1. Depoyu klonlayın

```bash
git clone <depo-adresi> orion-ai
cd orion-ai
```

### 2. Python bağımlılıklarını yükleyin

İsteğe bağlı olarak önce bir sanal ortam oluşturun:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

Ardından paketi yükleyin:

```bash
pip install openai
```

### 3. Ollama'yı kurun ve başlatın

[ollama.com/download](https://ollama.com/download) adresinden Ollama'yı kurun. Kurulumdan sonra sunucu genelde kendiliğinden başlar. Başlamazsa:

```bash
ollama serve
```

### 4. `orion-agent` modelini oluşturun

Orion, `orion-agent` adlı bir model bekler. Bu modelin tarifi depodaki [`Modelfile`](Modelfile) dosyasında bulunur. Önce temel modeli indirin, sonra modeli oluşturun:

```bash
ollama pull gemma3:4b
ollama create orion-agent -f Modelfile
```

Modelin hazır olduğunu kontrol edin:

```bash
ollama list
```

> 💡 `FROM` satırına Ollama'da bulunan herhangi bir modeli (ör. `gemma3:4b`, `qwen3:4b`, `llama3.2`) yazabilirsiniz.

---

## 💻 Kullanım

```bash
python main.py
```
## 🛠️ Yapılandırma

Ayarlar doğrudan `main.py` içinde yer alır:

| Ayar | Varsayılan | Ne İşe Yarar |
|---|---|---|
| `base_url` | `http://localhost:11434/v1` | Ollama sunucusunun adresi. Başka bir makinedeki Ollama'yı kullanmak için değiştirin. |
| `api_key` | `"ollama"` | Ollama anahtar istemez, ama `openai` kütüphanesi bir değer bekler. |
| `model` | `"orion-agent"` | Kullanılacak Ollama modelinin adı. `ollama list` çıktısındaki herhangi bir modelle değiştirilebilir. |
| `gecmis[-20:]` | Son 20 mesaj | Modele gönderilecek en fazla geçmiş mesajı (10 soru-cevap). Modelin bağlam sınırını (`num_ctx`) aşmamak için vardır. |

> 🔁 `openai` kütüphanesi kullanıldığı için `base_url`, `api_key` ve `model` değiştirilerek OpenAI uyumlu başka bir servise (LM Studio, vLLM, OpenAI vb.) de bağlanılabilir.

---

## 🍎 macOS Derlemesi (GitHub Actions)

`.github/workflows/mac.yml` iş akışı, Orion'u Python gerektirmeyen **tek dosyalık bir macOS uygulamasına** dönüştürür.

### İş akışının adımları

1. `macos-latest` üzerinde depoyu çeker
2. Python 3.12'yi kurar
3. `pyinstaller`, `openai` ve `httpx` paketlerini yükler
4. `pyinstaller --onefile --name orion main.py` ile çalıştırılabilir dosya üretir
5. Çıktıyı `orion-mac.tar.gz` olarak paketler
6. **"Orion AI"** adıyla artifact olarak yükler

### Çalıştırmak için

1. GitHub'da depoya gidin → **Actions** sekmesi
2. Soldan **Mac Build** iş akışını seçin
3. **Run workflow** düğmesine basın (`workflow_dispatch`, yani elle tetiklenir)
4. İş bitince sayfanın altındaki **Artifacts** bölümünden **Orion AI**'ı indirin

### Mac'te kullanmak için

```bash
unzip "Orion AI.zip"
tar -xzf orion-mac.tar.gz
chmod +x orion

# İmzasız uygulama olduğu için macOS engelleyebilir; karantinayı kaldırın:
xattr -d com.apple.quarantine orion

./orion
```

> ⚠️ Derlenmiş uygulama da çalışmak için Mac'te **Ollama'nın açık** ve **`orion-agent` modelinin kurulu** olmasını gerektirir.

---

## 📁 Proje Yapısı

```
orion-ai/
├── .github/
│   └── workflows/
│       └── mac.yml      # macOS derleme iş akışı (PyInstaller)
├── main.py              # Orion'un tüm kodu: karşılama, soru alma, modele bağlanma
├── Modelfile            # orion-agent modelinin Ollama tarifi
└── README.md            # Bu dosya
```

### `main.py` içindeki fonksiyonlar

| Fonksiyon | Görevi |
|---|---|
| `gecmis` | Oturum boyunca tüm konuşmayı (`user` ve `assistant` mesajları) tutan liste |
| `welcome()` | Karşılama mesajını yazar |
| `soru()` | Kullanıcıdan soru alır, geçmişle birlikte modele gönderir ve cevabı yazar |
| `while True:` | Programı sürekli açık tutan ana döngü |

---

## 🚧 Bilinen Sınırlamalar

- **Çıkış komutu yok:** Programdan yalnızca `Ctrl + C` ile çıkılabilir.
- **Uzun sohbetlerde unutma:** Modele yalnızca son 20 mesaj gönderilir; daha eskileri model göremez.
- **Akış (streaming) yok:** Cevap, model tamamen üretmeden ekrana gelmez.

---

## 🩺 Sorun Giderme

| Hata / Belirti | Olası Neden | Çözüm |
|---|---|---|
| `APIConnectionError` / `Connection refused` | Ollama çalışmıyor | `ollama serve` komutunu çalıştırın |
| `model "orion-agent" not found` | Model oluşturulmamış | `ollama create orion-agent -f Modelfile` |
| `ModuleNotFoundError: No module named 'openai'` | Paket yüklü değil | `pip install openai` |
| Cevap çok geç geliyor | Model büyük veya donanım yetersiz | Daha küçük bir temel model kullanın (ör. `gemma3:1b`) |
| macOS: *"geliştirici doğrulanamadı"* | Uygulama imzasız | `xattr -d com.apple.quarantine orion` |

---

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.

Orion'un kullandığı temel model **Gemma 3** (`gemma3:4b`) bu depoda yer almaz ve Google'ın [Gemma Kullanım Koşulları](https://ai.google.dev/gemma/terms)'na tabidir. Modeli Ollama ile indirdiğinizde bu koşullar geçerli olur.

---

<p align="center">⭐ Orion bir yapay zekâdır ve hata yapabilir. ⭐</p>
