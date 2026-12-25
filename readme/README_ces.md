<a id="ebook2audiobook"></a>
# 📚 Z e-knihy na audioknihu (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

CPU/GPU převodník z e-knihy na audioknihu s kapitolami a metadaty<br/>
s využitím pokročilých TTS enginů a mnoha dalšího.<br/>
Podporuje klonování hlasu a 1696 jazyků!
> DŮLEŽITÉ
**Tento nástroj je určen pouze pro použití s e-knihami bez DRM, získanými legálně.** <br>
Autoři nenesou odpovědnost za jakékoli zneužití tohoto softwaru ani za případné právní následky. <br>
Používejte tento nástroj zodpovědně a v souladu se všemi platnými zákony.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Díky podpoře vývojářů ebook2audiobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Spustit lokálně
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)INSTRUKCE
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Spuštění vzdáleně
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Grafické rozhraní (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klikněte pro zobrazení obrázků webového GUI</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Ukázky

**Ukázka nového výchozího hlasu**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Více ukázek</summary>

**Hlas ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Hlas deštivého dne**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Hlas Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Hlas Davida Attenborougha** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Příklad**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Obsah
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
## Funkce
- 🔧 **Podporované moduly TTS**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Převod více formátů souborů**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textové pole** pro přímý převod krátkého textu na zvuk
- 🔍 **OCR skenování** pro soubory s textovými stránkami ve formě obrázků
- 🔊 **Vysoce kvalitní převod textu na řeč**, od téměř reálného času po téměř skutečný hlas
- 🗣️ **Volitelné klonování hlasu** pomocí vlastního hlasového souboru
- 🌐 **Podporuje 1 696 jazyků** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Vhodné pro omezené zdroje** — běží na **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Výstupní formáty audioknihy**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **Podpora SML tagů** — jemné ovládání přerušení, pauz, přepínání hlasu a dalšího ([see below](#sml-tags-available))
- 🧩 **Volitelný vlastní model** pomocí vašeho vlastního natrénovaného modelu (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Doladěné přednastavené modely** natrénované týmem E2A<br/>
     <i>(Kontaktujte nás, pokud potřebujete další doladěné modely, nebo pokud chcete sdílet ty své v oficiálním seznamu předvoleb)</i>


<a id="hardware-requirements"></a>
##  Hardwarové požadavky
- 2 GB RAM min., 8 GB doporučeno.
- 1 GB VRAM min., 4 GB doporučeno.
- Povolená virtualizace při spuštění ve Windows (pouze Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Moderní TTS enginy jsou na CPU velmi pomalé, používejte tedy TTS nižší kvality jako YourTTS, Tacotron2 atd.</i>

<a id="supported-languages"></a>
## Podporované jazyky
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Podporované formáty e-knih
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Nejlepší výsledky**: `.epub` nebo `.mobi` pro automatickou detekci kapitol

<a id="output-and-process-formats"></a>
## Formáty výstupu a zpracování
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Formát zpracování lze změnit v lib/conf.py

## Dostupné SML tagy
- `[break]` — ticho (náhodný rozsah **0.3–0.6 sec.**)
- `[pause]` — ticho (náhodný rozsah **1.0–1.6 sec.**)
- `[pause:N]` — pevná pauza (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — přepnutí hlasu z výchozího nebo vybraného hlasu z GUI/CLI
- `[emotion:sadness]...[/emotion]` – Pouze Zonos2 a Zonos3: emoce pro pasáž (štěstí, smutek, znechucení, strach, překvapení, hněv, jiné, neutrální; Zonos3 také klid, zmatení) nebo kombinace jako `[emotion:sadness=0.7,neutral=0.3]`; ostatní moduly ji ignorují

**Podívejte se na náš další repozitář věnovaný automatickému přidávání SML do vaší e-knihy -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> DŮLEŽITÉ
**Než nahlásíte problém s instalací nebo chybu, pečlivě prohledejte záložku otevřených a uzavřených issues<br>
abyste se ujistili, že váš problém ještě neexistuje.**

POZNÁMKA
**Formát EPUB postrádá jakoukoli standardní strukturu definující, co je kapitola, odstavec, předmluva atd.<br>
Proto byste měli nejprve ručně odstranit veškerý text, který nechcete převádět na zvuk.**


<a id="instructions"></a>
### Pokyny
1. **Naklonujte repozitář**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Nainstalujte / Spusťte ebook2audiobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Poznámka pro uživatele MacOS: pro instalaci chybějících programů se instaluje homebrew.</i>
     
   - **Spouštěč pro Mac**  
     Dvakrát klikněte na `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     nebo
     Dvakrát klikněte na `ebook2audiobook.cmd`

     <i>Poznámka pro uživatele Windows: pro instalaci chybějících programů bez administrátorských oprávnění se instaluje scoop.</i>
   
1. **Otevřete webovou aplikaci**: Klikněte na adresu URL uvedenou v terminálu pro přístup k webové aplikaci a převod e-knih. `http://localhost:7860/`
2. **Pro veřejný odkaz**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (všechny OS, pouze jednou nainstalováno a s pythonem ze složky python_env)

> DŮLEŽITÉ
**Pokud je skript zastaven a znovu spuštěn, musíte obnovit své grafické rozhraní Gradio<br>
aby se webová stránka mohla znovu připojit k novému připojovacímu socketu.**

<a id="pip-install"></a>
### Instalace pomocí pip / pipx
Další způsob instalace a spuštění nástroje ebook2audiobook bez klonování repozitáře: pip nainstaluje příkaz `ebook2audiobook`<br>
(všechny operační systémy, jakákoli verze Pythonu 3.8+). Naklonovaný repozitář s výše uvedenými spouštěcími skripty funguje i nadále stejným způsobem.

1. **Nainstaluj příkaz** z PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   nebo s UV zářením
   ```bash
   uv tool install ebook2audiobook
   ```
   nebo s peckou
   ```bash
   pip install ebook2audiobook
   ```
   <i>Pro nejnovější kód, který ještě nebyl vydán, použijte `git+https://github.com/DrewThomasson/ebook2audiobook.git` namísto `ebook2audiobook`.</i>

2. **Nainstalujte / spusťte ebook2audiobook** se stejnými možnostmi jako spouštěcí skripty:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Pokud příkaz nebyl nalezen (složka se skripty pipu není ve vaší proměnné PATH): `python -m ebook2audiobook`

- Při prvním spuštění se ebook2audiobook zkopíruje do složky `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` v systému Windows) a zde se nainstaluje<br>
  se svým spouštěcím skriptem, přesně jako by to udělal `./ebook2audiobook.command` nebo `ebook2audiobook.cmd`.
- Chcete-li použít jinou složku, nastavte `E2A_HOME` před prvním spuštěním a ponechte toto nastavení i pro další spuštění<br>
  (tj. `export E2A_HOME=/data/ebook2audiobook` v systému Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook` a poté nový terminál v systému Windows).<br>
  Zkraťte cestu: maximálně 98 znaků v systému Linux/MacOS, 179 znaků v systému Windows, viz [Common Issues](#common-issues).
- Tato složka je běžná složka ebook2audiobook: `./ebook2audiobook.command` (`./e2a.sh`) a `ebook2audiobook.cmd` (`e2a.cmd`) v ní také fungují.
- Pokud tato složka již obsahuje naklonovanou nebo staženou knihu ebook2audiobook, spustí se tak, jak je, a pip ji nikdy nezmění.
- Relativní cesty zadané pro `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` a `--output_dir`<br>
  se načítají ze složky, do které zadáte příkaz.
- Není třeba deaktivovat prostředí venv nebo conda env: ebook2audiobook vždy běží ve vlastním prostředí `python_env`.
- **Docker**: `ebook2audiobook --script_mode build_docker` (volitelně s `--docker_mode compose` nebo `--docker_mode podman`)<br>
  vytvoří image z této složky. Spusťte příkazy `docker run` / `docker compose`, které také vytiskne z této složky:<br>
  jejich `./ebooks`, `./audiobooks`… připojení a soubory compose jsou k nim relativní. Obrázek má stejné možnosti,<br>
  s cestami uvnitř kontejneru (`/app/...`), viz [Docker](#docker).
- **Aktualizace**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` nebo `pip install -U ebook2audiobook`.<br>
  Při příštím spuštění se aktualizují soubory aplikace a zachovají se `python_env`, modely, hlasy, audioknihy a vše, co jste do složky přidali.
- **Odinstalovat**: `pip uninstall`, `pipx uninstall` nebo `uv tool uninstall` odstraní pouze příkaz:<br>
  Složka a její gigabajty modelů zůstávají. Nejprve odinstalujte ebook2audiobook pomocí samotného příkazu:
  1. Přesuňte své audioknihy z podsložky `audiobooks` složky: veškerý obsah složky bude smazán.
  2. `ebook2audiobook --uninstall`<br>
     Spustí odinstalační program složky, který vás požádá o potvrzení a poté odstraní zástupce a programy, které nainstaloval<br>
     (uvedeno v `.installed`) a obsah složky, poté složku smaže.
  3. Spusťte příkaz, který se zobrazí jako poslední, abyste odstranili samotný nástroj `ebook2audiobook`. Postup závisí na způsobu instalace:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` nebo `pip uninstall ebook2audiobook`.
  4. Pokud jste vytvořili obrazy Dockeru: `docker rmi athomasson2/ebook2audiobook:<tag>` a `docker volume rm e2a_venvs`<br>
     (s Podmanem: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` a `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Základní použití
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (všechny operační systémy)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Cesta k souboru vaší e-knihy
  - **[--voice]**: Cesta k souboru pro klonování hlasu (volitelné)
  - **[--language]**: Kód jazyka v ISO-639-3 (např.: ita pro italštinu, eng pro angličtinu, deu pro němčinu...).<br>
    Výchozí jazyk je eng a --language je volitelný pro výchozí jazyk nastavený v ./lib/lang.py.<br>
    Podporovány jsou také dvoupísmenné kódy ISO-639-1.


<a id="example-of-custom-model-zip-upload"></a>
###  Příklad nahrání vlastního modelu v zipu
  (musí jít o soubor .zip obsahující povinné soubory modelu. Příklad pro XTTSv2: config.json, model.pth, vocab.json a ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Poznámka: ref.wav vašeho vlastního modelu je vždy hlas zvolený pro převod</i>
     
- **<custom_model_path>**: Cesta k souboru `model_name.zip`,
      který musí obsahovat (podle TTS enginu) všechny povinné soubory<br>
      (viz ./lib/models.py).

### Podrobný návod se seznamem všech dostupných parametrů
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (všechny operační systémy)
     ```bash
     ebook2audiobook --help
     ```
   - **Nebo pro všechny OS**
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

POZNÁMKA: v režimu gradio/gui zrušíte probíhající převod jednoduše kliknutím na [X] v komponentě pro nahrání e-knihy.
TIP: pokud je potřeba o něco delší pauza, přidejte '[pause:3]' pro 3 s atd.

<a id="docker"></a>
### Docker
1. **Naklonujte repozitář**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Sestavte kontejner**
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
4. **Spusťte kontejner:**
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
- POZNÁMKA: MPS není v Dockeru zpřístupněno, proto je nutné použít CPU
- POZNÁMKA: Pojmenovaný svazek `e2a_venvs` uchovává moduly TTS nainstalované ve vlastním virtuálním prostředí (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS atd.)
  mezi spuštěními kontejneru, takže se pokaždé znovu neinstalují. Pro jejich resetování: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Nástroje
Samostatné nástroje spouštěné vlastním Pythonem e2a (`python_env`, vytvořený při prvním spuštění e2a).

<a id="preload-models"></a>
### Předběžné stažení modelů pro offline instalace: `tools/preload_models.py`
Stáhne všechny modely, které e2a používá (TTS enginy a jejich doladěné verze, převod hlasu, stanza, pyannote, demucs,
izolátor hlasu, hudební mezihry, balíčky argos-translate, data tesseractu, jieba a hlasy) do jedné složky uspořádané
přesně jako `./models`, např. na USB disk. Na offline počítači zkopírujte tuto složku do `./models` v e2a
a složku `voices` zapsanou vedle ní do `./voices` v e2a.
Každá dokončená úloha se zaznamená do `<models_dir>/.e2a_downloads.json`: opakované spuštění přeskočí hotové a znovu spustí
přerušené (ctrl-c, pád, odpojený disk) po odstranění jeho částečných souborů.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` vypíše úlohy a jejich stav (hotovo, přerušeno, čeká) bez stahování čehokoli.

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
### Překlad e-knih mimo e2a: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Přeloží soubory EPUB/AZW3, celou složku (`-r` pro její podsložky) nebo seznam cest (`@list.txt`)
do přeložených e-knih, offline, pomocí pluginu calibre Argos Translate dodávaného v
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Nezávislé na převodu do audioknihy: zapisuje pouze e-knihy.
Vyžaduje calibre (které e2a už potřebuje) a běží na `python_env` a balíčcích argos-translate z e2a:
jazykový pár, který e2a už používá, se znovu nestahuje, chybějící se stáhne při prvním použití.
Plugin se při prvním použití nainstaluje do vlastního profilu calibre e2a (`./run`), vaše calibre zůstane nedotčené.
`--to fra,ara,spa` překládá do několika jazyků najednou, jedna e-kniha na jazyk, a `--to all` do všech
jazyků dosažitelných ze zdroje (`--from`, jinak vlastní jazyk každé knihy; s `--no_download` jen nainstalované jazykové páry).
`--list --from eng` vypíše jazyky, do kterých se překládá z angličtiny (nainstalované, ke stažení nebo přes angličtinu pro
jiný zdrojový jazyk).
Ostatní formáty, které čte `ebook-convert` z calibre (PDF, DOCX, MOBI, TXT, ...), se jednou převedou do EPUB, před
prvním jazykem, a přeloží se jako EPUB: `--from` je potřeba, když neuvádějí žádný jazyk, což se u PDF a TXT často stává.
Bez `-o` nebo `--output_dir` se každý překlad uloží vedle své knihy jako `<name>.<lang>.<ext>`,
a kniha, jejíž překlad už existuje, se přeskočí (`--overwrite` pro nový překlad).
Spouštěče ve složce `tools/` spouštějí `tools/translate_ebook/translate_ebook.py` s `python_env`, není třeba nic aktivovat,
z libovolné složky (relativní cesty se berou od místa spuštění):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Nebo přímo s Pythonem z `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Pokud se spustí jiným Pythonem,
     skript se sám znovu spustí s tím z `python_env`.
   - **Docker**: spusťte jej uvnitř kontejneru e2a, např. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     s cestami, jak je vidí kontejner.
   - **Rychlost**: argostranslate běží na vlastních výchozích nastaveních (CTranslate2 volí vlákna a nejrychlejší typ výpočtu,
     int8 na CPU), ne na jednom vlákně e2a ve float32. Pro přepsání nastavte `ARGOS_INTRA_THREADS` nebo `ARGOS_COMPUTE_TYPE`.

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
### Zkontrolujte, zda v audioknize nejsou halucinace: `tools/check_audiobook_hallucinations.py`
Uvádí věty dokončené audioknihy e2a, které neobsahují text: nesrozumitelná řeč, slovo nebo fráze vyslovená dvakrát
nebo vynechána, mumlání před nebo po textu, věta příliš dlouhá nebo příliš krátká pro daný text (XTTS a ostatní
autoregresivní modely to občas dělají). Pouze hlášení: Audiokniha se nemění, vy rozhodujete, co je třeba opravit.
Čte `.vtt` e2a zápisy vedle každé audioknihy (jedna značka na větu), přepisuje každou větu s
`facebook/mms-1b-all` (1 162 jazyků, přibližně 4 GB, při prvním použití staženo do `./models/tts`) a porovnává
písmena obou textů, romanizovaná, takže funguje jakékoli písmo. Omezení vyplývají ze samotné knihy (mediány všech jejích
věty), jména nebo obtížný text je zvyšují pro celou knihu, zatímco halucinace vyniká.
U vět s méně než 10 písmeny a vět, které stále obsahují číslice, se provádí pouze kontrola délky, stejně jako u jazyka, který MMS nezná.
Bylo zachyceno chybějící slovo o 5 nebo více písmenech (všech 19 vět XTTS přečtených s vynechaným slovem), jednou v krátkém časovém úseku
zvuku kolem něj potvrzuje, že tam není: rozpoznávač vynechá slovo na začátku nebo na konci dlouhé věty
které slyší samo od sebe. Chybějící slovo o 3 nebo 4 písmenech většinou není: rozpoznávač vynechává krátká slova i v případě kvalitního zvuku.
Každá označená věta je vytištěna, jakmile je nalezena, a všechny věty jsou znovu uvedeny v tabulce na konci podle bloku a
čísla vět podle číslování e2a (od 0). Každá věta se svým problémem, svým textem, tím, co bylo místo toho slyšeno, a
jeho měření jsou uložena v `<audiobook>.hallucinations.json`. Během jeho běhu je věta posuzována podle předchozích vět
to, tabulka pro celou knihu: věta vytištěná dříve může být na konci vymazána, jak uvádí řádek pod tabulkou. Čísla pocházejí z `.vtt` (e2a označuje každou narážku `block <n> sentence <n>`); v dříve vytvořené audioknize
Bloky se počítají z kapitol, přičemž po každém vynechaném bloku se konverze ukončí.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Složka kontroluje každou audioknihu, která v ní obsahuje `.vtt` (všechny části rozdělené audioknihy).
   - `--language` je potřeba pro přeloženou knihu: její jazykový tag určuje jazyk e-knihy.
   - **Zařízení**: `--device` přebírá názvy e2a, `cpu`, `cuda`, `rocm`, `xpu`, `mps` nebo `jetson` (poloviční přesnost na
     grafické procesory, ale MPS). Ve výchozím nastavení je to ta, pro kterou byl e2a nainstalován, a CPU, pokud tuto nelze použít.
   - **Rychlost**: Generování 7,6 minuty zvuku trvalo 2,3 až 5,4 minuty na 4 jádrech procesoru. Pro celou knihu je vhodnější použít grafický procesor.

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
## Klonované hlasy
Můžete nahrát libovolný hlasový zvuk v kterémkoli z podporovaných zvukových formátů, ideální doba trvání je přibližně 1 až 5 milionů.
Nezáleží na tom, jestli má nahrávka hlučné pozadí nebo přehrává hudbu — E2A vám hlas vyčistí.
Pozadí je ve výchozím nastavení odstraněno pomocí demucs (htdemucs) nebo pomocí [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
na audio.cpp s `default_voice_separation_engine = 'voice_isolator'` v `lib/conf.py` (demucs převezme, pokud nemůže běžet).

Vestavěný seznam klonovaných hlasů je převážně v angličtině. Pokud potřebujete, aby hlasy v jiných jazycích byly oficiálně
přidáno do seznamu, kontaktujte nás a po kontrole je přidáme.

<a id="fine-tuned-tts-models"></a>
## Doladěné (fine-tuned) TTS modely
<a id="fine-tune-your-own-tts-model"></a>
#### Vylaďte svůj vlastní model TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Odšumění tréninkových dat

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Kolekce doladěných TTS modelů

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Pro vlastní model XTTSv2 je povinný referenční zvukový klip hlasu:

## Vaše vlastní úprava Ebook2Audiobook
Můžete libovolně upravovat libs/conf.py a přidávat či odebírat nastavení, která chcete. Pokud to plánujete, jednoduše si udělejte
kopii původního conf.py, abyste při každé aktualizaci ebook2audiobook mohli zazálohovat svůj upravený conf.py a vrátit
původní. Stejný postup musíte naplánovat i pro models.py. Pokud chcete ze svého vlastního modelu
udělat oficiální doladěný model ebook2audiobook, kontaktujte nás a my jej přidáme do seznamu předvoleb.

<a id="reverting-to-older-versions"></a>
## Návrat ke starším verzím
Vydání najdete -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Časté problémy:
- Moje GPU NVIDIA/ROCm/XPU/MPS není detekováno?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU je pomalé (lepší na serverovém SMP CPU), zatímco GPU může mít téměř převod v reálném čase.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Nemá však klonování hlasu zero-shot a hlasy jsou kvality Siri, ale na CPU je mnohem rychlejší).
- „Mám problémy se závislostmi“ - Použijte prostě Docker, je zcela samostatný a má režim headless,
   pro více informací přidejte na konec příkazu docker run parametr . `--help`
- „Mám problém s oříznutým zvukem!“ - PROSÍM, NAHLASTE TO JAKO ISSUE,
   nemluvíme každým jazykem a potřebujeme rady uživatelů, abychom doladili logiku dělení vět.😊
- „Cesta k této složce ebook2audiobook je příliš dlouhá“ nebo se Piper zastaví u `Error processing file '.../phontab'`?
   Piper načítá svá data espeak-ng z `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` v systému Windows) a nelze jej otevřít po 159 bajtech (229 bajtech v systému Windows),<br>
   Cesta ke složce tedy musí mít nejvýše 98 znaků v systémech Linux/MacOS a 179 znaků v systému Windows (znak, který není v kódování ASCII, se počítá jako 2 až 4 znaky).<br>
   Spouštěcí skripty ji kontrolují při každém spuštění, před instalací čehokoli, a zastaví se v delší složce, také v nainstalované.<br>
   Přesuňte složku na kratší cestu, její `python_env` a modely se přesunou s ní (pip / pipx / Nix: poté nastavte `E2A_HOME` na její novou cestu).

## ***** PLÁN ROZVOJE *****
- Všechny funkce otevřené veřejným příspěvkům ⭐
- Jakákoli pomoc od lidí mluvících některým z podporovaných jazyků, aby nám pomohli vylepšit modely ⭐
- [x] Náhled bloků/kapitol před zahájením převodu
- [x] Úprava po převedené větě pro chirurgickou změnu textu
- [x] Vytvářejte hudební úvody, mezihry a konce; upravujte mezihry a konce
- [x] Integrace SML tagů pro hlas, pauzu, přerušení a další změny
- [x] Informace o parametrech -h -help v různých jazycích
- [x] OCR skenování pro PDF / JPG / BMP / PNG / TIFF
- [x] Složka notebooků [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Zajistit, aby dělení čínského textu nerozdělovalo slova, a zlepšit načasování pauz [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker kompozice
- [x] Podman compose
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrace s Audiobookshelf
- [x] Možnost překladu e-knihy
- [x] Možnosti výstupního formátu
- [x] Převod s multiprocessingem
- [x] Dávkový převod složky e-knih
- [x] Detekce zařízení GPU
- [x] Odšumte jakýkoli referenční zvuk na pozadí pro nahrání hlasového klonování
- [x] Vlastní doladěné nahrávání modelu

#### Žádosti uživatelů
- [ ] Přidat jazykový model evropské portugalštiny alespoň pro xttsv2, fairseq, vits, piper (pomoc vítána)
- [ ] Přidat jazykový model sindhštiny alespoň pro xttsv2, fairseq, vits, piper (pomoc vítána)

#### Motory TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] Fish-speech / Fish Audio (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1)
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), váhy CC BY-NC 4.0 (pouze pro nekomerční použití)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1)
- [x] Ukecanec (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Konfucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1)
- [x] Dots TTS (https://github.com/dot-audio/dots-tts)[cite: 1)
- [x] GPT-SOVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1)
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1)
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Kapesní TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1)
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Supertonic (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1)
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Želva (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zóna 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kůra (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini na audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Překlad souboru Readme
- [x] Arabština (ara)
- [x] Čínština (zho)
- [x] Angličtina (eng)
- [x] Španělština (Spa)
- [x] Francouzština (fra)
- [x] Němčina (deu)
- [x] Italština (ita)
- [x] Portugalština (por)
- [x] Polština (pol)
- [x] Turečtina (tur)
- [x] Ruština (rus)
- [x] Holandština (nld)
- [x] Čeština (ces)
- [x] Japonština (jpn)
- [x] Hindština (hin)
- [x] Bengálština (ben)
- [x] Maďarština (Hun)
- [x] Korejština (kor)
- [x] Vietnamština (vie)
- [x] Švédština (swe)
- [x] Perština (fas)
- [x] Jorubština (yor)
- [x] Svahilština (swa)
- [x] Indonéština (ind)
- [x] Slovenština (slk)
- [x] Chorvatština (hrv)

#### Kompatibilita s operačními systémy
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (není podporováno)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac s čipem Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Přispívání
Před otevřením problému nebo požadavku na vytažení si přečtěte [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Pravidla normalizace kódu Pythonu,
branch and pull request workflow, GUI legendy a překlady README, přidání TTS enginu, testování.

## Hledáme darování hardwaru pro beta testy
Přijímáme jakýkoli druh hardwaru pro testování našeho vývoje, jako například:
- Nvidia podporující cuda >= 11,8
- Karty XPU intel
- Karty ROCm AMD podporující ROCm >=5,7
- Notebook HP Fury G10/G11 nebo Dell 7780 I7 nebo I9

## Poděkování
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Sada nástrojů pro hluboké učení pro převod textu na řeč, testovaná ve výzkumu a výrobě.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Rychlý a lokální neurální převod textu na řeč.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferenční kód pro Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) – kód inference ggml pro Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- All-in-one, čistý C++ inferenční engine pro audio modely, poháněný ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) – Hudební model Google Magenta, používaný pro mezihry vedle MusicGen (váhy CC BY 4.0).

<a id="special-thanks"></a>
## Zvláštní poděkování
Pro všechny finanční a kódové přispěvatele každý příspěvek a návrh pomáhá zlepšit kvalitu E2A.