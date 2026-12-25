<a id="ebook2audiobook"></a>
# 📚 ebook2audiobook (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

Konverter CPU/GPU dari E-Book ke buku audio dengan bab dan metadata<br/>
menggunakan mesin TTS canggih dan banyak lagi.<br/>
Mendukung kloning suara dan 1696 bahasa!
> [!IMPORTANT] 
**Alat ini ditujukan hanya untuk digunakan dengan eBook tanpa DRM yang diperoleh secara legal.** <br>
Penulis tidak bertanggung jawab atas penyalahgunaan perangkat lunak ini atau konsekuensi hukum yang timbul. <br>
Gunakan alat ini secara bertanggung jawab dan sesuai dengan semua hukum yang berlaku.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Terima kasih untuk mendukung pengembang ebook2audiobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Jalankan secara lokal
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge) ](# instructions)
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Jalankan dari jarak jauh
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Antarmuka GUI
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klik untuk melihat gambar GUI Web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demo

**Demo Suara Default Baru**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Demo lainnya</summary>

**Suara ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Suara Hari Hujan**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Suara Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Suara David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Contoh**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Daftar Isi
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
## Fitur
- 🔧 **Mesin TTS yang didukung**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Mengonversi berbagai format file**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Area Teks** untuk langsung mengonversi teks pendek menjadi audio
- 🔍 **Pemindaian OCR** untuk file dengan halaman teks berupa gambar
- 🔊 **Text-to-speech berkualitas tinggi**, dari hampir waktu nyata hingga suara hampir nyata
- 🗣️ **Kloning suara opsional** menggunakan file suara Anda sendiri
- 🌐 **Mendukung 1696 bahasa** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Ramah sumber daya rendah** — berjalan pada **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Format keluaran buku audio**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **Tag SML didukung** — kontrol terperinci atas jeda, hentian, peralihan suara, dan lainnya ([see below](#sml-tags-available))
- 🧩 **Model kustom opsional** menggunakan model latih Anda sendiri (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Model preset yang disetel halus** yang dilatih oleh Tim E2A<br/>
     <i>(Hubungi kami jika Anda memerlukan model yang disetel halus tambahan, atau jika Anda ingin membagikan milik Anda ke daftar preset resmi)</i>


<a id="hardware-requirements"></a>
##  Persyaratan Perangkat Keras
- RAM 2GB min, 8GB direkomendasikan.
- VRAM 1GB min, 4GB direkomendasikan.
- Virtualisasi diaktifkan jika berjalan di windows (hanya Docker).
- CPU, XPU (intel, AMD, ARM )*.
- Cuda, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Mesin TTS modern sangat lambat di CPU, jadi gunakan TTS berkualitas lebih rendah seperti YourTTS, Tacotron2 dll.</i>

<a id="supported-languages"></a>
## Bahasa yang Didukung
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Format eBook yang Didukung
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Hasil terbaik**: `.epub` atau `.mobi` untuk deteksi bab otomatis

<a id="output-and-process-formats"></a>
## Format Keluaran dan proses
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Format proses dapat diubah di lib/conf.py

## Tag SML yang tersedia
- `[break]` — hening (rentang acak **0.3–0.6 sec.**)
- `[pause]` — hening (rentang acak **1.0–1.6 sec.**)
- `[pause:N]` — jeda tetap (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — alihkan suara dari suara default atau suara yang dipilih dari GUI/CLI
- `[emotion:sadness]...[/emotion]` — Hanya Zonos2 dan Zonos3: emosi untuk suatu bagian (bahagia, sedih, jijik, takut, terkejut, marah, lainnya, netral; Zonos3 juga tenang, bingung) atau campuran seperti `[emotion:sadness=0.7,neutral=0.3]`; mesin lain mengabaikannya

**Lihat repo kami yang lain yang didedikasikan untuk menambahkan SML secara otomatis di eBook Anda -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT] 
**Sebelum memposting masalah pemasangan atau bug, cari dengan cermat di TAB masalah yang terbuka dan tertutup<br>
untuk memastikan masalah Anda belum ada.**

Surat Utang
**Format EPUB tidak memiliki struktur standar apa pun seperti apa itu bab, paragraf, kata pengantar, dll.<br>
Jadi Anda harus terlebih dahulu menghapus secara manual teks apa pun yang tidak ingin Anda konversi menjadi audio.**


<a id="instructions"></a>
### Petunjuk
1. **Kloning repositori**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Pasang / Jalankan ebook2audiobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Catatan untuk pengguna MacOS: homebrew dipasang untuk memasang program yang belum ada.</i>
     
   - **Peluncur Mac**  
     Klik dua kali `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     atau
     Klik dua kali `ebook2audiobook.cmd`

     <i>Catatan untuk pengguna Windows: scoop dipasang untuk memasang program yang hilang tanpa hak istimewa administrator.</i>
   
1. **Buka Aplikasi Web**: Klik URL yang disediakan di terminal untuk mengakses aplikasi web dan mengonversi eBook. `http://localhost:7860/`
2. **Untuk Tautan Publik**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (semua OS, hanya sekali diinstal dan dengan python dari folder python_env-nya)

> [!IMPORTANT] 
**Jika skrip dihentikan dan dijalankan lagi, Anda perlu menyegarkan antarmuka GUI gradio Anda<br>
agar halaman web dapat terhubung kembali ke soket koneksi yang baru.**

<a id="pip-install"></a>
### Instal dengan pip / pipx
Cara lain untuk menginstal dan meluncurkan ebook2audiobook, tanpa mengkloning repo: pip menginstal perintah `ebook2audiobook`<br>
(semua OS, Python 3.8+ apa pun). Repo yang dikloning dengan skrip peluncurannya di atas terus berfungsi dengan cara yang sama.

1. **Instal perintah** dari PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   atau dengan uv
   ```bash
   uv tool install ebook2audiobook
   ```
   atau dengan pip
   ```bash
   pip install ebook2audiobook
   ```
   <i>Untuk kode terbaru yang belum dirilis, gunakan `git+https://github.com/DrewThomasson/ebook2audiobook.git` menggantikan `ebook2audiobook`.</i>

2. **Instal/Jalankan ebook2audiobook**, dengan opsi yang sama dengan skrip peluncuran:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Jika perintah tidak ditemukan (folder skrip pip tidak ada di PATH Anda): `python -m ebook2audiobook`

- Saat pertama kali dijalankan, ebook2audiobook akan disalin ke `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` di Windows) dan diinstal di sana<br>
  dengan skrip peluncurannya, persis seperti yang akan dilakukan `./ebook2audiobook.command` atau `ebook2audiobook.cmd`.
- Untuk menggunakan folder lain, atur `E2A_HOME` sebelum memulai pertama kali dan pertahankan pengaturan tersebut untuk memulai berikutnya<br>
  (yaitu `export E2A_HOME=/data/ebook2audiobook` di Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook` lalu terminal baru di Windows).<br>
  Pastikan jalurnya pendek: maksimal 98 karakter di Linux/MacOS, 179 karakter di Windows, lihat [Common Issues](#common-issues).
- Folder itu adalah folder ebook2audiobook biasa: `./ebook2audiobook.command` (`./e2a.sh`) dan `ebook2audiobook.cmd` (`e2a.cmd`) juga berfungsi di dalamnya.
- Jika folder tersebut sudah berisi ebook2audiobook yang dikloning atau diunduh, folder tersebut akan dijalankan apa adanya dan pip tidak akan pernah mengubahnya.
- Jalur relatif yang diberikan ke `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model`, dan `--output_dir`<br>
  dibaca dari folder tempat Anda mengetikkan perintah.
- Tidak perlu menonaktifkan venv atau conda env Anda: ebook2audiobook selalu berjalan di `python_env`-nya sendiri.
- **Docker**: `ebook2audiobook --script_mode build_docker` (opsional dengan `--docker_mode compose` atau `--docker_mode podman`)<br>
  membuat image dari folder tersebut. Jalankan perintah `docker run` / `docker compose` yang dicetaknya dari folder tersebut juga:<br>
  `./ebooks`, `./audiobooks`... mount mereka dan file compose terkait dengannya. Image menggunakan opsi yang sama,<br>
  dengan jalur di dalam kontainer (`/app/...`), lihat [Docker](#docker).
- **Info Terbaru**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook`, atau `pip install -U ebook2audiobook`.<br>
  Saat berikutnya aplikasi dijalankan, file aplikasi akan diperbarui dan `python_env`, model, suara, buku audio, dan apa pun yang Anda tambahkan ke folder akan disimpan.
- **Hapus instalasi**: `pip uninstall`, `pipx uninstall`, atau `uv tool uninstall` hanya menghapus perintah:<br>
  folder dan gigabyte modelnya tetap ada. Hapus instalasi ebook2audiobook dengan perintah itu sendiri terlebih dahulu:
  1. Pindahkan buku audio Anda dari subfolder `audiobooks` folder: semua yang ada di folder akan dihapus.
  2. `ebook2audiobook --uninstall`<br>
     Ini menjalankan uninstaller folder, yang meminta Anda untuk mengonfirmasi, lalu menghapus pintasan, program yang diinstal<br>
     (tercantum di `.installed`) dan konten folder, lalu menghapus folder tersebut.
  3. Jalankan perintah yang terakhir dicetak untuk menghapus `ebook2audiobook` itu sendiri, yang bergantung pada cara Anda menginstalnya:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook`, atau `pip uninstall ebook2audiobook`.
  4. Jika Anda membuat image Docker: `docker rmi athomasson2/ebook2audiobook:<tag>` dan `docker volume rm e2a_venvs`<br>
     (dengan Podman: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` dan `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Penggunaan Dasar
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (semua OS)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Jalur ke file eBook Anda
  - **[--voice]**: Jalur file kloning suara (opsional)
  - **[--language]**: Kode bahasa dalam ISO-639-3 (yaitu: ita untuk Italia, eng untuk Inggris, deu untuk Jerman...).<br>
    Bahasa default adalah eng dan --language bersifat opsional untuk bahasa default yang diatur di ./lib/lang.py.<br>
    Kode ISO-639-1 2 huruf juga didukung.


<a id="example-of-custom-model-zip-upload"></a>
###  Contoh Unggah Model Kustom dalam Zip
  (harus berupa file .zip yang berisi file model wajib. Contoh untuk XTTSv2: config.json, model.pth, vocab.json, dan ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Catatan: ref.wav dari model kustom Anda selalu menjadi suara yang dipilih untuk konversi</i>
     
- **<custom_model_path>**: Jalur ke file `model_name.zip`,
      yang harus berisi (sesuai mesin tts) semua file wajib<br>
      (lihat ./lib/models.py).

### Panduan Lengkap dengan Daftar Semua Parameter yang Dapat Digunakan
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (semua OS)
     ```bash
     ebook2audiobook --help
     ```
   - **Atau untuk semua OS**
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

CATATAN: dalam mode gradio/gui, untuk membatalkan konversi yang sedang berjalan, cukup klik [X] dari komponen unggah eBook.
TIPS: jika perlu jeda lebih lama, tambahkan '[pause:3]' untuk 3 dtk. dll.

<a id="docker"></a>
### Docker
1. **Kloning repositori**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Bangun kontainer**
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
4. **Jalankan kontainer:**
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
- CATATAN: MPS tidak tersedia di Docker sehingga CPU harus digunakan
- CATATAN: volume bernama `e2a_venvs` menyimpan mesin TTS yang diinstal di venv-nya sendiri (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, dll.)
  di antara setiap kali kontainer dijalankan, sehingga tidak dipasang ulang setiap kali. Untuk meresetnya: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Alat
Alat mandiri yang dijalankan dengan Python milik e2a sendiri (`python_env`, dibuat saat e2a pertama kali dijalankan).

<a id="preload-models"></a>
### Pramuat model untuk instalasi offline: `tools/preload_models.py`
Mengunduh semua model yang digunakan e2a (mesin TTS dan hasil fine-tune-nya, konversi suara, stanza, pyannote, demucs,
voice isolator, musik interlude, paket argos-translate, data tesseract, jieba, dan suara) ke dalam satu folder yang disusun
persis seperti `./models`, misalnya flashdisk USB. Di mesin offline, salin folder tersebut ke `./models` milik e2a
dan folder `voices` yang ditulis di sebelahnya ke `./voices` milik e2a.
Setiap tugas yang selesai dicatat di `<models_dir>/.e2a_downloads.json`: menjalankan ulang akan melewati yang sudah selesai dan memulai
ulang yang terputus (ctrl-c, crash, flashdisk dicabut) setelah menghapus file parsialnya.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` menampilkan daftar tugas dan statusnya (selesai, terputus, tertunda) tanpa mengunduh apa pun.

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
### Terjemahkan ebook di luar e2a: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Menerjemahkan file EPUB/AZW3, seluruh folder (`-r` untuk subfoldernya) atau daftar path (`@list.txt`)
menjadi ebook terjemahan, secara offline, dengan plugin calibre Argos Translate yang disertakan di
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Terpisah dari konversi audiobook: alat ini hanya menulis ebook.
Alat ini memerlukan calibre (sudah diwajibkan oleh e2a) dan berjalan di `python_env` serta paket argos-translate milik e2a:
pasangan bahasa yang sudah digunakan e2a tidak diunduh lagi, pasangan yang belum ada diunduh saat pertama kali digunakan.
Plugin dipasang saat pertama kali digunakan ke profil calibre milik e2a sendiri (`./run`), calibre Anda tidak diubah.
`--to fra,ara,spa` menerjemahkan ke beberapa bahasa sekaligus, satu ebook per bahasa, dan `--to all` ke setiap
bahasa yang dapat dicapai dari sumber (`--from`, jika tidak, bahasa masing-masing buku; dengan `--no_download` hanya pasangan bahasa yang terpasang).
`--list --from eng` menampilkan bahasa-bahasa tujuan terjemahan dari bahasa Inggris (terpasang, dapat diunduh, atau melalui bahasa Inggris untuk
sumber lain).
Format lain yang dibaca `ebook-convert` milik calibre (PDF, DOCX, MOBI, TXT, ...) dikonversi ke EPUB sekali, sebelum
bahasa pertama, lalu diterjemahkan sebagai EPUB: `--from` diperlukan jika file tidak menyertakan bahasa, seperti yang sering terjadi pada PDF dan TXT.
Tanpa `-o` atau `--output_dir`, setiap terjemahan disimpan di sebelah bukunya sebagai `<name>.<lang>.<ext>`,
dan buku yang terjemahannya sudah ada akan dilewati (`--overwrite` untuk menerjemahkannya lagi).
Peluncur di folder `tools/` menjalankan `tools/translate_ebook/translate_ebook.py` dengan `python_env`, tidak ada yang perlu diaktifkan,
dari folder mana pun (path relatif dihitung dari lokasi peluncuran):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Atau langsung dengan Python dari `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Jika dijalankan dengan Python lain,
     skrip akan menjalankan ulang dirinya dengan Python dari `python_env`.
   - **Docker**: jalankan di dalam kontainer e2a, misalnya `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     dengan path sebagaimana terlihat dari kontainer.
   - **Kecepatan**: argostranslate berjalan dengan pengaturan bawaannya sendiri (CTranslate2 memilih jumlah thread dan jenis komputasi tercepat,
     int8 di CPU), bukan dengan 1 thread float32 milik e2a. Atur `ARGOS_INTRA_THREADS` atau `ARGOS_COMPUTE_TYPE` untuk menimpanya.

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
### Periksa apakah ada halusinasi dalam buku audio: `tools/check_audiobook_hallucinations.py`
Mencantumkan kalimat-kalimat dari buku audio e2a yang sudah selesai yang tidak mengucapkan teksnya: gumaman, kata atau frasa yang diucapkan dua kali
atau terlewatkan, bergumam sebelum atau sesudah teks, kalimat yang terlalu panjang atau terlalu pendek untuk teksnya (XTTS dan
mesin autoregresif melakukannya sesekali). Hanya laporan: buku audio tidak diubah, Anda memutuskan apa yang harus dikerjakan ulang.
Perangkat ini membaca `.vtt` e2a yang tertulis di samping setiap buku audio (satu isyarat per kalimat), mentranskripsikan setiap kalimat dengan
`facebook/mms-1b-all` (1162 bahasa, sekitar 4 GB, diunduh ke `./models/tts` saat pertama kali digunakan) dan membandingkan
huruf dari kedua teks, diromankan, sehingga semua jenis tulisan dapat digunakan. Batasnya berasal dari buku itu sendiri (median dari semua
kalimat), nama, atau teks yang sulit akan meningkatkan tingkatnya untuk seluruh buku, sedangkan halusinasi akan menonjol.
Kalimat yang kurang dari 10 huruf dan yang masih berisi angka hanya diperiksa panjangnya, begitu juga dengan bahasa yang tidak diketahui MMS.
Kata yang terlewat sebanyak 5 huruf atau lebih terdeteksi (semua 19 kalimat XTTS dibaca dengan satu kata terlewat), sekali dalam rentang waktu singkat
dari audio di sekitarnya mengonfirmasi bahwa kata tersebut tidak ada: pengenal melewatkan kata di awal atau di akhir kalimat panjang
yang didengarnya sendiri. Kata yang hilang berisi 3 atau 4 huruf biasanya bukan: pengenal suara juga melewatkan kata-kata pendek dalam audio yang bagus.
Setiap kalimat yang ditandai dicetak segera setelah ditemukan, semuanya dicetak lagi dalam tabel di bagian akhir, menurut blok dan
nomor kalimat seperti yang dinomori oleh e2a (dari 0). Setiap kalimat dengan masalahnya, teksnya, apa yang terdengar sebagai gantinya, dan
ukurannya disimpan di `<audiobook>.hallucinations.json`. Saat berjalan, sebuah kalimat dinilai berdasarkan kalimat-kalimat sebelumnya
Ini, tabel pada seluruh buku: kalimat yang dicetak lebih awal dapat dihapus di bagian akhir, baris di bawah tabel menyatakan demikian. Angka-angka berasal dari `.vtt` (e2a menamai setiap isyarat `block <n> sentence <n>`); dalam buku audio yang dibuat sebelumnya,
blok-blok dihitung dari bab-babnya, setelah blok dihilangkan dari konversi.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Folder memeriksa setiap buku audio di dalamnya yang memiliki `.vtt` (semua bagian dari buku audio yang terpisah).
   - `--language` diperlukan untuk buku yang diterjemahkan: tag bahasanya menyimpan bahasa ebook.
   - **Perangkat**: `--device` mengambil nama e2a, `cpu`, `cuda`, `rocm`, `xpu`, `mps`, atau `jetson` (presisi setengah pada
     GPU tetapi MPS). Secara default, ini adalah perangkat yang digunakan untuk menginstal e2a, dan cpu ketika perangkat tersebut tidak dapat digunakan.
   - **Kecepatan**: Audio berdurasi 7,6 menit membutuhkan waktu 2,3 hingga 5,4 menit pada 4 core CPU, GPU adalah solusi untuk seluruh buku.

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
## Suara Kloning
Anda dapat mengunggah audio suara apa pun dalam format audio yang didukung, durasi ideal adalah sekitar 1 hingga 5 mn.
Tidak masalah jika rekaman memiliki latar belakang berisik atau musik yang diputar di atasnya — E2A akan membersihkan suara untuk Anda.
Latar belakang dihapus oleh demucs (htdemucs) secara default, atau oleh [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
pada audio.cpp dengan `default_voice_separation_engine = 'voice_isolator'` di `lib/conf.py` (demucs mengambil alih jika tidak dapat dijalankan).

Daftar suara kloning bawaan terutama dalam bahasa Inggris. Jika Anda membutuhkan suara dalam bahasa lain untuk secara resmi
ditambahkan ke daftar, silakan hubungi kami dan kami akan menambahkannya setelah ditinjau.

<a id="fine-tuned-tts-models"></a>
## Model TTS yang Disetel Halus (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Selaraskan model tts Anda sendiri

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Menghilangkan derau dari data pelatihan

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Koleksi Model TTS yang Disetel Halus

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Untuk model kustom XTTSv2, klip audio referensi dari suara referensi wajib ada:

## Kustomisasi Ebook2Audiobook Anda sendiri
Anda bebas memodifikasi libs/conf.py untuk menambah atau menghapus pengaturan yang Anda inginkan. Jika Anda berencana melakukannya, cukup buat
salinan conf.py asli sehingga pada setiap pembaruan ebook2audiobook Anda akan mencadangkan conf.py yang dimodifikasi dan mengembalikan
yang asli. Anda harus merencanakan proses yang sama untuk models.py. Jika Anda ingin menjadikan model kustom Anda sendiri
sebagai model ebook2audiobook resmi yang disetel halus, silakan hubungi kami dan kami akan menambahkannya ke daftar preset.

<a id="reverting-to-older-versions"></a>
## Kembali ke Versi Lama
Rilis dapat ditemukan -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Masalah Umum:
- GPU NVIDIA/ROCm/XPU/MPS saya tidak terdeteksi?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU lambat (lebih baik di CPU smp server) sementara GPU dapat melakukan konversi hampir waktu nyata.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Namun ia tidak memiliki kloning suara zero-shot, dan merupakan suara berkualitas Siri, tetapi jauh lebih cepat di cpu).
- "Saya mengalami masalah dependensi" - Cukup gunakan docker, sepenuhnya mandiri dan memiliki mode headless,
   tambahkan parameter `--help` di akhir perintah docker run untuk informasi lebih lanjut.
- "Saya mendapat masalah audio terpotong!" - HARAP BUAT ISSUE TENTANG INI,
   kami tidak berbicara setiap bahasa dan memerlukan saran dari pengguna untuk menyetel halus logika pemisahan kalimat.😊
- "Jalur folder ebook2audiobook ini terlalu panjang", atau piper berhenti dengan `Error processing file '.../phontab'`?
   Piper membaca data espeak-ng-nya dari `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` di Windows) dan tidak dapat membukanya melebihi 159 byte (229 di Windows),<br>
   jadi jalur folder itu sendiri harus berisi paling banyak 98 karakter di Linux/MacOS, 179 karakter di Windows (karakter non-ASCII dihitung 2 hingga 4).<br>
   Skrip peluncuran memeriksanya setiap kali memulai, sebelum menginstal apa pun, dan berhenti di folder yang lebih panjang, juga folder yang sudah diinstal.<br>
   Pindahkan folder ke jalur yang lebih pendek, `python_env` dan modelnya akan ikut berpindah (pip / pipx / Nix: lalu atur `E2A_HOME` ke jalur barunya).

## ***** PETA JALAN *****
- Semua Fitur terbuka untuk Kontribusi publik ⭐
- Bantuan apa pun dari orang yang berbicara salah satu bahasa yang didukung untuk membantu kami meningkatkan model ⭐
- [x] Pratinjau Blok/Bab sebelum memulai konversi
- [x] Edit per kalimat yang dikonversi untuk perubahan teks yang presisi
- [x] Hasilkan intro, selingan, dan akhiran musik; edit selingan dan akhiran
- [x] Integrasi tag SML untuk suara, jeda, hentian, dan lebih banyak perubahan
- [x] Info parameter -h -help dalam berbagai bahasa
- [x] Pemindaian OCR untuk PDF / JPG / BMP / PNG / TIFF
- [x] Folder Notebook [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Membuat pemisahan teks Tiongkok tidak memisahkan kata dan meningkatkan pengaturan waktu jeda [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker menyusun
- [x] Komposisi podman
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrasi Audiobookshelf
- [x] Opsi Terjemahan eBook
- [x] Pilihan format keluaran
- [x] Konversi multiproses
- [x] Konversi folder eBook batch
- [x] Deteksi Perangkat GPU
- [x] Denoise audio referensi latar belakang apa pun untuk unggahan kloning suara
- [x] Unggahan model fine - tuned kustom

#### Permintaan Pengguna
- [ ] Menambahkan model bahasa Portugis Eropa setidaknya untuk xttsv2, fairseq, vits, piper (bantuan dipersilakan)
- [ ] Menambahkan model bahasa Sindhi setidaknya untuk xttsv2, fairseq, vits, piper (bantuan dipersilakan)

#### Mesin tts
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Suara Ikan/Audio Ikan (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Higgs Audio tts (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5 - tts (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3 - tts (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), bobot CC BY-NC 4.0 (hanya untuk penggunaan nonkomersial)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral tts (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Banyak Bicara (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Indeks - tts/ Indeks tts2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Angin tts (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucius4 tts (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Dots tts (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro - tts (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie tts (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss tts Lokal / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Tts Saku (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Fonon Gradium (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonik (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori tts (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Kura - kura (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kulit kayu (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus - tts (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark - tts (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini di audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Terjemahan Readme
- [x] Arab (ara)
- [x] Bahasa Mandarin (zho)
- [x] Bahasa Inggris (Eng)
- [x] Spanyol (spa)
- [x] Prancis (fra)
- [x] Jerman (deu)
- [x] Italia (ita)
- [x] Portugis (por)
- [x] Polandia (pol)
- [x] Turki (tur)
- [x] Rusia (rus)
- [x] Belanda (nld)
- [x] Ceko (ces)
- [x] Jepang (jpn)
- [x] Hindi (hin)
- [x] Benggali (ben)
- [x] Hungaria (hun)
- [x] Korea (kor)
- [x] Vietnam (vie)
- [x] Swedia (swe)
- [x] Persia (fas)
- [x] Yoruba (tahun)
- [x] Swahili (swa)
- [x] Bahasa Indonesia (ind)
- [x] Slowakia (slk)
- [x] Kroasia (hrv)

#### Kompatibilitas 💻 OS
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Tidak didukung)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Kontribusi
Sebelum membuka masalah atau pull request, baca [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Aturan normalisasi kode Python,
cabang dan tarik alur kerja permintaan, legenda GUI dan terjemahan Readme, menambahkan mesin tts, pengujian.

## Donasi perangkat keras untuk uji beta dicari
Kami menerima segala jenis perangkat keras untuk menguji pengembangan kami seperti:
- Nvidia penunjang cuda >= 11,8
- Kartu intel XPU
- Kartu AMD ROCm mendukung ROCm >=5,7
- Laptop HP Fury G10/G11 atau Dell 7780 I7 atau I9

## Kredit
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Toolkit pembelajaran mendalam untuk Teks-ke-Ucapan, yang telah teruji dalam penelitian dan produksi.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Mesin teks-ke-ucapan neural yang cepat dan lokal.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- kode inferensi ggml untuk Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- kode inferensi ggml untuk Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Mesin inferensi C++ murni all - in - one untuk model audio, didukung oleh ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Model musik Google Magenta, digunakan untuk interlude selain MusicGen (bobot CC BY 4.0).

<a id="special-thanks"></a>
## Terima Kasih Khusus
Kepada semua kontributor keuangan dan kode, setiap kontribusi dan saran membantu meningkatkan kualitas E2A.