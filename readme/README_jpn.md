<a id="ebook2audiobook"></a>
# ebook 📚 2 audiobook (E 2 A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

電子書籍から章とメタデータ付きのオーディオブックへのCPU/GPUコンバーター<br/>
高度なTTSエンジンなどを使用。<br/>
音声クローニングと1696言語をサポート！
> 重要
**このツールは、DRMフリーで合法的に取得された電子書籍でのみ使用することを目的としています。** <br>
作者は、このソフトウェアのいかなる誤用、またはそれに起因する法的結果について責任を負いません。 <br>
このツールは責任を持って、適用されるすべての法律に従って使用してください。

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Ebook 2 audiobook開発者をサポートしていただきありがとうございます！
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### ローカルで実行
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)手順
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### リモートで実行
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### グラフィカルインターフェース（GUI）
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>WebのGUI画像を見るにはクリック</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## デモ

**新しいデフォルト音声のデモ**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>その他のデモ</summary>

**ASMR音声** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**雨の日の音声**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**スカーレットの音声**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**デイヴィッド・アッテンボローの音声** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**例**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## 目次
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
## 機能
- 🔧 **対応しているTTSエンジン**：`XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **複数のファイル形式を変換**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 短いテキストを直接音声に変換する**テキストエリア**
- 🔍 画像としてのテキストページを含むファイル向けの**OCRスキャン**
- 🔊 **高品質なテキスト読み上げ**、ほぼリアルタイムからほぼ本物の音声まで
- 🗣️ 独自の音声ファイルを使用した**任意の音声クローン**
- 🌐 **1696言語をサポート** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **低リソースに優しい** — **2 GB RAM / 1 GB VRAM**（最小）で動作
- 🎵 **オーディオブックの出力形式**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🧠 **SMLタグ対応** — 中断、一時停止、音声切り替えなどのきめ細かな制御 () [see below](#sml-tags-available)
- 🧩 独自の学習済みモデルを使用した**任意のカスタムモデル** (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ E2Aチームによって学習された**ファインチューニング済みプリセットモデル** <br/>
     （追加のファインチューニング済みモデルが必要な場合、または公式プリセットリストにご自身のものを共有したい場合はご連絡ください） <i> </i>


<a id="hardware-requirements"></a>
##  ハードウェア要件
- RAM 2GB以上、8GB推奨。
- VRAM 1GB以上、4GB推奨。
- Windowsで実行する場合は仮想化を有効化（Dockerのみ）。
- CPU、XPU（intel、AMD、ARM）*。
- CUDA、ROCm、JETSON
- MPS（Apple Silicon CPU）

*<i> 最新のTTSエンジンはCPUで非常に遅いため、YourTTS、Tacotron2などの低品質のTTSを使用してください。</i>

<a id="supported-languages"></a>
## 対応言語
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## 対応する電子書籍形式
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **最良の結果**: 自動章検出には`.epub`または`.mobi`

<a id="output-and-process-formats"></a>
## 出力および処理形式
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- 処理形式はlib/conf.pyで変更できます

## 利用可能なSMLタグ
- `[break]` — 無音（ランダム範囲 **0.3–0.6 sec.**）
- `[pause]` — 無音（ランダム範囲 **1.0–1.6 sec.**）
- `[pause:N]` — 固定の一時停止（**N sec.**）
- `[voice:/path/to/voice/file]...[/voice]` — デフォルトまたはGUI/CLIで選択した音声から音声を切り替え
- `[emotion:sadness]...[/emotion]` — Zonos2およびZonos3のみ：文章の感情（喜び、悲しみ、嫌悪、恐怖、驚き、怒り、その他、中立；Zonos3では落ち着き、混乱も含む）または`[emotion:sadness=0.7,neutral=0.3]`のような感情の組み合わせ。他のエンジンでは無視されます。

**電子書籍にSMLを自動的に追加することに特化した別のリポジトリをご覧ください -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> 重要
**インストールやバグの問題を投稿する前に、未解決および解決済みの課題タブを注意深く検索してください<br>
あなたの問題がまだ存在しないことを確認するためです。**

注
**EPUB形式には、章、段落、序文などが何であるかを定義する標準的な構造がありません。<br>
そのため、まず音声に変換したくないテキストを手動で削除する必要があります。**


<a id="instructions"></a>
### 手順
1. **リポジトリをクローン**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **ebook2audiobookをインストール／実行**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>MacOSユーザーへの注意: 不足しているプログラムをインストールするためにhomebrewがインストールされます。</i>
     
   - **Macランチャー**  
     `Mac Ebook2Audiobook Launcher.command`をダブルクリック


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     または
     `ebook2audiobook.cmd` をダブルクリック

     <i>Windowsユーザーへの注意: 管理者権限なしで不足しているプログラムをインストールするためにscoopがインストールされます。</i>
   
1. **Webアプリを開く**: ターミナルに表示されるURLをクリックして、Webアプリにアクセスし電子書籍を変換します。 `http://localhost:7860/`
2. **公開リンクの場合**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share`（すべてのOS、インストール後1回のみ、python_envフォルダーのPythonを使用）

> 重要
**スクリプトを停止して再実行した場合、Gradio GUIインターフェースを更新する必要があります<br>
Webページが新しい接続ソケットに再接続できるようにするためです。**

<a id="pip-install"></a>
### pip / pipxでインストール
リポジトリをクローンせずに、ebook2audiobookをインストールして起動する別の方法：pipが`ebook2audiobook`コマンド<br>をインストールします
（すべてのOS、Python 3.8以降）。上記の起動スクリプトを含むクローンされたリポジトリは、引き続き同じように動作します。

1. PyPIから**コマンドをインストール**する
   ```bash
   pipx install ebook2audiobook
   ```
   またはUVで
   ```bash
   uv tool install ebook2audiobook
   ```
   またはpipで
   ```bash
   pip install ebook2audiobook
   ```
   <i>まだリリースされていない最新のコードについては、`ebook2audiobook`の代わりに`git+https://github.com/DrewThomasson/ebook2audiobook.git`を使用してください。</i>

2. **ebook2audiobookをインストール/実行**します。起動スクリプトと同じオプションを使用します。
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   コマンドが見つからない場合（pipのスクリプトフォルダがPATHにない場合）：`python -m ebook2audiobook`

- 初回起動時に、ebook2audiobookが`~/ebook2audiobook`（Windowsでは`%USERPROFILE%\ebook2audiobook`）にコピーされ、そこにインストールされます<br>
  `./ebook2audiobook.command`や`ebook2audiobook.cmd`と同じように、起動スクリプトで起動します。
- 別のフォルダを使用するには、最初の起動前に`E2A_HOME`を設定し、次回以降もその設定を維持してください<br>
  （つまり、Linux/MacOSでは`export E2A_HOME=/data/ebook2audiobook`、Windowsでは`setx E2A_HOME D:\ebook2audiobook`の後に新しいターミナル）。<br>
  パスを短く保ってください。Linux/MacOSでは最大98文字、Windowsでは179文字です。[Common Issues](#common-issues)を参照してください。
- このフォルダは通常のebook2audiobookフォルダです。`./ebook2audiobook.command`（`./e2a.sh`）と`ebook2audiobook.cmd`（`e2a.cmd`）もこのフォルダで動作します。
- そのフォルダにすでにクローンまたはダウンロードされたebook2audiobookが存在する場合、そのまま起動され、pipはその内容を変更しません。
- `--ebook`、`--ebooks_dir`、`--voice`、`--voice_map`、`--custom_model`、および`--output_dir`<br>に指定された相対パス
  コマンドを入力したフォルダから読み取られます。
- venvやconda envを無効化する必要はありません。ebook2audiobookは常に独自の`python_env`で実行されます。
- **Docker**：`ebook2audiobook --script_mode build_docker`（オプションで`--docker_mode compose`または`--docker_mode podman`）<br>
  そのフォルダーからイメージをビルドします。そのフォルダーから出力される`docker run` / `docker compose`コマンドも実行します。<br>
  それらの`./ebooks`、`./audiobooks`...のマウントとcomposeファイルは、それに関連しています。イメージは同じオプションを使用します。<br>
  コンテナ内のパス（`/app/...`）については、[Docker](#docker)を参照してください。
- **更新**: `pipx upgrade ebook2audiobook`、`uv tool upgrade ebook2audiobook`、または`pip install -U ebook2audiobook`。<br>
  次回起動時にアプリファイルが更新され、`python_env`、モデル、音声、オーディオブック、およびフォルダに追加したものがすべて保持されます。
- **アンインストール**: `pip uninstall`、`pipx uninstall`、または`uv tool uninstall`のみでは、コマンドのみが削除されます:<br>
  フォルダとその数ギガバイトのモデルは残ります。まず、コマンド自体でebook2audiobookをアンインストールします。
  1. オーディオブックをフォルダの`audiobooks`サブフォルダから移動してください。フォルダ内のすべてが削除されます。
  2. `ebook2audiobook --uninstall`<br>
     フォルダのアンインストーラが実行され、確認を求められた後、ショートカットとインストールされたプログラムが削除されます<br>
     （`.installed`に記載）とフォルダーの内容を削除してから、フォルダーを削除します。
  3. `ebook2audiobook`自体を削除するために、最後に表示されるコマンドを実行します。これは、インストール方法によって異なります。<br>
     `pipx uninstall ebook2audiobook`、`uv tool uninstall ebook2audiobook`、または`pip uninstall ebook2audiobook`。
  4. Dockerイメージをビルドした場合：`docker rmi athomasson2/ebook2audiobook:<tag>`および`docker volume rm e2a_venvs`<br>
     （Podmanの場合：`podman rmi localhost/athomasson2/ebook2audiobook:<tag>`および`podman volume rm e2a_venvs`）。

<a id="basic-usage"></a>
### 基本的な使い方
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install**（すべてのOS）
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: 電子書籍ファイルへのパス
  - **[--voice]**: 音声クローンファイルのパス（任意）
  - **[--language]**: ISO-639-3形式の言語コード（例: イタリア語はita、英語はeng、ドイツ語はdeu...）。<br>
    デフォルト言語はengで、--languageは./lib/lang.pyで設定されたデフォルト言語の場合は任意です。<br>
    2文字のISO-639-1コードも対応しています。


<a id="example-of-custom-model-zip-upload"></a>
###  カスタムモデルZipアップロードの例
  （必須のモデルファイルを含む.zipファイルである必要があります。XTTSv2の例: config.json、model.pth、vocab.json、ref.wav）
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>注意: カスタムモデルのref.wavは、常に変換に使用される音声になります</i>
     
- **<custom_model_path>**: `model_name.zip`ファイルへのパス、
      これは（ttsエンジンに応じて）すべての必須ファイルを含む必要があります<br>
      （./lib/models.pyを参照）。

### 使用可能な全パラメータ一覧付きの詳細ガイド
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **pip / pipx install**（すべてのOS）
     ```bash
     ebook2audiobook --help
     ```
   - **またはすべてのOS共通**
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

注意: gradio/guiモードでは、実行中の変換をキャンセルするには、電子書籍アップロードコンポーネントの[X]をクリックするだけです。
ヒント: もう少し長い間を入れたい場合は、3秒の場合'[pause:3]'を追加するなど。

<a id="docker"></a>
### Docker
1. **リポジトリをクローン**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **コンテナをビルド**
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
4. **コンテナを実行:**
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
- 注意: MPSはDocker内に公開されないため、CPUを使用する必要があります
- 注：指定されたボリューム`e2a_venvs`は、TTSエンジンを独自のvenv（GPT-SoVITS、Zonos2、Zonos3、OmniVoice、F5-TTS、ZipVoice、Orpheus、Spark-TTS、ChatTTS、OpenVoice、MeloTTS、CSM、Kitten TTSなど）にインストールしたままにします。
  コンテナの実行をまたいで保持するため、毎回再インストールされることはありません。リセットするには: `docker volume rm e2a_venvs`

<a id="tools"></a>
## ツール
e2a自身のPython（`python_env`、e2aの初回起動時に作成）で実行するスタンドアロンツールです。

<a id="preload-models"></a>
### オフラインインストール用にモデルを事前ダウンロード: `tools/preload_models.py`
e2aが使用するすべてのモデル（TTSエンジンとそのファインチューン、音声変換、stanza、pyannote、demucs、
音声アイソレータ、音楽のインターリュード、argos-translateパッケージ、Tesseractデータ、Jieba、および音声）を1つのフォルダにまとめて配置します。
`./models` とまったく同じ構成の1つのフォルダ（例: USBメモリ）にダウンロードします。オフラインのマシンでは、そのフォルダをe2aの `./models` に、
その横に書き出された `voices` フォルダをe2aの `./voices` にコピーします。
完了した各ジョブは `<models_dir>/.e2a_downloads.json` に記録されます。再実行すると完了済みのものはスキップされ、
中断されたもの（ctrl-c、クラッシュ、USBメモリの抜去）は部分ファイルを削除したうえで最初からやり直されます。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` は何もダウンロードせずに、ジョブとその状態（完了、中断、未実行）を一覧表示します。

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
### e2aの外で電子書籍を翻訳: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3ファイル、フォルダ全体（`-r` でサブフォルダも対象）、またはパスのリスト（`@list.txt`）を、
オフラインで翻訳済みの電子書籍にします。使用するのは次の場所に同梱されたArgos Translate calibreプラグインです:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`。オーディオブック変換とは独立しており、電子書籍を書き出すだけです。
calibre（e2aですでに必要）が必要で、e2aの `python_env` とargos-translateパッケージで動作します。
e2aがすでに使用している言語ペアは再ダウンロードされず、不足しているものは初回使用時にダウンロードされます。
プラグインは初回使用時にe2a専用のcalibreプロファイル（`./run`）にインストールされ、お使いのcalibreには影響しません。
`--to fra,ara,spa` は複数の言語へ一度に翻訳し（言語ごとに1冊）、`--to all` はソース言語から
到達可能なすべての言語へ翻訳します（`--from`、指定がなければ各書籍自身の言語。`--no_download` ではインストール済みの言語ペアのみ）。
`--list --from eng` は英語から翻訳できる言語を一覧表示します（インストール済み、ダウンロード可能、または
ほかのソース言語の場合は英語経由）。
calibreの `ebook-convert` が読み込めるその他の形式（PDF、DOCX、MOBI、TXT など）は、最初の言語の前に
一度だけEPUBに変換され、EPUBとして翻訳されます。言語情報を持たない場合（PDFやTXTによくあります）は `--from` が必要です。
`-o` または `--output_dir` を指定しない場合、各翻訳は元の書籍の横に `<name>.<lang>.<ext>` として保存され、
翻訳がすでに存在する書籍はスキップされます（再翻訳するには `--overwrite`）。
`tools/` フォルダ内のランチャーは `python_env` で `tools/translate_ebook/translate_ebook.py` を実行するため、有効化は不要で、
どのフォルダからでも実行できます（相対パスは起動した場所が基準になります）:
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - または `python_env` のPythonで直接実行: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     （Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`）。ほかのPythonで起動した場合、
     スクリプトは `python_env` のPythonで自身を再起動します。
   - **Docker**: e2aコンテナ内で実行します。例: `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     パスはコンテナから見たものを指定します。
   - **速度**: argostranslateは独自のデフォルト設定で動作します（CTranslate2がスレッド数と最速の計算タイプを選択し、
     CPUではint8）。e2aの1スレッド・float32ではありません。上書きするには `ARGOS_INTRA_THREADS` または `ARGOS_COMPUTE_TYPE` を設定します。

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
### オーディオブックにハルシネーションがないか確認する：`tools/check_audiobook_hallucinations.py`
テキストが読み上げられない、完了したe2aオーディオブックの文章を一覧表示します：早口言葉、2回読み上げられる単語またはフレーズ
またはスキップされたり、テキストの前後に不明瞭な発話があったり、テキストに対して文章が長すぎたり短すぎたりする（XTTSおよびその他の
自己回帰エンジンは時折これを行います）。レポートのみ：オーディオブックは変更されません。やり直す箇所をあなたが決定します。
各オーディオブックの横に記載されている`.vtt` e2aを読み取り（文ごとに1つのキュー）、すべての文を
`facebook/mms-1b-all`（1162言語、約4 GB、初回使用時に`./models/tts`にダウンロード）をインストールし、
両方のテキストの文字がローマ字表記されているため、どの文字表記でも機能します。制限は書籍自体に由来します（すべての文字の
文章）、名前、または難しい文章は、幻覚が目立つ一方で、本全体でそれらを提起します。
10文字未満の文章や数字を含む文章は、MMSが認識できない言語と同様に、長さのチェックのみが行われます。
5文字以上の単語が1つ抜けている場合（XTTSの文章19件すべてで1単語が抜けている状態で読み上げられた場合）、短いウィンドウで1回検出されます。
周囲の音声から、その単語が存在しないことが確認できます。認識エンジンは、長い文の最初または最後に単語を落とします。
自力で聞き取った単語です。3文字または4文字の単語が欠落している場合、ほとんどの場合、それは該当しません。認識エンジンは、音声が良好な場合でも短い単語を落とすことがあります。
フラグが立てられた各文は、検出されるとすぐに印刷され、すべてが最後に表にまとめられ、ブロックと
e2aが文に付番した番号（0から）。各文には、問題、テキスト、代わりに聞こえた内容、そして
その測定値は`<audiobook>.hallucinations.json`に保存されます。実行中は、文がその前の文に基づいて評価されます。
それは、書籍全体の表です。最初に印刷された文は、最後に消去することができます。表の下の行にそのように記載されています。数字は`.vtt`から来ています（e2aは各キューに`block <n> sentence <n>`という名前を付けます）。以前に作成されたオーディオブックでは、
ブロックは章からカウントされ、変換から除外されたブロックの後はカウントされません。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - フォルダは、`.vtt`（分割されたオーディオブックのすべてのパート）を持つすべてのオーディオブックをチェックします。
   - 翻訳された書籍には`--language`が必要です。その言語タグが電子書籍の言語を保持します。
   - **デバイス**：`--device`はe2aの名前、`cpu`、`cuda`、`rocm`、`xpu`、`mps`、または`jetson`（半精度
     GPUですが、MPS）。デフォルトでは、e2aがインストールされたもの、およびそれが使用できない場合はCPUが使用されます。
   - **速度**：7.6分の音声に、4つのCPUコアで2.3〜5.4分かかりました。書籍全体を処理するにはGPUが必要です。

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
## クローン音声
サポートされているオーディオフォーマットのいずれかで任意のボイスオーディオをアップロードできます。理想的な長さは約1〜5分です。
録音にノイズの多い背景や音楽が再生されているかどうかは関係ありません。E 2 Aが音声をクリーンアップします。
バックグラウンドは、デフォルトではdemucs（htdemucs）によって、または[Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)によって削除されます。
audio.cppで`default_voice_separation_engine = 'voice_isolator'`を`lib/conf.py`に（実行できない場合はdemucsが引き継ぎます）。

内蔵されているクローン音声リストは、主に英語です。他の言語での音声が正式に必要な場合
リストに追加されました。お問い合わせください。審査後に追加させていただきます。

<a id="fine-tuned-tts-models"></a>
## ファインチューニング済み（fine-tuned）TTSモデル
<a id="fine-tune-your-own-tts-model"></a>
#### 独自のTTSモデルを微調整する

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### 学習データのノイズ除去

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### ファインチューニング済みTTSモデルのコレクション

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

カスタムXTTSv2モデルには、音声の参照オーディオクリップが必須です:

## 独自のEbook2Audiobookカスタマイズ
libs/conf.pyを自由に変更して、必要な設定を追加または削除できます。これを計画している場合は、単に
オリジナルのconf.pyのコピーを作成しておけば、ebook2audiobookを更新するたびに変更したconf.pyをバックアップし、
オリジナルを元に戻すことができます。models.pyについても同じ手順を計画する必要があります。独自のカスタムモデルを
公式のファインチューニング済みebook2audiobookモデルにしたい場合は、ご連絡いただければプリセットリストに追加します。

<a id="reverting-to-older-versions"></a>
## 旧バージョンに戻す
リリースはこちら -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## よくある問題:
- NVIDIA/ROCm/XPU/MPS GPUが検出されない？？ -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPUは遅い（サーバーのSMP CPUの方が良い）一方、GPUはほぼリアルタイムの変換が可能です。
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   （ただし、zero-shotの音声クローンはなく、Siri品質の音声ですが、cpuでははるかに高速です）。
- 「依存関係の問題があります」 - 単にdockerを使ってください、完全に自己完結型でheadlessモードがあります、
   詳細についてはdocker runコマンドの末尾に`--help`パラメータを追加してください。
- 「音声が途切れる問題があります！」 - これについてISSUEを作成してください、
   私たちはすべての言語を話せるわけではなく、文の分割ロジックを微調整するためにユーザーのアドバイスが必要です。😊
- 「このebook2audiobookフォルダのパスが長すぎます」またはPiperが`Error processing file '.../phontab'`で停止しますか？
   Piperは、`python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>からespeak-ngデータを読み取ります
   （Windowsでは`python_env\Lib\site-packages\piper\espeak-ng-data`）で、159バイト（Windowsでは229バイト）を超えて開くことができません。<br>
   したがって、フォルダパス自体は、Linux/MacOSでは最大98文字、Windowsでは179文字でなければなりません（非ASCII文字は2～4文字とカウントされます）。<br>
   起動スクリプトは、何かをインストールする前に、毎回起動時にこれをチェックし、より長いフォルダ、つまりインストール済みのフォルダで停止します。<br>
   フォルダーをより短いパスに移動すると、その`python_env`とモデルも一緒に移動します（pip / pipx / Nix：その後、`E2A_HOME`を新しいパスに設定します）。

## ***** ロードマップ *****
- すべての機能が公開された貢献に開かれています ⭐
- モデルの改善に役立つよう、対応言語のいずれかを話す人々からのあらゆる支援 ⭐
- [x] 変換を開始する前にブロック／章をプレビュー
- [x] 外科的なテキスト変更のために変換された文ごとに編集
- [x] 音楽のイントロ、インタールーデス、エンディングを生成し、インタールーデスとエンディングを編集
- [x] 音声、一時停止、中断、その他の変更のためのSMLタグ統合
- [x] さまざまな言語での-h -helpパラメータ情報
- [x] PDF / JPG / BMP / PNG / TIFF向けのOCRスキャン
- [x] ノートブックフォルダ [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] 中国語のテキスト分割が単語を分割しないようにし、一時停止のタイミングを改善する [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker作成
- [x] ポッドマン作曲
- [x] Kaggleノートブック
- [x] Google Colabノートブック
- [x] Audiobookshelf統合
- [x] 電子書籍翻訳オプション
- [x] 出力形式の選択
- [x] マルチプロセス変換
- [x] バッチ電子書籍フォルダ変換
- [x] GPUデバイス検出
- [x] 音声クローンアップロードのバックグラウンドリファレンス音声をノイズ除去する
- [x] カスタム微調整されたモデルのアップロード

#### ユーザーリクエスト
- [ ] 少なくともxttsv2、fairseq、vits、piper向けにヨーロッパポルトガル語の言語モデルを追加（支援歓迎）
- [ ] 少なくともxttsv2、fairseq、vits、piper向けにシンド語の言語モデルを追加（支援歓迎）

#### TTSエンジン
- [x] ドラマボックス（https://github.com/dramabox-ai/dramabox)[cite: 1]）
- [x] FireRed Audio/FireRedTTS 3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] 魚の会話/魚の音声（https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] HiggsオーディオTTS（https://github.com/higgs-audio/higgs-audio)[cite: 1]）
- [x] Maya 1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice（https://github.com/k2-fsa/OmniVoice)[cite: 1]）
- [x] F 5 - TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS（https://github.com/k2-fsa/ZipVoice)
- [x] Qwen 3 - TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice（https://github.com/vibevoice-community/VibeVoice)[cite: 1]）
- [x] VoxCPM 2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS（https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS（https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca（https://huggingface.co/n4ze3m/tiny-voca)
- [x] ケールTTS（https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS（https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS（https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS（https://huggingface.co/software-mansion/Reverb-TTS), BY-NC 4.0（非商用利用のみ）
- [x] Chotu-TTS（https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2（https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5（https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS（https://github.com/voxtral/voxtral-tts)[cite: 1]）
- [x] おしゃべり（https://github.com/resemble-ai/chatterbox)[cite: 1]）
- [x] CosyVoice/CosyVoice 3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index - tts/Index TTS 2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv 2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS（https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]）
- [x] 孔子4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] ドットTTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro - TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio（https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS（https://github.com/magpie-tts/magpie-tts)[cite: 1]）
- [x] MioTTS（https://github.com/mio-tts/miotts)[cite: 1]）
- [x] Moss TTSローカル/ナノ（https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] ポケットTTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] グラディウム・フォノン（https://github.com/gradium-ai/xn-ptts)[cite: 1]）
- [x] 上音（https://github.com/supertone-inc/supertonic)[cite: 1]）
- [x] いろどりTTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] パイパー（https://github.com/rhasspy/piper)[cite: 1]）
- [x] VITS（https://github.com/jaywalnut330/vits)[cite: 1]）
- [x] Fairseq（https://github.com/facebookresearch/fairseq)[cite: 1]）
- [x] GlowTTS（https://github.com/jaywalnut330/glow-tts)[cite: 1]）
- [x] Tacotron 2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] カメ(https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2（https://github.com/Zyphra/zonos2.cpp)[cite: 1]）
- [x] Zonos3（https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]）
- [x] BARK (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS（https://github.com/Edresson/YourTTS)[cite: 1]）
- [x] Orpheus - TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice（https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS（https://github.com/2noise/ChatTTS)
- [x] Spark - TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS（https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS（KittenTTS 2）/ Kitten TTS2（audio.cpp上のKittenTTS Mini）（https://github.com/KittenML/KittenTTS)
- [x] CSM（https://github.com/SesameAILabs/csm)

#### Readmeの翻訳
- [x] アラビア語(ara)
- [x] 中国語(zho)
- [x] 英語（ ENGLISH ）
- [x] スペイン語（スパ）
- [x] フランス語(fra)
- [x] ドイツ語(DEU)
- [x] イタリア語(ita)
- [x] ポルトガル語（ポーランド）
- [x] ポーランド語(pol)
- [x] トルコ語(TUR)
- [x] ロシア語(rus)
- [x] オランダ語(nld)
- [x] チェコ語(ces)
- [x] 日本語(jpn)
- [x] ヒンディー語(HIN)
- [x] ベンガル語（ベン）
- [x] ハンガリー語(HUN)
- [x] 韓国語(kor)
- [x] ベトナム語(VIE)
- [x] スウェーデン語(スウェーデン)
- [x] ペルシャ語(fas)
- [x] ヨルバ語(yor)
- [x] スワヒリ語(swa)
- [x] インドネシア語（インド）
- [x] スロバキア語(SLK)
- [x] クロアチア語(hrv)

#### 💻 OSの互換性
- [x] 🪟 Windows x 86
- [ ] 🪟 ARM Windows（非対応）
- [x] 🍎 Mac Intel x 86
- [x] 🍎 Appleシリコン搭載Mac
- [x] Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## 貢献
イシューやプルリクエストを開く前に、[CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): Pythonコード正規化ルールを読んでください。
ブランチおよびプルリクエストワークフロー、GUI凡例およびREADME翻訳、TTSエンジンの追加、テスト。

## ベータテスト用のハードウェア寄付を募集
開発のテストのために、以下のようなあらゆる種類のハードウェアを受け付けています:
- CUDAをサポートするNVIDIA >= 11.8
- XPUインテルカード
- ROCmをサポートするROCm AMDカード>= 5.7
- ノートパソコンHP Fury G10/G11またはDell 7780 I7またはI9

## クレジット
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- テキスト読み上げ用の深層学習ツールキット。研究および実稼働環境で実績あり。
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- 高速でローカルなニューラルテキスト読み上げエンジン。
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2用のggml推論コード。
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Miniのggml推論コード。
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- ggmlを搭載した、オーディオモデル用のオールインワンの純粋なC++推論エンジン。
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Google Magentaの音楽モデル。MusicGen以外の間奏に使用（重み付けCC BY 4.0）。

<a id="special-thanks"></a>
## 特別な感謝
すべての財務およびコード貢献者にとって、それぞれの貢献と提案はE 2 Aの品質を向上させるのに役立ちます。