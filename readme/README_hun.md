<a id="ebook2audiobook"></a>
# 📚 E-könyvből hangoskönyv (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

CPU/GPU átalakító e-könyvből hangoskönyvvé fejezetekkel és metaadatokkal<br/>
fejlett TTS-motorok használatával és még sok mással.<br/>
Támogatja a hangklónozást és az 1696 nyelvet!
> FONTOS
**Ez az eszköz kizárólag DRM-mentes, legálisan beszerzett e-könyvekhez használható.** <br>
A szerzők nem felelősek a szoftver bárminemű visszaéléséért, sem az ebből eredő jogi következményekért. <br>
Használd ezt az eszközt felelősségteljesen, az összes vonatkozó törvénnyel összhangban.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Köszönjük, hogy támogatja az ebook2audiobook fejlesztőket!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Futtatás helyileg
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)UTASÍTÁSOK
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Futtatás távolról
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Grafikus felület (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Kattints a webes GUI képeinek megtekintéséhez</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demók

**Az új alapértelmezett hang demója**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>További demók</summary>

**ASMR hang** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Esős napi hang**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett hang**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough hang** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Példa**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Tartalomjegyzék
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
## Funkciók
- 🔧 **Támogatott szövegfelolvasó motorok**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Több fájlformátum átalakítása**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 **Szövegmező** rövid szöveg közvetlen hanggá alakításához
- 🔍 **OCR-beolvasás** képként megjelenő szöveges oldalakat tartalmazó fájlokhoz
- 🔊 **Kiváló minőségű szövegfelolvasás**, a közel valós időtől a szinte valós hangig
- 🗣️ **Opcionális hangklónozás** a saját hangfájlod használatával
- 🌐 **1696 nyelvet támogat** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Erőforrás-barát** — fut **2 GB RAM / 1 GB VRAM (minimum)** mellett
- 🎵 **Hangoskönyv kimeneti formátumok**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🧠 **SML címkék támogatása** — szünetek, megállások, hangváltás és egyebek finom vezérlése () [see below](#sml-tags-available)
- 🧩 **Opcionális egyéni modell** a saját betanított modelled használatával (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Finomhangolt előbeállított modellek**, amelyeket az E2A csapata tanított be <br/>
     (Lépj kapcsolatba velünk, ha további finomhangolt modellekre van szükséged, vagy ha meg szeretnéd osztani a sajátjaidat a hivatalos előbeállítások listáján) <i> </i>


<a id="hardware-requirements"></a>
##  Hardverkövetelmények
- 2 GB RAM min., 8 GB ajánlott.
- 1 GB VRAM min., 4 GB ajánlott.
- Engedélyezett virtualizáció, ha Windowson fut (csak Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- Cuda, ROCm, JETSON
- MPS (Apple Silicon CPU)

*<i> A modern TTS-motorok nagyon lassúak CPU-n, ezért használj alacsonyabb minőségű TTS-t, mint a YourTTS, Tacotron2 stb.</i>

<a id="supported-languages"></a>
## Támogatott nyelvek
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Támogatott e-könyv formátumok
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Legjobb eredmények**: `.epub` vagy `.mobi` az automatikus fejezetfelismeréshez

<a id="output-and-process-formats"></a>
## Kimeneti és feldolgozási formátumok
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- A feldolgozási formátum a lib/conf.py fájlban módosítható

## Elérhető SML címkék
- `[break]` — csend (véletlenszerű tartomány **0.3–0.6 sec.**)
- `[pause]` — csend (véletlenszerű tartomány **1.0–1.6 sec.**)
- `[pause:N]` — fix szünet (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — hangváltás az alapértelmezett vagy a GUI/CLI-ben kiválasztott hangról
- `[emotion:sadness]...[/emotion]` – Csak a Zonos2 és a Zonos3 esetében: egy szövegrész érzelmi töltete (öröm, szomorúság, undor, félelem, meglepetés, harag, egyéb, semleges; a Zonos3 esetében nyugalom, zavarodottság is) vagy egy keverék, például `[emotion:sadness=0.7,neutral=0.3]`; a többi motor figyelmen kívül hagyja ezt

**Nézd meg másik repónkat, amely az SML automatikus hozzáadásának szentelt az e-könyvedhez -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> FONTOS
**Mielőtt telepítési vagy hibajegyet nyitnál, gondosan keress rá a nyitott és lezárt jegyek fülön<br>
hogy biztos legyél benne, hogy a problémád még nem létezik.**

Megjegyzés
**Az EPUB formátum nem rendelkezik semmilyen szabványos struktúrával arra nézve, hogy mi a fejezet, bekezdés, előszó stb.<br>
Ezért először manuálisan el kell távolítanod minden olyan szöveget, amelyet nem szeretnél hanggá alakítani.**


<a id="instructions"></a>
### Útmutató
1. **A tároló klónozása**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Telepítsd / Futtasd az ebook2audiobookot**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Megjegyzés MacOS-felhasználóknak: a hiányzó programok telepítéséhez a homebrew települ.</i>
     
   - **Mac indító**  
     Kattints duplán a `Mac Ebook2Audiobook Launcher.command` fájlra


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     vagy
     Kattintson duplán az `ebook2audiobook.cmd` fájlra

     <i>Megjegyzés Windows-felhasználóknak: a scoop telepítésre kerül a hiányzó programok rendszergazdai jogosultságok nélküli telepítéséhez.</i>
   
1. **Nyisd meg a webalkalmazást**: Kattints a terminálban megadott URL-re a webalkalmazás eléréséhez és az e-könyvek átalakításához. `http://localhost:7860/`
2. **Nyilvános linkhez**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (minden operációs rendszer, csak egyszer telepítve és a python_env mappájában található Pythonnal)

> FONTOS
**Ha a szkriptet leállítják és újra futtatják, frissítened kell a Gradio GUI felületedet<br>
hogy a weboldal újra tudjon csatlakozni az új kapcsolati sockethez.**

<a id="pip-install"></a>
### Telepítés pip / pipx segítségével
Az ebook2audiobook telepítésének és indításának másik módja az adattár klónozása nélkül: a pip telepíti a `ebook2audiobook` parancsot<br>
(minden operációs rendszer, bármilyen Python 3.8 vagy újabb verzió). A klónozott adattár a fenti indítási szkriptekkel továbbra is ugyanúgy működik.

1. **Telepítse a parancsot** a PyPI-ből
   ```bash
   pipx install ebook2audiobook
   ```
   vagy UV-vel
   ```bash
   uv tool install ebook2audiobook
   ```
   vagy maggal
   ```bash
   pip install ebook2audiobook
   ```
   <i>A még nem kiadott legújabb kód esetében használja a következőt: `git+https://github.com/DrewThomasson/ebook2audiobook.git` a következő helyett: `ebook2audiobook`.</i>

2. **Telepítse/futtassa az ebook2audiobook eszközt** az indítóparancsfájlokkal megegyező beállításokkal:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Ha a parancs nem található (a pip parancsfájlok mappája nincs a PATH változóban): `python -m ebook2audiobook`

- Az első indításkor az ebook2audiobook alkalmazást a rendszer a(z) `~/ebook2audiobook` mappába másolja (Windows rendszeren a(z) `%USERPROFILE%\ebook2audiobook` mappába), és ott telepíti<br>
  az indítási parancsfájljával, pontosan úgy, ahogy a(z) `./ebook2audiobook.command` vagy a(z) `ebook2audiobook.cmd` tenné.
- Másik mappa használatához állítsa be a(z) `E2A_HOME` értéket az első indítás előtt, és hagyja beállítva a következő indításokhoz<br>
  (azaz `export E2A_HOME=/data/ebook2audiobook` Linuxon/MacOS-on, `setx E2A_HOME D:\ebook2audiobook`, majd egy új terminál Windowson).<br>
  Legyen rövid az elérési útja: legfeljebb 98 karakter Linux/MacOS rendszeren, 179 karakter Windows rendszeren, lásd: [Common Issues](#common-issues).
- Ez egy szokásos ebook2audiobook mappa: a(z) `./ebook2audiobook.command` (`./e2a.sh`) és a(z) `ebook2audiobook.cmd` (`e2a.cmd`) is működik benne.
- Ha ebben a mappában már van egy klónozott vagy letöltött ebook2audiobook, akkor az változatlanul elindul, és a pip soha nem módosítja.
- A(z) `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` és `--output_dir`<br> számára megadott relatív elérési utak
  abból a mappából kerülnek beolvasásra, ahová a parancsot beírja.
- Nem kell kikapcsolnia a venv-et vagy a conda env-et: az ebook2audiobook mindig a saját `python_env`-jában fut.
- **Docker**: `ebook2audiobook --script_mode build_docker` (opcionálisan `--docker_mode compose` vagy `--docker_mode podman`)<br>
  létrehozza a lemezképet ebből a mappából. Futtassa az `docker run` / `docker compose` parancsokat, amelyeket szintén ebből a mappából ír ki:<br>
  a `./ebooks`, `./audiobooks`... csatolásaik és a compose-fájlok ehhez viszonyítva értendők. A kép ugyanazokat az opciókat veszi fel,<br>
  a konténeren belüli útvonalakkal (`/app/...`), lásd: [Docker](#docker).
- **Frissítés**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` vagy `pip install -U ebook2audiobook`.<br>
  A következő indításkor frissülnek az alkalmazásfájlok, és megmaradnak a következők: `python_env`, modellek, hangok, hangoskönyvek és minden, amit a mappához adott.
- **Eltávolítás**: A(z) `pip uninstall`, `pipx uninstall` vagy `uv tool uninstall` önmagában csak a parancsot távolítja el:<br>
  a mappa és a benne lévő gigabájtnyi modell megmarad. Először távolítsa el az ebook2audiobook programot magával a paranccsal:
  1. Helyezze át a hangoskönyveket a mappa `audiobooks` almappájából: a mappa teljes tartalma törlődik.
  2. `ebook2audiobook --uninstall`<br>
     Elindítja a mappa eltávolítóját, amely kéri a megerősítést, majd eltávolítja a parancsikonokat és az általa telepített programokat<br>
     (a(z) `.installed` alatt felsorolva) és a mappa tartalmát, majd törli a mappát.
  3. Futtassa azt a parancsot, amelyet utoljára ír ki, hogy eltávolítsa magát a(z) `ebook2audiobook` programot. Ez attól függ, hogyan telepítette:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` vagy `pip uninstall ebook2audiobook`.
  4. Ha Docker-képeket hozott létre: `docker rmi athomasson2/ebook2audiobook:<tag>` és `docker volume rm e2a_venvs`<br>
     (Podman használatával: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` és `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Alapvető használat
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx telepítése** (minden operációs rendszer)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Az e-könyv fájlod elérési útja
  - **[--voice]**: A hangklónozó fájl elérési útja (opcionális)
  - **[--language]**: Nyelvkód ISO-639-3 formátumban (pl.: ita olaszhoz, eng angolhoz, deu némethez...).<br>
    Az alapértelmezett nyelv az eng, és a --language opcionális a ./lib/lang.py fájlban beállított alapértelmezett nyelvhez.<br>
    A kétbetűs ISO-639-1 kódok is támogatottak.


<a id="example-of-custom-model-zip-upload"></a>
###  Példa egyéni modell zip-feltöltésére
  (a kötelező modellfájlokat tartalmazó .zip fájlnak kell lennie. Példa XTTSv2-höz: config.json, model.pth, vocab.json és ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Megjegyzés: az egyéni modell ref.wav fájlja mindig az átalakításhoz kiválasztott hang</i>
     
- **<custom_model_path>**: A `model_name.zip` fájl elérési útja,
      amelynek (a TTS-motortól függően) tartalmaznia kell az összes kötelező fájlt<br>
      (lásd ./lib/models.py).

### Részletes útmutató az összes használható paraméter listájával
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx telepítése** (minden operációs rendszer)
     ```bash
     ebook2audiobook --help
     ```
   - **Vagy minden operációs rendszeren**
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

MEGJEGYZÉS: gradio/gui módban a folyamatban lévő átalakítás megszakításához egyszerűen kattints az e-könyv feltöltési komponens [X] gombjára.
TIPP: ha kicsit több szünet szükséges, adj hozzá '[pause:3]'-at 3 mp-hez stb.

<a id="docker"></a>
### Docker
1. **A tároló klónozása**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **A konténer felépítése**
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
4. **A konténer futtatása:**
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
- MEGJEGYZÉS: az MPS nem érhető el a Dockerben, ezért CPU-t kell használni
- MEGJEGYZÉS: A(z) `e2a_venvs` nevű kötet a TTS-motorokat a saját virtuális környezetükben tartja (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS stb.)
  a konténer futtatásai között, így nem kell minden alkalommal újratelepíteni őket. Visszaállításukhoz: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Eszközök
Önálló eszközök, amelyek az e2a saját Pythonjával futnak (`python_env`, az e2a első indításakor jön létre).

<a id="preload-models"></a>
### Modellek előzetes letöltése offline telepítéshez: `tools/preload_models.py`
Letölti az e2a által használt összes modellt (TTS-motorok és finomhangolt változataik, hangkonverzió, stanza, pyannote, demucs,
hangszigetelő, zenei közjátékok, argos-translate csomagok, tesseract adatok, jieba és a hangok) egyetlen, elrendezett mappába
pontosan olyan, mint a `./models` mappáé, pl. egy USB-kulcson. Az offline gépen másolja ezt a mappát az e2a `./models` mappájába,
a mellé írt `voices` mappát pedig az e2a `./voices` mappájába.
Minden befejezett feladat rögzítésre kerül a `<models_dir>/.e2a_downloads.json` fájlban: az újrafuttatás kihagyja a kész feladatokat, és újraindítja
a megszakítottakat (ctrl-c, összeomlás, kihúzott kulcs), miután törölte azok részleges fájljait.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - A `--dry_run` letöltés nélkül listázza a feladatokat és állapotukat (kész, megszakítva, függőben).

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
### E-könyvek fordítása az e2a-n kívül: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Lefordítja az EPUB/AZW3 fájlokat, egy teljes mappát (`-r` az almappáihoz) vagy egy útvonallistát (`@list.txt`)
lefordított e-könyvekké, offline, a következő helyen mellékelt Argos Translate calibre bővítménnyel:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Független a hangoskönyv-átalakítástól: csak e-könyveket ír.
calibre szükséges hozzá (amit az e2a már igényel), és az e2a `python_env` környezetén és argos-translate csomagjain fut:
az e2a által már használt nyelvpár nem töltődik le újra, a hiányzó az első használatkor töltődik le.
A bővítmény az első használatkor az e2a saját calibre profiljába (`./run`) települ, az Ön calibre-je érintetlen marad.
A `--to fra,ara,spa` egyszerre több nyelvre fordít, nyelvenként egy e-könyvet, a `--to all` pedig minden olyan
nyelvre, amelyet a forrás elér (`--from`, különben minden könyv saját nyelve; `--no_download` esetén csak a telepített nyelvpárok).
A `--list --from eng` kilistázza azokat a nyelveket, amelyekre az angol lefordítható (telepített, letölthető, vagy más forrásnyelv esetén
az angolon keresztül).
A calibre `ebook-convert` eszköze által olvasott egyéb formátumok (PDF, DOCX, MOBI, TXT, ...) egyszer EPUB-ba konvertálódnak az
első nyelv előtt, és EPUB-ként fordítódnak: a `--from` akkor szükséges, ha nincs megadva nyelvük, ami PDF és TXT esetén gyakori.
`-o` vagy `--output_dir` nélkül minden fordítás a könyve mellé kerül `<name>.<lang>.<ext>` néven,
és az a könyv, amelynek fordítása már létezik, kimarad (`--overwrite` az újrafordításhoz).
A `tools/` mappában lévő indítók a `python_env` segítségével futtatják a `tools/translate_ebook/translate_ebook.py` fájlt, semmit sem kell aktiválni,
bármelyik mappából (a relatív útvonalak az indítás helyétől számítanak):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Vagy közvetlenül a `python_env` Pythonjával: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Ha más Pythonnal indítják,
     a szkript újraindítja magát a `python_env` Pythonjával.
   - **Docker**: futtassa az e2a konténeren belül, pl. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     a konténerből látható útvonalakkal.
   - **Sebesség**: az argostranslate a saját alapértelmezéseivel fut (a CTranslate2 választja ki a szálakat és a leggyorsabb számítási típust,
     CPU-n int8), nem az e2a egyszálas float32 beállításával. Felülírásukhoz állítsa be az `ARGOS_INTRA_THREADS` vagy `ARGOS_COMPUTE_TYPE` változót.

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
### Ellenőrizze, hogy az hangoskönyvben vannak-e hallucinációk: `tools/check_audiobook_hallucinations.py`
Felsorolja egy elkészült e2a-hangoskönyv azon mondatait, amelyek nem mondják ki a szövegüket: gügyögés, kétszer kimondott szó vagy kifejezés
vagy kihagyja, motyog a szöveg előtt vagy után, a mondat túl hosszú vagy túl rövid a szöveghez képest (XTTS és a többi
az autoregresszív motorok ezt időnként megteszik). Csak jelentés: a hangoskönyv nem változik, Ön dönt arról, hogy mit kell újra csinálni.
Elolvassa az egyes hangoskönyvek mellett található `.vtt` e2a-feliratokat (mondatonként egy jel), és minden mondatot leír
`facebook/mms-1b-all` (1162 nyelv, kb. 4 GB, az első használatkor letöltve ide: `./models/tts`), és összehasonlítja a
mindkét szöveg betűit, átírva latin betűkkel, így bármilyen írásmód működik. A korlátokat maga a könyv szabja meg (az összes betűjének mediánja
mondatok), nevek vagy nehéz szöveg az egész könyvben növeli ezek számát, míg a hallucinációk kiemelkednek.
A 10 betűnél rövidebb mondatok és a számjegyeket tartalmazó mondatok esetében csak a hosszúság ellenőrzésére kerül sor, akárcsak az MMS által nem ismert nyelvek esetében.
Egy 5 vagy több betűből álló hiányzó szót észlel a rendszer (mind a 19 XTTS-mondatban, amelyet egy kihagyott szóval olvas fel), egyszer egy rövid időablakban
a körülötte lévő hanganyag megerősíti, hogy nincs ott: a felismerő kihagy egy szót egy hosszú mondat elején vagy végén
amit önállóan hall. A legtöbbször nem hiányzik egy 3 vagy 4 betűs szó: a felismerőprogram a jó minőségű hangfelvételen is kihagyja a rövid szavakat.
Minden megjelölt mondat ki lesz nyomtatva, amint megtaláljuk, majd mindegyikük újra megjelenik egy táblázatban a végén, a blokkjuk és
a mondatok számozása az e2a számozása szerint (0-tól kezdve). Minden mondat a saját problémájával, a saját szövegével, azzal, amit ehelyett hallottak, és
a mértékei a(z) `<audiobook>.hallucinations.json`-ba vannak mentve. Működése közben egy mondatot az előtte lévő mondatok alapján ítél meg.
azaz a teljes könyvre vonatkozó táblázat: egy korábban kinyomtatott mondat a végén törölhető, ezt jelzi a táblázat alatti sor. A számok a `.vtt`-ból származnak (az e2a minden jelzést `block <n> sentence <n>`-nek nevez el); egy korábban készült hangoskönyvben
a blokkokat a fejezeteiből számoljuk, miután egy blokkot kihagytunk az átalakításból.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - A mappa minden olyan benne lévő hangoskönyvet ellenőriz, amelynek megvan a `.vtt`-ja (a felosztott hangoskönyv összes része).
   - A(z) `--language` szükséges a lefordított könyvhöz: a nyelvcímkéje megőrzi az e-könyv nyelvét.
   - **Eszköz**: A(z) `--device` az e2a neveit veszi fel: `cpu`, `cuda`, `rocm`, `xpu`, `mps` vagy `jetson` (félpontosság
     a GPU-k, de az MPS). Alapértelmezés szerint az az eszköz, amelyre az e2a-t telepítették, és a CPU, ha az nem használható.
   - **Sebesség**: 7,6 percnyi hanganyag feldolgozása 2,3–5,4 percet vett igénybe 4 CPU-maggal, egy egész könyvhöz pedig GPU-ra van szükség.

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
## Klónozott hangok
Bármilyen hangfelvételt feltölthet bármelyik támogatott hangformátumban, az ideális időtartam 1-5 mn.
Nem számít, hogy a felvétel zajos háttérrel vagy zenével rendelkezik — az E2A megtisztítja a hangot az Ön számára.
A háttér eltávolítását alapértelmezés szerint a demucs (htdemucs) végzi, vagy a(z) [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
az audio.cpp fájlon a(z) `default_voice_separation_engine = 'voice_isolator'` használatával a(z) `lib/conf.py` fájlban (a demucs veszi át, ha nem futtatható).

A beépített klónozott hangok listája főként angol nyelven érhető el. Ha más nyelvű hangokra van szüksége ahhoz, hogy hivatalosan
hozzáadva a listához. Vedd fel velünk a kapcsolatot, és az ellenőrzés után hozzáadjuk őket.

<a id="fine-tuned-tts-models"></a>
## Finomhangolt (fine-tuned) TTS modellek
<a id="fine-tune-your-own-tts-model"></a>
#### Finomhangolja saját TTS-modelljét

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Tanítóadatok zajszűrése

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Finomhangolt TTS modellek gyűjteménye

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Egyéni XTTSv2 modellhez kötelező egy referencia hangklip a hangról:

## A saját Ebook2Audiobook testreszabásod
Szabadon módosíthatod a libs/conf.py fájlt a kívánt beállítások hozzáadásához vagy eltávolításához. Ha ezt tervezed, egyszerűen készíts
egy másolatot az eredeti conf.py fájlról, hogy minden ebook2audiobook frissítésnél elmenthesd a módosított conf.py fájlodat, és visszatehesd
az eredetit. Ugyanezt a folyamatot kell megtervezned a models.py esetében is. Ha szeretnéd a saját egyéni modelledet
hivatalos finomhangolt ebook2audiobook modellé tenni, lépj kapcsolatba velünk, és hozzáadjuk az előbeállítások listájához.

<a id="reverting-to-older-versions"></a>
## Visszatérés régebbi verziókhoz
A kiadások itt találhatók -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Gyakori problémák:
- Az NVIDIA/ROCm/XPU/MPS GPU-mat nem érzékeli?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  A CPU lassú (jobb szerver SMP CPU-n), míg a GPU szinte valós idejű átalakítást tud nyújtani.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Nincs azonban zero-shot hangklónozása, és a hangok Siri minőségűek, de CPU-n sokkal gyorsabb).
- „Függőségi problémáim vannak” - Egyszerűen használd a Dockert, teljesen önálló, és van headless módja,
   adj hozzá  paramétert a docker run parancs végéhez további információkért. `--help`
- „Levágott hang problémám van!” - KÉRJÜK, NYISS ERRŐL EGY ISSUE-T,
   nem beszélünk minden nyelvet, és szükségünk van a felhasználók tanácsaira a mondatfelosztási logika finomhangolásához.😊
- „Az ebook2audiobook mappa elérési útja túl hosszú”, vagy a Piper `Error processing file '.../phontab'`-val áll le?
   A Piper az espeak-ng adatait innen olvassa be: `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` Windows rendszeren), és nem lehet megnyitni 159 bájt (Windows rendszeren 229 bájt) felett,<br>
   így magának a mappaútvonalnak legfeljebb 98 karakterből kell állnia Linux/MacOS rendszeren, 179 karakterből pedig Windows rendszeren (egy nem ASCII-karakter 2–4 karakternek számít).<br>
   Az indítóparancsfájlok minden indításkor ellenőrzik ezt, mielőtt bármit telepítenének, és megállnak egy hosszabb mappánál, amely egyben telepített mappa is.<br>
   Helyezze át a mappát egy rövidebb elérési útra, a `python_env` és a modellek vele együtt átkerülnek (pip / pipx / Nix: ezután állítsa a(z) `E2A_HOME` értékét az új elérési útra).

## ***** ÜTEMTERV *****
- Minden funkció nyitva a nyilvános hozzájárulások előtt ⭐
- Bármilyen segítség a támogatott nyelvek valamelyikét beszélő emberektől, hogy segítsenek javítani a modelleket ⭐
- [x] Blokkok/fejezetek előnézete az átalakítás megkezdése előtt
- [x] Szerkesztés átalakított mondatonként a sebészi pontosságú szövegmódosításhoz
- [x] Zenei intrók, közjátékok és befejezések létrehozása; közjátékok és befejezések szerkesztése
- [x] SML címkék integrációja hanghoz, szünethez, megszakításhoz és további módosításokhoz
- [x] A -h -help paraméterek információi különböző nyelveken
- [x] OCR-beolvasás PDF / JPG / BMP / PNG / TIFF formátumokhoz
- [x] Notebookok mappa [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] A kínai szövegfelosztás úgy alakítása, hogy ne vágjon szét szavakat, és a szünetek időzítésének javítása [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dokkolófájl
- [x] Docker Compose
- [x] Podman zeneszerző
- [x] Kaggle notebook
- [x] Google Colab notebook
- [x] Audiobookshelf integráció
- [x] E-könyv fordítási opció
- [x] Kimeneti formátum választása
- [x] Átalakítás többszálú feldolgozással
- [x] E-könyv mappa kötegelt átalakítása
- [x] GPU-eszköz észlelése
- [x] Bármilyen háttér-referenciahang denoise a hangklónozás feltöltéséhez
- [x] Egyedi, finomhangolt modellfeltöltés

#### Felhasználói igények
- [ ] Európai portugál nyelvi modell hozzáadása legalább xttsv2, fairseq, vits, piper számára (segítség szívesen látott)
- [ ] Szindhi nyelvi modell hozzáadása legalább xttsv2, fairseq, vits, piper számára (segítség szívesen látott)

#### TTS motorok
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fish-speech / Fish Audio (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1)
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1)
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), súlyok CC BY-NC 4.0 (csak nem kereskedelmi célú felhasználás)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtrális TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Beszélőcske (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Konfuciusz4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Pontok TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Szarka TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS helyi / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] ÚjTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Szupertonikus (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1)
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1)
- [x] Teknősbéka (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zóna2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zóna3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kéreg (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini az audio.cpp-n) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### A Readme fordítása
- [x] Arab (ara)
- [x] Kínai (zho)
- [x] Angol (eng)
- [x] Spanyol (Spa)
- [x] Francia (fra)
- [x] Német (deu)
- [x] Olasz (ita)
- [x] Portugál (por)
- [x] Lengyel (pol)
- [x] Török (tur)
- [x] Orosz (orosz)
- [x] Holland (nld)
- [x] Cseh (ces)
- [x] Japán (jpn)
- [x] hindi (hin)
- [x] Bengáli (ben)
- [x] magyar (hun)
- [x] Koreai (kor)
- [x] Vietnami (vie)
- [x] Svéd (swe)
- [x] Perzsa (fas)
- [x] joruba (yor)
- [x] Szuahéli (swa)
- [x] Indonéz (ind)
- [x] Szlovák (slk)
- [x] Horvát (hrv)

#### Operációs rendszer kompatibilitás
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (nem támogatott)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Apple Silicon Mac
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Hozzájárulás
Egy probléma vagy lekérési kérés megnyitása előtt olvassa el a [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Python-kód normalizálási szabályait,
branch and pull request workflow, GUI legendák és README fordítások, TTS motor hozzáadása, tesztelés.

## Hardveradományt keresünk béta tesztekhez
Bármilyen típusú hardvert elfogadunk a fejlesztésünk teszteléséhez, például:
- Nvidia cuda tartó >= 11,8
- XPU intel kártyák
- ROCm AMD kártyák ROCm >=5,7 támogatással
- HP Fury G10/G11 vagy Dell 7780 I7 vagy I9 laptop

## kreditek
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- A Text-to-Speech mélyreható tanulási eszköztára, amelyet a kutatásban és a termelésben teszteltek.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Gyors és helyi neurális szövegfelolvasó motor.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml következtetési kód a Zonos2 számára.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- ggml-inferenciakód a Zonos3-Mini számára.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Egy all-in-one, tiszta C++ következtetési motor hangmodellekhez, ggml meghajtással.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- A Google Magenta zenei modellje, amelyet a MusicGen mellett az intermezzókhoz használnak (súlyozások: CC BY 4.0).

<a id="special-thanks"></a>
## Külön köszönet
Minden pénzügyi és kód közreműködő számára minden hozzájárulás és javaslat hozzájárul az E2A minőségének javításához.