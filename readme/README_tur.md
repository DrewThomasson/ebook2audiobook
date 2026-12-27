<a id="ebook2audiobook"></a>
# 📚 e-kitaptan sesli kitaba (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

E-Kitaptan bölümler ve meta verilerle sesli kitaba CPU/GPU dönüştürücü<br/>
gelişmiş TTS motorları ve çok daha fazlasını kullanarak.<br/>
Ses klonlamayı ve 1696 dili destekler!
> ÖNEMLİ
**Bu araç yalnızca DRM içermeyen, yasal olarak edinilmiş e-kitaplarla kullanılmak üzere tasarlanmıştır.** <br>
Yazarlar, bu yazılımın herhangi bir şekilde kötüye kullanılmasından veya bundan kaynaklanan yasal sonuçlardan sorumlu değildir. <br>
Bu aracı sorumlu bir şekilde ve geçerli tüm yasalara uygun olarak kullanın.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### ebook2audiobook geliştiricilerini desteklediğiniz için teşekkürler!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Yerel olarak çalıştırma
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)KULLANMA TALİMATLARI
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Uzaktan çalıştırma
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Grafik Arayüz (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Web GUI görüntülerini görmek için tıklayın</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demolar

**Yeni Varsayılan Ses Demosu**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Daha fazla demo</summary>

**ASMR Sesi** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Yağmurlu Gün Sesi**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett Sesi**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough Sesi** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Örnek**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## İçindekiler
- [ebook2audiobook](#ebook2audiobook)
- [Features](#features)
- [GUI Interface](#gui-interface)
- [Demos](#demos)
- [Supported Languages](#supported-languages)
- [Minimum Requirements](#hardware-requirements)
- [Usage](#instructions)
  - [Run Locally](#instructions)
    - [Launching Gradio Web Interface](#instructions)
    - [Install with pip / pipx](#pip-install)
    - [Basic Headless Usage](#basic-usage)
    - [Headless Custom XTTS Model Usage](#example-of-custom-model-zip-upload)
    - [Help command output](#help-command-output)
  - [Run Remotely](#run-remotely)
  - [Docker](#docker)
    - [Steps to Run](#docker)
- [Tools](#tools)
  - [Preload models for offline installs](#preload-models)
  - [Translate ebooks out of e2a](#translate-ebooks)
  - [Check an audiobook for hallucinations](#check-audiobook-hallucinations)
  
- [Cloned Voices](#cloned-voices)
- [Fine Tuned TTS models](#fine-tuned-tts-models) 
  - [Collection of Fine-Tuned TTS Models](#fine-tuned-tts-collection)
  - [Train TTS Model](#fine-tune-your-own-tts-model)
- [Supported eBook Formats](#supported-ebook-formats)
- [Output Formats](#output-and-process-formats)
- [Revert to older Version](#reverting-to-older-versions)
- [Common Issues](#common-issues)
- [Contributing](#contributing)
- [Special Thanks](#special-thanks)
- [Table of Contents](#table-of-contents)


<a id="features"></a>
## Özellikler
- 🔧 **Desteklenen TTS motorları**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Birden fazla dosya biçimini dönüştürme**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 **Metin Alanı** kısa bir metni doğrudan sese dönüştürmek için
- 🔍 **OCR taraması** metin sayfaları görüntü olan dosyalar için
- 🔊 **Yüksek kaliteli metinden konuşmaya**, neredeyse gerçek zamanlıdan neredeyse gerçek sese kadar
- 🗣️ **İsteğe bağlı ses klonlama** kendi ses dosyanızı kullanarak
- 🌐 **1696 dili destekler** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Düşük kaynak dostu** — **2 GB RAM / 1 GB VRAM (minimum)** ile çalışır
- 🎵 **Sesli kitap çıktı biçimleri**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🧠 **SML etiketleri desteklenir** — kesintiler, duraklamalar, ses değiştirme ve daha fazlasının ince ayarlı kontrolü () [see below](#sml-tags-available)
- 🧩 **İsteğe bağlı özel model** kendi eğittiğiniz modeli kullanarak (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **E2A Ekibi tarafından eğitilmiş ince ayarlı ön ayar modelleri** <br/>
     (Ek ince ayarlı modellere ihtiyacınız olursa veya kendinizinkileri resmi ön ayar listesinde paylaşmak isterseniz bizimle iletişime geçin) <i> </i>


<a id="hardware-requirements"></a>
##  Donanım Gereksinimleri
- 2 GB RAM min., 8 GB önerilir.
- 1 GB VRAM min., 4 GB önerilir.
- Windows üzerinde çalıştırılıyorsa sanallaştırma etkin (yalnızca Docker).
- CPU, XPU (intel, AMD, ARM )*.
- Cuda, ROCm, JETSON
- MPS (Apple Silicon CPU)

*<i> Modern TTS motorları CPU'da çok yavaştır, bu yüzden YourTTS, Tacotron2 gibi daha düşük kaliteli TTS kullanın.</i>

<a id="supported-languages"></a>
## Desteklenen Diller
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Desteklenen E-Kitap Biçimleri
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **En iyi sonuçlar**: otomatik bölüm algılama için `.epub` veya `.mobi`

<a id="output-and-process-formats"></a>
## Çıktı ve işlem Biçimleri
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- İşlem biçimi lib/conf.py dosyasında değiştirilebilir

## Kullanılabilir SML etiketleri
- `[break]` — sessizlik (rastgele aralık **0.3–0.6 sec.**)
- `[pause]` — sessizlik (rastgele aralık **1.0–1.6 sec.**)
- `[pause:N]` — sabit duraklama (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — varsayılan sesten veya GUI/CLI'den seçilen sesten ses değiştirme
- `[emotion:sadness]...[/emotion]` — Yalnızca Zonos2 ve Zonos3: Bir pasaj için duygu (mutluluk, üzüntü, tiksinme, korku, şaşırma, öfke, diğer, nötr; Zonos3 ayrıca sakin, şaşkın) veya `[emotion:sadness=0.7,neutral=0.3]` gibi bir karışım; diğer motorlar bunu dikkate almaz

**E-kitabınıza otomatik olarak SML eklemeye adanmış diğer deposumuza göz atın -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> ÖNEMLİ
**Bir kurulum veya hata sorunu göndermeden önce, açık ve kapalı sorunlar sekmesini dikkatlice arayın<br>
sorununuzun zaten var olmadığından emin olmak için.**

Not
**EPUB biçimi, bölüm, paragraf, önsöz vb. şeylerin ne olduğunu tanımlayan herhangi bir standart yapıdan yoksundur.<br>
Bu yüzden önce sese dönüştürmek istemediğiniz her metni manuel olarak kaldırmalısınız.**


<a id="instructions"></a>
### Talimatlar
1. **Depoyu klonlayın**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **ebook2audiobook'u kurun / çalıştırın**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>MacOS kullanıcıları için not: eksik programları kurmak için homebrew kurulur.</i>
     
   - **Mac Başlatıcı**  
     `Mac Ebook2Audiobook Launcher.command` dosyasına çift tıklayın


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     veya
     `ebook2audiobook.cmd` dosyasına çift tıklayın

     <i>Windows kullanıcıları için not: yönetici ayrıcalıkları olmadan eksik programları kurmak için scoop kurulur.</i>
   
1. **Web Uygulamasını açın**: Web uygulamasına erişmek ve e-kitapları dönüştürmek için terminalde verilen URL'ye tıklayın. `http://localhost:7860/`
2. **Genel Bağlantı için**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (tüm işletim sistemleri, yalnızca bir kez kurulmuş ve python_env klasöründeki python ile)

> ÖNEMLİ
**Komut dosyası durdurulup tekrar çalıştırılırsa, Gradio GUI arayüzünüzü yenilemeniz gerekir<br>
web sayfasının yeni bağlantı soketine yeniden bağlanmasına izin vermek için.**

<a id="pip-install"></a>
### Pip / pipx ile yükleyin
Depoyu klonlamadan ebook2audiobook'u yüklemenin ve başlatmanın başka bir yolu: pip, `ebook2audiobook` komutunu yükler<br>
(tüm işletim sistemleri, herhangi bir python 3.8+). Yukarıdaki başlatma komut dosyalarıyla birlikte kopyalanan depo aynı şekilde çalışmaya devam eder.

1. PyPI'dan **komutu yükleyin**
   ```bash
   pipx install ebook2audiobook
   ```
   veya UV ile
   ```bash
   uv tool install ebook2audiobook
   ```
   veya çekirdekli
   ```bash
   pip install ebook2audiobook
   ```
   <i>Henüz yayımlanmamış en son kod için `ebook2audiobook` yerine `git+https://github.com/DrewThomasson/ebook2audiobook.git` kullanın.</i>

2. **Ebook2audiobook'u yükleyin/çalıştırın**, başlatma komut dosyalarıyla aynı seçenekleri kullanın:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Komut bulunamazsa (pip'in komut dosyaları klasörü PATH'inizde değilse): `python -m ebook2audiobook`

- İlk başlatma işleminde ebook2audiobook uygulaması `~/ebook2audiobook` konumuna (Windows'ta `%USERPROFILE%\ebook2audiobook` konumuna) kopyalanır ve oraya yüklenir<br>
  tam olarak `./ebook2audiobook.command` veya `ebook2audiobook.cmd`'in yapacağı gibi başlatma komut dosyasıyla.
- Başka bir klasör kullanmak için ilk başlatmadan önce `E2A_HOME` ayarını yapın ve sonraki başlatmalar için bu ayarı koruyun<br>
  (yani Linux/MacOS'ta `export E2A_HOME=/data/ebook2audiobook`, Windows'ta `setx E2A_HOME D:\ebook2audiobook` ardından yeni bir terminal).<br>
  Yolunu kısa tutun: Linux/MacOS'ta en fazla 98 karakter, Windows'ta 179 karakter, bkz. [Common Issues](#common-issues).
- Bu klasör normal bir ebook2audiobook klasörüdür: `./ebook2audiobook.command` (`./e2a.sh`) ve `ebook2audiobook.cmd` (`e2a.cmd`) de bu klasörde çalışır.
- Bu klasörde zaten kopyalanmış veya indirilmiş bir ebook2audiobook varsa olduğu gibi başlatılır ve pip bunu asla değiştirmez.
- `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` ve `--output_dir`<br> için verilen göreli yollar
  komutu yazdığınız klasörden okunur.
- Venv'inizi veya conda env'inizi devre dışı bırakmanıza gerek yok: ebook2audiobook her zaman kendi `python_env`'ında çalışır.
- **Docker**: `ebook2audiobook --script_mode build_docker` (isteğe bağlı olarak `--docker_mode compose` veya `--docker_mode podman` ile)<br>
  görüntüyü o klasörden oluşturur. Bu klasörden yazdırdığı `docker run` / `docker compose` komutlarını da çalıştırın:<br>
  `./ebooks`, `./audiobooks`... bağlantı noktaları ve compose dosyaları buna göredir. Görüntü aynı seçenekleri alır,<br>
  konteynerin içindeki yollarla (`/app/...`), bkz. [Docker](#docker).
- **Güncelleme**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` veya `pip install -U ebook2audiobook`.<br>
  Bir sonraki başlatmada uygulama dosyaları güncellenir ve `python_env`, modeller, sesler, sesli kitaplar ve klasöre eklediğiniz her şey korunur.
- **Kaldır**: Yalnızca `pip uninstall`, `pipx uninstall` veya `uv tool uninstall` komutunu kaldırır:<br>
  klasör ve içindeki gigabaytlarca model kalır. Önce ebook2audiobook'u komutun kendisiyle kaldırın:
  1. Sesli kitaplarınızı klasörün `audiobooks` alt klasöründen çıkarın: Klasördeki her şey silinir.
  2. `ebook2audiobook --uninstall`<br>
     Klasörün kaldırma aracını çalıştırır, sizden onaylamanızı ister ve ardından kısayolları, yüklediği programları kaldırır<br>
     (`.installed` içinde listelenmiştir) ve klasör içeriğini siler, ardından klasörü siler.
  3. `ebook2audiobook` uygulamasını kaldırmak için en son yazdırdığı komutu çalıştırın. Bu, uygulamayı nasıl yüklediğinize bağlıdır:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` veya `pip uninstall ebook2audiobook`.
  4. Docker görüntüleri oluşturduysanız: `docker rmi athomasson2/ebook2audiobook:<tag>` ve `docker volume rm e2a_venvs`<br>
     (Podman ile: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` ve `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Temel Kullanım
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (tüm işletim sistemleri)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: E-kitap dosyanızın yolu
  - **[--voice]**: Ses klonlama dosyası yolu (isteğe bağlı)
  - **[--language]**: ISO-639-3 formatında dil kodu (örn.: İtalyanca için ita, İngilizce için eng, Almanca için deu...).<br>
    Varsayılan dil eng'dir ve --language, ./lib/lang.py içinde ayarlanan varsayılan dil için isteğe bağlıdır.<br>
    2 harfli ISO-639-1 kodları da desteklenir.


<a id="example-of-custom-model-zip-upload"></a>
###  Özel Model Zip Yükleme Örneği
  (zorunlu model dosyalarını içeren bir .zip dosyası olmalıdır. XTTSv2 için örnek: config.json, model.pth, vocab.json ve ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Not: özel modelinizin ref.wav dosyası, dönüştürme için her zaman seçilen sestir</i>
     
- **<custom_model_path>**: `model_name.zip` dosyasının yolu,
      bu dosya (TTS motoruna göre) tüm zorunlu dosyaları içermelidir<br>
      (bkz. ./lib/models.py).

### Kullanılabilecek Tüm Parametrelerin Listesiyle Ayrıntılı Kılavuz
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (tüm işletim sistemleri)
     ```bash
     ebook2audiobook --help
     ```
   - **Veya tüm işletim sistemleri için**
    ```python
     app.py --help
    ```

<a id="help-command-output"></a>
```bash
usage: app.py [-h] [--session SESSION] [--share] [--headless] [--ebook EBOOK] [--ebooks_dir EBOOKS_DIR]
              [--language LANGUAGE] [--voice VOICE] [--voice_map VOICE_MAP] [--device {CPU,CUDA,MPS,ROCM,XPU,JETSON}]
              [--tts_engine {XTTS,BARK,VITS,FAIRSEQ,TACOTRON,YOURTTS,xtts,bark,vits,fairseq,tacotron,yourtts}]
              [--custom_model CUSTOM_MODEL] [--fine_tuned FINE_TUNED] [--output_format OUTPUT_FORMAT]
              [--output_channel OUTPUT_CHANNEL] [--temperature TEMPERATURE] [--length_penalty LENGTH_PENALTY]
              [--num_beams NUM_BEAMS] [--repetition_penalty REPETITION_PENALTY] [--top_k TOP_K] [--top_p TOP_P]
              [--speed SPEED] [--enable_text_splitting] [--text_temp TEXT_TEMP] [--waveform_temp WAVEFORM_TEMP]
              [--output_dir OUTPUT_DIR] [--version]

Convert eBooks to Audiobooks using a Text-to-Speech model. You can either launch the Gradio interface or run the script in headless mode for direct conversion.

options:
  -h, --help            show this help message and exit
  --session SESSION     Session to resume the conversion in case of interruption, crash,
                            or reuse of custom models and custom cloning voices.

**** The following option is for gradio/gui mode only:
  --share               (Optional) Enable a public shareable Gradio link.

**** The following options are for --headless mode only:
  --headless            Run the script in headless mode
  --ebook EBOOK         Path to the ebook file for conversion. Cannot be used when --ebooks_dir is present.
  --ebooks_dir EBOOKS_DIR
                        Relative or absolute path of the directory containing the files to convert.
                            Cannot be used when --ebook is present.
  --text TEXT           Raw text for conversion. Cannot be used when --ebook or --ebooks_dir is present.
  --language LANGUAGE   Language of the e-book. Default language is set
                            in ./lib/lang.py sed as default if not present. All compatible language codes are in ./lib/lang.py

optional parameters:
  --translate ISO3      (Optional) Translate ebook to a target language (ISO 639-3 code, e.g. eng, fra, deu) before TTS synthesis.
                            Uses argostranslate. The target language becomes the effective TTS language for the run.
                            A copy of the source ebook is made with the _<iso3> suffix so translated and non-translated
                            outputs stay isolated (independent process folder, audio chunks, and final file).
  --voice VOICE         (Optional) Path to the voice cloning file for TTS engine.
                            Uses the default voice if not present.
  --voice_map VOICE_MAP
                        (Optional, --ebooks_dir only) Path to a JSON file mapping ebook path -> voice path.
                            Each entry overrides --voice for that specific ebook. Missing/null entries fall back to --voice.
                            Keys may be absolute paths or basenames. Example:
                            {"book1.epub": "/voices/eng/adult/female/alice.wav", "/abs/path/book2.epub": null}
  --device {CPU,CUDA,MPS,ROCM,XPU,JETSON}
                        (Optional) Processor unit type for the conversion.
                            Default is set in ./lib/conf.py if not present. Fall back to CPU if CUDA or MPS is not available.
  --tts_engine {XTTS,BARK,VITS,FAIRSEQ,TACOTRON,YOURTTS,xtts,bark,vits,fairseq,tacotron,yourtts}
                        (Optional) Preferred TTS engine (available are: ['XTTS', 'BARK', 'VITS', 'FAIRSEQ', 'TACOTRON', 'YOURTTS', 'xtts', 'bark', 'vits', 'fairseq', 'tacotron', 'yourtts'].
                            Default depends on the selected language. The tts engine should be compatible with the chosen language
  --custom_model CUSTOM_MODEL
                        (Optional) Path to the custom model zip file cntaining mandatory model files.
                            Please refer to ./lib/models.py
  --fine_tuned FINE_TUNED
                        (Optional) Fine tuned model path. Default is builtin model.
  --output_format OUTPUT_FORMAT
                        (Optional) Output audio format. Default is m4b set in ./lib/conf.py
  --output_channel OUTPUT_CHANNEL
                        (Optional) Output audio channel. Default is mono set in ./lib/conf.py
  --temperature TEMPERATURE
                        (xtts only, optional) Temperature for the model.
                            Default to config.json model. Higher temperatures lead to more creative outputs.
  --length_penalty LENGTH_PENALTY
                        (xtts only, optional) A length penalty applied to the autoregressive decoder.
                            Default to config.json model. Not applied to custom models.
  --num_beams NUM_BEAMS
                        (xtts only, optional) Controls how many alternative sequences the model explores. Must be equal or greater than length penalty.
                            Default to config.json model.
  --repetition_penalty REPETITION_PENALTY
                        (xtts only, optional) A penalty that prevents the autoregressive decoder from repeating itself.
                            Default to config.json model.
  --top_k TOP_K         (xtts only, optional) Top-k sampling.
                            Lower values mean more likely outputs and increased audio generation speed.
                            Default to config.json model.
  --top_p TOP_P         (xtts only, optional) Top-p sampling.
                            Lower values mean more likely outputs and increased audio generation speed. Default to config.json model.
  --speed SPEED         (xtts only, optional) Speed factor for the speech generation.
                            Default to config.json model.
  --enable_text_splitting
                        (xtts only, optional) Enable TTS text splitting. This option is known to not be very efficient.
                            Default to config.json model.
  --text_temp TEXT_TEMP
                        (bark only, optional) Text Temperature for the model.
                            Default to config.json model.
  --waveform_temp WAVEFORM_TEMP
                        (bark only, optional) Waveform Temperature for the model.
                            Default to config.json model.
  --output_dir OUTPUT_DIR
                        (Optional) Path to the output directory. Default is set in ./lib/conf.py
  --abs_url ABS_URL     Audiobookshelf server URL (e.g. http://localhost:13378).
  --abs_api_token ABS_API_TOKEN
                        Audiobookshelf API token.
  --abs_library ABS_LIBRARY
                        Audiobookshelf library ID.
  --enable_interlude    Add music before the first chapter, between chapters, and at the end of the audiobook. Settings are in ./lib/conf_interlude.py
  --interlude_model {audiocraft,magenta}
                        (with --enable_interlude, optional) Music model of the interludes: audiocraft (MusicGen) or magenta (Magenta RealTime 3).
                            Default is audiocraft, the only one used on CPU. When magenta cannot run on this machine, a warning says why and audiocraft takes over.
  --version             Show the version of the script and exit

Example usage:
Windows:
    Gradio/GUI:
    ebook2audiobook.cmd
    Headless mode:
    ebook2audiobook.cmd --headless --ebook '/path/to/file' --language eng
Linux/Mac:
    Gradio/GUI:
    ./ebook2audiobook.command
    Headless mode:
    ./ebook2audiobook.command --headless --ebook '/path/to/file' --language eng
pip/pipx install (all OS, python 3.8+, no clone needed):
    pipx install ebook2audiobook
    (or: uv tool install ebook2audiobook, or: pip install ebook2audiobook)
    Gradio/GUI:
    ebook2audiobook
    Headless mode:
    ebook2audiobook --headless --ebook '/path/to/file' --language eng
    Docker build image:
    ebook2audiobook --script_mode build_docker [--docker_mode compose|podman]
    The first start installs e2a in ~/ebook2audiobook, or in the folder set in E2A_HOME,
    where ./ebook2audiobook.command (e2a.sh) or ebook2audiobook.cmd (e2a.cmd) also work.
    Run the docker commands printed after a build from that folder.
    Uninstall: ebook2audiobook --uninstall (it deletes the audiobooks folder too), then the command it prints.

SML tags available:
	[break] — silence (random range **0.3–0.6 sec.**)
	[pause] — silence (random range **1.0–1.6 sec.**)
	[pause:N] — fixed pause (**N sec.**)
	[voice:/path/to/voice/file]...[/voice] — switch voice from default or selected voice from GUI/CLI
	[emotion:sadness]...[/emotion] — Zonos2 and Zonos3 only: emotion for a passage (happiness, sadness, disgust, fear, surprise, anger, other, neutral; Zonos3 also calm, confused) or a mix like [emotion:sadness=0.7,neutral=0.3]; other engines ignore it

```

NOT: gradio/gui modunda, çalışan bir dönüştürmeyi iptal etmek için e-kitap yükleme bileşenindeki [X] üzerine tıklamanız yeterlidir.
İPUCU: biraz daha duraklamaya ihtiyaç varsa, 3 sn. için '[pause:3]' ekleyin vb.

<a id="docker"></a>
### Docker
1. **Depoyu klonlayın**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Konteyneri derleyin**
```bash
    Windows:
        Docker:
            ebook2audiobook.cmd --script_mode build_docker
        Docker Compose:
            ebook2audiobook.cmd --script_mode build_docker --docker_mode compose
        Podman Compose:
            ebook2audiobook.cmd --script_mode build_docker --docker_mode podman
    Linux/Mac
        Docker:
            ./ebook2audiobook.command --script_mode build_docker
        Docker Compose
            ./ebook2audiobook.command --script_mode build_docker --docker_mode compose
        Podman Compose:
            ./ebook2audiobook.command --script_mode build_docker --docker_mode podman
```
4. **Konteyneri çalıştırın:**
```bash
Docker run image:
    Gradio/GUI:
        CPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cpu
        CUDA:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --gpus all --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cu[118/122/124/126 etc..]
        ROCM:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --device=/dev/kfd --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:rocm[6.0/6.1/6.4 etc..]
        XPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:xpu
        JETSON:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" --runtime nvidia --rm -it -p 7860:7860 athomasson2/ebook2audiobook:jetson[5/6/7 etc...]
    Headless mode:
        CPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cpu --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        CUDA:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --gpus all --rm -it -p 7860:7860 athomasson2/ebook2audiobook:cu[118/122/124/126 etc..] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        ROCM:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --device=/dev/kfd --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:rocm[6.0/6.1/6.4 etc.] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        XPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --device=/dev/dri --rm -it -p 7860:7860 athomasson2/ebook2audiobook:xpu --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        JETSON:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2a_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --runtime nvidia --rm -it -p 7860:7860 athomasson2/ebook2audiobook:jetson[5/6/7 etc.] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
Docker Compose (i.e. cuda 12.8:
        Run Gradio GUI:
               DEVICE_TAG=cu128 docker compose --profile cuda up --no-log-prefix
        Run Headless mode:
               DEVICE_TAG=cu128 docker compose --profile cuda run --rm ebook2audiobook-cuda --headless --ebook "/app/ebooks/myfile.pdf" --voice /app/voices/eng/adult/female/some_voice.wav etc..
Podman Compose (i.e. cuda 12.8:
        Run Gradio GUI:
               DEVICE_TAG=cu128 podman-compose -f podman-compose.yml --profile cuda up
        Run Headless mode:
               DEVICE_TAG=cu128 podman-compose -f podman-compose.yml --profile cuda run --rm ebook2audiobook-cuda --headless --ebook "/app/ebooks/myfile.pdf" --voice /app/voices/eng/adult/female/some_voice.wav etc..
```
- NOT: MPS Docker içinde kullanıma açık değildir, bu yüzden CPU kullanılmalıdır
- NOT: Belirtilen `e2a_venvs` birimi, TTS motorlarını kendi sanal ortamlarında (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS vb.) yüklü olarak tutar.
  konteyner çalıştırmaları arasında korur, böylece her seferinde yeniden kurulmazlar. Sıfırlamak için: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Araçlar
e2a'nın kendi Python'u (`python_env`, e2a'nın ilk açılışında oluşturulur) ile çalışan bağımsız araçlar.

<a id="preload-models"></a>
### Çevrimdışı kurulumlar için modelleri önceden indirme: `tools/preload_models.py`
e2a'nın kullandığı tüm modelleri (TTS motorları ve ince ayarlı sürümleri, ses dönüştürme, stanza, pyannote, demucs,
ses izolatörü, müzik araları, argos-translate paketleri, tesseract verileri, jieba ve sesler) tek bir klasörde düzenlenmiştir
tam olarak `./models` gibi düzenlenir, örneğin bir USB bellek. Çevrimdışı makinede bu klasörü e2a'nın `./models` klasörüne,
yanına yazılan `voices` klasörünü de e2a'nın `./voices` klasörüne kopyalayın.
Tamamlanan her iş `<models_dir>/.e2a_downloads.json` dosyasına kaydedilir: yeniden çalıştırma tamamlananları atlar ve
yarıda kesilenleri (ctrl-c, çökme, çıkarılan bellek) kısmi dosyalarını sildikten sonra yeniden başlatır.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` hiçbir şey indirmeden işleri ve durumlarını (tamamlandı, kesildi, bekliyor) listeler.

```bash
usage: preload_models.py [-h] [--only ONLY] [--skip SKIP] [--languages LANGUAGES]
                         [--audiocpp_packages AUDIOCPP_PACKAGES] [--refresh] [--dry_run]
                         models_dir

Download every model e2a uses into one folder laid out exactly like ./models (i.e. a USB key for offline
installs).

positional arguments:
  models_dir            Target folder, i.e. /media/user/KEY/models or E:\models

options:
  -h, --help            show this help message and exit
  --only ONLY           Comma list of categories: common,xtts,bark,tortoise,vits,fairseq,glowtts,tacotron,yo
                        urtts,piper,zonos2,zonos3,audiocpp,audiocpp_server,gptsovits,f5tts,zipvoice,omnivoic
                        e,orpheus,sparktts,chattts,csm,kitten_tts,openvoice,melotts,phonon,stanza,pyannote,d
                        emucs,voice_isolator,interlude,argos,tessdata,jieba,voices
  --skip SKIP           Comma list of categories to leave out
  --languages LANGUAGES
                        Comma list of e2a ISO-639-3 codes (eng,fra,ita...): single-language models and fine-
                        tunes for these only, multilingual models only for engines speaking one of them
  --audiocpp_packages AUDIOCPP_PACKAGES
                        audiocpp_server category: auto (the packages this machine runs, GPU and CPU), all
                        (every platform, for a key used elsewhere), or a comma list of audiocpp_packages
                        keys from lib/conf_models.py
  --refresh             Run every job again, even those already marked done (files already there are still
                        not downloaded twice)
  --dry_run             List every download job with its state (done, interrupted, todo) and exit
```

<a id="translate-ebooks"></a>
### e2a dışında e-kitap çevirme: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3 dosyalarını, bütün bir klasörü (alt klasörleri için `-r`) veya bir yol listesini (`@list.txt`)
çevrimdışı olarak çevrilmiş e-kitaplara dönüştürür; bunun için şu dosyayla gelen Argos Translate calibre eklentisini kullanır:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Sesli kitap dönüştürmeden bağımsızdır: yalnızca e-kitap yazar.
calibre gerektirir (e2a için zaten gerekli) ve e2a'nın `python_env` ortamı ile argos-translate paketleri üzerinde çalışır:
e2a'nın zaten kullandığı bir dil çifti yeniden indirilmez, eksik olan ilk kullanımda indirilir.
Eklenti ilk kullanımda e2a'nın kendi calibre profiline (`./run`) kurulur, sizin calibre kurulumunuza dokunulmaz.
`--to fra,ara,spa` aynı anda birkaç dile çevirir, her dil için bir e-kitap; `--to all` ise kaynak dilin
ulaştığı her dile çevirir (`--from`, yoksa her kitabın kendi dili; `--no_download` ile yalnızca kurulu dil çiftleri).
`--list --from eng` İngilizcenin çevrilebildiği dilleri listeler (kurulu, indirilebilir veya başka bir kaynak dil için
İngilizce üzerinden).
calibre'nin `ebook-convert` aracının okuduğu diğer biçimler (PDF, DOCX, MOBI, TXT, ...) ilk dilden önce bir kez
EPUB'a dönüştürülür ve EPUB olarak çevrilir: dil bilgisi taşımadıklarında (PDF ve TXT'de sık görülür) `--from` gerekir.
`-o` veya `--output_dir` olmadan her çeviri kitabının yanına `<name>.<lang>.<ext>` olarak kaydedilir
ve çevirisi zaten bulunan kitap atlanır (yeniden çevirmek için `--overwrite`).
`tools/` klasöründeki başlatıcılar `tools/translate_ebook/translate_ebook.py` dosyasını `python_env` ile çalıştırır, etkinleştirilecek bir şey yoktur,
herhangi bir klasörden çalışır (göreli yollar başlatıldığı yere göre alınır):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Veya doğrudan `python_env` içindeki Python ile: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Başka bir Python ile başlatılırsa
     betik kendini `python_env` içindeki Python ile yeniden başlatır.
   - **Docker**: e2a konteyneri içinde çalıştırın, örneğin `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     yolları konteynerin gördüğü şekilde vererek.
   - **Hız**: argostranslate kendi varsayılanlarıyla çalışır (CTranslate2 iş parçacıklarını ve en hızlı hesaplama türünü seçer,
     CPU'da int8), e2a'nın float32'deki tek iş parçacığıyla değil. Bunları geçersiz kılmak için `ARGOS_INTRA_THREADS` veya `ARGOS_COMPUTE_TYPE` ayarlayın.

```bash
usage: translate_ebook.py [-h] [-t LANG[,LANG...]] [-f LANG] [-r] [-o OUTPUT] [--output_dir OUTPUT_DIR]
                          [--overwrite] [-m {replace,bilingual}] [--device {cpu,cuda,auto}]
                          [--batch_size BATCH_SIZE] [--no_cache] [--no_download] [--allow_changes] [--list]
                          [books ...]

Translate ebooks offline, out of e2a, with the Argos Translate calibre plugin
(tools/translate_ebook/argostranslate-calibre-plugin.zip). EPUB/AZW3 are translated as they are, the other formats
calibre's ebook-convert reads (PDF, DOCX, MOBI, ...) are converted to EPUB once, before the first
language, and their translations saved as EPUB. It runs on e2a's python_env and argos-translate packages
(models/argos-translate): a language pair e2a already uses is not downloaded again, a missing one is
downloaded on first use (direct or through English). The plugin is installed into e2a's own calibre
profile (run/) on first use, your calibre setup is left untouched.
Translated paths are printed on stdout, progress and logs on stderr.

positional arguments:
  books                 Ebook files (EPUB, AZW3, or PDF, DOCX, MOBI... converted to EPUB first) or folders
                        to translate; @list.txt reads paths from a file, one per line

options:
  -h, --help            show this help message and exit
  -t, --to LANG[,LANG...]
                        Target language(s), ISO-639-1 or ISO-639-3 codes, comma separated for several (fr,
                        fra or fra,ara,spa): one translated ebook per language. all: every language the
                        source reaches (see --list --from), installed ones only with --no_download
  -f, --from LANG       Source language, ISO-639-1 or ISO-639-3 code (default: read from each book)
  -r, --recursive       Also look for books in the subfolders of the given folders
  -o, --output OUTPUT   Output file, single input only, same extension as the input, .epub for a converted
                        one (default: <name>.<lang>.<ext> next to the input)
  --output_dir OUTPUT_DIR
                        Write the translations into this folder (subfolders are mirrored with -r) instead of
                        next to each book
  --overwrite           Translate again even if the output file already exists (skipped otherwise)
  -m, --mode {replace,bilingual}
                        replace: the translation replaces the text. bilingual: each paragraph is followed by
                        its translation, saved as <name>.<lang>.bilingual.<ext> (default: replace)
  --device {cpu,cuda,auto}
                        Device argostranslate runs on (default: cpu)
  --batch_size BATCH_SIZE
                        Segments sent to the translation worker per request (default: 16)
  --no_cache            Neither read nor write the translation cache (run/argos_translate/cache.sqlite), the
                        one that makes a second run of the same book near instant
  --no_download         Never download a missing argos-translate package, fail instead
  --allow_changes       Only when argostranslate is missing from python_env: install it even if packages
                        already there would change version
  --list                List the installed and the downloadable language pairs, then exit. With --from
                        and/or --to: only their pairs, plus the targets a source reaches through English

examples:
  translate_ebook.py book.epub --to fr
  translate_ebook.py book.epub --to fra,ara,spa
  translate_ebook.py book.azw3 --from en --to deu -o /path/to/book_deu.azw3
  translate_ebook.py /path/to/books -r --to es,it --output_dir /path/to/books_translated
  translate_ebook.py book.epub --from eng --to all
  translate_ebook.py @books.txt --to ita --mode bilingual
  translate_ebook.py --list
  translate_ebook.py --list --from eng
```

<a id="check-audiobook-hallucinations"></a>
### Bir sesli kitapta halüsinasyon olup olmadığını kontrol edin: `tools/check_audiobook_hallucinations.py`
Tamamlanmış bir e2a sesli kitabının metnini okumayan cümlelerini listeler: gevezelik, iki kez söylenen bir kelime veya ifade
veya atlanmış, metinden önce veya sonra mırıldanma, metnine göre çok uzun veya çok kısa bir cümle (XTTS ve diğerleri)
otoregresif motorlar bunu ara sıra yapar). Yalnızca rapor: Sesli kitap değiştirilmez, neyi yeniden yapacağınıza siz karar verirsiniz.
Her sesli kitabın yanına yazılan `.vtt` e2a'yı okur (her cümle için bir işaret), her cümleyi
`facebook/mms-1b-all` (1162 dil, yaklaşık 4 GB, ilk kullanımda `./models/tts` içine indirilir) ve
her iki metnin de harfleri Latin harflerine çevrilmiştir, bu nedenle herhangi bir yazı sistemi kullanılabilir. Sınırlar kitabın kendisinden kaynaklanmaktadır (tüm harflerinin medyanları
cümleler), isimler veya zor bir metin bunları tüm kitap için artırırken bir halüsinasyon göze çarpar.
10 harften kısa cümleler ve hâlâ rakam içerenler, tıpkı MMS'in bilmediği bir dil gibi yalnızca uzunluk kontrolünden geçer.
5 harf veya daha uzun bir eksik kelime, kısa bir süre içinde bir kez yakalanır (XTTS cümlelerinin tümünde 19 kelime eksiktir).
etrafındaki sesin analizi, sözcüğün orada olmadığını doğrular: Tanıyıcı, uzun bir cümlenin başında veya sonunda bir sözcüğü atlar
kendi duyduğu kelimeleri. 3 veya 4 harften oluşan bir kelimenin eksik olması genellikle sorun teşkil etmez: Tanıma sistemi, ses kalitesi iyi olsa bile kısa kelimeleri atlayabilir.
İşaretlenen her cümle, bulunur bulunmaz yazdırılır; hepsi yine sonunda, bloklarına ve
cümle numaraları, e2a'nın numaralandırdığı şekildedir (0'dan itibaren). Her cümle kendi sorunu, metni, bunun yerine ne duyulduğu ve
ölçümleri `<audiobook>.hallucinations.json` içinde kaydedilir. Çalışırken, bir cümle önceki cümlelere göre değerlendirilir.
Bu, tüm kitapla ilgili tablodur: Başlarda yazdırılan bir cümle sonunda silinebilir; tablonun altındaki satırda bu belirtilmiştir. Sayılar `.vtt`'dan gelir (e2a her ipucuna bir ad verir `block <n> sentence <n>`); daha önce yapılmış bir sesli kitapta,
bloklar, dönüştürmenin dışında bırakılan bir bloktan sonra, bölümlerinden sayılır.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Bir klasör, içindeki `.vtt` simgesine sahip her sesli kitabı (bölünmüş bir sesli kitabın tüm bölümlerini) kontrol eder.
   - `--language` çevrilmiş bir kitap için gereklidir: Dil etiketi e-kitabın dilini korur.
   - **Cihaz**: `--device`, e2a'nın `cpu`, `cuda`, `rocm`, `xpu`, `mps` veya `jetson` adlarını alır (yarı hassasiyet
     GPU'lar ancak MPS). Varsayılan olarak, e2a'nın yüklendiği cihazdır ve bu cihaz kullanılamadığında cpu kullanılır.
   - **Hız**: 7,6 dakikalık ses kaydının 4 CPU çekirdeğinde işlenmesi 2,3 ila 5,4 dakika sürdü. Bir GPU, tüm bir kitabı işlemek için idealdir.

```bash
usage: check_audiobook_hallucinations.py [-h] [-l LANGUAGE] [--vtt VTT] [-o OUTPUT]
                                         [--device {auto,cpu,cuda,rocm,xpu,mps,jetson}]
                                         audiobooks [audiobooks ...]

Report the sentences of an e2a audiobook that do not say their text: babble, a word or a phrase
said twice or skipped, mumble before or after the text, a sentence too long or too short for its text.
Report only: the audiobook is not changed.
It reads the .vtt e2a writes beside each audiobook (one cue per sentence), transcribes each sentence with
facebook/mms-1b-all (1162 languages, downloaded into models/tts on first use) and compares the letters of
both texts, romanized (uroman, pykakasi for Japanese). The limits come from the book itself, from the
medians of all its sentences: names or a hard text raise them for the whole book, a hallucination stands out.
Each flagged sentence is printed as soon as it is found, all of them in a table at the end, by their block and
sentence numbers as in e2a (from 0). Every sentence with its problem, its text, what was heard and its measures
is saved in <audiobook>.hallucinations.json.

positional arguments:
  audiobooks            Audiobook files (m4b, mp3, flac...) with their .vtt beside them, or folders holding
                        them

options:
  -h, --help            show this help message and exit
  -l LANGUAGE, --language LANGUAGE
                        Language spoken, e2a ISO-639-3 code (default: the audiobook's language tag; set it
                        for a translated book, its tag keeps the ebook's language)
  --vtt VTT             Subtitles of the audiobook, single audiobook only (default: <audiobook>.vtt)
  -o OUTPUT, --output OUTPUT
                        JSON report, single audiobook only (default: <audiobook>.hallucinations.json beside
                        it)
  --device {auto,cpu,cuda,rocm,xpu,mps,jetson}
                        Device the speech recognizer runs on, named as in e2a (default: the one e2a was
                        installed for, cpu when it cannot be used)

examples:
  check_audiobook_hallucinations.py audiobooks/cli/book.m4b
  check_audiobook_hallucinations.py audiobooks/cli/book.m4b --language fra --device cuda
  check_audiobook_hallucinations.py audiobooks/cli
```

<a id="cloned-voices"></a>
## Klonlanmış Sesler
Desteklenen ses formatlarından herhangi birinde herhangi bir ses dosyasını yükleyebilirsiniz, ideal süre yaklaşık 1 ila 5 dakikadır.
Kaydın gürültülü bir arka plana sahip olması veya üzerinde müzik çalması önemli değildir — E2A sesi sizin için temizleyecektir.
Arka plan varsayılan olarak demucs (htdemucs) tarafından veya [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator) tarafından kaldırılır
audio.cpp üzerinde `default_voice_separation_engine = 'voice_isolator'` ile `lib/conf.py` içinde (çalışamazsa demucs devralır).

Yerleşik klonlanmış sesler listesi esas olarak İngilizcedir. Resmi olarak başka dillerde seslere ihtiyacınız varsa
listeye eklendi, lütfen bizimle iletişime geçin. İncelemeden sonra bunları ekleyeceğiz.

<a id="fine-tuned-tts-models"></a>
## İnce Ayarlı (fine-tuned) TTS modelleri
<a id="fine-tune-your-own-tts-model"></a>
#### Kendi TTS modelinize ince ayar yapın

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Eğitim verilerinin gürültüsünü giderme

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### İnce Ayarlı TTS Modelleri Koleksiyonu

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Özel bir XTTSv2 modeli için sesin referans ses klibi zorunludur:

## Kendi Ebook2Audiobook özelleştirmeniz
İstediğiniz ayarları eklemek veya kaldırmak için libs/conf.py dosyasını değiştirmekte özgürsünüz. Bunu yapmayı planlıyorsanız, sadece
orijinal conf.py dosyasının bir kopyasını alın, böylece her ebook2audiobook güncellemesinde değiştirilmiş conf.py dosyanızı yedekleyip
orijinalini geri koyabilirsiniz. Aynı süreci models.py için de planlamalısınız. Kendi özel modelinizi
resmi bir ince ayarlı ebook2audiobook modeli yapmak isterseniz, lütfen bizimle iletişime geçin, onu ön ayar listesine ekleyelim.

<a id="reverting-to-older-versions"></a>
## Eski Sürümlere Dönme
Sürümler burada bulunabilir -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Yaygın Sorunlar:
- NVIDIA/ROCm/XPU/MPS GPU'm algılanmıyor mu?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU yavaştır (sunucu smp CPU'sunda daha iyi), GPU ise neredeyse gerçek zamanlı dönüştürme yapabilir.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Ancak zero-shot ses klonlaması yoktur ve sesler Siri kalitesindedir, ama cpu'da çok daha hızlıdır).
- "Bağımlılık sorunları yaşıyorum" - Sadece Docker'ı kullanın, tamamen bağımsızdır ve headless modu vardır,
   daha fazla bilgi için docker run komutunun sonuna `--help` parametresini ekleyin.
- "Kesik ses sorunu yaşıyorum!" - LÜTFEN BUNUNLA İLGİLİ BİR ISSUE AÇIN,
   her dili konuşmuyoruz ve cümle bölme mantığını ince ayarlamak için kullanıcıların tavsiyesine ihtiyacımız var.😊
- "Bu ebook2audiobook klasörünün yolu çok uzun" veya piper `Error processing file '.../phontab'` ile mi duruyor?
   Piper, espeak-ng verilerini `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br> konumundan okur
   (Windows'ta `python_env\Lib\site-packages\piper\espeak-ng-data`) ve 159 bayttan (Windows'ta 229) sonra açılamaz,<br>
   Bu nedenle klasör yolunun kendisi Linux/MacOS'ta en fazla 98 karakter, Windows'ta 179 karakter olmalıdır (ASCII olmayan bir karakter 2 ila 4 karakter olarak sayılır).<br>
   Başlatma komut dosyaları, herhangi bir şey yüklemeden önce her başlatmada bunu kontrol eder ve daha uzun bir klasörde, yüklü bir klasörde de durur.<br>
   Klasörü daha kısa bir yola taşıyın, `python_env` ve modeller de onunla birlikte taşınır (pip / pipx / Nix: ardından `E2A_HOME` öğesini yeni yoluna ayarlayın).

## ***** YOL HARİTASI *****
- Tüm Özellikler kamuya açık Katkılara açık ⭐
- Modelleri geliştirmemize yardımcı olmak için desteklenen dillerden herhangi birini konuşan kişilerden gelen her türlü yardım ⭐
- [x] Dönüştürmeyi başlatmadan önce Blokları/Bölümleri önizleme
- [x] Cerrahi metin değişikliği için dönüştürülen cümleye göre düzenleme
- [x] Müzik tanıtımları, aralıkları ve sonları oluşturun; aralıkları ve sonları düzenleyin
- [x] Ses, duraklama, kesinti ve daha fazla değişiklik için SML etiketi entegrasyonu
- [x] Farklı dillerde -h -help parametre bilgisi
- [x] PDF / JPG / BMP / PNG / TIFF için OCR taraması
- [x] Notebooklar Klasörü [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Çince metin bölmenin kelimeleri bölmemesini sağlamak ve duraklama zamanlamasını iyileştirmek [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker oluşturma
- [x] Podman beste
- [x] Kaggle Defter
- [x] Google Colab Not Defteri
- [x] Audiobookshelf entegrasyonu
- [x] E-kitap Çeviri seçeneği
- [x] Çıktı biçimi seçenekleri
- [x] Çoklu işlemeyle dönüştürme
- [x] Toplu e-kitap klasörü dönüştürme
- [x] GPU Aygıt algılama
- [x] Ses klonlama yüklemesi için herhangi bir arka plan referans sesini gürültüden arındırın
- [x] Özel ince ayarlı model yükleme

#### Kullanıcı İstekleri
- [ ] En azından xttsv2, fairseq, vits, piper için Avrupa Portekizcesi dil modeli ekleme (yardım memnuniyetle karşılanır)
- [ ] En azından xttsv2, fairseq, vits, piper için Sindhi dil modeli ekleme (yardım memnuniyetle karşılanır)

#### TTS motorları
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Ses / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Balık - konuşma/ Balık Sesi (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Ses TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), ağırlık CC BY-NC 4.0 (yalnızca ticari olmayan kullanım)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Geveze (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Dizin - tts/ Dizin TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Konfüçyüs4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Noktalar TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Saksağan TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Yosun TTS Yerel / nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Cep TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium Fononu (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Süpertonik (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Kaplumbağa (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kabuk (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (audio.cpp üzerinde KittenTTS Mini) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme Çevirisi
- [x] Arapça (ara)
- [x] Çince (zho)
- [x] İngilizce (ENG)
- [x] İspanyolca (spa)
- [x] Fransızca (fra)
- [x] Almanca (deu)
- [x] İtalyanca (ita)
- [x] Portekizce (por)
- [x] Lehçe (pol)
- [x] Türkçe (tur)
- [x] Rusça (Rusça)
- [x] Felemenkçe (Nld)
- [x] Çekçe (ces)
- [x] Japonca (jpn)
- [x] Hintçe (hin)
- [x] Bengalce (ben)
- [x] Macarca (Hun)
- [x] Korece (kor)
- [x] Vietnamca (VIe)
- [x] İsveççe (Swe)
- [x] Farsça (fas)
- [x] Yorubaca (yor)
- [x] Svahili dili (swa)
- [x] Endonezce (ind)
- [x] Slovakça (slk)
- [x] Hırvatça (hrv)

#### 💻 İşletim Sistemi Uyumluluğu
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Desteklenmiyor)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Apple Silicon Mac
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Katkıda Bulunma
Bir sorunu veya çekme isteğini açmadan önce [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Python kodu normalleştirme kurallarını okuyun,
şube ve çekme talebi iş akışı, GUI göstergeleri ve README çevirileri, bir TTS motoru ekleme, test etme.

## Beta testleri için donanım bağışı aranıyor
Geliştirmemizi test etmek için her türlü donanımı kabul ediyoruz, örneğin:
- NVIDIA destek Cuda >= 11.8
- XPU bilgi kartları
- ROCm >=5.7 destekleyen ROCm AMD kartları
- HP Fury G10/G11 veya Dell 7780 I7 veya I9 dizüstü bilgisayar

## Kredi
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Araştırma ve üretimde kendini kanıtlamış, metinden konuşmaya yönelik bir derin öğrenme araç seti.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Hızlı ve yerel sinir ağı tabanlı metinden konuşmaya dönüştürme motoru.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2 için ggml çıkarım kodu.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini için ggml çıkarım kodu.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Ggml ile çalışan, ses modelleri için hepsi bir arada, saf C++ çıkarım motoru.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- MusicGen'in yanı sıra ara geçişlerde kullanılan Google Magenta'nın müzik modeli (ağırlıklar CC BY 4.0).

<a id="special-thanks"></a>
## Özel Teşekkürler
Tüm mali ve koda katkıda bulunanlara, her katkı ve öneri E2A'nın kalitesini artırmaya yardımcı olur.