<a id="ebook2audiobook"></a>
# 📚 Sách điện tử thành sách nói (E2A)
<a href="https://trendshift.io/repositories/12252?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-12252" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/repositories/12252" alt="DrewThomasson%2Febook2audiobook | Trendshift" width="250" height="55"/></a>

Bộ chuyển đổi CPU/GPU từ sách điện tử sang sách nói với các chương và siêu dữ liệu<br/>
sử dụng các engine TTS tiên tiến và nhiều hơn nữa.<br/>
Hỗ trợ nhân bản giọng nói và 1696 ngôn ngữ!
> LƯU Ý QUAN TRỌNG
**Công cụ này chỉ dành để sử dụng với các sách điện tử không có DRM và được mua hợp pháp.** <br>
Các tác giả không chịu trách nhiệm cho bất kỳ việc lạm dụng phần mềm này hay bất kỳ hậu quả pháp lý nào phát sinh. <br>
Hãy sử dụng công cụ này một cách có trách nhiệm và tuân thủ mọi luật hiện hành.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Cảm ơn sự hỗ trợ của các nhà phát triển ebook2audiobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Chạy cục bộ
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Hướng Dẫn
[![Docker Build](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/DrewThomasson/ebook2audiobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/DrewThomasson/ebook2audiobook/releases/latest)   

<a href="https://github.com/DrewThomasson/ebook2audiobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a><a href="https://hub.docker.com/r/athomasson2/ebook2audiobook">
<img alt="Docker Pull Count" src="https://img.shields.io/docker/pulls/athomasson2/ebook2audiobook.svg"/>
</a>

<a id="run-remotely"></a>
### Chạy từ xa
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/ebook2audiobook)
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DrewThomasson/ebook2audiobook/blob/main/Notebooks/colab_ebook2audiobook.ipynb) [![Kaggle](https://img.shields.io/badge/Kaggle-035a7d?style=flat&logo=kaggle&logoColor=white)](https://github.com/Rihcus/ebook2audiobookXTTS/blob/main/Notebooks/kaggle-ebook2audiobook.ipynb)

<a id="gui-interface"></a>
#### Giao diện đồ họa (GUI)
![demo_web_gui](https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Nhấp để xem hình ảnh của GUI web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/DrewThomasson/ebook2audiobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Bản demo

**Bản demo giọng mặc định mới**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Thêm bản demo</summary>

**Giọng ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Giọng ngày mưa**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Giọng Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Giọng David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Ví dụ**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Mục lục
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
## Tính năng
- 🔧 **Công cụ TTS được hỗ trợ**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Chuyển đổi nhiều định dạng tệp**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Vùng văn bản** để chuyển trực tiếp một đoạn văn bản ngắn thành âm thanh
- 🔍 **Quét OCR** cho các tệp có trang văn bản dưới dạng hình ảnh
- 🔊 **Chuyển văn bản thành giọng nói chất lượng cao**, từ gần thời gian thực đến giọng gần như thật
- 🗣️ **Nhân bản giọng nói tùy chọn** bằng tệp giọng nói của riêng bạn
- 🌐 **Hỗ trợ 1.696 ngôn ngữ** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Thân thiện với tài nguyên thấp** — chạy trên **2 GB RAM / 1 GB VRAM (tối thiểu)**
- 🎵 **Định dạng đầu ra sách nói**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🧠 **Hỗ trợ thẻ SML** — kiểm soát chi tiết các điểm ngắt, khoảng dừng, chuyển giọng và hơn thế nữa ([see below](#sml-tags-available))
- 🧩 **Mô hình tùy chỉnh tùy chọn** bằng mô hình do bạn tự huấn luyện (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Các mô hình thiết lập sẵn đã tinh chỉnh** được huấn luyện bởi Nhóm E2A<br/>
     <i>(Liên hệ với chúng tôi nếu bạn cần thêm các mô hình đã tinh chỉnh, hoặc nếu bạn muốn chia sẻ mô hình của mình vào danh sách thiết lập sẵn chính thức)</i>


<a id="hardware-requirements"></a>
##  Yêu cầu phần cứng
- 2 GB RAM tối thiểu, 8 GB khuyến nghị.
- 1 GB VRAM tối thiểu, 4 GB khuyến nghị.
- Bật ảo hóa nếu chạy trên Windows (chỉ Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Các engine TTS hiện đại rất chậm trên CPU, vì vậy hãy dùng TTS chất lượng thấp hơn như YourTTS, Tacotron2, v.v.</i>

<a id="supported-languages"></a>
## Ngôn ngữ được hỗ trợ
[+1696 languages here](https://github.com/DrewThomasson/ebook2audiobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Định dạng sách điện tử được hỗ trợ
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Kết quả tốt nhất**: `.epub` hoặc `.mobi` để tự động phát hiện chương

<a id="output-and-process-formats"></a>
## Định dạng đầu ra và xử lý
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Định dạng xử lý có thể được thay đổi trong lib/conf.py

## Các thẻ SML có sẵn
- `[break]` — khoảng lặng (phạm vi ngẫu nhiên **0.3–0.6 sec.**)
- `[pause]` — khoảng lặng (phạm vi ngẫu nhiên **1.0–1.6 sec.**)
- `[pause:N]` — khoảng dừng cố định (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — chuyển giọng từ giọng mặc định hoặc giọng được chọn từ GUI/CLI
- `[emotion:sadness]...[/emotion]` — Chỉ áp dụng cho Zonos2 và Zonos3: cảm xúc đối với một đoạn văn (hạnh phúc, buồn bã, ghê tởm, sợ hãi, ngạc nhiên, tức giận, khác, trung lập; Zonos3 còn có thêm bình tĩnh, bối rối) hoặc một sự pha trộn như `[emotion:sadness=0.7,neutral=0.3]`; các công cụ khác bỏ qua yếu tố này

**Hãy xem repo khác của chúng tôi dành riêng cho việc thêm SML tự động vào sách điện tử của bạn -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> LƯU Ý QUAN TRỌNG
**Trước khi đăng vấn đề cài đặt hoặc lỗi, hãy tìm kiếm cẩn thận trong tab các vấn đề đang mở và đã đóng<br>
để chắc chắn rằng vấn đề của bạn chưa tồn tại.**

Thuyết minh
**Định dạng EPUB thiếu bất kỳ cấu trúc chuẩn nào như thế nào là một chương, đoạn văn, lời nói đầu, v.v.<br>
Vì vậy, trước tiên bạn nên xóa thủ công bất kỳ văn bản nào bạn không muốn chuyển thành âm thanh.**


<a id="instructions"></a>
### Hướng dẫn
1. **Clone kho mã nguồn**
	```bash
	git clone https://github.com/DrewThomasson/ebook2audiobook.git
	cd ebook2audiobook
	```

2. **Cài đặt / Chạy ebook2audiobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2audiobook.command
     ```
     <i>Lưu ý cho người dùng MacOS: homebrew sẽ được cài đặt để cài các chương trình còn thiếu.</i>
     
   - **Trình khởi chạy Mac**  
     Nhấp đúp vào `Mac Ebook2Audiobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2audiobook.cmd
     ```
     hoặc
     Nhấp đúp vào `ebook2audiobook.cmd`

     <i>Lưu ý cho người dùng Windows: scoop được cài đặt để cài các chương trình còn thiếu mà không cần quyền quản trị viên.</i>
   
1. **Mở ứng dụng Web**: Nhấp vào URL được cung cấp trong terminal để truy cập ứng dụng web và chuyển đổi sách điện tử. `http://localhost:7860/`
2. **Để có liên kết công khai**:
   `./ebook2audiobook.command --share` (Linux/MacOS)
   `ebook2audiobook.cmd --share` (Windows)
   `python app.py --share` (tất cả các hệ điều hành, chỉ cài đặt một lần và với python trong thư mục python_env của nó)

> LƯU Ý QUAN TRỌNG
**Nếu tập lệnh bị dừng và chạy lại, bạn cần làm mới giao diện GUI Gradio của mình<br>
để trang web kết nối lại với socket kết nối mới.**

<a id="pip-install"></a>
### Cài đặt bằng pip / pipx
Một cách khác để cài đặt và khởi chạy ebook2audiobook, mà không cần sao chép kho lưu trữ: pip cài đặt lệnh `ebook2audiobook`<br>
(tất cả các hệ điều hành, bất kỳ phiên bản Python 3.8+ nào). Kho lưu trữ được sao chép cùng với các tập lệnh khởi chạy ở trên vẫn hoạt động theo cách tương tự.

1. **Cài đặt lệnh** từ PyPI
   ```bash
   pipx install ebook2audiobook
   ```
   hoặc có tia UV
   ```bash
   uv tool install ebook2audiobook
   ```
   hoặc với pip
   ```bash
   pip install ebook2audiobook
   ```
   <i>Đối với mã mới nhất chưa được phát hành, hãy sử dụng `git+https://github.com/DrewThomasson/ebook2audiobook.git` thay cho `ebook2audiobook`.</i>

2. **Cài đặt / Chạy ebook2audiobook**, với các tùy chọn giống như các tập lệnh khởi chạy:
   ```bash
   ebook2audiobook
   ```
   ```bash
   ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Nếu không tìm thấy lệnh (thư mục tập lệnh của pip không nằm trong PATH của bạn): `python -m ebook2audiobook`

- Lần khởi chạy đầu tiên sẽ sao chép ebook2audiobook vào `~/ebook2audiobook` (`%USERPROFILE%\ebook2audiobook` trên Windows) và cài đặt ứng dụng tại đó<br>
  với tập lệnh khởi chạy của nó, giống hệt như `./ebook2audiobook.command` hoặc `ebook2audiobook.cmd` sẽ làm.
- Để sử dụng một thư mục khác, hãy đặt `E2A_HOME` trước lần khởi chạy đầu tiên và giữ nguyên cài đặt đó cho các lần tiếp theo<br>
  (tức là `export E2A_HOME=/data/ebook2audiobook` trên Linux/MacOS, `setx E2A_HOME D:\ebook2audiobook` sau đó là một cửa sổ dòng lệnh mới trên Windows).<br>
  Giữ cho đường dẫn ngắn gọn: tối đa 98 ký tự trên Linux/MacOS, 179 ký tự trên Windows, xem [Common Issues](#common-issues).
- Thư mục đó là một thư mục ebook2audiobook thông thường: `./ebook2audiobook.command` (`./e2a.sh`) và `ebook2audiobook.cmd` (`e2a.cmd`) cũng hoạt động trong thư mục đó.
- Nếu thư mục đó đã chứa một ebook2audiobook được sao chép hoặc tải xuống, tệp đó sẽ được khởi chạy nguyên trạng và pip sẽ không bao giờ thay đổi tệp đó.
- Đường dẫn tương đối được cung cấp cho `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` và `--output_dir`<br>
  được đọc từ thư mục nơi bạn nhập lệnh.
- Bạn không cần phải hủy kích hoạt venv hoặc conda env: ebook2audiobook luôn chạy trong `python_env` riêng của nó.
- **Docker**: `ebook2audiobook --script_mode build_docker` (tùy chọn với `--docker_mode compose` hoặc `--docker_mode podman`)<br>
  xây dựng hình ảnh từ thư mục đó. Chạy các lệnh `docker run` / `docker compose` mà nó in ra từ thư mục đó luôn:<br>
  các điểm gắn kết `./ebooks`, `./audiobooks`... của chúng và các tệp compose có liên quan đến điểm gắn kết đó. Hình ảnh sử dụng các tùy chọn tương tự,<br>
  với các đường dẫn bên trong container (`/app/...`), xem [Docker](#docker).
- **Cập nhật**: `pipx upgrade ebook2audiobook`, `uv tool upgrade ebook2audiobook` hoặc `pip install -U ebook2audiobook`.<br>
  Lần khởi chạy tiếp theo sẽ cập nhật các tệp của ứng dụng và giữ lại `python_env`, các mô hình, giọng nói, sách nói và mọi nội dung bạn đã thêm vào thư mục.
- **Gỡ cài đặt**: Chỉ `pip uninstall`, `pipx uninstall` hoặc `uv tool uninstall` mới xóa lệnh:<br>
  thư mục và hàng gigabyte mô hình trong đó vẫn được giữ lại. Trước tiên, hãy gỡ cài đặt ebook2audiobook bằng chính lệnh này:
  1. Di chuyển sách nói của bạn ra khỏi thư mục con `audiobooks` của thư mục: mọi nội dung trong thư mục sẽ bị xóa.
  2. `ebook2audiobook --uninstall`<br>
     Nó chạy trình gỡ cài đặt của thư mục, yêu cầu bạn xác nhận rồi xóa các lối tắt, các chương trình mà nó đã cài đặt<br>
     (được liệt kê trong `.installed`) và nội dung thư mục, sau đó xóa thư mục.
  3. Chạy lệnh mà nó in ra cuối cùng để gỡ bỏ chính `ebook2audiobook`, tùy thuộc vào cách bạn đã cài đặt nó:<br>
     `pipx uninstall ebook2audiobook`, `uv tool uninstall ebook2audiobook` hoặc `pip uninstall ebook2audiobook`.
  4. Nếu bạn đã dựng ảnh Docker: `docker rmi athomasson2/ebook2audiobook:<tag>` và `docker volume rm e2a_venvs`<br>
     (với Podman: `podman rmi localhost/athomasson2/ebook2audiobook:<tag>` và `podman volume rm e2a_venvs`).

<a id="basic-usage"></a>
### Cách dùng cơ bản
   - **Linux/MacOS**:
     ```bash
     ./ebook2audiobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **cài đặt pip / pipx** (tất cả các hệ điều hành)
     ```bash
     ebook2audiobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Đường dẫn đến tệp sách điện tử của bạn
  - **[--voice]**: Đường dẫn tệp nhân bản giọng nói (tùy chọn)
  - **[--language]**: Mã ngôn ngữ ở ISO-639-3 (ví dụ: ita cho tiếng Ý, eng cho tiếng Anh, deu cho tiếng Đức...).<br>
    Ngôn ngữ mặc định là eng và --language là tùy chọn cho ngôn ngữ mặc định được đặt trong ./lib/lang.py.<br>
    Các mã ISO-639-1 gồm 2 chữ cái cũng được hỗ trợ.


<a id="example-of-custom-model-zip-upload"></a>
###  Ví dụ tải lên mô hình tùy chỉnh dạng Zip
  (phải là tệp .zip chứa các tệp mô hình bắt buộc. Ví dụ với XTTSv2: config.json, model.pth, vocab.json và ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Lưu ý: ref.wav của mô hình tùy chỉnh luôn là giọng được chọn cho quá trình chuyển đổi</i>
     
- **<custom_model_path>**: Đường dẫn đến tệp `model_name.zip`,
      tệp này phải chứa (tùy theo engine tts) tất cả các tệp bắt buộc<br>
      (xem ./lib/models.py).

### Hướng dẫn chi tiết kèm danh sách tất cả tham số có thể dùng
   - **Linux/MacOS**
     ```bash
     ./ebook2audiobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2audiobook.cmd --help
     ```
   - **cài đặt pip / pipx** (tất cả các hệ điều hành)
     ```bash
     ebook2audiobook --help
     ```
   - **Hoặc cho mọi hệ điều hành**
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

LƯU Ý: ở chế độ gradio/gui, để hủy một quá trình chuyển đổi đang chạy, chỉ cần nhấp vào [X] trên thành phần tải lên sách điện tử.
MẸO: nếu cần thêm khoảng dừng, hãy thêm '[pause:3]' cho 3 giây, v.v.

<a id="docker"></a>
### Docker
1. **Clone kho mã nguồn**:
```bash
   git clone https://github.com/DrewThomasson/ebook2audiobook.git
   cd ebook2audiobook
```
2. **Build container**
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
4. **Chạy container:**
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
- LƯU Ý: MPS không được cung cấp trong Docker nên phải dùng CPU
- LƯU Ý: ổ đĩa `e2a_venvs` được nêu tên lưu giữ các công cụ TTS được cài đặt trong môi trường ảo riêng (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, v.v.)
  giữa các lần chạy container, nên chúng không bị cài lại mỗi lần. Để đặt lại: `docker volume rm e2a_venvs`

<a id="tools"></a>
## Công cụ
Các công cụ độc lập, chạy bằng Python riêng của e2a (`python_env`, được tạo khi khởi chạy e2a lần đầu).

<a id="preload-models"></a>
### Tải trước mô hình cho cài đặt ngoại tuyến: `tools/preload_models.py`
Tải xuống mọi mô hình e2a sử dụng (các engine TTS và bản tinh chỉnh của chúng, chuyển đổi giọng nói, stanza, pyannote, demucs,
bộ lọc tiếng ồn, các đoạn nhạc đệm, các gói argos-translate, dữ liệu tesseract, jieba và các giọng nói) vào một thư mục được sắp xếp
giống hệt `./models`, ví dụ một USB. Trên máy ngoại tuyến, sao chép thư mục đó vào `./models` của e2a
và thư mục `voices` được ghi bên cạnh vào `./voices` của e2a.
Mỗi tác vụ hoàn tất được ghi lại trong `<models_dir>/.e2a_downloads.json`: lần chạy lại sẽ bỏ qua những gì đã xong và chạy
lại những gì bị gián đoạn (ctrl-c, sự cố, rút USB) sau khi xóa các tệp dở dang của nó.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` liệt kê các tác vụ và trạng thái của chúng (hoàn tất, bị gián đoạn, đang chờ) mà không tải xuống gì.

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
### Dịch ebook bên ngoài e2a: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Dịch các tệp EPUB/AZW3, cả một thư mục (`-r` cho các thư mục con) hoặc một danh sách đường dẫn (`@list.txt`)
thành ebook đã dịch, ngoại tuyến, bằng plugin calibre Argos Translate đi kèm trong
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Độc lập với việc chuyển đổi sách nói: nó chỉ ghi ra ebook.
Công cụ cần calibre (e2a vốn đã yêu cầu) và chạy trên `python_env` cùng các gói argos-translate của e2a:
cặp ngôn ngữ mà e2a đã dùng sẽ không được tải lại, cặp còn thiếu sẽ được tải ở lần dùng đầu tiên.
Plugin được cài ở lần dùng đầu tiên vào hồ sơ calibre riêng của e2a (`./run`), calibre của bạn được giữ nguyên.
`--to fra,ara,spa` dịch sang nhiều ngôn ngữ cùng lúc, mỗi ngôn ngữ một ebook, và `--to all` sang mọi
ngôn ngữ mà nguồn có thể dịch tới (`--from`, nếu không thì ngôn ngữ riêng của từng cuốn sách; với `--no_download` chỉ các cặp ngôn ngữ đã cài).
`--list --from eng` liệt kê các ngôn ngữ mà tiếng Anh có thể dịch sang (đã cài, có thể tải, hoặc qua tiếng Anh đối với
nguồn khác).
Các định dạng khác mà `ebook-convert` của calibre đọc được (PDF, DOCX, MOBI, TXT, ...) được chuyển sang EPUB một lần, trước
ngôn ngữ đầu tiên, và được dịch dưới dạng EPUB: cần `--from` khi chúng không ghi ngôn ngữ, như PDF và TXT thường gặp.
Nếu không có `-o` hoặc `--output_dir`, mỗi bản dịch được lưu cạnh cuốn sách của nó dưới tên `<name>.<lang>.<ext>`,
và sách đã có bản dịch sẽ bị bỏ qua (`--overwrite` để dịch lại).
Các trình khởi chạy trong thư mục `tools/` chạy `tools/translate_ebook/translate_ebook.py` bằng `python_env`, không cần kích hoạt gì,
từ bất kỳ thư mục nào (đường dẫn tương đối được tính từ nơi khởi chạy):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Hoặc chạy trực tiếp bằng Python của `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Nếu được khởi chạy bằng Python khác,
     script sẽ tự khởi động lại bằng Python của `python_env`.
   - **Docker**: chạy bên trong container e2a, ví dụ `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     với đường dẫn nhìn từ bên trong container.
   - **Tốc độ**: argostranslate chạy với mặc định riêng của nó (CTranslate2 chọn số luồng và kiểu tính toán nhanh nhất,
     int8 trên CPU), không phải 1 luồng float32 của e2a. Đặt `ARGOS_INTRA_THREADS` hoặc `ARGOS_COMPUTE_TYPE` để ghi đè.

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
### Kiểm tra xem sách nói có bị ảo giác không: `tools/check_audiobook_hallucinations.py`
Liệt kê các câu trong một cuốn sách nói e2a đã hoàn thành mà không đọc đúng nội dung: nói lắp bắp, nói một từ hoặc một cụm từ hai lần
hoặc bị bỏ qua, lầm bầm trước hoặc sau đoạn văn, một câu quá dài hoặc quá ngắn so với đoạn văn (XTTS và các
các công cụ tự hồi quy thỉnh thoảng làm như vậy). Chỉ báo cáo: sách nói không bị thay đổi, bạn quyết định phần nào cần làm lại.
Nó đọc các ký hiệu e2a `.vtt` được viết bên cạnh mỗi cuốn sách nói (một dấu hiệu cho mỗi câu), chuyển ngữ mỗi câu bằng
`facebook/mms-1b-all` (1.162 ngôn ngữ, khoảng 4 GB, được tải xuống `./models/tts` khi sử dụng lần đầu) và so sánh
các chữ cái của cả hai văn bản, được Latinh hóa, vì vậy mọi hệ chữ viết đều hoạt động. Các giới hạn đến từ chính cuốn sách (các giá trị trung vị của tất cả
câu), tên hoặc văn bản khó hiểu sẽ làm tăng tỷ lệ này cho toàn bộ cuốn sách, trong khi hiện tượng ảo giác sẽ nổi bật.
Các câu có dưới 10 ký tự và các câu vẫn còn chứa chữ số chỉ được kiểm tra độ dài, cũng như các ngôn ngữ mà MMS không biết.
Một từ bị thiếu có từ 5 chữ cái trở lên được phát hiện (tất cả 19 câu XTTS được đọc với một từ bị thiếu), một lần trong một khoảng thời gian ngắn
của âm thanh xung quanh xác nhận rằng từ đó không có ở đó: công cụ nhận dạng bỏ qua một từ ở đầu hoặc cuối một câu dài
mà nó tự nghe được. Hầu hết các trường hợp thiếu một từ gồm 3 hoặc 4 chữ cái không phải là lỗi: công cụ nhận dạng cũng bỏ qua các từ ngắn ngay cả khi âm thanh tốt.
Mỗi câu được gắn cờ sẽ được in ra ngay khi được tìm thấy, tất cả các câu này sẽ được in lại trong một bảng ở cuối, theo khối và
số thứ tự câu theo cách e2a đánh số (từ 0). Mỗi câu với vấn đề của nó, văn bản của nó, những gì đã được nghe thấy thay vào đó và
các phép đo của nó được lưu trong `<audiobook>.hallucinations.json`. Trong khi chạy, một câu được đánh giá dựa trên các câu trước đó
nó, bảng trên toàn bộ cuốn sách: một câu được in ở đầu có thể được xóa ở cuối, dòng bên dưới bảng cho biết như vậy. Các số đến từ `.vtt` (e2a đặt tên cho mỗi dấu hiệu `block <n> sentence <n>`); trong một cuốn sách nói được thực hiện trước đó,
các khối được tính từ các chương của nó, sau khi một khối bị bỏ qua khỏi quá trình chuyển đổi.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Một thư mục kiểm tra mọi sách nói trong đó có `.vtt` (tất cả các phần của một cuốn sách nói được chia nhỏ).
   - `--language` là bắt buộc đối với sách đã dịch: thẻ ngôn ngữ của nó cho biết ngôn ngữ của sách điện tử.
   - **Thiết bị**: `--device` lấy tên của e2a, `cpu`, `cuda`, `rocm`, `xpu`, `mps` hoặc `jetson` (độ chính xác nửa trên
     các GPU nhưng MPS). Theo mặc định, đó là thiết bị mà e2a đã được cài đặt cho, và cpu khi không thể sử dụng thiết bị đó.
   - **Tốc độ**: 7,6 phút âm thanh mất 2,3 đến 5,4 phút trên 4 lõi CPU, GPU là lựa chọn phù hợp để xử lý toàn bộ một cuốn sách.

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
## Giọng nói được nhân bản
Bạn có thể tải lên bất kỳ âm thanh giọng nói nào ở bất kỳ định dạng âm thanh nào được hỗ trợ, thời lượng lý tưởng là khoảng 1 đến 5 phút.
Không có vấn đề gì nếu bản ghi âm có nền ồn ào hoặc phát nhạc trên đó — E2A sẽ làm sạch giọng nói cho bạn.
Theo mặc định, âm nền được loại bỏ bằng demucs (htdemucs) hoặc bằng [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
trên audio.cpp với `default_voice_separation_engine = 'voice_isolator'` trong `lib/conf.py` (demucs sẽ tiếp quản nếu không thể chạy).

Danh sách giọng nói nhân bản tích hợp chủ yếu bằng tiếng Anh. Nếu bạn cần giọng nói bằng các ngôn ngữ khác để được chính thức
đã thêm vào danh sách, vui lòng liên hệ với chúng tôi và chúng tôi sẽ thêm chúng sau khi đánh giá.

<a id="fine-tuned-tts-models"></a>
## Các mô hình TTS đã tinh chỉnh (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Tinh chỉnh mô hình TTS của riêng bạn

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Khử nhiễu dữ liệu huấn luyện

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Bộ sưu tập các mô hình TTS đã tinh chỉnh

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Đối với mô hình tùy chỉnh XTTSv2, một đoạn âm thanh tham chiếu của giọng nói là bắt buộc:

## Tùy chỉnh Ebook2Audiobook của riêng bạn
Bạn được tự do sửa đổi libs/conf.py để thêm hoặc bớt các cài đặt mà bạn muốn. Nếu định làm vậy, chỉ cần tạo
một bản sao của conf.py gốc để mỗi lần cập nhật ebook2audiobook bạn sẽ sao lưu conf.py đã sửa đổi của mình và đặt
lại bản gốc. Bạn phải lên kế hoạch cho quy trình tương tự với models.py. Nếu bạn muốn biến mô hình tùy chỉnh của riêng mình
thành một mô hình ebook2audiobook đã tinh chỉnh chính thức, vui lòng liên hệ với chúng tôi và chúng tôi sẽ thêm nó vào danh sách thiết lập sẵn.

<a id="reverting-to-older-versions"></a>
## Quay lại phiên bản cũ
Có thể tìm các bản phát hành -> [here](https://github.com/DrewThomasson/ebook2audiobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Các vấn đề thường gặp:
- GPU NVIDIA/ROCm/XPU/MPS của tôi không được phát hiện?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU chậm (tốt hơn trên CPU smp máy chủ) trong khi GPU có thể chuyển đổi gần như thời gian thực.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Tuy nhiên nó không có nhân bản giọng nói zero-shot, và là giọng chất lượng Siri, nhưng nhanh hơn nhiều trên cpu).
- "Tôi gặp vấn đề về phụ thuộc" - Chỉ cần dùng docker, nó hoàn toàn độc lập và có chế độ headless,
   thêm tham số  ở cuối lệnh docker run để biết thêm thông tin. `--help`
- "Tôi gặp vấn đề âm thanh bị cắt cụt!" - VUI LÒNG TẠO MỘT ISSUE VỀ VIỆC NÀY,
   chúng tôi không nói được mọi ngôn ngữ và cần lời khuyên từ người dùng để tinh chỉnh logic chia câu.😊
- "Đường dẫn của thư mục ebook2audiobook này quá dài" hoặc piper dừng lại với `Error processing file '.../phontab'`?
   Piper đọc dữ liệu espeak-ng của mình từ `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` trên Windows) và không thể mở tệp quá 159 byte (229 trên Windows),<br>
   vì vậy, chính đường dẫn thư mục phải có tối đa 98 ký tự trên Linux/MacOS, 179 ký tự trên Windows (một ký tự không phải ASCII được tính là 2 đến 4 ký tự).<br>
   Các tập lệnh khởi chạy sẽ kiểm tra điều này ở mỗi lần khởi động, trước khi cài đặt bất kỳ thứ gì, và dừng lại ở một thư mục dài hơn, cũng là một thư mục đã được cài đặt.<br>
   Di chuyển thư mục đến một đường dẫn ngắn hơn, `python_env` và các mô hình sẽ di chuyển theo (pip / pipx / Nix: sau đó đặt `E2A_HOME` thành đường dẫn mới của nó).

## ***** LỘ TRÌNH *****
- Tất cả các Tính năng đều mở cho Đóng góp công khai ⭐
- Mọi sự giúp đỡ từ những người nói bất kỳ ngôn ngữ nào được hỗ trợ để giúp chúng tôi cải thiện các mô hình ⭐
- [x] Xem trước các Khối/Chương trước khi bắt đầu chuyển đổi
- [x] Chỉnh sửa theo từng câu đã chuyển đổi để thay đổi văn bản chính xác
- [x] Tạo phần giới thiệu âm nhạc, đoạn ngắt và kết thúc; chỉnh sửa đoạn ngắt và kết thúc
- [x] Tích hợp thẻ SML cho giọng nói, khoảng dừng, điểm ngắt và nhiều thay đổi hơn
- [x] Thông tin tham số -h -help bằng các ngôn ngữ khác nhau
- [x] Quét OCR cho PDF / JPG / BMP / PNG / TIFF
- [x] Thư mục Notebooks [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Làm cho việc chia văn bản tiếng Trung không cắt từ và cải thiện thời gian dừng [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Soạn nhạc Docker
- [x] Podman compose
- [x] Sổ ghi chép Kaggle
- [x] Máy tính xách tay Google Colab
- [x] Tích hợp Audiobookshelf
- [x] Tùy chọn dịch sách điện tử
- [x] Các lựa chọn định dạng đầu ra
- [x] Chuyển đổi đa xử lý
- [x] Chuyển đổi thư mục sách điện tử theo lô
- [x] Phát hiện thiết bị GPU
- [x] Làm nhiễu bất kỳ âm thanh tham chiếu nền nào để tải lên nhân bản giọng nói
- [x] Tải lên mô hình tinh chỉnh tùy chỉnh

#### Yêu cầu người dùng
- [ ] Thêm mô hình ngôn ngữ tiếng Bồ Đào Nha châu Âu cho ít nhất xttsv2, fairseq, vits, piper (hoan nghênh sự giúp đỡ)
- [ ] Thêm mô hình ngôn ngữ tiếng Sindhi cho ít nhất xttsv2, fairseq, vits, piper (hoan nghênh sự giúp đỡ)

#### Động cơ TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] Âm thanh FireRed/ FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Âm thanh Fish-speech/ Fish (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] TTS âm thanh Higgs (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), trọng số CC BY-NC 4.0 (chỉ sử dụng phi thương mại))
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Hộp trò chuyện (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Chỉ mục-tts / Chỉ mục TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] TTS Khổng Tử4 (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Chấm TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS cục bộ / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradi Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Siêu âm (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Rùa (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Vỏ cây (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini trên audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Dịch Readme
- [x] Tiếng Ả Rập (ara)
- [x] Tiếng Trung (zho)
- [x] English (ENG)
- [x] Tây Ban Nha (spa)
- [x] Tiếng Pháp (fra)
- [x] Tiếng Đức (deu)
- [x] Tiếng Ý (ita)
- [x] Tiếng Bồ Đào Nha (por)
- [x] Tiếng Ba Lan (pol)
- [x] Tiếng Thổ Nhĩ Kỳ (tur)
- [x] Tiếng Nga (rus)
- [x] Tiếng Hà Lan (nld)
- [x] Tiếng Séc (ces)
- [x] Tiếng Nhật (jpn)
- [x] Tiếng Hindi (hin)
- [x] Tiếng Bengali (ben)
- [x] Tiếng Hungary (hun)
- [x] Tiếng Hàn (kor)
- [x] Vietnamese (VIE)
- [x] Tiếng Thụy Điển (swe)
- [x] Tiếng Ba Tư (FAS)
- [x] Tiếng Yoruba (yor)
- [x] Tiếng Swahili (swa)
- [x] Tiếng Indonesia (ind)
- [x] Tiếng Slovak (slk)
- [x] Tiếng Croatia (hrv)

#### Tương thích hệ điều hành
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Không được hỗ trợ)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Máy Mac dùng chip Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Đóng góp
Trước khi mở một vấn đề hoặc một yêu cầu kéo, hãy đọc [CONTRIBUTING.md](https://github.com/DrewThomasson/ebook2audiobook/blob/main/CONTRIBUTING.md): các quy tắc chuẩn hóa mã Python,
quy trình làm việc yêu cầu rẽ nhánh và kéo, chú thích GUI và bản dịch README, thêm công cụ TTS, kiểm tra.

## Cần quyên góp phần cứng cho việc thử nghiệm beta
Chúng tôi chấp nhận bất kỳ loại phần cứng nào để thử nghiệm quá trình phát triển của mình, chẳng hạn như:
- Nvidia hỗ trợ cuda >= 11.8
- Thẻ Intel XPU
- Thẻ ROCm AMD hỗ trợ ROCm >=5.7
- Máy tính xách tay HP Fury G10/G11 hoặc Dell 7780 I7 hoặc I9

## Tín dụng
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Bộ công cụ học sâu dành cho công nghệ chuyển văn bản thành giọng nói, đã được kiểm nghiệm thực tế trong nghiên cứu và sản xuất.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Công cụ chuyển văn bản thành giọng nói bằng mạng nơ-ron nhanh và cục bộ.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- mã suy luận ggml cho Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- mã suy luận ggml cho Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Một công cụ suy luận C++ thuần túy, tất cả trong một, dành cho các mô hình âm thanh, được hỗ trợ bởi ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Mô hình âm nhạc của Google Magenta, được sử dụng cho các đoạn nhạc đệm bên cạnh MusicGen (trọng số CC BY 4.0).

<a id="special-thanks"></a>
## Lời cảm ơn đặc biệt
Đối với tất cả những người đóng góp tài chính và mã, mỗi đóng góp và đề xuất giúp cải thiện chất lượng của E2A.