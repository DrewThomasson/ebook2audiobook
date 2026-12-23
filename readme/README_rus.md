<a id="ebook2audiobook"></a>
# 📚 Из электронной книги в аудиокнигу (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

CPU/GPU конвертер из электронной книги в аудиокнигу с главами и метаданными<br/>
с использованием передовых движков TTS и многого другого.<br/>
Поддерживает голосовое клонирование и 1696 языков!
> Важно
**Этот инструмент предназначен для использования только с электронными книгами без DRM, приобретёнными законным путём.** <br>
Авторы не несут ответственности за любое неправомерное использование этого программного обеспечения или за вытекающие из этого правовые последствия. <br>
Используйте этот инструмент ответственно и в соответствии со всеми применимыми законами.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Спасибо за поддержку разработчиков ebook2audiobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Запуск локально
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)](#instructions)
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Запуск удалённо
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Графический интерфейс (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Нажмите, чтобы увидеть изображения веб-интерфейса</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Демо

**Демо нового голоса по умолчанию**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Больше демо</summary>

**Голос ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Голос дождливого дня**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Голос Скарлетт**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Голос Дэвида Аттенборо** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Пример**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Содержание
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
## Возможности
- 🔧 **Поддерживаемые движки TTS**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Преобразование нескольких форматов файлов**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Текстовое поле** для прямого преобразования короткого текста в аудио
- 🔍 **Сканирование OCR** для файлов с текстовыми страницами в виде изображений
- 🔊 **Высококачественное преобразование текста в речь**, от почти реального времени до почти настоящего голоса
- 🗣️ **Необязательное клонирование голоса** с использованием вашего собственного голосового файла
- 🌐 **Поддерживает 1696 языков** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Дружелюбен к слабым ресурсам** — работает на **2 ГБ ОЗУ / 1 ГБ VRAM (минимум)**
- 🎵 **Форматы вывода аудиокниги**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **Поддержка тегов SML** — точный контроль над прерываниями, паузами, сменой голоса и многим другим ([see below](#sml-tags-available))
- 🧩 **Необязательная пользовательская модель** с использованием вашей собственной обученной модели (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Дообученные предустановленные модели**, обученные командой E2A<br/>
     <i>(Свяжитесь с нами, если вам нужны дополнительные дообученные модели, или если вы хотите поделиться своими в официальном списке предустановок)</i>


<a id="hardware-requirements"></a>
##  Требования к оборудованию
- 2 ГБ ОЗУ мин., 8 ГБ рекомендуется.
- 1 ГБ VRAM мин., 4 ГБ рекомендуется.
- Виртуализация включена при запуске в Windows (только Docker).
- ЦП, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Современные движки TTS очень медленны на CPU, поэтому используйте TTS более низкого качества, такие как YourTTS, Tacotron2 и т. д.</i>

<a id="supported-languages"></a>
## Поддерживаемые языки
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Поддерживаемые форматы электронных книг
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Лучшие результаты**: `.epub` или `.mobi` для автоматического определения глав

<a id="output-and-process-formats"></a>
## Форматы вывода и обработки
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Формат обработки можно изменить в lib/conf.py

## Доступные теги SML
- `[break]` — тишина (случайный диапазон **0.3–0.6 sec.**)
- `[pause]` — тишина (случайный диапазон **1.0–1.6 sec.**)
- `[pause:N]` — фиксированная пауза (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — переключение голоса с голоса по умолчанию или выбранного из GUI/CLI
- `[emotion:sadness]...[/emotion]` — только Zonos2 и Zonos3: эмоция для отрывка (радость, грусть, отвращение, страх, удивление, гнев, другое, нейтрально; Zonos3 также спокойствие, замешательство) или сочетание, например `[emotion:sadness=0.7,neutral=0.3]`; другие движки игнорируют это

**Проверьте наш другой репозиторий, предназначенный для автоматического добавления SML в вашу электронную книгу -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> Важно
**Прежде чем сообщать о проблеме с установкой или ошибке, внимательно поищите во вкладке открытых и закрытых задач<br>
чтобы убедиться, что вашей проблемы ещё не существует.**

Примечание
**Формат EPUB не имеет какой-либо стандартной структуры, определяющей, что такое глава, абзац, предисловие и т. д.<br>
Поэтому сначала вам следует вручную удалить весь текст, который вы не хотите преобразовывать в аудио.**


<a id="instructions"></a>
### Инструкции
1. **Клонировать репозиторий**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Установите / Запустите ebook2audiobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Примечание для пользователей MacOS: для установки отсутствующих программ устанавливается homebrew.</i>
     
   - **Лаунчер для Mac**  
     Дважды щёлкните `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     или
     Дважды щёлкните `ebook2audiobook.cmd`

     <i>Примечание для пользователей Windows: устанавливается scoop для установки отсутствующих программ без прав администратора.</i>
   
1. **Откройте веб-приложение**: Нажмите на URL, указанный в терминале, чтобы получить доступ к веб-приложению и преобразовывать электронные книги. `http://localhost:7860/`
2. **Для публичной ссылки**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (все ОС, только после установки и с Python из папки python_env)

> Важно
**Если скрипт остановлен и запущен снова, вам нужно обновить ваш интерфейс Gradio GUI<br>
чтобы веб-страница смогла повторно подключиться к новому сокету соединения.**

<a id="pip-install"></a>
### Установка с помощью pip / pipx
Другой способ установки и запуска ebook2audiobook без клонирования репозитория: pip устанавливает команду `ebook2audiobook`<br>
(все ОС, любая версия Python 3.8+). Клонированный репозиторий с указанными выше скриптами запуска продолжает работать так же.

1. **Установите команду** из PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   или с УФ-излучением
   ```bash
   uv tool install ebook2audiobook
   ```
   или с косточкой
   ```bash
   pip install ebook2audiobook
   ```
   <i>Для последнего кода, который еще не выпущен, используйте `git+https://github.com/DrewThomasson/ebook2audiobook.git` вместо `ebook2audiobook`.</i>

2. **Установите/запустите ebook2audiobook** с теми же параметрами, что и в скриптах запуска:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Если команда не найдена (папка со скриптами pip не указана в переменной PATH): `python -m ebook2audiobook`

- При первом запуске ebook2audiobook копируется в `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` в Windows) и устанавливается там<br>
  с помощью своего скрипта запуска, точно так же, как это сделали бы `./ebook2audiobook.command` или `ebook2audiobook.cmd`.
- Чтобы использовать другую папку, установите `E2A_HOME` перед первым запуском и сохраните эту настройку для последующих запусков<br>
  (т. е. `export E2A_HOME=/data/ebook2audiobook` в Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook`, затем новый терминал в Windows).<br>
  Путь должен быть коротким: не более 98 символов в Linux/MacOS и 179 символов в Windows (см. [Common Issues](#common-issues)).
- Эта папка является обычной папкой ebook2audiobook: `./ebook2audiobook.command` (`./e2a.sh`) и `ebook2audiobook.cmd` (`e2a.cmd`) также работают в ней.
- Если в этой папке уже есть клонированная или загруженная книга ebook2audiobook, она запускается как есть, и pip никогда не изменяет ее.
- Относительные пути, указанные для `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` и `--output_dir`<br>
  считываются из папки, в которой вы вводите команду.
- Нет необходимости деактивировать venv или conda env: ebook2audiobook всегда работает в собственном `python_env`.
- **Docker**: `ebook2audiobook --script_mode build_docker` (опционально с `--docker_mode compose` или `--docker_mode podman`)<br>
  создает образ из этой папки. Также выполните команды `docker run` / `docker compose`, которые он выводит из этой папки:<br>
  их `./ebooks`, `./audiobooks`... точки монтирования и файлы compose относятся к ней. Образ принимает те же параметры,<br>
  с путями внутри контейнера (`/app/...`), см. [Docker](#docker).
- **Обновление**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` или `pip install -U ebook2audiobook`.<br>
  При следующем запуске файлы приложения будут обновлены, а `python_env`, модели, голоса, аудиокниги и всё, что вы добавили в папку, будут сохранены.
- **Удалить**: `pip uninstall`, `pipx uninstall` или `uv tool uninstall` удаляют только команду:<br>
  папка и ее гигабайты моделей остаются. Сначала удалите ebook2audiobook с помощью самой команды:
  1. Переместите аудиокниги из вложенной папки `audiobooks`: всё содержимое папки будет удалено.
  2. `ebook2audiobook --uninstall`<br>
     Запускается программа удаления папки, которая запрашивает подтверждение, а затем удаляет ярлыки и установленные программы<br>
     (указано в `.installed`) и содержимое папки, а затем удаляет папку.
  3. Выполните команду, которая выводится последней, чтобы удалить сам `ebook2audiobook`. Команда зависит от того, как вы установили программу:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` или `pip uninstall ebook2audiobook`.
  4. Если вы создали образы Docker: `docker rmi athomasson2/ebook2audiobook:<tag>` и `docker volume rm e2a_venvs`<br>
     (с Podman: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` и `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Базовое использование
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (все ОС)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Путь к файлу вашей электронной книги
  - **[--voice]**: Путь к файлу для клонирования голоса (необязательно)
  - **[--language]**: Код языка в ISO-639-3 (т. е.: ita для итальянского, eng для английского, deu для немецкого...).<br>
    Язык по умолчанию — eng, и --language является необязательным для языка по умолчанию, заданного в ./lib/lang.py.<br>
    Также поддерживаются двухбуквенные коды ISO-639-1.


<a id="example-of-custom-model-zip-upload"></a>
###  Пример загрузки пользовательской модели в zip
  (должен быть .zip-файл с обязательными файлами модели. Пример для XTTSv2: config.json, model.pth, vocab.json и ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Примечание: ref.wav вашей пользовательской модели всегда является голосом, выбранным для конвертации</i>
     
- **<custom_model_path>**: Путь к файлу `model_name.zip`,
      который должен содержать (в зависимости от движка tts) все обязательные файлы<br>
      (см. ./lib/models.py).

### Подробное руководство со списком всех доступных параметров
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install** (все ОС)
     ```bash
     ebook2audiobook --help
     ```
   - **Или для всех ОС**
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

ПРИМЕЧАНИЕ: в режиме gradio/gui, чтобы отменить выполняющееся преобразование, просто нажмите [X] компонента загрузки электронной книги.
СОВЕТ: если нужна чуть большая пауза, добавьте '[pause:3]' для 3 сек. и т. д.

<a id="docker"></a>
### Docker
1. **Клонировать репозиторий**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Собрать контейнер**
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
4. **Запустить контейнер:**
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
- ПРИМЕЧАНИЕ: MPS недоступен в Docker, поэтому необходимо использовать CPU
- ПРИМЕЧАНИЕ. Указанный том `e2a_venvs` содержит движки TTS, установленные в их собственных виртуальных средах (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS и т. д.).
  между запусками контейнера, поэтому они не переустанавливаются каждый раз. Чтобы сбросить их: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Инструменты
Автономные инструменты, запускаемые собственным Python e2a (`python_env`, создаётся при первом запуске e2a).

<a id="preload-models"></a>
### Предзагрузка моделей для офлайн-установки: `tools/preload_models.py`
Скачивает все модели, которые использует e2a (TTS-движки и их дообученные версии, преобразование голоса, stanza, pyannote, demucs,
Voice Isolator, музыкальные вставки, пакеты Argos Translate, данные Tesseract, Jieba и голоса) в одну папку, расположенную
точно как у `./models`, например на USB-накопитель. На офлайн-машине скопируйте эту папку в `./models` e2a,
а записанную рядом с ней папку `voices` — в `./voices` e2a.
Каждая завершённая задача записывается в `<models_dir>/.e2a_downloads.json`: повторный запуск пропускает выполненное и заново запускает
прерванное (ctrl-c, сбой, извлечённый накопитель), предварительно удалив частично скачанные файлы.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` выводит список задач и их состояние (выполнена, прервана, ожидает) без загрузки чего-либо.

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
### Перевод электронных книг вне e2a: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Переводит файлы EPUB/AZW3, целую папку (`-r` для её подпапок) или список путей (`@list.txt`)
в переведённые электронные книги, офлайн, с помощью плагина calibre Argos Translate, поставляемого в
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Не зависит от конвертации в аудиокнигу: он только создаёт электронные книги.
Требуется calibre (уже необходимый для e2a); работает на `python_env` и пакетах argos-translate из e2a:
языковая пара, которую e2a уже использует, повторно не скачивается, отсутствующая скачивается при первом использовании.
Плагин устанавливается при первом использовании в собственный профиль calibre e2a (`./run`), ваш calibre остаётся нетронутым.
`--to fra,ara,spa` переводит сразу на несколько языков, по одной книге на язык, а `--to all` — на все
языки, достижимые из исходного (`--from`, иначе собственный язык каждой книги; с `--no_download` — только установленные языковые пары).
`--list --from eng` выводит языки, на которые переводится английский (установленные, доступные для загрузки или через английский для
другого исходного языка).
Другие форматы, которые читает `ebook-convert` из calibre (PDF, DOCX, MOBI, TXT, ...), один раз конвертируются в EPUB перед
первым языком и переводятся как EPUB: `--from` нужен, если в них не указан язык, что часто бывает с PDF и TXT.
Без `-o` или `--output_dir` каждый перевод сохраняется рядом со своей книгой как `<name>.<lang>.<ext>`,
а книга, перевод которой уже существует, пропускается (`--overwrite`, чтобы перевести её заново).
Лаунчеры в папке `tools/` запускают `tools/translate_ebook/translate_ebook.py` через `python_env`, ничего активировать не нужно,
из любой папки (относительные пути отсчитываются от места запуска):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Или напрямую через Python из `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). При запуске любым другим Python
     скрипт перезапускает себя с Python из `python_env`.
   - **Docker**: запускайте его внутри контейнера e2a, например `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     с путями, видимыми из контейнера.
   - **Скорость**: argostranslate работает со своими настройками по умолчанию (CTranslate2 выбирает число потоков и самый быстрый тип вычислений,
     int8 на CPU), а не с одним потоком в float32, как e2a. Задайте `ARGOS_INTRA_THREADS` или `ARGOS_COMPUTE_TYPE`, чтобы переопределить их.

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
### Проверьте аудиокнигу на наличие галлюцинаций: `tools/check_audiobook_hallucinations.py`
Перечисляет предложения завершенной аудиокниги e2a, в которых не произносится текст: бессвязная речь, слово или фраза, произнесенные дважды
или пропущен, бормотание до или после текста, предложение слишком длинное или слишком короткое для текста (XTTS и другие
авторегрессивные движки делают это время от времени). Только отчет: аудиокнига не изменена, вы решаете, что нужно переделать.
Оно считывает `.vtt` e2a, записанные рядом с каждой аудиокнигой (один сигнал на предложение), транскрибирует каждое предложение с помощью
`facebook/mms-1b-all` (1162 языка, около 4 ГБ, загружается в `./models/tts` при первом использовании) и сравнивает
буквы обоих текстов, транслитерированные латиницей, поэтому подходит любой алфавит. Ограничения обусловлены самой книгой (медианы всех ее
предложения), имена или сложный текст повышают их для всей книги, а галлюцинация выделяется.
Для предложений, состоящих менее чем из 10 букв, и предложений, в которых остались цифры, выполняется только проверка длины, как и для языка, который MMS не распознает.
Пропущенное слово из 5 и более букв распознается (все 19 предложений XTTS, прочитанных с пропущенным словом), один раз за короткий промежуток времени
аудио вокруг него подтверждает, что его там нет: система распознавания пропускает слово в начале или в конце длинного предложения
которые он слышит сам по себе. Пропущенное слово из 3 или 4 букв, как правило, не является таковым: система распознавания пропускает короткие слова даже при хорошем качестве звука.
Каждое отмеченное предложение выводится на печать, как только оно будет найдено, и все они снова выводятся в таблице в конце, по их блокам и
номера предложений, как их нумерует e2a (начиная с 0). Каждое предложение со своей проблемой, своим текстом, тем, что было услышано вместо него, и
его показатели сохраняются в `<audiobook>.hallucinations.json`. Во время работы предложение оценивается на основе предыдущих предложений
Это таблица для всей книги: предложение, напечатанное ранее, может быть удалено в конце, об этом говорится в строке под таблицей. Цифры взяты из `.vtt` (e2a присваивает имя каждому звуковому сигналу `block <n> sentence <n>`); в ранее созданном аудиокниге
блоки считаются по главам, после блока, исключенного из преобразования.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Папка проверяет каждую содержащуюся в ней аудиокнигу, у которой есть `.vtt` (все части разделенной аудиокниги).
   - `--language` необходим для переведенной книги: его языковой тег сохраняет язык электронной книги.
   - **Устройство**: `--device` принимает имена e2a: `cpu`, `cuda`, `rocm`, `xpu`, `mps` или `jetson` (половинная точность на
     графические процессоры, но MPS). По умолчанию используется тот, для которого был установлен e2a, а когда его нельзя использовать — ЦП.
   - **Скорость**: для обработки 7,6 минуты аудио на 4 ядрах ЦП потребовалось от 2,3 до 5,4 минуты. Для целой книги лучше использовать графический процессор.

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
## Клонированные голоса
Вы можете загрузить любой голосовой звук в любом из поддерживаемых аудиоформатов, идеальная продолжительность составляет от 1 до 5 мин.
Неважно, имеет ли запись шумный фон или над ней играет музыка — E2A очистит голос для вас.
Фоновый шум по умолчанию удаляется с помощью demucs (htdemucs) или [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
в audio.cpp с `default_voice_separation_engine = 'voice_isolator'` в `lib/conf.py` (demucs берет на себя управление, если он не может работать).

Встроенный список клонированных голосов в основном на английском языке. Если вам нужны голоса на других языках, чтобы быть официально
добавлены в список, свяжитесь с нами, и мы добавим их после проверки.

<a id="fine-tuned-tts-models"></a>
## Дообученные (fine-tuned) модели TTS
<a id="fine-tune-your-own-tts-model"></a>
#### Тонкая настройка собственной модели TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Шумоподавление обучающих данных

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Коллекция дообученных моделей TTS

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Для пользовательской модели XTTSv2 обязателен референсный аудиоклип голоса:

## Ваша собственная настройка Ebook2Audiobook
Вы можете свободно изменять libs/conf.py, чтобы добавлять или удалять нужные вам настройки. Если вы планируете это сделать, просто сделайте
копию оригинального conf.py, чтобы при каждом обновлении ebook2audiobook вы могли создать резервную копию вашего изменённого conf.py и вернуть
оригинал. Вы должны спланировать тот же процесс для models.py. Если вы хотите сделать свою собственную модель
официальной дообученной моделью ebook2audiobook, пожалуйста, свяжитесь с нами, и мы добавим её в список предустановок.

<a id="reverting-to-older-versions"></a>
## Возврат к старым версиям
Релизы можно найти -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Распространённые проблемы:
- Мой графический процессор NVIDIA/ROCm/XPU/MPS не обнаружен?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU медленный (лучше на серверном SMP CPU), тогда как GPU может обеспечить почти преобразование в реальном времени.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Однако у него нет клонирования голоса zero-shot, и это голоса качества Siri, но он намного быстрее на cpu).
- «У меня проблемы с зависимостями» - Просто используйте docker, он полностью автономен и имеет режим headless,
   добавьте параметр  в конец команды docker run для получения дополнительной информации. `--help`
- «У меня проблема с обрезанным звуком!» - ПОЖАЛУЙСТА, СОЗДАЙТЕ ОБ ЭТОМ ISSUE,
   мы не говорим на каждом языке и нуждаемся в советах пользователей, чтобы доработать логику разбиения предложений.😊
- «Путь к папке ebook2audiobook слишком длинный» или piper останавливается с сообщением `Error processing file '.../phontab'`?
   Piper считывает данные espeak-ng из `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` в Windows) и не может открыть его после 159 байт (229 байт в Windows),<br>
   поэтому сам путь к папке должен содержать не более 98 символов в Linux/MacOS и 179 символов в Windows (символ, не относящийся к ASCII, считается за 2–4 символа).<br>
   Скрипты запуска проверяют его при каждом запуске, прежде чем что-либо устанавливать, и останавливаются в более длинной папке, а также в установленной папке.<br>
   Переместите папку в каталог с более коротким путем, и ее `python_env` и модели переместятся вместе с ней (pip / pipx / Nix: затем укажите `E2A_HOME` новый путь).

## ДК
- Все функции открыты для публичных вкладов ⭐
- Любая помощь от людей, говорящих на любом из поддерживаемых языков, чтобы помочь нам улучшить модели ⭐
- [x] Предварительный просмотр блоков/глав перед началом преобразования
- [x] Редактировать по предложению, преобразованному для изменения хирургического текста
- [x] Создание музыкальных интро, интерлюдий и окончаний; редактирование интерлюдий и окончаний
- [x] Интеграция тегов SML для голоса, паузы, перерыва и других изменений
- [x] -h -help информация о параметрах на разных языках
- [x] Сканирование OCR для PDF / JPG / BMP / PNG / tiff
- [x] Папка записных книжек [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Сделать так, чтобы разделение текста на китайском языке не разделяло слова, и улучшить время паузы [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker Compose;
- [x] Подман сочиняет
- [x] Ноутбук Kaggle
- [x] Записная книжка Google Colab
- [x] Интеграция с аудиокнижной полкой
- [x] Вариант перевода электронной книги
- [x] Выбор формата вывода
- [x] Многопроцессорное преобразование
- [x] Пакетное преобразование папок электронных книг
- [x] Обнаружение устройства
- [x] Удалите шум из любого фонового эталонного аудио для загрузки голосового клонирования
- [x] Загрузка индивидуально настроенной модели

#### Запрос предложений
- [ ] Добавить языковую модель европейского португальского хотя бы для xttsv2, fairseq, vits, piper (помощь приветствуется)
- [ ] Добавить языковую модель синдхи хотя бы для xttsv2, fairseq, vits, piper (помощь приветствуется)

#### Двигатели TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] Голос рыбы / Звук рыбы (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] TTS Higgs Audio (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Майя1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS для Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), весов CC BY-NC 4.0 (только для некоммерческого использования)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Болтун (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Индекс-tts / Индекс TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Конфуций4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Точки TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS локальный / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Карманный TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Фонон градиума (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Супертоника (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Волынщик (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Черепаха (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Зоны2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Зона 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Кора (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini на audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Перевод Readme
- [x] Арабский (ara)
- [x] Китайский (zho)
- [x] Английский (ENG)
- [x] Испанский (спа)
- [x] Французский (фра)
- [x] Немецкий (DEU)
- [x] Итальянский (ита)
- [x] Португальский (por)
- [x] Польский (pol)
- [x] Турецкий (tur)
- [x] Русский (rus)
- [x] Голландский (nld)
- [x] Чешский (ces)
- [x] Японский (jpn)
- [x] Хинди
- [x] Бенгальский (ben)
- [x] Hungarian (HUN)
- [x] Корейский (кор)
- [x] Вьетнамский (VIE)
- [x] Шведский (Swe)
- [x] Персидский (фас)
- [x] Йоруба (йор)
- [x] Суахили (сва)
- [x] Индонезийский (инд.)
- [x] Словацкий (slk)
- [x] Хорватский (грн)

#### Совместимость с ОС:
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (не поддерживается)
- [x] 🍎 Mac Intel x86
- [x] Apple silicon
- [x] Linux (rpm-based) x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Участие в разработке
Перед открытием задачи или пул-запроса прочитайте [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Правила нормализации кода Python,
рабочий процесс запроса ветвления и тяги, легенды графического интерфейса и переводы README, добавление движка TTS, тестирование.

## Требуется пожертвование оборудования для бета-тестов
Мы принимаем любое оборудование для тестирования нашей разработки, например:
- Nvidia поддерживает cuda >= 11,8
- Карты XPU Intel
- Карты ROCm AMD, поддерживающие ROCm >=5,7
- Ноутбук HP Fury G10/G11 или Dell 7780 I7 или I9

## З.е.
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Инструментарий глубокого обучения для преобразования текста в речь, проверенный в бою в исследованиях и производстве.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Быстрый и локальный нейронный движок преобразования текста в речь.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml код вывода для Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- код вывода ggml для Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Универсальный, чистый механизм вывода на C++ для аудиомоделей, работающий на ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Музыкальная модель Google Magenta, используемая для вставок помимо MusicGen (веса CC BY 4.0).

<a id="special-thanks"></a>
## Особая благодарность
Для всех финансовых и кодовых вкладчиков каждый вклад и предложение помогают улучшить качество E2A.