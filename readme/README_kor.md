<a id="ebook2audiobook"></a>
# 📚 전자책을 오디오북으로(E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

전자책을 챕터 및 메타데이터가 포함된 오디오북으로 변환하는 CPU/GPU 변환기<br/>
고급 TTS 엔진 등을 사용합니다.<br/>
음성 복제 및 1696개 언어 지원!
> 중 요
**이 도구는 DRM이 없고 합법적으로 취득한 전자책에만 사용하도록 만들어졌습니다.** <br>
저작자는 이 소프트웨어의 어떠한 오용이나 그로 인한 법적 결과에 대해 책임지지 않습니다. <br>
이 도구를 책임감 있게, 그리고 적용 가능한 모든 법률을 준수하여 사용하십시오.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Ebook2audiobook 개발자를 지원해 주셔서 감사합니다!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### 로컬로 실행
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)복약 안내
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### 원격으로 실행
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### 그래픽 인터페이스(GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>웹 GUI 이미지를 보려면 클릭하세요</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## 데모

**새로운 기본 음성 데모**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>추가 데모</summary>

**ASMR 음성** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**비 오는 날 음성**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**스칼렛 음성**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**데이비드 애튼버러 음성** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**예시**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## 목차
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
## 기능
- 🔧 **지원되는 TTS 엔진**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **여러 파일 형식 변환**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 짧은 텍스트를 직접 오디오로 변환하는 **텍스트 영역**
- 🔍 이미지로 된 텍스트 페이지가 있는 파일을 위한 **OCR 스캔**
- 🔊 **고품질 텍스트 음성 변환**, 거의 실시간부터 거의 실제 음성까지
- 🗣️ 자신의 음성 파일을 사용한 **선택적 음성 복제**
- 🌐 **1,696개 언어 지원** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **저사양 친화적** — **2 GB RAM / 1 GB VRAM**(최소)에서 실행
- 🎵 **오디오북 출력 형식**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **SML 태그 지원** — 중단, 멈춤, 음성 전환 등의 세밀한 제어 ([see below](#sml-tags-available))
- 🧩 자신이 학습한 모델을 사용한 **선택적 커스텀 모델** (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ E2A 팀이 학습한 **미세 조정된 프리셋 모델**<br/>
     <i>(추가 미세 조정된 모델이 필요하거나, 공식 프리셋 목록에 자신의 모델을 공유하고 싶으시면 저희에게 연락하세요)</i>


<a id="hardware-requirements"></a>
##  하드웨어 요구 사항
- RAM 2GB 최소, 8GB 권장.
- VRAM 1GB 최소, 4GB 권장.
- Windows에서 실행하는 경우 가상화 활성화(Docker 전용).
- CPU, XPU(intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS(Apple Silicon CPU)

*<i> 최신 TTS 엔진은 CPU에서 매우 느리므로 YourTTS, Tacotron2 등 더 낮은 품질의 TTS를 사용하세요.</i>

<a id="supported-languages"></a>
## 지원 언어
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## 지원되는 전자책 형식
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **최상의 결과**: 자동 챕터 감지에는 `.epub` 또는 `.mobi`

<a id="output-and-process-formats"></a>
## 출력 및 처리 형식
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- 처리 형식은 lib/conf.py에서 변경할 수 있습니다

## 사용 가능한 SML 태그
- `[break]` — 무음(무작위 범위 **0.3–0.6 sec.**)
- `[pause]` — 무음(무작위 범위 **1.0–1.6 sec.**)
- `[pause:N]` — 고정 멈춤(**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — 기본 음성 또는 GUI/CLI에서 선택한 음성에서 음성 전환
- `[emotion:sadness]...[/emotion]` — Zonos2 및 Zonos3 전용: 구절에 대한 감정(기쁨, 슬픔, 혐오, 두려움, 놀람, 분노, 기타, 중립. Zonos3의 경우 차분함, 혼란도 포함) 또는 `[emotion:sadness=0.7,neutral=0.3]`과 같은 혼합 감정. 다른 엔진은 이를 무시합니다.

**전자책에 SML을 자동으로 추가하는 데 전념하는 다른 저장소를 확인하세요 -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> 중 요
**설치 또는 버그 문제를 게시하기 전에, 열린 문제와 닫힌 문제 탭을 주의 깊게 검색하여<br>
귀하의 문제가 아직 존재하지 않는지 확인하십시오.**

비 고
**EPUB 형식에는 챕터, 단락, 서문 등이 무엇인지 정의하는 어떠한 표준 구조도 없습니다.<br>
따라서 먼저 오디오로 변환하고 싶지 않은 텍스트를 수동으로 제거해야 합니다.**


<a id="instructions"></a>
### 사용 방법
1. **저장소 복제**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **ebook2audiobook 설치 / 실행**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>MacOS 사용자 참고: 누락된 프로그램을 설치하기 위해 homebrew가 설치됩니다.</i>
     
   - **Mac 런처**  
     `Mac Ebook2Audiobook Launcher.command`를 더블 클릭하세요


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     또는
     `ebook2audiobook.cmd`를 더블 클릭

     <i>Windows 사용자 참고: 관리자 권한 없이 누락된 프로그램을 설치하기 위해 scoop이 설치됩니다.</i>
   
1. **웹 앱 열기**: 터미널에 제공된 URL을 클릭하여 웹 앱에 접속하고 전자책을 변환하세요. `http://localhost:7860/`
2. **공개 링크의 경우**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (모든 OS, 한 번만 설치하고 python_env 폴더의 Python 사용)

> 중 요
**스크립트를 중지하고 다시 실행하면 Gradio GUI 인터페이스를 새로 고쳐야 합니다<br>
웹 페이지가 새로운 연결 소켓에 다시 연결될 수 있도록 하기 위해서입니다.**

<a id="pip-install"></a>
### pip/pipx로 설치
리포지토리를 복제하지 않고 ebook2audiobook을 설치하고 실행하는 또 다른 방법: pip가 `ebook2audiobook` 명령을 설치합니다<br>
(모든 OS, Python 3.8 이상). 위의 실행 스크립트가 포함된 복제된 리포지토리는 계속해서 동일한 방식으로 작동합니다.

1. PyPI에서 **명령어 설치**
   ```bash
   pipx install ebook2audiobook
   ```
   또는 자외선(UV)
   ```bash
   uv tool install ebook2audiobook
   ```
   또는 pip를 사용하여 설치
   ```bash
   pip install ebook2audiobook
   ```
   <i>아직 출시되지 않은 최신 코드의 경우, `ebook2audiobook` 대신 `git+https://github.com/DrewThomasson/ebook2audiobook.git`을(를) 사용하세요.</i>

2. **ebook2audiobook 설치/실행** (실행 스크립트와 동일한 옵션 사용):
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   명령어를 찾을 수 없는 경우(pip의 스크립트 폴더가 PATH에 없는 경우): `python -m ebook2audiobook`

- 첫 번째 시작 시 ebook2audiobook을 `~/ebook2audiobook`(Windows의 경우 `%USERPROFILE%\ebook2audiobook`)에 복사하고 해당 위치에 설치합니다.<br>
  `./ebook2audiobook.command` 또는 `ebook2audiobook.cmd`과 정확히 동일한 방식으로 실행 스크립트를 사용하여 실행합니다.
- 다른 폴더를 사용하려면 첫 번째 시작 전에 `E2A_HOME`을(를) 설정하고 다음 시작을 위해 계속 설정된 상태로 유지하세요.<br>
  (즉, Linux/MacOS에서는 `export E2A_HOME=/data/ebook2audiobook`, Windows에서는 `setx E2A_HOME D:\ebook2audiobook` 다음 새 터미널).<br>
  경로를 짧게 유지하세요. Linux/MacOS에서는 최대 98자, Windows에서는 179자입니다. [Common Issues](#common-issues)을(를) 참조하세요.
- 이 폴더는 일반적인 ebook2audiobook 폴더입니다. `./ebook2audiobook.command`(`./e2a.sh`) 및 `ebook2audiobook.cmd`(`e2a.cmd`)도 이 폴더에서 작동합니다.
- 해당 폴더에 이미 복제되거나 다운로드된 ebook2audiobook이 있는 경우, 그대로 시작되며 pip는 이를 변경하지 않습니다.
- `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` 및 `--output_dir`<br>에 지정된 상대 경로
  명령을 입력하는 폴더에서 읽습니다.
- venv 또는 conda env를 비활성화할 필요가 없습니다. ebook2audiobook은 항상 자체 `python_env`에서 실행됩니다.
- **Docker**: `ebook2audiobook --script_mode build_docker`(선택적으로 `--docker_mode compose` 또는 `--docker_mode podman` 포함)<br>
  해당 폴더에서 이미지를 빌드합니다. 해당 폴더에서 출력되는 `docker run` / `docker compose` 명령어도 실행하세요.<br>
  해당 `./ebooks`, `./audiobooks`... 마운트 및 Compose 파일은 이를 기준으로 합니다. 이미지는 동일한 옵션을 사용합니다.<br>
  컨테이너(`/app/...`) 내부의 경로와 함께, [Docker](#docker)을(를) 참조하세요.
- **업데이트**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` 또는 `pip install -U ebook2audiobook`.<br>
  다음 시작 시 앱 파일이 업데이트되며 `python_env`, 모델, 음성, 오디오북 및 폴더에 추가한 모든 항목이 유지됩니다.
- **제거**: `pip uninstall`, `pipx uninstall` 또는 `uv tool uninstall`만으로는 명령만 제거됩니다.<br>
  폴더와 수 기가바이트의 모델은 그대로 유지됩니다. 먼저 ebook2audiobook 자체를 명령어로 제거합니다.
  1. 오디오북을 폴더의 `audiobooks` 하위 폴더에서 다른 곳으로 옮기세요. 폴더에 있는 모든 항목이 삭제됩니다.
  2. `ebook2audiobook --uninstall`<br>
     폴더의 제거 프로그램을 실행하며, 제거 프로그램을 통해 확인을 요청한 다음 바로 가기와 설치된 프로그램을 제거합니다.<br>
     (`.installed`에 나열됨) 및 폴더 콘텐츠를 삭제한 다음 폴더를 삭제합니다.
  3. `ebook2audiobook` 자체를 제거하기 위해 마지막으로 출력되는 명령을 실행하세요. 이 작업은 을 어떻게 설치했는지에 따라 달라집니다.<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` 또는 `pip uninstall ebook2audiobook`.
  4. Docker 이미지를 빌드한 경우: `docker rmi athomasson2/ebook2audiobook:<tag>` 및 `docker volume rm e2a_venvs`<br>
     (Podman 사용 시: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` 및 `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### 기본 사용법
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx 설치** (모든 OS)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: 전자책 파일의 경로
  - **[--voice]**: 음성 복제 파일 경로(선택 사항)
  - **[--language]**: ISO-639-3 형식의 언어 코드(예: 이탈리아어는 ita, 영어는 eng, 독일어는 deu...).<br>
    기본 언어는 eng이며, ./lib/lang.py에 설정된 기본 언어의 경우 --language는 선택 사항입니다.<br>
    2글자 ISO-639-1 코드도 지원됩니다.


<a id="example-of-custom-model-zip-upload"></a>
###  사용자 지정 모델 Zip 업로드 예시
  (필수 모델 파일이 포함된 .zip 파일이어야 합니다. XTTSv2 예시: config.json, model.pth, vocab.json 및 ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>참고: 사용자 지정 모델의 ref.wav는 항상 변환에 사용되는 음성입니다</i>
     
- **<custom_model_path>**: `model_name.zip` 파일의 경로,
      이 파일은 (tts 엔진에 따라) 모든 필수 파일을 포함해야 합니다<br>
      (./lib/models.py 참조).

### 사용 가능한 모든 매개변수 목록이 포함된 자세한 가이드
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx 설치** (모든 OS)
     ```bash
     ebook2audiobook --help
     ```
   - **또는 모든 OS 공통**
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

참고: gradio/gui 모드에서 진행 중인 변환을 취소하려면 전자책 업로드 구성 요소의 [X]를 클릭하기만 하면 됩니다.
팁: 좀 더 긴 멈춤이 필요하면 3초의 경우 '[pause:3]'을 추가하는 등.

<a id="docker"></a>
### Docker
1. **저장소 복제**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **컨테이너 빌드**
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
4. **컨테이너 실행:**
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
- 참고: MPS는 Docker에 노출되지 않으므로 CPU를 사용해야 합니다
- 참고: 지정된 볼륨 `e2a_venvs`은 TTS 엔진을 자체 가상 환경(GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS 등)에 설치된 상태로 유지합니다.
  컨테이너 실행 간에 유지하므로 매번 다시 설치되지 않습니다. 초기화하려면: `docker volume rm e2a_venvs`

<a id="tools"></a>
## 도구
e2a 자체 Python(`python_env`, e2a를 처음 실행할 때 생성됨)으로 실행하는 독립형 도구입니다.

<a id="preload-models"></a>
### 오프라인 설치용 모델 미리 받기: `tools/preload_models.py`
e2a가 사용하는 모든 모델(TTS 엔진과 파인튜닝 모델, 음성 변환, stanza, pyannote, demucs,
음성 분리, 음악 인터루드, Argos-Translate 패키지, Tesseract 데이터, Jieba, 음성)을 하나의 폴더에 정리하여 저장합니다.
`./models`와 똑같은 구조의 폴더 하나(예: USB 메모리)에 내려받습니다. 오프라인 컴퓨터에서는 그 폴더를 e2a의 `./models`에,
그 옆에 생성된 `voices` 폴더를 e2a의 `./voices`에 복사합니다.
완료된 작업은 모두 `<models_dir>/.e2a_downloads.json`에 기록됩니다. 다시 실행하면 완료된 작업은 건너뛰고,
중단된 작업(ctrl-c, 충돌, USB 분리)은 부분 파일을 삭제한 뒤 처음부터 다시 시작합니다.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run`은 아무것도 내려받지 않고 작업과 그 상태(완료, 중단, 대기)를 나열합니다.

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
### e2a 밖에서 전자책 번역: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3 파일, 폴더 전체(`-r`은 하위 폴더 포함) 또는 경로 목록(`@list.txt`)을
오프라인으로 번역된 전자책으로 만듭니다. 다음 위치에 포함된 Argos Translate calibre 플러그인을 사용합니다:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. 오디오북 변환과는 별개이며, 전자책만 생성합니다.
calibre(e2a에 이미 필요함)가 필요하며 e2a의 `python_env`와 argos-translate 패키지로 실행됩니다.
e2a가 이미 사용하는 언어 쌍은 다시 내려받지 않고, 없는 언어 쌍은 처음 사용할 때 내려받습니다.
플러그인은 처음 사용할 때 e2a 전용 calibre 프로필(`./run`)에 설치되며, 사용자의 calibre는 그대로 유지됩니다.
`--to fra,ara,spa`는 여러 언어로 한 번에 번역하고(언어당 전자책 한 권), `--to all`은 원본 언어에서
도달할 수 있는 모든 언어로 번역합니다(`--from`, 없으면 각 책의 언어. `--no_download`를 쓰면 설치된 언어 쌍만).
`--list --from eng`는 영어에서 번역할 수 있는 언어를 나열합니다(설치됨, 다운로드 가능, 또는
다른 원본 언어의 경우 영어를 거쳐서).
calibre의 `ebook-convert`가 읽을 수 있는 다른 형식(PDF, DOCX, MOBI, TXT 등)은 첫 번째 언어를 번역하기 전에
한 번만 EPUB으로 변환된 뒤 EPUB으로 번역됩니다. 언어 정보가 없는 경우(PDF와 TXT에서 흔함) `--from`이 필요합니다.
`-o` 또는 `--output_dir`이 없으면 각 번역본은 원본 책 옆에 `<name>.<lang>.<ext>`로 저장되고,
번역본이 이미 있는 책은 건너뜁니다(다시 번역하려면 `--overwrite`).
`tools/` 폴더의 실행기는 `python_env`로 `tools/translate_ebook/translate_ebook.py`를 실행하므로 따로 활성화할 필요가 없으며,
어느 폴더에서든 실행할 수 있습니다(상대 경로는 실행한 위치 기준):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - 또는 `python_env`의 Python으로 직접 실행: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). 다른 Python으로 실행하면
     스크립트가 `python_env`의 Python으로 스스로 다시 시작합니다.
   - **Docker**: e2a 컨테이너 안에서 실행합니다. 예: `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     경로는 컨테이너 기준으로 지정합니다.
   - **속도**: argostranslate는 자체 기본값으로 실행됩니다(CTranslate2가 스레드 수와 가장 빠른 연산 유형을 선택하며,
     CPU에서는 int8). e2a의 단일 스레드 float32가 아닙니다. 재정의하려면 `ARGOS_INTRA_THREADS` 또는 `ARGOS_COMPUTE_TYPE`을 설정하세요.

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
### 오디오북에서 환각 현상이 있는지 확인: `tools/check_audiobook_hallucinations.py`
텍스트가 음성으로 재생되지 않는 완료된 e2a 오디오북의 문장을 나열합니다. 예: 더듬는 소리, 단어나 구가 두 번 반복되는 경우
또는 생략되거나, 텍스트 전후에 중얼거림이 있거나, 텍스트에 비해 문장이 너무 길거나 너무 짧은 경우(XTTS 및 기타
자동회귀 엔진은 가끔 그렇게 합니다). 보고만: 오디오북은 변경되지 않으며, 다시 작업할 부분을 사용자가 결정합니다.
이 기능은 각 오디오북 옆에 있는 `.vtt` e2a를 읽고(문장당 하나의 큐), 모든 문장을
`facebook/mms-1b-all`(1,162개 언어, 약 4GB, 최초 사용 시 `./models/tts`에 다운로드)을 다운로드하고
두 텍스트의 문자가 로마자 표기되어 있으므로 모든 스크립트가 작동합니다. 제한은 책 자체(모든 단어의 중간값)에서 비롯됩니다.
문장), 이름 또는 어려운 텍스트는 전체 책에서 이러한 문제를 야기하지만, 환각은 눈에 띕니다.
10자 미만의 문장과 여전히 숫자를 포함하는 문장은 MMS가 인식하지 못하는 언어와 마찬가지로 길이만 확인됩니다.
5자 이상의 누락된 단어가 한 번의 짧은 시간 동안 포착됩니다(단어가 누락된 채로 읽힌 XTTS 문장 19개 모두).
주변의 오디오가 존재하지 않음을 확인합니다. 인식기는 긴 문장의 시작 또는 끝에서 단어를 생략합니다.
스스로 듣는 단어. 3~4글자의 단어가 누락되는 경우는 대부분 그렇지 않습니다. 인식기는 음질이 좋은 오디오에서도 짧은 단어를 누락합니다.
각 플래그가 지정된 문장은 발견되는 즉시 인쇄되며, 모든 문장은 끝부분의 표에 블록 및
e2a가 문장을 번호 매기는 방식(0부터 시작)으로 문장 번호 매기기. 각 문장에는 문제, 텍스트, 대신 들은 내용, 그리고
측정값은 `<audiobook>.hallucinations.json`에 저장됩니다. 실행되는 동안 문장은 이전 문장을 기준으로 평가됩니다.
전체 책에 대한 표: 이전에 인쇄된 문장은 마지막에 지울 수 있습니다. 표 아래의 줄에 그렇게 나와 있습니다. 숫자는 `.vtt`에서 가져옵니다(e2a는 각 큐를 `block <n> sentence <n>`이라고 명명함). 이전에 제작된 오디오북에서는
블록은 챕터에서 계산되며, 변환에서 제외된 블록 이후부터 계산됩니다.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - 폴더는 `.vtt`(분할된 오디오북의 모든 부분)이 있는 모든 오디오북을 확인합니다.
   - 번역된 책에는 `--language`이(가) 필요합니다. 이 언어 태그는 전자책의 언어를 유지합니다.
   - **디바이스**: `--device`이(가) e2a의 이름인 `cpu`, `cuda`, `rocm`, `xpu`, `mps` 또는 `jetson`을(를) 취합니다(반정밀도
     GPU이지만 MPS). 기본적으로 e2a가 설치된 장치이며, 해당 장치를 사용할 수 없는 경우 CPU입니다.
   - **속도**: 7.6분의 오디오를 생성하는 데 CPU 코어 4개에서 2.3~5.4분이 소요되었습니다. 책 전체를 생성하려면 GPU를 사용해야 합니다.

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
## 복제된 음성
지원되는 오디오 형식으로 모든 음성 오디오를 업로드할 수 있으며, 이상적인 지속 시간은 약 1 ~ 5분입니다.
녹음에 시끄러운 배경이 있거나 음악이 재생되는지 여부는 중요하지 않습니다. E2A가 음성을 정리합니다.
배경은 기본적으로 demucs(htdemucs)에 의해 제거되거나 [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)에 의해 제거됩니다.
audio.cpp에서 `lib/conf.py`의 `default_voice_separation_engine = 'voice_isolator'`(실행할 수 없는 경우 demucs가 대신 실행).

내장된 복제된 음성 목록은 주로 영어로 되어 있습니다. 공식적으로 사용하려면 다른 언어로 된 목소리가 필요한 경우
목록에 추가되었습니다. 문의해 주시면 검토 후 추가해 드리겠습니다.

<a id="fine-tuned-tts-models"></a>
## 미세 조정된(fine-tuned) TTS 모델
<a id="fine-tune-your-own-tts-model"></a>
#### 나만의 TTS 모델 미세 조정

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### 학습 데이터의 노이즈 제거

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### 미세 조정된 TTS 모델 모음

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

커스텀 XTTSv2 모델의 경우 음성의 참조 오디오 클립이 필수입니다:

## 자신만의 Ebook2Audiobook 사용자 정의
원하는 설정을 추가하거나 제거하기 위해 libs/conf.py를 자유롭게 수정할 수 있습니다. 이를 계획하고 있다면, 단순히
원본 conf.py의 복사본을 만들어 두면 ebook2audiobook을 업데이트할 때마다 수정된 conf.py를 백업하고 원본을
다시 되돌릴 수 있습니다. models.py에 대해서도 동일한 과정을 계획해야 합니다. 자신만의 커스텀 모델을
공식 미세 조정된 ebook2audiobook 모델로 만들고 싶다면, 저희에게 연락해 주시면 프리셋 목록에 추가하겠습니다.

<a id="reverting-to-older-versions"></a>
## 이전 버전으로 되돌리기
릴리스는 여기에서 찾을 수 있습니다 -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## 일반적인 문제:
- 내 NVIDIA/ROCm/XPU/MPS GPU가 감지되지 않나요?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU는 느립니다(서버 SMP CPU에서 더 좋음) 반면 GPU는 거의 실시간 변환이 가능합니다.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (하지만 zero-shot 음성 복제는 없으며 Siri 품질의 음성이지만 cpu에서 훨씬 빠릅니다).
- "종속성 문제가 있습니다" - 그냥 docker를 사용하세요, 완전히 독립적이며 headless 모드가 있습니다,
   자세한 정보는 docker run 명령 끝에 `--help` 매개변수를 추가하세요.
- "오디오가 잘리는 문제가 있습니다!" - 이에 대해 ISSUE를 작성해 주세요,
   저희는 모든 언어를 구사하지 못하며 문장 분할 로직을 미세 조정하기 위해 사용자의 조언이 필요합니다.😊
- '이 ebook2audiobook 폴더의 경로가 너무 깁니다' 또는 piper가 `Error processing file '.../phontab'`에서 중지되나요?
   Piper는 `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>에서 espeak-ng 데이터를 읽습니다.
   (Windows에서는 `python_env\Lib\site-packages\piper\espeak-ng-data`)이며 159바이트(Windows에서는 229바이트)를 초과하여 열 수 없습니다.<br>
   따라서 폴더 경로 자체는 Linux/MacOS에서는 최대 98자, Windows에서는 179자여야 합니다(ASCII가 아닌 문자는 2~4자로 계산).<br>
   시작 스크립트는 무엇이든 설치하기 전에 매번 시작 시 이를 확인하고, 더 긴 폴더와 설치된 폴더에서도 중지합니다.<br>
   폴더를 더 짧은 경로로 이동하면 `python_env` 및 모델이 함께 이동합니다(pip / pipx / Nix: 그런 다음 `E2A_HOME`을 새 경로로 설정).

## ***** 로드맵 *****
- 모든 기능이 공개 기여에 열려 있습니다 ⭐
- 모델 개선을 돕기 위해 지원 언어 중 하나를 구사하는 사람들의 모든 도움 ⭐
- [x] 변환을 시작하기 전에 블록/챕터 미리 보기
- [x] 정밀한 텍스트 변경을 위해 변환된 문장 단위로 편집
- [x] 음악 인트로, 인터루드 및 엔딩 생성, 인터루드 및 엔딩 편집
- [x] 음성, 멈춤, 중단 및 추가 변경을 위한 SML 태그 통합
- [x] 다양한 언어로 된 -h -help 매개변수 정보
- [x] PDF / JPG / BMP / PNG / TIFF용 OCR 스캔
- [x] 노트북 폴더 [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] 중국어 텍스트 분할이 단어를 분리하지 않도록 하고 멈춤 타이밍 개선 [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker 작성
- [x] Podman compose
- [x] Kaggle 노트북
- [x] Google Colab 노트북
- [x] Audiobookshelf 통합
- [x] 전자책 번역 옵션
- [x] 출력 형식 선택
- [x] 멀티프로세싱 변환
- [x] 일괄 전자책 폴더 변환
- [x] GPU 장치 감지
- [x] 음성 복제 업로드를 위한 모든 배경 참조 오디오 잡음 제거
- [x] 맞춤형 미세 조정 모델 업로드

#### 사용자 요청
- [ ] 최소한 xttsv2, fairseq, vits, piper용 유럽 포르투갈어 언어 모델 추가(도움 환영)
- [ ] 최소한 xttsv2, fairseq, vits, piper용 신디어 언어 모델 추가(도움 환영)

#### TTS 엔진
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1)
- [x] FireRed Audio/FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] 피쉬 스피치/피쉬 오디오 (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] 힉스 오디오 TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice(https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1)
- [x] ZipVoice / LuxTTS(https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS(https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice(https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS(https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca(https://huggingface.co/n4ze3m/tiny-voca)
- [x] 케일 TTS(https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS(https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS(https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS(https://huggingface.co/software-mansion/Reverb-TTS), 가중치 CC BY-NC 4.0(비상업적 용도로만 사용 가능))
- [x] Chotu-TTS(https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2(https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS(https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice/CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts/Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2(https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] 브리즈 TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] 공자4 TTS(https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] 점 TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1)
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] MOSS TTS 로컬/나노 (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] 포켓 TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] 그라디움 포논 (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] 초음파 (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] 이로도리 TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] 파이퍼 (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq(https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2(https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] 거북이 (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] 껍질 (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS(https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice(https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS(https://github.com/2noise/ChatTTS)
- [x] Spark-TTS(https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS(https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS(KittenTTS 2) / Kitten TTS2(audio.cpp 기반 KittenTTS Mini) (https://github.com/KittenML/KittenTTS)
- [x] CSM(https://github.com/SesameAILabs/csm)

#### Readme 번역
- [x] 아랍어 (ara)
- [x] 중국어 (zho)
- [x] 영어(eng)
- [x] 스페인어 (스파)
- [x] 프랑스어(fra)
- [x] 독일어 (deu)
- [x] 이탈리아어 (ita)
- [x] 포르투갈어 (por)
- [x] 폴란드어 (pol)
- [x] 터키어 (tur)
- [x] 러시아어 (rus)
- [x] 네덜란드어 (nld)
- [x] 체코어 (ces)
- [x] 일본어 (jpn)
- [x] 힌디어 (HIN)
- [x] 벵골어 (ben)
- [x] 헝가리어 (훈)
- [x] 한국어 (kor)
- [x] 베트남어 (VIE)
- [x] 스웨덴어 (swe)
- [x] 페르시아어 (fas)
- [x] 요루바어 (yor)
- [x] 스와힐리어 (swa)
- [x] 인도네시아어 (인도)
- [x] 슬로바키아어 (slk)
- [x] 크로아티아어 (HRV)

#### 💻 OS 호환성
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows(지원되지 않음)
- [x] 🍎 Mac Intel x86
- [x] 🍎 애플 실리콘 맥
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## 기여
문제 또는 끌어오기 요청을 열기 전에 [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Python 코드 정규화 규칙을 읽고,
분기 및 풀 요청 워크플로, GUI 범례 및 README 번역, TTS 엔진 추가, 테스트.

## 베타 테스트를 위한 하드웨어 기부를 찾습니다
다음과 같이 개발 테스트를 위한 모든 종류의 하드웨어를 받습니다:
- Nvidia supporting cuda > = 11.8
- XPU INTEL CARDS
- ROCm > = 5.7을 지원하는 ROCm AMD 카드
- 노트북 HP Fury G10/G11 또는 Dell 7780 I7 또는 I9

## 크레디트
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- 연구 및 실제 제작 과정에서 검증된 TTS(텍스트-음성 변환)용 딥러닝 툴킷.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- 빠르고 로컬 기반의 신경망 TTS(텍스트-음성 변환) 엔진.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2용 ggml 추론 코드.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini용 ggml 추론 코드.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- ggml 기반의 오디오 모델용 올인원 순수 C++ 추론 엔진.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- MusicGen 외에 인터루드에 사용되는 Google Magenta의 음악 모델(가중치 CC BY 4.0).

<a id="special-thanks"></a>
## 특별히 감사드립니다
모든 재정 및 코드 기여자에게 각 기여와 제안은 E2A의 품질을 개선하는 데 도움이 됩니다.