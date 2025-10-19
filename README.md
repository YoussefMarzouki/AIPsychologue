# AIpsychologue

Brief project README for AIpsychologue.

## Description
AIpsychologue is a small project that provides tools and examples for building and testing conversational and therapeutic AI prototypes. It includes scripts, sample data, and configuration for local development.

## Requirements
- Python 3.8+
- Virtual environment (recommended)
- Dependencies listed in requirements.txt (if present)

## Installation
1. Clone the repository.
2. Create and activate a virtual environment:
   python -m venv .venv
   .venv\Scripts\activate (Windows) or source .venv/bin/activate (macOS/Linux)
3. Install dependencies:
   pip install -r requirements.txt

## Usage
- Run main scripts from the project root, e.g.:
  python src/main.py
- See comments in source files for usage details and configuration options.

## Project structure
- src/      - project source code
- data/     - sample data and fixtures
- tests/    - unit and integration tests
- README.md - this file

## Contributing
Follow standard Git workflow. Open issues and pull requests for changes.

## License
Specify a license in LICENSE file.

## Contact
Use project issue tracker for questions and bug reports.

...existing code...

## Installation — Packages & Commands (Windows-focused examples)

Recommended: create and activate a virtual environment before installing packages.

Windows (PowerShell) quick setup:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # or .venv\Scripts\activate for cmd
python -m pip install --upgrade pip
```

Core Python packages used in this project (one-line install):
```powershell
pip install numpy librosa soundfile transformers requests flask pymongo tensorflow
```

Notes and optional alternatives:
- librosa requires soundfile; the command above installs it.
- TensorFlow: for CPU on Windows use the main package; for GPU follow official TF docs for matching CUDA/cuDNN versions.

Automatic ASR (Whisper) options:
1) OpenAI Whisper (requires torch + ffmpeg)
```powershell
python -m pip uninstall whisper -y      # remove incompatible pip package if present
python -m pip install -U openai-whisper
python -m pip install -U torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

2) faster-whisper (recommended on Windows for speed)
```powershell
python -m pip uninstall whisper -y
python -m pip install -U faster-whisper
python -m pip install -U torch --index-url https://download.pytorch.org/whl/cpu
```

FFmpeg (required by whisper/faster-whisper):
```powershell
choco install ffmpeg -y   # if you have Chocolatey
# OR download static build from https://ffmpeg.org and add the /bin folder to PATH
```

Transformer-based sentiment models:
```powershell
pip install transformers[sentencepiece]   # installs transformers and optional tokenizers
```

MongoDB (development local server):
```powershell
choco install mongodb -y
# After install, run mongod as a service or start manually; or use MongoDB Atlas for cloud DB.
```

Helpful utilities / dev:
```powershell
pip install pytest black flake8
```

Generating a requirements.txt:
```powershell
pip freeze > requirements.txt
```

If you run into the ctypes/libc TypeError on Windows caused by the PyPI package named "whisper", uninstall it as shown above and install one of the supported alternatives (openai-whisper or faster-whisper).

Add platform-specific GPU wheels for torch if you have CUDA (see PyTorch install page).// filepath: c:\Users\marzo\OneDrive\Documents\AIpsychologue\README.md
# AIpsychologue

Brief project README for AIpsychologue.

## Description
AIpsychologue is a small project that provides tools and examples for building and testing conversational and therapeutic AI prototypes. It includes scripts, sample data, and configuration for local development.

## Requirements
- Python 3.8+
- Virtual environment (recommended)
- Dependencies listed in requirements.txt (if present)

## Installation
1. Clone the repository.
2. Create and activate a virtual environment:
   python -m venv .venv
   .venv\Scripts\activate (Windows) or source .venv/bin/activate (macOS/Linux)
3. Install dependencies:
   pip install -r requirements.txt

## Usage
- Run main scripts from the project root, e.g.:
  python src/main.py
- See comments in source files for usage details and configuration options.

## Project structure
- src/      - project source code
- data/     - sample data and fixtures
- tests/    - unit and integration tests
- README.md - this file

## Contributing
Follow standard Git workflow. Open issues and pull requests for changes.

## License
Specify a license in LICENSE file.

## Contact
Use project issue tracker for questions and bug reports.

...existing code...

## Installation — Packages & Commands (Windows-focused examples)

Recommended: create and activate a virtual environment before installing packages.

Windows (PowerShell) quick setup:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # or .venv\Scripts\activate for cmd
python -m pip install --upgrade pip
```

Core Python packages used in this project (one-line install):
```powershell
pip install numpy librosa soundfile transformers requests flask pymongo tensorflow
```

Notes and optional alternatives:
- librosa requires soundfile; the command above installs it.
- TensorFlow: for CPU on Windows use the main package; for GPU follow official TF docs for matching CUDA/cuDNN versions.

Automatic ASR (Whisper) options:
1) OpenAI Whisper (requires torch + ffmpeg)
```powershell
python -m pip uninstall whisper -y      # remove incompatible pip package if present
python -m pip install -U openai-whisper
python -m pip install -U torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

2) faster-whisper (recommended on Windows for speed)
```powershell
python -m pip uninstall whisper -y
python -m pip install -U faster-whisper
python -m pip install -U torch --index-url https://download.pytorch.org/whl/cpu
```

FFmpeg (required by whisper/faster-whisper):
```powershell
choco install ffmpeg -y   # if you have Chocolatey
# OR download static build from https://ffmpeg.org and add the /bin folder to PATH
```

Transformer-based sentiment models:
```powershell
pip install transformers[sentencepiece]   # installs transformers and optional tokenizers
```

MongoDB (development local server):
```powershell
choco install mongodb -y
# After install, run mongod as a service or start manually; or use MongoDB Atlas for cloud DB.
```

Helpful utilities / dev:
```powershell
pip install pytest black flake8
```

Generating a requirements.txt:
```powershell
pip freeze > requirements.txt
```

If you run into the ctypes/libc TypeError on Windows caused by the PyPI package named "whisper", uninstall it as shown above and install one of the supported alternatives (openai-whisper or faster-whisper).

Add platform-specific GPU wheels for torch if you have CUDA (see PyTorch install page).