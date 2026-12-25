<a id="ebook2audiobook"></a>
# 📚 Z e-knihy na audioknihu (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

CPU/GPU prevodník z e-knihy na audioknihu s kapitolami a metadátami<br/>
s využitím pokročilých TTS enginov a mnohého ďalšieho.<br/>
Podporuje klonovanie hlasu a 1696 jazykov!
> Dôležité
**Tento nástroj je určený len na použitie s e-knihami bez DRM, získanými legálne.** <br>
Autori nenesú zodpovednosť za akékoľvek zneužitie tohto softvéru ani za prípadné právne následky. <br>
Používajte tento nástroj zodpovedne a v súlade so všetkými platnými zákonmi.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Vďaka podpore vývojárov ebook2audiobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Spustiť lokálne
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)pokyny).
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Spustenie vzdialene
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Grafické rozhranie (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Kliknite pre zobrazenie obrázkov webového GUI</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Ukážky

**Ukážka nového predvoleného hlasu**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Viac ukážok</summary>

**Hlas ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Hlas daždivého dňa**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Hlas Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Hlas Davida Attenborougha** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Príklad**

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
## Funkcie
- 🔧 **Podporované nástroje TTS**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Prevod viacerých formátov súborov**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textové pole** na priamy prevod krátkeho textu na zvuk
- 🔍 **OCR skenovanie** pre súbory s textovými stránkami vo forme obrázkov
- 🔊 **Vysokokvalitný prevod textu na reč**, od takmer reálneho času po takmer skutočný hlas
- 🗣️ **Voliteľné klonovanie hlasu** pomocou vlastného hlasového súboru
- 🌐 **Podporuje 1 696 jazykov** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Vhodné pre obmedzené zdroje** — beží na **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Výstupné formáty audioknihy**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **Podpora SML tagov** — jemné ovládanie prerušení, páuz, prepínania hlasu a ďalšieho ([see below](#sml-tags-available))
- 🧩 **Voliteľný vlastný model** pomocou vášho vlastného natrénovaného modelu (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Doladené prednastavené modely** natrénované tímom E2A<br/>
     <i>(Kontaktujte nás, ak potrebujete ďalšie doladené modely, alebo ak chcete zdieľať tie svoje v oficiálnom zozname predvolieb)</i>


<a id="hardware-requirements"></a>
##  Hardvérové požiadavky
- 2 GB RAM min., 8 GB odporúčané.
- 1 GB VRAM min., 4 GB odporúčané.
- Povolená virtualizácia pri spustení vo Windows (iba Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Moderné TTS enginy sú na CPU veľmi pomalé, používajte teda TTS nižšej kvality ako YourTTS, Tacotron2 atď.</i>

<a id="supported-languages"></a>
## Podporované jazyky
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Podporované formáty e-kníh
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Najlepšie výsledky**: `.epub` alebo `.mobi` pre automatickú detekciu kapitol

<a id="output-and-process-formats"></a>
## Formáty výstupu a spracovania
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Formát spracovania je možné zmeniť v lib/conf.py

## Dostupné SML tagy
- `[break]` — ticho (náhodný rozsah **0.3–0.6 sec.**)
- `[pause]` — ticho (náhodný rozsah **1.0–1.6 sec.**)
- `[pause:N]` — pevná pauza (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — prepnutie hlasu z predvoleného alebo vybraného hlasu z GUI/CLI
- `[emotion:sadness]...[/emotion]` – len Zonos2 a Zonos3: emócia pre pasáž (radosť, smútok, znechutenie, strach, prekvapenie, hnev, iné, neutrálne; Zonos3 tiež pokoj, zmätenosť) alebo kombinácia ako `[emotion:sadness=0.7,neutral=0.3]`; ostatné nástroje ju ignorujú

**Pozrite si náš ďalší repozitár venovaný automatickému pridávaniu SML do vašej e-knihy -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> Dôležité
**Skôr než nahlásite problém s inštaláciou alebo chybu, dôkladne prehľadajte záložku otvorených a uzavretých issues<br>
aby ste sa uistili, že váš problém ešte neexistuje.**

Upozornenie
**Formát EPUB postráda akúkoľvek štandardnú štruktúru definujúcu, čo je kapitola, odsek, predslov atď.<br>
Preto by ste mali najprv ručne odstrániť všetok text, ktorý nechcete prevádzať na zvuk.**


<a id="instructions"></a>
### Pokyny
1. **Naklonujte repozitár**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Nainštalujte / Spustite ebook2audiobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Poznámka pre používateľov MacOS: na inštaláciu chýbajúcich programov sa inštaluje homebrew.</i>
     
   - **Spúšťač pre Mac**  
     Dvakrát kliknite na `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     alebo
     Dvakrát kliknite na `ebook2audiobook.cmd`

     <i>Poznámka pre používateľov Windows: na inštaláciu chýbajúcich programov bez administrátorských oprávnení sa inštaluje scoop.</i>
   
1. **Otvorte webovú aplikáciu**: Kliknite na adresu URL uvedenú v termináli pre prístup k webovej aplikácii a prevod e-kníh. `http://localhost:7860/`
2. **Pre verejný odkaz**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (všetky OS, iba raz nainštalované a s pythonom v priečinku python_env)

> Dôležité
**Ak je skript zastavený a znovu spustený, musíte obnoviť svoje grafické rozhranie Gradio<br>
aby sa webová stránka mohla znovu pripojiť k novému pripojovaciemu socketu.**

<a id="pip-install"></a>
### Inštalácia pomocou nástroja pip/pipx
Ďalší spôsob inštalácie a spustenia nástroja ebook2audiobook bez klonovania repozitára: pip nainštaluje príkaz `ebook2audiobook`<br>
(všetky operačné systémy, akákoľvek verzia Pythonu 3.8 a novšia). Klonovaný repozitár s vyššie uvedenými spúšťacími skriptmi naďalej funguje rovnakým spôsobom.

1. **Nainštalujte príkaz** z PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   alebo s UV žiarením
   ```bash
   uv tool install ebook2audiobook
   ```
   alebo s semenom
   ```bash
   pip install ebook2audiobook
   ```
   <i>V prípade najnovšieho kódu, ktorý ešte nebol vydaný, použite `git+https://github.com/DrewThomasson/ebook2audiobook.git` namiesto `ebook2audiobook`.</i>

2. **Nainštalujte/spustite nástroj ebook2audiobook** s rovnakými možnosťami ako spustiteľné skripty:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Ak sa príkaz nenašiel (priečinok so skriptmi nástroja pip nie je vo vašej premennej PATH): `python -m ebook2audiobook`

- Pri prvom spustení sa ebook2audiobook skopíruje do priečinka `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` v systéme Windows) a nainštaluje sa tam<br>
  so svojím spúšťacím skriptom, presne tak, ako by to urobili `./ebook2audiobook.command` alebo `ebook2audiobook.cmd`.
- Ak chcete použiť iný priečinok, nastavte `E2A_HOME` pred prvým spustením a ponechajte ho nastavený aj pre ďalšie spustenia.<br>
  (t. j. `export E2A_HOME=/data/ebook2audiobook` v systéme Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook` a potom nový terminál v systéme Windows).<br>
  Zabezpečte, aby bola jeho cesta krátka: maximálne 98 znakov v systéme Linux/MacOS, 179 znakov v systéme Windows, pozri [Common Issues](#common-issues).
- Tento priečinok je bežný priečinok ebook2audiobook: `./ebook2audiobook.command` (`./e2a.sh`) a `ebook2audiobook.cmd` (`e2a.cmd`) v ňom tiež fungujú.
- Ak sa v tomto priečinku už nachádza klonovaná alebo stiahnutá kniha ebook2audiobook, spustí sa tak, ako je, a nástroj pip ju nikdy nezmení.
- Relatívne cesty zadané pre `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` a `--output_dir`<br>
  sa načítajú z priečinka, v ktorom zadáte príkaz.
- Nie je potrebné deaktivovať vaše prostredie venv alebo conda env: ebook2audiobook vždy beží vo svojom vlastnom prostredí `python_env`.
- **Docker**: `ebook2audiobook --script_mode build_docker` (voliteľne s `--docker_mode compose` alebo `--docker_mode podman`)<br>
  vytvorí obraz z tohto priečinka. Spustite príkazy `docker run` / `docker compose`, ktoré sa zobrazia aj z tohto priečinka:<br>
  ich `./ebooks`, `./audiobooks`... pripojenia a súbory Compose sú k nim relatívne. Obrázok používa rovnaké možnosti,<br>
  s cestami vo vnútri kontajnera (`/app/...`), pozri [Docker](#docker).
- **Aktualizácia**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` alebo `pip install -U ebook2audiobook`.<br>
  Pri ďalšom spustení sa aktualizujú súbory aplikácie a zachovajú sa `python_env`, modely, hlasy, audioknihy a všetko, čo ste pridali do priečinka.
- **Odinštalovať**: `pip uninstall`, `pipx uninstall` alebo `uv tool uninstall` odstráni iba príkaz:<br>
  Priečinok a jeho gigabajty modelov zostávajú. Najskôr odinštalujte nástroj ebook2audiobook pomocou samotného príkazu:
  1. Presuňte svoje audioknihy z podsložky `audiobooks` tejto zložky: všetko v tejto zložke sa odstráni.
  2. `ebook2audiobook --uninstall`<br>
     Spustí sa odinštalátor priečinka, ktorý vás požiada o potvrdenie a potom odstráni skratky a programy, ktoré nainštaloval<br>.
     (uvedené v `.installed`) a obsah priečinka, potom priečinok odstráni.
  3. Spustite príkaz, ktorý sa zobrazí ako posledný, aby ste odstránili samotný nástroj `ebook2audiobook`. Spôsob odstránenia závisí od toho, ako ste ho nainštalovali:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` alebo `pip uninstall ebook2audiobook`.
  4. Ak ste vytvorili obrazy Docker: `docker rmi athomasson2/ebook2audiobook:<tag>` a `docker volume rm e2a_venvs`<br>
     (s Podmanom: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` a `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Základné použitie
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (všetky OS)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Cesta k súboru vašej e-knihy
  - **[--voice]**: Cesta k súboru pre klonovanie hlasu (voliteľné)
  - **[--language]**: Kód jazyka v ISO-639-3 (napr.: ita pre taliančinu, eng pre angličtinu, deu pre nemčinu...).<br>
    Predvolený jazyk je eng a --language je voliteľný pre predvolený jazyk nastavený v ./lib/lang.py.<br>
    Podporované sú aj dvojpísmenové kódy ISO-639-1.


<a id="example-of-custom-model-zip-upload"></a>
###  Príklad nahratia vlastného modelu v zipe
  (musí ísť o súbor .zip obsahujúci povinné súbory modelu. Príklad pre XTTSv2: config.json, model.pth, vocab.json a ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Poznámka: ref.wav vášho vlastného modelu je vždy hlas zvolený na prevod</i>
     
- **<custom_model_path>**: Cesta k súboru `model_name.zip`,
      ktorý musí obsahovať (podľa TTS enginu) všetky povinné súbory<br>
      (pozri ./lib/models.py).

### Podrobný návod so zoznamom všetkých dostupných parametrov
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (všetky OS)
     ```bash
     ebook2audiobook --help
     ```
   - **Alebo pre všetky OS**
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

POZNÁMKA: v režime gradio/gui zrušíte prebiehajúci prevod jednoducho kliknutím na [X] v komponente na nahranie e-knihy.
TIP: ak je potrebná o niečo dlhšia pauza, pridajte '[pause:3]' pre 3 s atď.

<a id="docker"></a>
### Docker
1. **Naklonujte repozitár**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Zostavte kontajner**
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
4. **Spustite kontajner:**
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
- POZNÁMKA: MPS nie je v Dockeri sprístupnené, preto je nutné použiť CPU
- POZNÁMKA: pomenovaný zväzok `e2a_venvs` uchováva moduly TTS nainštalované vo vlastnom virtuálnom prostredí (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS atď.)
  medzi spusteniami kontajnera, takže sa zakaždým znova neinštalujú. Na ich resetovanie: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Nástroje
Samostatné nástroje spúšťané vlastným Pythonom e2a (`python_env`, vytvorený pri prvom spustení e2a).

<a id="preload-models"></a>
### Predbežné stiahnutie modelov pre offline inštalácie: `tools/preload_models.py`
Stiahne všetky modely, ktoré e2a používa (TTS enginy a ich doladené verzie, prevod hlasu, stanza, pyannote, demucs,
izolátor hlasu, hudobné medzihry, balíky Argos-Translate, údaje Tesseract, Jieba a hlasy) do jedného priečinka usporiadaného
presne ako `./models`, napr. na USB kľúč. Na offline počítači skopírujte tento priečinok do `./models` v e2a
a priečinok `voices` zapísaný vedľa neho do `./voices` v e2a.
Každá dokončená úloha sa zaznamená do `<models_dir>/.e2a_downloads.json`: opätovné spustenie preskočí hotové a znova spustí
prerušené (ctrl-c, pád, odpojený kľúč) po odstránení jeho čiastočných súborov.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` vypíše úlohy a ich stav (hotovo, prerušené, čaká) bez sťahovania čohokoľvek.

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
### Preklad e-kníh mimo e2a: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Preloží súbory EPUB/AZW3, celý priečinok (`-r` pre jeho podpriečinky) alebo zoznam ciest (`@list.txt`)
do preložených e-kníh, offline, pomocou pluginu calibre Argos Translate dodávaného v
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Nezávislé od prevodu na audioknihu: zapisuje iba e-knihy.
Vyžaduje calibre (ktoré e2a už potrebuje) a beží na `python_env` a balíkoch argos-translate z e2a:
jazykový pár, ktorý e2a už používa, sa znova nesťahuje, chýbajúci sa stiahne pri prvom použití.
Plugin sa pri prvom použití nainštaluje do vlastného profilu calibre e2a (`./run`), vaše calibre zostane nedotknuté.
`--to fra,ara,spa` prekladá do viacerých jazykov naraz, jedna e-kniha na jazyk, a `--to all` do všetkých
jazykov dosiahnuteľných zo zdroja (`--from`, inak vlastný jazyk každej knihy; s `--no_download` iba nainštalované jazykové páry).
`--list --from eng` vypíše jazyky, do ktorých sa prekladá z angličtiny (nainštalované, na stiahnutie alebo cez angličtinu pre
iný zdrojový jazyk).
Ostatné formáty, ktoré číta `ebook-convert` z calibre (PDF, DOCX, MOBI, TXT, ...), sa raz prevedú do EPUB, pred
prvým jazykom, a preložia sa ako EPUB: `--from` je potrebný, keď neuvádzajú žiadny jazyk, čo sa pri PDF a TXT často stáva.
Bez `-o` alebo `--output_dir` sa každý preklad uloží vedľa svojej knihy ako `<name>.<lang>.<ext>`,
a kniha, ktorej preklad už existuje, sa preskočí (`--overwrite` na nový preklad).
Spúšťače v priečinku `tools/` spúšťajú `tools/translate_ebook/translate_ebook.py` s `python_env`, netreba nič aktivovať,
z ľubovoľného priečinka (relatívne cesty sa berú od miesta spustenia):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Alebo priamo s Pythonom z `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Ak sa spustí iným Pythonom,
     skript sa sám znova spustí s tým z `python_env`.
   - **Docker**: spustite ho vnútri kontajnera e2a, napr. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     s cestami, ako ich vidí kontajner.
   - **Rýchlosť**: argostranslate beží na vlastných predvolených nastaveniach (CTranslate2 volí vlákna a najrýchlejší typ výpočtu,
     int8 na CPU), nie na jednom vlákne e2a vo float32. Na prepísanie nastavte `ARGOS_INTRA_THREADS` alebo `ARGOS_COMPUTE_TYPE`.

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
### Skontrolujte audioknihu z hľadiska halucinácií: `tools/check_audiobook_hallucinations.py`
Uvádza vety dokončenej audioknihy e2a, ktoré neobsahujú svoj text: nezrozumiteľné zvuky, slovo alebo fráza vyslovené dvakrát
alebo vynechaný, mumlanie pred textom alebo po ňom, veta, ktorá je na daný text príliš dlhá alebo príliš krátka (XTTS a ostatné
autoregresívne nástroje to robia občas). Iba hlásenie: Audiokniha sa nemení, vy rozhodnete, čo chcete prepracovať.
Prečíta `.vtt` e2a, ktoré sú napísané vedľa každej audioknihy (jedna značka na vetu), prepíše každú vetu s
`facebook/mms-1b-all` (1 162 jazykov, približne 4 GB, pri prvom použití sa stiahne do `./models/tts`) a porovnáva
písmen oboch textov, romanizovaných, takže funguje akékoľvek písmo. Obmedzenia vyplývajú zo samotnej knihy (mediány všetkých jej
vety), mená alebo náročný text ich zvyšujú pre celú knihu, zatiaľ čo halucinácia vyniká.
Vety kratšie ako 10 písmen a tie, ktoré stále obsahujú číslice, prechádzajú len kontrolou dĺžky, rovnako ako jazyk, ktorý MMS nepozná.
Chýbajúce slovo s 5 alebo viacerými písmenami je zachytené (všetkých 19 viet vytvorených pomocou technológie XTTS, ktoré boli prečítané s vynechaným slovom), raz počas krátkeho časového úseku
zvuku okolo neho potvrdzuje, že tam nie je: rozpoznávač vynechá slovo na začiatku alebo na konci dlhej vety
ktoré počuje samo od seba. Chýbajúce slovo s 3 alebo 4 písmenami väčšinou nie je: rozpoznávač vynecháva krátke slová aj v prípade kvalitného zvuku.
Každá označená veta sa vytlačí hneď, ako sa nájde, a všetky sa opäť uvedú v tabuľke na konci podľa ich bloku a
čísla viet podľa ich očíslovania v systéme e2a (od 0). Každá veta so svojím problémom, svojím textom, tým, čo bolo namiesto toho počuté, a
jeho miery sú uložené v `<audiobook>.hallucinations.json`. Počas jeho prebiehania sa veta posudzuje na základe predchádzajúcich viet
to, tabuľka v celej knihe: veta vytlačená skôr môže byť na konci vymazaná, ako to uvádza riadok pod tabuľkou. Čísla pochádzajú z `.vtt` (e2a pomenúva každý signál `block <n> sentence <n>`); v audioknihe vytvorenej predtým,
Bloky sa počítajú z jeho kapitol, pričom sa po jednom bloku vynechá konverzia.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Priečinok označuje každý audioknihu v ňom, ktorá má svoj `.vtt` (všetky časti rozdelenej audioknihy).
   - `--language` je potrebné pre preloženú knihu: jej jazykový štítok zachováva jazyk elektronickej knihy.
   - **Zariadenie**: `--device` preberá názvy e2a, `cpu`, `cuda`, `rocm`, `xpu`, `mps` alebo `jetson` (polovičná presnosť na
     grafické procesory, ale MPS). V predvolenom nastavení je to ten, pre ktorý bol e2a nainštalovaný, a CPU, keď ho nie je možné použiť.
   - **Rýchlosť**: Spracovanie 7,6 minúty zvuku trvalo 2,3 až 5,4 minúty na 4 jadrovom procesore CPU. Pri celej knihe je vhodnejšie použiť grafický procesor GPU.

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
Môžete nahrať akýkoľvek hlasový zvuk v ktoromkoľvek z podporovaných zvukových formátov, ideálne trvanie je približne 1 až 5 miliónov.
Nezáleží na tom, či má nahrávka hlučné pozadie alebo cez ňu hrá hudba — E2A hlas vyčistí za vás.
Pozadie sa predvolene odstráni pomocou nástroja demucs (htdemucs) alebo pomocou nástroja [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
v súbore audio.cpp s `default_voice_separation_engine = 'voice_isolator'` v `lib/conf.py` (ak ho nie je možné spustiť, prevezme ho demucs).

Vstavaný zoznam klonovaných hlasov je prevažne v angličtine. Ak potrebujete, aby hlasy v iných jazykoch boli oficiálne
pridané do zoznamu, kontaktujte nás a po kontrole ich pridáme.

<a id="fine-tuned-tts-models"></a>
## Doladené (fine-tuned) TTS modely
<a id="fine-tune-your-own-tts-model"></a>
#### Dolaďte svoj vlastný model TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Odšumenie tréningových dát

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Kolekcia doladených TTS modelov

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Pre vlastný model XTTSv2 je povinný referenčný zvukový klip hlasu:

## Vaša vlastná úprava Ebook2Audiobook
Môžete ľubovoľne upravovať libs/conf.py a pridávať či odstraňovať nastavenia, ktoré chcete. Ak to plánujete, jednoducho si urobte
kópiu pôvodného conf.py, aby ste pri každej aktualizácii ebook2audiobook mohli zálohovať svoj upravený conf.py a vrátiť
pôvodný. Rovnaký postup musíte naplánovať aj pre models.py. Ak chcete zo svojho vlastného modelu
urobiť oficiálny doladený model ebook2audiobook, kontaktujte nás a my ho pridáme do zoznamu predvolieb.

<a id="reverting-to-older-versions"></a>
## Návrat k starším verziám
Vydania nájdete -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Časté problémy:
- Moje GPU NVIDIA/ROCm/XPU/MPS nie je detekované?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU je pomalé (lepšie na serverovom SMP CPU), zatiaľ čo GPU môže mať takmer prevod v reálnom čase.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Nemá však klonovanie hlasu zero-shot a hlasy sú kvality Siri, ale na CPU je oveľa rýchlejšie).
- „Mám problémy so závislosťami“ - Použite jednoducho Docker, je úplne samostatný a má režim headless,
   pre viac informácií pridajte na koniec príkazu docker run parameter . `--help`
- „Mám problém s oREZaným zvukom!“ - PROSÍM, NAHLÁSTE TO AKO ISSUE,
   nehovoríme každým jazykom a potrebujeme rady používateľov, aby sme doladili logiku delenia viet.😊
- „Cesta k tomuto priečinku ebook2audiobook je príliš dlhá“ alebo sa Piper zastaví pri `Error processing file '.../phontab'`?
   Piper číta svoje údaje espeak-ng z `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` v systéme Windows) a nemôžete ho otvoriť po 159 bajtov (229 v systéme Windows),<br>
   Preto musí mať samotná cesta k priečinku najviac 98 znakov v systéme Linux/MacOS a 179 znakov v systéme Windows (znak, ktorý nie je znakom ASCII, sa počíta ako 2 až 4 znaky).<br>
   Spúšťacie skripty ju kontrolujú pri každom spustení, pred inštaláciou čohokoľvek, a zastavia sa v dlhšom priečinku, aj v nainštalovanom.<br>
   Presuňte priečinok na kratšiu cestu. Jeho `python_env` a modely sa presunú spolu s ním (pip / pipx / Nix: potom nastavte `E2A_HOME` na jeho novú cestu).

## ***** PLÁN ROZVOJA *****
- Všetky funkcie otvorené verejným príspevkom ⭐
- Akákoľvek pomoc od ľudí hovoriacich niektorým z podporovaných jazykov, aby nám pomohli vylepšiť modely ⭐
- [x] Náhľad blokov/kapitol pred začatím prevodu
- [x] Úprava po prevedenej vete pre chirurgickú zmenu textu
- [x] Generovanie hudobných úvodov, medzihier a koncov; úprava medzihier a koncov
- [x] Integrácia SML tagov pre hlas, pauzu, prerušenie a ďalšie zmeny
- [x] Informácie o parametroch -h -help v rôznych jazykoch
- [x] OCR skenovanie pre PDF / JPG / BMP / PNG / TIFF
- [x] Priečinok notebookov [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Zabezpečiť, aby delenie čínskeho textu nerozdeľovalo slová, a zlepšiť načasovanie páuz [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker zložiť
- [x] Podman zložiť
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrácia s Audiobookshelf
- [x] Možnosť prekladu e-knihy
- [x] Možnosti výstupného formátu
- [x] Prevod s multiprocessingom
- [x] Dávkový prevod priečinka e-kníh
- [x] Detekcia zariadenia GPU
- [x] Znížiť šum akéhokoľvek referenčného zvuku na pozadí pre nahrávanie hlasového klonovania
- [x] Vlastné doladené nahrávanie modelu

#### Žiadosti používateľov
- [ ] Pridať jazykový model európskej portugalčiny aspoň pre xttsv2, fairseq, vits, piper (pomoc vítaná)
- [ ] Pridať jazykový model sindhčiny aspoň pre xttsv2, fairseq, vits, piper (pomoc vítaná)

#### Motory TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fish-speech / Fish Audio (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1)
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1)
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1)
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), váhy CC BY-NC 4.0 (iba na nekomerčné použitie)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Konfucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1)
- [x] Bodky TTS (https://github.com/dot-audio/dots-tts)[cite: 1)
- [x] GPT-SOVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1)
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1)
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1)
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Vreckový TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1)
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Supertonic (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1)
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1)
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1)
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Korytnačka (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zóna 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kôra (https://github.com/suno-ai/bark)[cite: 1)
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini na audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Preklad súboru Readme
- [x] Arabčina (ara)
- [x] Čínština (zho)
- [x] Angličtina (ENG)
- [x] Španielčina (kúpele)
- [x] Francúzština (fra)
- [x] Nemčina (deu)
- [x] Taliančina (ita)
- [x] Portugalčina (por)
- [x] Poľština (pol)
- [x] Turečtina (tur)
- [x] Ruština (rus)
- [x] Holandčina (nld)
- [x] Čeština (ces)
- [x] Japončina (jpn)
- [x] Hindčina (hin)
- [x] Bengálčina (BEN)
- [x] Maďarčina (HUN)
- [x] Kórejčina (kor)
- [x] Vietnamčina (vie)
- [x] Švédčina (swe)
- [x] Perzština (fas)
- [x] Jorubčina (yor)
- [x] Svahilčina (swa)
- [x] Indonézština (ind)
- [x] Slovenčina (slk)
- [x] Chorvátčina (hrv)

#### Kompatibilita 💻 OS
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (nie je podporované)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac s čipom Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Prispievanie
Pred otvorením problému alebo žiadosti o vytiahnutie si prečítajte [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Pravidlá normalizácie kódu Pythonu,
workflow branch and pull request, GUI legendy a README preklady, pridanie TTS motora, testovanie.

## Hľadáme darovanie hardvéru na beta testy
Prijímame akýkoľvek druh hardvéru na testovanie nášho vývoja, ako napríklad:
- Nvidia podporujúca cuda >= 11,8
- XPU Intel karty
- Karty ROCm AMD podporujúce ROCm >=5,7
- Notebook HP Fury G10/G11 alebo Dell 7780 I7 alebo I9

## Poďakovanie
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Sada nástrojov na hlboké učenie pre Text-to-Speech, testovaná v boji vo výskume a výrobe.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Rýchly a lokálny neurónový prevod textu na reč.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferenčný kód pre Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- kód inferencie ggml pre Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- All-in-one, čistý C++ inferenčný engine pre audio modely, poháňaný ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Hudobný model od spoločnosti Google Magenta, ktorý sa používa na medzihry okrem modelu MusicGen (váhy CC BY 4.0).

<a id="special-thanks"></a>
## Osobitné poďakovanie
Všetkým finančným a kódovým prispievateľom každý príspevok a návrh pomáha zlepšiť kvalitu E2A.