<a id="ebook2audiobook"></a>
# 📚 e-bok till ljudbok (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

CPU/GPU-omvandlare från e-bok till ljudbok med kapitel och metadata<br/>
med avancerade TTS-motorer och mycket mer.<br/>
Stöder röstkloning och 1696 språk!
> VIKTIGT
**Detta verktyg är endast avsett att användas med DRM-fria, lagligt förvärvade e-böcker.** <br>
Författarna ansvarar inte för något missbruk av denna programvara eller för eventuella rättsliga följder. <br>
Använd detta verktyg ansvarsfullt och i enlighet med alla tillämpliga lagar.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Tack vare stöd för ebook2audiobook-utvecklare!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Kör lokalt
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)instruktioner.
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Kör på distans
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Grafiskt gränssnitt (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klicka för att se bilder på webb-GUI:t</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demos

**Demo av den nya standardrösten**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Fler demos</summary>

**ASMR-röst** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Regnig dag-röst**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett-röst**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough-röst** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Exempel**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Innehållsförteckning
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
## Funktioner
- 🔧 **TTS-motorer som stöds**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Konvertera flera filformat**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textområde** för att direkt konvertera en kort text till ljud
- 🔍 **OCR-skanning** för filer med textsidor som bilder
- 🔊 **Högkvalitativ text-till-tal**, från nära realtid till en nästan verklig röst
- 🗣️ **Valfri röstkloning** med din egen röstfil
- 🌐 **Stöder 1 696 språk** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Resurssnål** — körs på **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Utdataformat för ljudbok**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **SML-taggar stöds** — finkornig kontroll av avbrott, pauser, röstbyte och mer ([see below](#sml-tags-available))
- 🧩 **Valfri anpassad modell** med din egen tränade modell (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Finjusterade förinställda modeller** tränade av E2A-teamet<br/>
     <i>(Kontakta oss om du behöver ytterligare finjusterade modeller, eller om du vill dela dina egna i den officiella förinställningslistan)</i>


<a id="hardware-requirements"></a>
##  Hårdvarukrav
- 2 GB RAM min., 8 GB rekommenderas.
- 1 GB VRAM min., 4 GB rekommenderas.
- Virtualisering aktiverad vid körning på Windows (endast Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- Cuda, ROCm, JETSON
- MPS (Apple Silicon-CPU)

*<i> Moderna TTS-motorer är mycket långsamma på CPU, så använd TTS av lägre kvalitet som YourTTS, Tacotron2 osv.</i>

<a id="supported-languages"></a>
## Språk som stöds
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## E-boksformat som stöds
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Bästa resultat**: `.epub` eller `.mobi` för automatisk kapiteldetektering

<a id="output-and-process-formats"></a>
## Utdata- och bearbetningsformat
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Bearbetningsformatet kan ändras i lib/conf.py

## Tillgängliga SML-taggar
- `[break]` — tystnad (slumpmässigt intervall **0.3–0.6 sec.**)
- `[pause]` — tystnad (slumpmässigt intervall **1.0–1.6 sec.**)
- `[pause:N]` — fast paus (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — byt röst från standard- eller vald röst från GUI/CLI
- `[emotion:sadness]...[/emotion]` – Endast Zonos2 och Zonos3: känsla för ett avsnitt (glädje, sorg, avsky, rädsla, förvåning, ilska, annat, neutral; Zonos3 även lugn, förvirrad) eller en blandning som `[emotion:sadness=0.7,neutral=0.3]`; andra motorer ignorerar det

**Kolla in vårt andra repo som är dedikerat till att lägga till SML automatiskt i din e-bok -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> VIKTIGT
**Innan du rapporterar ett installations- eller buggproblem, sök noggrant i fliken med öppna och stängda ärenden<br>
för att vara säker på att ditt problem inte redan finns.**

UPPMÄRKSAMMA
**EPUB-formatet saknar all standardstruktur för vad som är ett kapitel, ett stycke, ett förord osv.<br>
Du bör därför först manuellt ta bort all text som du inte vill omvandla till ljud.**


<a id="instructions"></a>
### Instruktioner
1. **Klona repot**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Installera / Kör ebook2audiobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Obs för MacOS-användare: homebrew installeras för att installera saknade program.</i>
     
   - **Mac-startprogram**  
     Dubbelklicka på `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     eller
     Dubbelklicka på `ebook2audiobook.cmd`

     <i>Notera för Windows-användare: scoop installeras för att installera saknade program utan administratörsbehörighet.</i>
   
1. **Öppna webbappen**: Klicka på URL:en som anges i terminalen för att komma åt webbappen och konvertera e-böcker. `http://localhost:7860/`
2. **För en offentlig länk**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (alla operativsystem, endast när det har installerats och med Python i mappen python_env)

> VIKTIGT
**Om skriptet stoppas och körs igen måste du uppdatera ditt Gradio-GUI-gränssnitt<br>
så att webbsidan kan återansluta till den nya anslutningssocketen.**

<a id="pip-install"></a>
### Installera med pip/pipx
Ett annat sätt att installera och starta ebook2audiobook, utan att klona repot: pip installerar kommandot `ebook2audiobook`<br>
(alla operativsystem, vilken version av Python som helst 3.8+). Den klonade databasen med sina startskript ovan fortsätter att fungera på samma sätt.

1. **Installera kommandot** från PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   eller med UV
   ```bash
   uv tool install ebook2audiobook
   ```
   eller med kärna
   ```bash
   pip install ebook2audiobook
   ```
   <i>För den senaste koden som ännu inte har släppts ska du använda `git+https://github.com/DrewThomasson/ebook2audiobook.git` i stället för `ebook2audiobook`.</i>

2. **Installera/Kör ebook2audiobook**, med samma alternativ som startskripten:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Om kommandot inte hittas (pips skriptmapp finns inte i din PATH): `python -m ebook2audiobook`

- Vid första starten kopieras ebook2audiobook till `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` på Windows) och installeras där<br>
  med dess startskript, precis som `./ebook2audiobook.command` eller `ebook2audiobook.cmd` skulle göra.
- För att använda en annan mapp ska du ställa in `E2A_HOME` före den första starten och behålla inställningen för de kommande<br>
  (dvs. `export E2A_HOME=/data/ebook2audiobook` på Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook` och sedan en ny terminal på Windows).<br>
  Håll dess sökväg kort: högst 98 tecken på Linux/MacOS, 179 på Windows, se [Common Issues](#common-issues).
- Den mappen är en vanlig ebook2audiobook-mapp: `./ebook2audiobook.command` (`./e2a.sh`) och `ebook2audiobook.cmd` (`e2a.cmd`) fungerar också i den.
- Om den mappen redan innehåller en klonad eller nedladdad ebook2audiobook startas den som den är och pip ändrar den aldrig.
- Relativa sökvägar angivna för `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` och `--output_dir`<br>
  läses från mappen där du skriver kommandot.
- Du behöver inte inaktivera din venv eller conda env: ebook2audiobook körs alltid i sin egen `python_env`.
- **Docker**: `ebook2audiobook --script_mode build_docker` (eventuellt med `--docker_mode compose` eller `--docker_mode podman`)<br>
  skapar image-filen från den mappen. Kör även kommandona `docker run` / `docker compose` som skrivs ut från den mappen:<br>
  deras `./ebooks`, `./audiobooks` … monteringar och compose-filerna är relativa till den. Image-filen använder samma alternativ,<br>
  med sökvägar inuti containern (`/app/...`), se [Docker](#docker).
- **Uppdatering**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` eller `pip install -U ebook2audiobook`.<br>
  Nästa gång du startar uppdateras appfilerna och `python_env`, modeller, röster, ljudböcker och allt du har lagt till i mappen behålls.
- **Avinstallera**: `pip uninstall`, `pipx uninstall` eller `uv tool uninstall` tar endast bort kommandot:<br>
  mappen och dess gigabyte med modeller blir kvar. Avinstallera först ebook2audiobook med själva kommandot:
  1. Flytta dina ljudböcker från mappens undermapp `audiobooks`: allt i mappen raderas.
  2. `ebook2audiobook --uninstall`<br>
     Den kör avinstallationsprogrammet för mappen, som ber dig att bekräfta och sedan tar bort genvägarna, de program som den installerade<br>
     (listad i `.installed`) och mappinnehållet, och raderar sedan mappen.
  3. Kör kommandot som skrivs ut sist för att ta bort själva `ebook2audiobook`, vilket beror på hur du installerade det:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` eller `pip uninstall ebook2audiobook`.
  4. Om du byggde Docker-avbildningar: `docker rmi athomasson2/ebook2audiobook:<tag>` och `docker volume rm e2a_venvs`<br>
     (med Podman: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` och `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Grundläggande användning
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (alla operativsystem)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Sökväg till din e-boksfil
  - **[--voice]**: Sökväg till fil för röstkloning (valfritt)
  - **[--language]**: Språkkod i ISO-639-3 (dvs.: ita för italienska, eng för engelska, deu för tyska...).<br>
    Standardspråket är eng och --language är valfritt för standardspråket som anges i ./lib/lang.py.<br>
    De tvåbokstaviga ISO-639-1-koderna stöds också.


<a id="example-of-custom-model-zip-upload"></a>
###  Exempel på uppladdning av en anpassad modell som zip
  (måste vara en .zip-fil som innehåller de obligatoriska modellfilerna. Exempel för XTTSv2: config.json, model.pth, vocab.json och ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Obs: ref.wav i din anpassade modell är alltid den röst som väljs för konverteringen</i>
     
- **<custom_model_path>**: Sökväg till filen `model_name.zip`,
      som måste innehålla (beroende på TTS-motorn) alla obligatoriska filer<br>
      (se ./lib/models.py).

### Detaljerad guide med en lista över alla tillgängliga parametrar
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (alla operativsystem)
     ```bash
     ebook2audiobook --help
     ```
   - **Eller för alla operativsystem**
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

NOTERA: i gradio/gui-läget avbryter du en pågående konvertering genom att helt enkelt klicka på [X] i komponenten för e-boksuppladdning.
TIPS: om det behövs lite mer paus, lägg till '[pause:3]' för 3 sek. osv.

<a id="docker"></a>
### Docker
1. **Klona repot**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Bygg containern**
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
4. **Kör containern:**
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
- OBS: MPS exponeras inte i Docker, så CPU måste användas
- OBS! Den namngivna volymen `e2a_venvs` behåller TTS-motorerna installerade i sin egen venv (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS osv.)
  mellan containerkörningar, så att de inte installeras om varje gång. För att återställa dem: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Verktyg
Fristående verktyg som körs med e2a:s egen Python (`python_env`, skapad vid första starten av e2a).

<a id="preload-models"></a>
### Förladda modeller för offlineinstallationer: `tools/preload_models.py`
Laddar ner alla modeller som e2a använder (TTS-motorer och deras finjusteringar, röstkonvertering, stanza, pyannote, demucs,
röstisolator, musikinterludier, argos-translate-paket, tesseract-data, jieba och rösterna) i en mapp som är upplagd
exakt som `./models`, t.ex. ett USB-minne. På den frånkopplade datorn kopierar du mappen till e2a:s `./models`
och mappen `voices` som skrivits bredvid den till e2a:s `./voices`.
Varje avslutat jobb registreras i `<models_dir>/.e2a_downloads.json`: en ny körning hoppar över det som är klart och startar
om det som avbröts (ctrl-c, krasch, urkopplat minne) efter att ha tagit bort dess ofullständiga filer.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` listar jobben och deras status (klart, avbrutet, väntande) utan att ladda ner något.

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
### Översätt e-böcker utanför e2a: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Översätter EPUB/AZW3-filer, en hel mapp (`-r` för dess undermappar) eller en lista med sökvägar (`@list.txt`)
till översatta e-böcker, offline, med calibre-pluginet Argos Translate som levereras i
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Oberoende av ljudbokskonverteringen: det skriver bara e-böcker.
Det kräver calibre (som e2a redan behöver) och körs på e2a:s `python_env` och argos-translate-paket:
ett språkpar som e2a redan använder laddas inte ner igen, ett saknat laddas ner vid första användningen.
Pluginet installeras vid första användningen i e2a:s egen calibre-profil (`./run`), din calibre lämnas orörd.
`--to fra,ara,spa` översätter till flera språk på en gång, en e-bok per språk, och `--to all` till alla
språk som källan når (`--from`, annars varje boks eget språk; med `--no_download` endast installerade språkpar).
`--list --from eng` listar de språk som engelska översätts till (installerade, nedladdningsbara eller via engelska för
ett annat källspråk).
Andra format som calibres `ebook-convert` läser (PDF, DOCX, MOBI, TXT, ...) konverteras en gång till EPUB, före det
första språket, och översätts som EPUB: `--from` behövs när de inte anger något språk, vilket PDF och TXT ofta inte gör.
Utan `-o` eller `--output_dir` sparas varje översättning bredvid sin bok som `<name>.<lang>.<ext>`,
och en bok vars översättning redan finns hoppas över (`--overwrite` för att översätta den igen).
Startskripten i mappen `tools/` kör `tools/translate_ebook/translate_ebook.py` med `python_env`, inget behöver aktiveras,
från valfri mapp (relativa sökvägar utgår från där det startas):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Eller direkt med Python från `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Startas det med någon annan Python,
     startar skriptet om sig självt med den från `python_env`.
   - **Docker**: kör det i e2a-containern, t.ex. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     med sökvägar som containern ser dem.
   - **Hastighet**: argostranslate körs med sina egna standardinställningar (CTranslate2 väljer trådar och den snabbaste beräkningstypen,
     int8 på CPU), inte med e2a:s enda tråd i float32. Ange `ARGOS_INTRA_THREADS` eller `ARGOS_COMPUTE_TYPE` för att åsidosätta dem.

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
### Kontrollera en ljudbok för hallucinationer: `tools/check_audiobook_hallucinations.py`
Visar meningarna i en färdig e2a-ljudbok som inte säger sin text: pladder, ett ord eller en fras som sägs två gånger
eller hoppas över, mumlar före eller efter texten, en mening som är alldeles för lång eller för kort för sin text (XTTS och de andra
autoregressiva motorer gör det då och då). Endast rapport: Ljudboken ändras inte, du bestämmer vad som ska göras om.
Den läser av `.vtt` e2a-skriften bredvid varje ljudbok (ett cue per mening), transkriberar varje mening med
`facebook/mms-1b-all` (1 162 språk, cirka 4 GB, laddas ner till `./models/tts` vid första användningen) och jämför
bokstäver i båda texterna, romaniserade, så att alla skriftsystem fungerar. Begränsningarna kommer från själva boken (medianerna för alla dess
meningar), namn eller en svår text höjer dem för hela boken medan en hallucination sticker ut.
Meningar med färre än 10 bokstäver och de som fortfarande innehåller siffror genomgår endast längdkontrollen, liksom språk som MMS inte känner till.
Ett saknat ord på 5 bokstäver eller fler upptäcks (alla 19 i XTTS-meningar som läses upp med ett ord utelämnat), en gång under en kort period
av ljudet runt omkring bekräftar att det inte finns där: taligenkänningen hoppar över ett ord i början eller slutet av en lång mening
som den hör på egen hand. Ett saknat ord på 3 eller 4 bokstäver är oftast inte det: igenkänningsfunktionen utelämnar korta ord även i bra ljud.
Varje markerad mening skrivs ut så snart den hittas, och alla skrivs ut igen i en tabell i slutet, sorterade efter block och
meningsnummer som e2a numrerar dem (från 0). Varje mening med sitt problem, sin text, vad som hördes istället och
dess mått sparas i `<audiobook>.hallucinations.json`. Medan den körs bedöms en mening utifrån meningarna före
den, tabellen för hela boken: en mening som skrivs ut tidigt kan raderas i slutet, det står så på raden under tabellen. Siffrorna kommer från `.vtt` (e2a namnger varje cue `block <n> sentence <n>`); i en ljudbok som gjorts tidigare,
blocken räknas från dess kapitel, efter att ett block har utelämnats från konverteringen.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - En mapp kontrollerar varje ljudbok i den som har sin `.vtt` (alla delar av en delad ljudbok).
   - `--language` behövs för en översatt bok: dess språktagg anger e-bokens språk.
   - **Enhet**: `--device` tar e2a:s namn, `cpu`, `cuda`, `rocm`, `xpu`, `mps` eller `jetson` (halv precision på
     GPU:erna men MPS). Som standard är det den som e2a installerades för, och cpu när den inte kan användas.
   - **Hastighet**: 7,6 minuter ljud tog 2,3 till 5,4 minuter på 4 CPU-kärnor. En GPU är lösningen för en hel bok.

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
## Klonade röster
Du kan ladda upp valfritt röstljud i något av de ljudformat som stöds, den ideala varaktigheten är cirka 1 till 5 minuter.
Det spelar ingen roll om inspelningen har en bullrig bakgrund eller musik som spelas över den — E2A kommer att städa upp rösten åt dig.
Bakgrunden tas bort av demucs (htdemucs) som standard, eller av [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
på audio.cpp med `default_voice_separation_engine = 'voice_isolator'` i `lib/conf.py` (demucs tar över om den inte kan köras).

Den inbyggda klonade röstlistan är huvudsakligen på engelska. Om du behöver röster på andra språk för att vara officiellt
tillagd i listan, vänligen kontakta oss så lägger vi till dem efter granskning.

<a id="fine-tuned-tts-models"></a>
## Finjusterade (fine-tuned) TTS-modeller
<a id="fine-tune-your-own-tts-model"></a>
#### Finjustera din egen TTS-modell

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Brusreducera träningsdata

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Samling av finjusterade TTS-modeller

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

För en anpassad XTTSv2-modell är ett referensljudklipp av rösten obligatoriskt:

## Din egen anpassning av Ebook2Audiobook
Du är fri att ändra libs/conf.py för att lägga till eller ta bort de inställningar du vill. Om du planerar att göra det, gör helt enkelt
en kopia av den ursprungliga conf.py så att du vid varje ebook2audiobook-uppdatering kan säkerhetskopiera din ändrade conf.py och lägga
tillbaka originalet. Du måste planera samma process för models.py. Om du vill göra din egen anpassade modell
till en officiell finjusterad ebook2audiobook-modell, kontakta oss så lägger vi till den i förinställningslistan.

<a id="reverting-to-older-versions"></a>
## Återgå till äldre versioner
Utgåvor finns -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Vanliga problem:
- Min NVIDIA/ROCm/XPU/MPS-GPU upptäcks inte?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU:n är långsam (bättre på en server-SMP-CPU) medan GPU:n kan ha nästan realtidskonvertering.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Den har dock inte zero-shot-röstkloning, och rösterna är av Siri-kvalitet, men den är mycket snabbare på CPU).
- "Jag har problem med beroenden" - Använd bara Docker, den är helt fristående och har ett headless-läge,
   lägg till parametern  i slutet av docker run-kommandot för mer information. `--help`
- "Jag har ett problem med avklippt ljud!" - VÄNLIGEN SKAPA ETT ÄRENDE OM DETTA,
   vi talar inte alla språk och behöver råd från användare för att finjustera logiken för meningsdelning.😊
- "Sökvägen till den här ebook2audiobook-mappen är för lång", eller stannar piper med `Error processing file '.../phontab'`?
   Piper läser sina espeak-ng-data från `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` på Windows) och kan inte öppna den efter 159 byte (229 på Windows),<br>
   så själva mappvägen får vara högst 98 tecken på Linux/MacOS, 179 på Windows (ett icke-ASCII-tecken räknas som 2 till 4).<br>
   Startskripten kontrollerar det vid varje start, innan de installerar något, och stannar i en längre mapp, även en installerad sådan.<br>
   Flytta mappen till en kortare sökväg, dess `python_env` och modeller flyttas med den (pip / pipx / Nix: ställ sedan in `E2A_HOME` till dess nya sökväg).

## ***** FÄRDPLAN *****
- Alla funktioner öppna för offentliga bidrag ⭐
- All hjälp från personer som talar något av de språk som stöds för att hjälpa oss förbättra modellerna ⭐
- [x] Förhandsgranska block/kapitel innan konverteringen startar
- [x] Redigering per konverterad mening för kirurgisk textändring
- [x] Generera musikintros, mellanspel och slut; redigera mellanspel och slut
- [x] Integrering av SML-taggar för röst, paus, avbrott och fler ändringar
- [x] Info om parametrarna -h -help på olika språk
- [x] OCR-skanning för PDF / JPG / BMP / PNG / TIFF
- [x] Notebooks-mapp [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Få kinesisk textdelning att inte dela ord och förbättra pausernas timing [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfil
- [x] Docker komponera
- [x] Podman komponera
- [x] Kaggle-notebook
- [x] Google Colab-notebook
- [x] Audiobookshelf-integrering
- [x] Alternativ för e-boksöversättning
- [x] Val av utdataformat
- [x] Konvertering med multiprocessing
- [x] Batchkonvertering av en e-boksmapp
- [x] Detektering av GPU-enhet
- [x] Denoise alla bakgrundsreferensljud för uppladdning av röstkloning
- [x] Anpassad finjusterad modelluppladdning

#### Användarförfrågningar
- [ ] Lägg till en europeisk portugisisk språkmodell för åtminstone xttsv2, fairseq, vits, piper (hjälp välkomnas)
- [ ] Lägg till en sindhi-språkmodell för åtminstone xttsv2, fairseq, vits, piper (hjälp välkomnas)

#### TTS-motorer
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1)
- [x] FireRed Audio/FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fisk-tal / fiskljud (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Vågen-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), vikter CC BY-NC 4.0 (endast för icke-kommersiell användning)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1)
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Konfutse4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Punkter TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Ficka TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradiumfonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Supertonisk (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITSAR (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlödTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1)
- [x] Sköldpadda (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zon os2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zon os3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Skälla (https://github.com/suno-ai/bark)[cite: 1]
- [x] DinTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini på audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme-översättning
- [x] Arabiska (ara)
- [x] Kinesiska (zho)
- [x] Engelska (eng)
- [x] Spanska (spa)
- [x] Franska (från)
- [x] Tyska (DEU)
- [x] Italienska (ita)
- [x] Portugisiska (por)
- [x] Polska (pol)
- [x] Turkiska (tur)
- [x] Ryska (rus)
- [x] Nederländska (nld)
- [x] Tjeckiska (ces)
- [x] Japanska (jpn)
- [x] Hindi (hin)
- [x] Bengali (ben)
- [x] Ungerska (hun)
- [x] Koreanska (kor)
- [x] Vietnamesiska (VIE)
- [x] Svenska (Swe)
- [x] Persiska (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonesiska (ind)
- [x] Slovakiska (slk)
- [x] Kroatiska (hrv)

#### 💻 OS-kompatibilitet
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (stöds inte)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac med Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Att medverka
Innan du öppnar ett problem eller en pull-begäran, läs [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Python-kodens normaliseringsregler,
arbetsflöde för förgrenings- och pull-begäran, GUI-förklaringar och README-översättningar, lägga till en TTS-motor, testa.

## Hårdvarudonation för betatester sökes
Vi tar emot alla typer av hårdvara för att testa vår utveckling, till exempel:
- Nvidia stödjande cuda >= 11,8
- XPU-intelkort
- ROCm AMD-kort som stöder ROCm >=5,7
- Bärbar dator HP Fury G10/G11 eller Dell 7780 I7 eller I9

## Omfang
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) - En djupinlärningsverktygslåda för text-till-tal, stridstestad inom forskning och produktion.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) - Snabb och lokal neural text-till-tal-motor.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferenskod för Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) – ggml-inferenskod för Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) - En allt-i-ett, ren C++ inferensmotor för ljudmodeller, som drivs av ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) – Google Magentas musikmodell, som används för intermezzon vid sidan av MusicGen (vikter CC BY 4.0).

<a id="special-thanks"></a>
## Särskilt tack
Till alla ekonomiska och kodbidragsgivare bidrar varje bidrag och förslag till att förbättra kvaliteten på E2A.