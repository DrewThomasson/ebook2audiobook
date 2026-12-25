<a id="ebook2audiobook"></a>
# 📚 Livre numérique vers livre audio (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

Convertisseur CPU/GPU de E-Book en livre audio avec chapitres et métadonnées<br/>
en utilisant des moteurs TTS avancés et bien plus encore.<br/>
Prend en charge le clonage vocal et 1696 langues !
> Important
**Cet outil est destiné à être utilisé uniquement avec des livres électroniques non MDR acquis légalement.** <br>
Les auteurs ne sont pas responsables de toute utilisation abusive de ce logiciel ou des conséquences juridiques qui en découlent. <br>
Utilisez cet outil de manière responsable et conformément à toutes les lois applicables.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Merci de soutenir les développeurs d'ebook2audiobook !
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Exécuter localement
Instructions [![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### exécuter à distance
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Interface GUI
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Cliquez pour voir les images de l'interface graphique Web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Démos

**Nouvelle démo vocale par défaut**

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Plus de démos</summary>

**ASMR Voice**

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Rainy Day Voice**

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Voix de Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough Voice**

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Exemple**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## Lisezmoi.md

<a id="table-of-contents"></a>
## Table des matières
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
## Caractéristiques
- 🔧 **Moteurs TTS pris en charge** : `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Convertir plusieurs formats de fichiers** : `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **TextArea** pour convertir directement un texte court en audio
- 🔍 **Numérisation OCR** pour les fichiers avec des pages de texte en tant qu'images
- 🔊 **Du texte à la parole de haute qualité** de la voix en temps quasi réel à la voix en temps quasi réel
- 🗣️ **Clonage vocal facultatif** à l'aide de votre propre fichier vocal
- 🌐 **Prend en charge 1696 langues** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Adapté aux faibles ressources** — fonctionne sur **2 Go de RAM / 1 Go de VRAM (minimum)**
- 🎵 **Formats de sortie des livres audio** : mono ou stéréo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **Tags SML pris en charge** — contrôle fin des pauses, des pauses, de la commutation vocale et plus encore ([see below](#sml-tags-available))
- 🧩 **Modèle personnalisé en option** en utilisant votre propre modèle formé (XTTSv2, VITS, FAIRSEQ, PIPER, autres sur demande)
- 🎛️ **Modèles prédéfinis affinés** formés par l'équipe E2A<br/>
     <i>(Contactez-nous si vous avez besoin de modèles affinés supplémentaires ou si vous souhaitez partager le vôtre avec la liste officielle des préréglages)</i>


<a id="hardware-requirements"></a>
##  Exigences Matérielles
- 2 Go de RAM minimum, 8 Go recommandés.
- 1 Go de VRAM minimum, 4 Go recommandés.
- Virtualisation activée si elle est exécutée sur Windows (Docker uniquement).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (processeur Apple Silicon)

*<i> Les moteurs TTS modernes sont très lents sur le processeur, alors utilisez des TTS de qualité inférieure comme YourTTS, Tacotron2, etc.</i>

<a id="supported-languages"></a>
## Langues prises en charge
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Formats de livres électroniques pris en charge
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Meilleurs résultats** : `.epub` ou `.mobi` pour la détection automatique de chapitre

<a id="output-and-process-formats"></a>
## Formats de sortie et de processus
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Le format du processus peut être modifié dans lib/conf.py

## Balises SML disponibles
- `[break]` — silence (plage aléatoire **0,3-0,6 sec.**)
- `[pause]` — silence (plage aléatoire **1,0-1,6 sec.**)
- `[pause:N]` — pause fixe (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — changer la voix de la voix par défaut ou sélectionnée à partir de l'interface graphique/CLI
- `[emotion:sadness]...[/emotion]` — Zonos2 et Zonos3 uniquement : émotion pour un passage (joie, tristesse, dégoût, peur, surprise, colère, autre, neutre ; Zonos3 également calme, confus) ou un mélange comme `[emotion:sadness=0.7,neutral=0.3]` ; les autres moteurs l'ignorent

**Consultez notre autre dépôt dédié à l'ajout automatique de SML dans votre ebook -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> Important
**Avant de publier une recherche de problème d'installation ou de bogue avec soin dans l'ONGLET des problèmes ouverts et fermés<br>
pour vous assurer que votre problème n'existe pas déjà.**

REMARQUE
**Le format ePub n'a pas de structure standard telle qu'un chapitre, un paragraphe, une préface, etc.<br>
Vous devez donc d'abord supprimer manuellement tout texte que vous ne souhaitez pas convertir en audio.**


<a id="instructions"></a>
### Instructions
1. **Cloner le dépôt**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Installer / Exécuter ebook2audiobook** :

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Note pour les utilisateurs de MacOS : homebrew est installé pour installer les programmes manquants.</i>
     
   - **Lanceur Mac**
     Double clic `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     ou
     Double-cliquez sur `ebook2audiobook.cmd`

     <i>Remarque pour les utilisateurs de Windows : scoop est installé pour installer les programmes manquants sans privilèges d'administrateur.</i>
   
1. **Ouvrez l'application Web** : cliquez sur l'URL fournie dans le terminal pour accéder à l'application Web et convertir les livres électroniques. `http://localhost:7860/`
2. **Pour le lien public** :
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (tous les systèmes d'exploitation, uniquement une fois installé et avec le Python de son dossier python_env)

> Important
**Si le script est arrêté et exécuté à nouveau, vous devez actualiser votre interface graphique gradio<br>
pour permettre à la page Web de se reconnecter à la nouvelle prise de connexion.**

<a id="pip-install"></a>
### Installer avec pip/pipx
Une autre façon d'installer et de lancer ebook2audiobook, sans cloner le dépôt : pip installe la commande `ebook2audiobook`<br>
(tous les systèmes d’exploitation, n’importe quelle version de Python 3.8 ou ultérieure). Le dépôt cloné avec ses scripts de lancement ci-dessus continue de fonctionner de la même manière.

1. **Installer la commande** à partir de PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   ou avec des UV
   ```bash
   uv tool install ebook2audiobook
   ```
   ou avec un pépin
   ```bash
   pip install ebook2audiobook
   ```
   <i>Pour le dernier code qui n'a pas encore été publié, utilisez `git+https://github.com/DrewThomasson/ebook2audiobook.git` au lieu de `ebook2audiobook`.</i>

2. **Installer/Exécuter ebook2audiobook**, avec les mêmes options que les scripts de lancement :
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Si la commande est introuvable (le dossier des scripts de pip ne figure pas dans votre PATH) : `python -m ebook2audiobook`

- Au premier démarrage, ebook2audiobook est copié dans `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` sous Windows) et installé à cet emplacement<br>
  avec son script de lancement, exactement comme le feraient `./ebook2audiobook.command` ou `ebook2audiobook.cmd`.
- Pour utiliser un autre dossier, définissez-le `E2A_HOME` avant le premier démarrage et conservez-le pour les suivants<br>
  (c'est-à-dire `export E2A_HOME=/data/ebook2audiobook` sur Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook` puis un nouveau terminal sur Windows).<br>
  Gardez son chemin d'accès court : 98 caractères au maximum sous Linux/MacOS, 179 sous Windows, voir [Common Issues](#common-issues).
- Ce dossier est un dossier ebook2audiobook standard : `./ebook2audiobook.command` (`./e2a.sh`) et `ebook2audiobook.cmd` (`e2a.cmd`) y fonctionnent également.
- Si ce dossier contient déjà un ebook2audiobook cloné ou téléchargé, il est lancé tel quel et pip ne le modifie jamais.
- Chemins relatifs donnés à `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` et `--output_dir`<br>
  sont lus à partir du dossier dans lequel vous saisissez la commande.
- Pas besoin de désactiver votre environnement virtuel ou votre environnement Conda : ebook2audiobook fonctionne toujours dans son propre `python_env`.
- **Docker** : `ebook2audiobook --script_mode build_docker` (éventuellement avec `--docker_mode compose` ou `--docker_mode podman`)<br>
  compile l'image à partir de ce dossier. Exécutez également les commandes `docker run` / `docker compose` qu’il affiche à partir de ce dossier :<br>
  leurs `./ebooks`, `./audiobooks`... montages et les fichiers compose sont relatifs à celui-ci. L'image prend les mêmes options,<br>
  avec des chemins à l’intérieur du conteneur (`/app/...`), voir [Docker](#docker).
- **Mise à jour** : `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` ou `pip install -U ebook2audiobook`.<br>
  Au prochain démarrage, les fichiers de l'application seront mis à jour et `python_env`, les modèles, les voix, les livres audio et tout ce que vous avez ajouté au dossier seront conservés.
- **Désinstaller** : `pip uninstall`, `pipx uninstall` ou `uv tool uninstall` seuls ne font que supprimer la commande :<br>
  le dossier et ses gigaoctets de modèles restent. Désinstallez d'abord ebook2audiobook avec la commande elle-même :
  1. Déplacez vos livres audio hors du sous-dossier `audiobooks` du dossier : tout le contenu du dossier sera supprimé.
  2. `ebook2audiobook --uninstall`<br>
     Il exécute le programme de désinstallation du dossier, qui vous demande de confirmer, puis supprime les raccourcis et les programmes qu’il a installés<br>
     (répertorié dans `.installed`) et le contenu du dossier, puis il supprime le dossier.
  3. Exécutez la dernière commande affichée pour supprimer `ebook2audiobook` lui-même, ce qui dépend de la manière dont vous l’avez installé :<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` ou `pip uninstall ebook2audiobook`.
  4. Si vous avez créé des images Docker : `docker rmi athomasson2/ebook2audiobook:<tag>` et `docker volume rm e2a_venvs`<br>
     (avec Podman : `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` et `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Utilisation de base
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (tous les systèmes d’exploitation)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]** : Chemin d'accès à votre fichier eBook
  - **[--voice]** : Chemin du fichier de clonage vocal (facultatif)
  - **[--language]** : Code de langue en ISO-639-3 (i.e. : ita pour l'italien, eng pour l'anglais, deu pour l'allemand...).<br>
    La langue par défaut est eng et --language est facultatif pour la langue par défaut définie dans ./lib/lang.py.<br>
    Les codes ISO-639-1 à 2 lettres sont également pris en charge.


<a id="example-of-custom-model-zip-upload"></a>
###  Exemple d'envoi d'un modèle personnalisé en zip
  (doit être un fichier .zip contenant les fichiers obligatoires du modèle. Exemple pour XTTSv2 : config.json, model.pth, vocab.json et ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Remarque : le ref.wav de votre modèle personnalisé est toujours la voix sélectionnée pour la conversion</i>
     
- **<custom_model_path>** : chemin du fichier `model_name.zip`,
      qui doit contenir (selon le moteur tts) tous les fichiers obligatoires<br>
      (voir ./lib/models.py).

### Guide détaillé avec la liste de tous les paramètres utilisables
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (tous les systèmes d’exploitation)
     ```bash
     ebook2audiobook --help
     ```
   - **Ou pour tous les systèmes d'exploitation**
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

REMARQUE : en mode gradio/gui, pour annuler une conversion en cours, cliquez simplement sur le [X] du composant de téléchargement de livre électronique.
ASTUCE : s'il faut une pause plus longue, ajoutez '[pause:3]' pour 3 s, etc.

<a id="docker"></a>
### Docker
1. **Cloner le dépôt** :
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Construire le conteneur**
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
4. **Lancer le conteneur :**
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
- REMARQUE : MPS n'est pas exposé dans Docker, le CPU doit donc être utilisé
- REMARQUE : le volume nommé `e2a_venvs` conserve les moteurs TTS installés dans leur propre environnement virtuel (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, etc.)
  d'une exécution du conteneur à l'autre, ils ne sont donc pas réinstallés à chaque fois. Pour les réinitialiser : `docker volume rm e2a_venvs`

<a id="tools"></a>
## Outils
Outils autonomes, exécutés avec le Python propre à e2a (`python_env`, créé au premier lancement d'e2a).

<a id="preload-models"></a>
### Précharger les modèles pour les installations hors ligne : `tools/preload_models.py`
Télécharge tous les modèles utilisés par e2a (moteurs TTS et leurs fine-tunes, conversion de voix, stanza, pyannote, demucs,
l’isolateur vocal, les interludes musicaux, les paquets argos-translate, les données tesseract, jieba et les voix) dans un seul dossier organisé
exactement comme `./models`, par exemple sur une clé USB. Sur la machine hors ligne, copiez ce dossier dans `./models` d'e2a
et le dossier `voices` écrit à côté dans `./voices` d'e2a.
Chaque tâche terminée est enregistrée dans `<models_dir>/.e2a_downloads.json` : une nouvelle exécution saute ce qui est fait et relance
ce qui a été interrompu (ctrl-c, plantage, clé débranchée) après avoir supprimé ses fichiers partiels.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` liste les tâches et leur état (terminée, interrompue, en attente) sans rien télécharger.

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
### Traduire des ebooks hors d'e2a : `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Traduit des fichiers EPUB/AZW3, un dossier entier (`-r` pour ses sous-dossiers) ou une liste de chemins (`@list.txt`)
en ebooks traduits, hors ligne, avec le plugin calibre Argos Translate fourni dans
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Indépendant de la conversion en livre audio : il n'écrit que des ebooks.
Il nécessite calibre (déjà requis par e2a) et utilise le `python_env` et les paquets argos-translate d'e2a :
une paire de langues déjà utilisée par e2a n'est pas retéléchargée, une paire manquante est téléchargée à la première utilisation.
Le plugin est installé à la première utilisation dans le profil calibre propre à e2a (`./run`), votre calibre reste intact.
`--to fra,ara,spa` traduit en plusieurs langues à la fois, un ebook par langue, et `--to all` dans toutes les
langues atteintes depuis la source (`--from`, sinon la langue de chaque livre ; seulement les paires installées avec `--no_download`).
`--list --from eng` liste les langues vers lesquelles l'anglais traduit (installées, téléchargeables, ou via l'anglais pour
une autre source).
Les autres formats lus par `ebook-convert` de calibre (PDF, DOCX, MOBI, TXT, ...) sont convertis une seule fois en EPUB, avant la
première langue, puis traduits en EPUB : `--from` est nécessaire quand ils n'indiquent aucune langue, comme souvent les PDF et TXT.
Sans `-o` ni `--output_dir`, chaque traduction est enregistrée à côté de son livre sous `<name>.<lang>.<ext>`,
et un livre dont la traduction existe déjà est ignoré (`--overwrite` pour le traduire à nouveau).
Les lanceurs du dossier `tools/` exécutent `tools/translate_ebook/translate_ebook.py` avec `python_env`, rien à activer,
depuis n'importe quel dossier (les chemins relatifs partent de l'endroit où il est lancé) :
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Ou directement avec le Python de `python_env` : `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows : `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Lancé avec un autre Python,
     le script se relance lui-même avec celui de `python_env`.
   - **Docker** : exécutez-le dans le conteneur e2a, par ex. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     avec les chemins vus depuis le conteneur.
   - **Vitesse** : argostranslate utilise ses propres réglages par défaut (CTranslate2 choisit les threads et le type de calcul le plus rapide,
     int8 sur CPU), et non le thread unique en float32 d'e2a. Définissez `ARGOS_INTRA_THREADS` ou `ARGOS_COMPUTE_TYPE` pour les remplacer.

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
### Vérifiez qu'un livre audio ne contient pas d'hallucinations : `tools/check_audiobook_hallucinations.py`
Répertorie les phrases d'un livre audio e2a terminé qui ne prononcent pas leur texte : charabia, un mot ou une expression prononcés deux fois
ou sautée, murmure avant ou après le texte, une phrase bien trop longue ou trop courte pour son texte (XTTS et les autres
les moteurs autorégressifs le font de temps en temps). Rapport uniquement : le livre audio n'est pas modifié, c'est vous qui décidez ce qu'il faut refaire.
Il lit le `.vtt` e2a écrit à côté de chaque livre audio (un repère par phrase), transcrit chaque phrase avec
`facebook/mms-1b-all` (1 162 langues, environ 4 Go, téléchargé dans `./models/tts` lors de la première utilisation) et compare les
lettres des deux textes, romanisées, de sorte que n'importe quelle écriture fonctionne. Les limites proviennent du livre lui-même (les médianes de toutes ses
phrases), des noms ou un texte difficile les font apparaître dans l'ensemble du livre, tandis qu'une hallucination se distingue.
Les phrases de moins de 10 lettres et celles qui contiennent encore des chiffres ne font l’objet que d’un contrôle de la longueur, tout comme les langues que MMS ne connaît pas.
Un mot manquant de 5 lettres ou plus est détecté (les 19 phrases XTTS lues avec un mot manquant), une fois sur une courte période
de l'audio environnant confirme qu'il n'est pas là : le système de reconnaissance omet un mot au début ou à la fin d'une longue phrase
qu'il entend de lui-même. Un mot manquant de 3 ou 4 lettres n'est généralement pas un problème : le système de reconnaissance vocale omet également les mots courts dans les enregistrements audio de bonne qualité.
Chaque phrase signalée est imprimée dès qu'elle est trouvée, puis toutes sont à nouveau répertoriées dans un tableau à la fin, par bloc et
numéros de phrases tels qu'e2a les numérote (à partir de 0). Chaque phrase avec son problème, son texte, ce qui a été entendu à la place et
ses mesures sont enregistrées dans `<audiobook>.hallucinations.json`. Pendant son exécution, une phrase est évaluée par rapport aux phrases précédentes
Le tableau sur l'ensemble du livre : une phrase imprimée plus tôt peut être effacée à la fin, comme l'indique la ligne sous le tableau. Les numéros proviennent du `.vtt` (e2a nomme chaque repère `block <n> sentence <n>`) ; dans un livre audio réalisé précédemment,
Les blocs sont comptés à partir de ses chapitres, après un bloc omis lors de la conversion.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Un dossier vérifie tous les livres audio qu'il contient qui ont leur `.vtt` (toutes les parties d'un livre audio divisé).
   - `--language` est nécessaire pour un livre traduit : sa balise de langue conserve la langue du livre électronique.
   - **Appareil** : `--device` prend les noms d’e2a, `cpu`, `cuda`, `rocm`, `xpu`, `mps` ou `jetson` (demi-précision sur
     les GPU mais MPS). Par défaut, il s’agit de celui pour lequel e2a a été installé, et du processeur lorsque celui-ci ne peut pas être utilisé.
   - **Vitesse** : 7,6 minutes d'audio ont pris entre 2,3 et 5,4 minutes sur 4 cœurs de processeur ; un GPU est la solution pour un livre entier.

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
## Voix clonées
Vous pouvez télécharger n'importe quel audio vocal dans n'importe lequel des formats audio pris en charge, la durée idéale est d'environ 1 à 5 min.
Peu importe si l'enregistrement a un fond bruyant ou de la musique qui y joue — E2A nettoiera la voix pour vous.
L’arrière-plan est supprimé par demucs (htdemucs) par défaut, ou par le [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
sur audio.cpp avec `default_voice_separation_engine = 'voice_isolator'` dans `lib/conf.py` (demucs prend le relais s’il ne peut pas s’exécuter).

La liste des voix clonées intégrée est principalement en anglais. Si vous avez besoin de voix dans d'autres langues pour être officiellement
ajouté à la liste, veuillez nous contacter et nous les ajouterons après vérification.

<a id="fine-tuned-tts-models"></a>
## Modèles TTS affinés
<a id="fine-tune-your-own-tts-model"></a>
#### Affinez votre propre modèle TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Données d'entraînement au débruitage

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Collection TTS affinée

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Pour un modèle personnalisé XTTSv2, un clip audio de référence de la référence vocale est obligatoire :

## Votre propre personnalisation Ebook2Audiobook
Vous êtes libre de modifier libs/conf.py pour ajouter ou supprimer les paramètres que vous souhaitez. Si vous prévoyez de le faire, faites simplement
une copie du fichier conf.py original, donc à chaque mise à jour de ebook2audiobook, vous sauvegarderez votre fichier conf.py modifié et mettrez
revenir à l'original. Vous devez planifier le même processus pour models.py. Si vous souhaitez créer votre propre modèle personnalisé
en tant que modèle officiel ebook2audiobook affiné, veuillez nous contacter et nous l'ajouterons à la liste des préréglages.

<a id="reverting-to-older-versions"></a>
## Revenir à une version antérieure
Les versions publiées sont disponibles -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Questions courantes :
- Mon GPU NVIDIA/ROCm/XPU/MPS n'est pas détecté ? ? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  Le processeur est lent (mieux sur le processeur smp du serveur) tandis que le GPU peut avoir une conversion presque en temps réel.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Il n'y a pas de clonage de voix à zéro, et il s'agit de voix de qualité Siri, mais c'est beaucoup plus rapide sur le processeur).
- "J'ai des problèmes de dépendances" - Utilisez simplement Docker, il est entièrement autonome et dispose d'un mode headless,
   ajoutez le paramètre `--help` à la fin de la commande docker run pour plus d'informations.
- « Je reçois un problème audio tronqué ! « - S'IL VOUS PLAÎT FAIRE UN PROBLÈME À CE SUJET,
   nous ne parlons pas toutes les langues et avons besoin des conseils des utilisateurs pour affiner la logique de fractionnement des phrases.😊
- « Le chemin de ce dossier ebook2audiobook est trop long », ou piper s'arrête avec `Error processing file '.../phontab'` ?
   Piper lit ses données espeak-ng à partir de `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` sous Windows) et ne peut pas l'ouvrir au-delà de 159 octets (229 octets sous Windows),<br>
   Le chemin d’accès au dossier lui-même doit donc comporter 98 caractères au maximum sous Linux/MacOS, et 179 caractères sous Windows (un caractère non ASCII compte pour 2 à 4 caractères).<br>
   Les scripts de lancement le vérifient à chaque démarrage, avant d’installer quoi que ce soit, et s’arrêtent dans un dossier plus long, également installé.<br>
   Déplacez le dossier vers un chemin plus court ; son `python_env` et ses modèles seront déplacés avec lui (pip/pipx/Nix : définissez ensuite `E2A_HOME` sur son nouveau chemin).

## Feuille de route
- Toutes les fonctionnalités ouvertes aux contributions publiques ⭐
- Toute aide de personnes parlant l'une des langues prises en charge pour nous aider à améliorer les modèles ⭐
- [x] Prévisualisez les blocs/chapitres avant de commencer la conversion
- [x] Modifier par phrase convertie pour le changement de texte chirurgical
- [x] Générer des intros de musique, des intermèdes et des fins ; éditer les intermèdes et les fins
- [x] Intégration de balises SML pour la voix, la pause, la pause et d'autres modifications
- [x] -h -help informations sur les paramètres dans différentes langues
- [x] Numérisation OCR pour PDF / JPG / BMP / PNG / TIFF
- [x] Dossier des blocs-notes [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Faire en sorte que le fractionnement du texte chinois ne divise pas les mots et améliore la synchronisation des pauses [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker Compose
- [x] Podman compose
- [x] Carnet Kaggle
- [x] Bloc-notes Google Colab
- [x] Intégration Audiobookshelf
- [x] Option Traduction de livre électronique
- [x] Choix du format de sortie
- [x] Conversion multiprocesseur
- [x] Conversion par lots du dossier ebook
- [x] Détection des dispositifs
- [x] Dénoisez tout son de référence d'arrière-plan pour le téléchargement de clonage vocal
- [x] Téléchargement personnalisé du modèle affiné

#### Demandes utilisateur
- [ ] Ajouter un modèle de langue portugaise européenne pour xttsv2, fairseq, vits, piper au moins (aide bienvenue)
- [ ] Ajouter un modèle en langue sindhi pour xttsv2, fairseq, vits, piper au moins (aide bienvenue)

#### Moteurs TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] Audio FireRed/ FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Voix de poisson/Audio de poisson (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Synthèse vocale audio Higgs (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Synthèse vocale Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), poids CC BY-NC 4.0 (usage non commercial uniquement)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Bavard (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice/CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Indice-tts / Indice TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Points TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Local/Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Synthèse vocale de poche (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Phonon de Gradium (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonique (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Tortue (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zones2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zones3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Écorce (https://github.com/suno-ai/bark)[cite: 1]
- [x] VotreTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini sur audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] Gestion de la réussite des clients 0 https://github.com/SesameAILabs/csm)

#### Traduction du fichier Readme
- [x] Arabe (ara)
- [x] Chinois (zho)
- [x] FRANCAIS (FR)
- [x] Espagnol (spa)
- [x] Français (FRA)
- [x] Allemand (deu)
- [x] Italien (ita)
- [x] Portugais (por)
- [x] Polonais (POL)
- [x] Turc (tur)
- [x] Russe (rus)
- [x] Néerlandais (nld)
- [x] Tchèque (ces)
- [x] Japonais (JPN)
- [x] Hindi (hin)
- [x] Bengali (ben)
- [x] Hongrois - HUN
- [x] Coréen (kor)
- [x] Vietnamien (vie)
- [x] Suédois (swe)
- [x] Persan (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonésien (ind)
- [x] Slovaque (slovaque)
- [x] Croate (hrv)

#### OS compatibles
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (non pris en charge)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac à puce Apple
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Contribuer
Avant d'ouvrir un ticket ou une demande d'extraction, lisez [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md) : Règles de normalisation du code Python,
flux de travail de demande de branchement et de tirage, légendes de l'interface graphique et traductions README, ajout d'un moteur TTS, test.

## Don de matériel pour les tests bêta recherchés
Nous acceptons tout type de matériel pour tester notre développement comme :
- Nvidia soutenant cuda >= 11,8
- Cartes intel XPU
- Cartes ROCm AMD prenant en charge ROCm >=5,7
- Ordinateur portable HP Fury G10/G11 ou Dell 7780 I7 ou I9

## Crédits
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) - Une boîte à outils d'apprentissage en profondeur pour la synthèse vocale, testée au combat dans la recherche et la production.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Moteur de synthèse vocale neuronal rapide et local.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- code d'inférence ggml pour Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Code d’inférence ggml pour Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) - Un moteur d'inférence C++ pur tout-en-un pour les modèles audio, alimenté par ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Le modèle musical de Google Magenta, utilisé pour les interludes à côté de MusicGen (poids CC BY 4.0).

<a id="special-thanks"></a>
## Remerciements particuliers
Pour tous les contributeurs financiers et de code, chaque contribution et suggestion contribue à améliorer la qualité d'E2A.