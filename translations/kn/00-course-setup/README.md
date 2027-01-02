# ಕೋರ್ಸ್ ಸೆಟಪ್

## ಪರಿಚಯ

ಈ ಪಾಠದಲ್ಲಿ ಈ ಕೋರ್ಸ್‌ನ ಕೋಡ್ ಮಾದರಿಗಳನ್ನು ಹೇಗೆ ರನ್ ಮಾಡುವುದು ಎಂಬುದನ್ನು ಕಲಿಯುತ್ತೀರಿ.

## ಇತರ ಕಲಿಯುವವರೊಂದಿಗೆ ಸೇರಿ ಮತ್ತು ಸಹಾಯ ಪಡೆಯಿರಿ

ನಿಮ್ಮ ರೆಪೊವನ್ನು ಕ್ಲೋನ್ ಮಾಡುವ ಮೊದಲು, ಸೇರಿ [AI Agents For Beginners Discord ಚಾನಲ್‌ಗೆ](https://aka.ms/ai-agents/discord) ಸೆಟಪ್‌ಗೆ ಸಂಬಂಧಿಸಿದ ಸಹಾಯ, ಕೋರ್ಸ್ ಕುರಿತು ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಇತರ ಕಲಿಯುವವರೊಂದಿಗೆ ಸಂಪರ್ಕ ಪಡೆಯಲು.

## ಈ ರೆಪೊವನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ ಅಥವಾ ಫೋರ್ಕ್ ಮಾಡಿ

ಪ್ರಾರಂಭಿಸಲು, ದಯವಿಟ್ಟು GitHub ರೆಪೊಸಿಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ ಅಥವಾ ಫೋರ್ಕ್ ಮಾಡಿ. ಇದರಿಂದ ಕೋರ್ಸ್ ವಿಷಯದ ನಿಮ್ಮದೇ ಆವೃತ್ತಿ ಸಿದ್ಧವಾಗುತ್ತದೆ; ಅದನ್ನು ನೀವು ರನ್ ಮಾಡಬಹುದು, ಪರೀಕ್ಷಿಸಬಹುದು ಮತ್ತು ಬದಲಾಯಿಸಬಹುದು!

ಇದನ್ನು ಕ್ಲಿಕ್ ಮಾಡುವ ಮೂಲಕ ಮಾಡಬಹುದು <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">ರೆಪೊವನ್ನು ಫೋರ್ಕ್ ಮಾಡಿ</a>

ಈಗ ಕೆಳಗಿನ ಲಿಂಕ್‌ನಲ್ಲಿ ಈ ಕೋರ್ಸ್‌ನ ನಿಮ್ಮದೇ ಫೋರ್ಕ್ ಮಾಡಿದ ಆವೃತ್ತಿ ಇರಬೇಕು:

![ಫೋರ್ಕ್ ಮಾಡಿದ ರೆಪೊ](../../../translated_images/kn/forked-repo.33f27ca1901baa6a.webp)

### ಕಡಿಮೆ ಇತಿಹಾಸದ ಕ್ಲೋನ್ (ಕಾರ್ಯಾಗಾರಕ್ಕೆ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ / Codespaces)

  >ಪೂರ್ಣ ರೆಪೊಸಿಟರಿ ದೊಡ್ಡದಾಗಿರಬಹುದು (~3 GB) ಪೂರ್ಣ ಇತಿಹಾಸ ಮತ್ತು ಎಲ್ಲಾ ಫೈಲ್‌ಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುವಾಗ. ನೀವು ಕಾರ್ಯಾಗಾರಕ್ಕೆ ಮಾತ್ರ ಹಾಜರಾಗುತ್ತಿದ್ದರೆ ಅಥವಾ ಕೆಲವು ಪಾಠದ ಫೋಲ್ಡರ್‌ಗಳು ಮಾತ್ರ ಬೇಕಿದ್ದರೆ, ಕಡಿಮೆ ಇತಿಹಾಸದ ಕ್ಲೋನ್ (ಅಥವಾ ಭಾಗಶಃ ಕ್ಲೋನ್) ಹೆಚ್ಚು ಕಡಿಮೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ.

#### ತ್ವರಿತ ಕಡಿಮೆ-ಇತಿಹಾಸದ ಕ್ಲೋನ್ — ಕನಿಷ್ಠ ಇತಿಹಾಸ, ಎಲ್ಲಾ ಫೈಲ್‌ಗಳು

ಬದಲಾಯಿಸಿ `<your-username>` ಕೆಳಗಿನ ಆಜ್ಞೆಗಳಲ್ಲಿ ನಿಮ್ಮ ಫೋರ್ಕ್ URL ನೊಂದಿಗೆ (ಅಥವಾ ನೀವು ಬಯಸಿದರೆ ಅಪ್‌ಸ್ಟ್ರೀಮ್ URL ನೊಂದಿಗೆ).

ಇತ್ತೀಚಿನ ಕಮಿಟ್ ಇತಿಹಾಸವನ್ನು ಮಾತ್ರ ಕ್ಲೋನ್ ಮಾಡಲು (ಸಣ್ಣ ಡೌನ್‌ಲೋಡ್):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

ನಿರ್ದಿಷ್ಟ ಬ್ರಾಂಚ್ ಅನ್ನು ಕ್ಲೋನ್ ಮಾಡಲು:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### ಭಾಗಶಃ (ಸ್ಪಾರ್ಸ್) ಕ್ಲೋನ್ — ಕನಿಷ್ಠ ಬ್ಲಾಬ್‌ಗಳು + ಆಯ್ದ ಫೋಲ್ಡರ್‌ಗಳು ಮಾತ್ರ

ಇದು ಭಾಗಶಃ ಕ್ಲೋನ್ ಮತ್ತು ಸ್ಪಾರ್ಸ್-ಚೆಕ್‌ಔಟ್ ಬಳಸುತ್ತದೆ (ಇದಕ್ಕೆ Git 2.25+ ಅಗತ್ಯವಿದೆ; ಭಾಗಶಃ ಕ್ಲೋನ್ ಬೆಂಬಲವಿರುವ ಇತ್ತೀಚಿನ Git ಅನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

ರೆಪೊ ಫೋಲ್ಡರ್‌ಗೆ ಪ್ರವೇಶಿಸಿ:

```bash
cd ai-agents-for-beginners
```

ನಂತರ ನಿಮಗೆ ಬೇಕಾದ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಸೂಚಿಸಿ (ಕೆಳಗಿನ ಉದಾಹರಣೆಯಲ್ಲಿ ಎರಡು ಫೋಲ್ಡರ್‌ಗಳಿವೆ):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

ಕ್ಲೋನ್ ಮಾಡಿ ಫೈಲ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ ನಂತರ, ಫೈಲ್‌ಗಳು ಮಾತ್ರ ಬೇಕಿದ್ದು ಸ್ಥಳಾವಕಾಶ ಉಳಿಸಬೇಕಾದರೆ (ಗಿಟ್ ಇತಿಹಾಸವಿಲ್ಲದೆ), ದಯವಿಟ್ಟು ರೆಪೊಸಿಟರಿ ಮೆಟಾಡೇಟಾವನ್ನು ಅಳಿಸಿ (💀ಹಿಂತಿರುಗಿಸಲಾಗದು — Git ಕಾರ್ಯಕ್ಷಮತೆಯೆಲ್ಲವನ್ನೂ ಕಳೆದುಕೊಳ್ಳುತ್ತೀರಿ):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### GitHub Codespaces ಬಳಸುವುದು (ಸ್ಥಳೀಯವಾಗಿ ದೊಡ್ಡ ಡೌನ್‌ಲೋಡ್‌ಗಳನ್ನು ತಪ್ಪಿಸಲು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

- ಇದಕ್ಕಾಗಿ ಹೊಸ Codespace ರಚಿಸಿ [GitHub UI](https://github.com/codespaces).  

- ಹೊಸದಾಗಿ ರಚಿಸಿದ Codespace‌ನ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಮೇಲಿನ ಕಡಿಮೆ-ಇತಿಹಾಸದ ಅಥವಾ ಸ್ಪಾರ್ಸ್ ಕ್ಲೋನ್ ಆಜ್ಞೆಗಳಲ್ಲಿ ಒಂದನ್ನು ಚಲಾಯಿಸಿ/ನಿಮಗೆ ಬೇಕಾದ ಪಾಠದ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಮಾತ್ರ Codespace ಕಾರ್ಯಸ್ಥಳಕ್ಕೆ ತರಲು.
- ಐಚ್ಛಿಕ: Codespaces ಒಳಗೆ ಕ್ಲೋನ್ ಮಾಡಿದ ನಂತರ, ಹೆಚ್ಚುವರಿ ಸ್ಥಳವನ್ನು ಮರಳಿ ಪಡೆಯಲು .git ಅನ್ನು ತೆಗೆದುಹಾಕಿ (ತೆಗೆದುಹಾಕುವ ಆಜ್ಞೆಗಳನ್ನು ಮೇಲೆ ನೋಡಿ).
- ಗಮನಿಸಿ: ರೆಪೊವನ್ನು ನೇರವಾಗಿ Codespaces‌ನಲ್ಲಿ ತೆರೆಯಲು ನೀವು ಬಯಸಿದರೆ (ಹೆಚ್ಚುವರಿ ಕ್ಲೋನ್ ಇಲ್ಲದೆ), Codespaces devcontainer ಪರಿಸರವನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ ಮತ್ತು ನಿಮಗೆ ಬೇಕಾದುದಕ್ಕಿಂತ ಹೆಚ್ಚಿನ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸಬಹುದು ಎಂಬುದನ್ನು ಗಮನಿಸಿ.

#### ಸಲಹೆಗಳು

- ಸಂಪಾದಿಸಲು ಬಯಸಿದರೆ, ಕ್ಲೋನ್ URL ಅನ್ನು ಯಾವಾಗಲೂ ನಿಮ್ಮ ಫೋರ್ಕ್‌ನ URL ನಿಂದ ಬದಲಾಯಿಸಿ/ಕಮಿಟ್ ಮಾಡಿ.
- ನಂತರ ನಿಮಗೆ ಹೆಚ್ಚಿನ ಇತಿಹಾಸ ಅಥವಾ ಫೈಲ್‌ಗಳು ಬೇಕಾದರೆ, ಅವುಗಳನ್ನು ಪಡೆದುಕೊಳ್ಳಬಹುದು ಅಥವಾ ಹೆಚ್ಚುವರಿ ಫೋಲ್ಡರ್‌ಗಳನ್ನು ಸೇರಿಸಲು sparse-checkout ಅನ್ನು ಹೊಂದಿಸಬಹುದು.

## ಕೋಡ್ ರನ್ ಮಾಡುವುದು

AI ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವ ಪ್ರಾಯೋಗಿಕ ಅನುಭವ ಪಡೆಯಲು ನೀವು ರನ್ ಮಾಡಬಹುದಾದ Jupyter ನೋಟ್‌ಬುಕ್‌ಗಳ ಸರಣಿಯನ್ನು ಈ ಕೋರ್ಸ್ ಒದಗಿಸುತ್ತದೆ.

Foundry ನೋಟ್‌ಬುಕ್‌ಗಳು ಬಳಸುವುದು **Microsoft Agent Framework (MAF)**. `FoundryChatClient` ಇದಕ್ಕೆ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ **ನಿಮ್ಮ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ನ Responses API**. ಏಜೆಂಟ್ ಮತ್ತು ಅದರ Python ಸಾಧನಗಳು ಕರ್ನಲ್‌ನಲ್ಲಿ ರನ್ ಆಗುತ್ತವೆ; ಇದನ್ನು ಕರೆಯುವುದರಿಂದ `as_agent()` ಹೋಸ್ಟ್ ಮಾಡಲಾದ ಏಜೆಂಟ್ ಪ್ರಕಟವಾಗುವುದಿಲ್ಲ.

ಕೆಳಗಿನ ಸೂಚನೆಗಳು ಅನ್ವಯಿಸುವುದು `*-python-agent-framework.ipynb` ನೋಟ್‌ಬುಕ್‌ಗಳಿಗೆ. ಪ್ರತ್ಯೇಕ Azure OpenAI ಮತ್ತು ಸ್ಥಳೀಯ-ಮಾದರಿ ನೋಟ್‌ಬುಕ್‌ಗಳು ಸೇರಿದಂತೆ, ಇತರ Python ಮಾದರಿಗಳಿಗೆ ತಮ್ಮದೇ ಆದ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳಿವೆ.

## ಅವಶ್ಯಕತೆಗಳು

- Python 3.12+
  - **ಗಮನಿಸಿ**: Python3.12 ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡದಿದ್ದರೆ, ಅದನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ. ಸರಿಯಾದ ಆವೃತ್ತಿಗಳು requirements.txt ಫೈಲ್‌ನಿಂದ ಇನ್‌ಸ್ಟಾಲ್ ಆಗುವಂತೆ, ನಂತರ python3.12 ಬಳಸಿ ನಿಮ್ಮ venv ರಚಿಸಿ.
  
    >ಉದಾಹರಣೆ

    Python venv ಡೈರೆಕ್ಟರಿಯನ್ನು ರಚಿಸಿ:

    ```bash
    python -m venv venv
    ```

    ನಂತರ ಇದಕ್ಕಾಗಿ venv ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10+: .NET ಬಳಸುವ ಮಾದರಿ ಕೋಡ್‌ಗಳಿಗಾಗಿ, ಇದನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ಅಥವಾ ಅದರ ನಂತರದ ಆವೃತ್ತಿ. ನಂತರ, ಇನ್‌ಸ್ಟಾಲ್ ಆಗಿರುವ .NET SDK ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — ದೃಢೀಕರಣಕ್ಕೆ ಅಗತ್ಯ. ಇದರಿಂದ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Azure ಚಂದಾದಾರಿಕೆ** — Microsoft Foundry ಮತ್ತು Microsoft Foundry Agent Service ಅನ್ನು ಪ್ರವೇಶಿಸಲು.
- **Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್** — ನಿಯೋಜಿತ ಮಾದರಿಯಿರುವ ಪ್ರಾಜೆಕ್ಟ್ (ಉದಾ., `gpt-5-mini`). ನೋಡಿ [ಹಂತ 1](#step-1-create-a-microsoft-foundry-project) ಕೆಳಗೆ.

ನಾವು ಸೇರಿಸಿದ್ದೇವೆ `requirements.txt` ಈ ರೆಪೊಸಿಟರಿಯ ಮೂಲದಲ್ಲಿ ಕೋಡ್ ಮಾದರಿಗಳನ್ನು ರನ್ ಮಾಡಲು ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ Python ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ಫೈಲ್.

ರೆಪೊಸಿಟರಿಯ ಮೂಲದಲ್ಲಿರುವ ನಿಮ್ಮ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸುವ ಮೂಲಕ ಅವುಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಬಹುದು:

```bash
pip install -r requirements.txt
```

ಸಂಘರ್ಷಗಳು ಮತ್ತು ಸಮಸ್ಯೆಗಳನ್ನು ತಪ್ಪಿಸಲು Python ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸುವಂತೆ ನಾವು ಶಿಫಾರಸು ಮಾಡುತ್ತೇವೆ.

## VSCode ಸೆಟಪ್ ಮಾಡಿ

VSCode‌ನಲ್ಲಿ Python‌ನ ಸರಿಯಾದ ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತಿದ್ದೀರಿ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

![ಚಿತ್ರ](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Microsoft Foundry ಮತ್ತು Microsoft Foundry Agent Service ಅನ್ನು ಸೆಟಪ್ ಮಾಡಿ

### ಹಂತ 1: Microsoft Foundry ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ

ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ರನ್ ಮಾಡಲು ನಿಮಗೆ ನಿಯೋಜಿತ ಮಾದರಿಯಿರುವ Microsoft Foundry **ಪ್ರಾಜೆಕ್ಟ್** ಅಗತ್ಯ. ಈಗಾಗಲೇ ಒಂದಕ್ಕೆ ಪ್ರವೇಶವಿದ್ದರೆ, ಹಂತ 2ಕ್ಕೆ ತೆರಳಿ. ಇಲ್ಲದಿದ್ದರೆ, ಪ್ರಸ್ತುತ Microsoft Foundry ಅನುಭವದಲ್ಲಿ ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ; ಹಬ್ ಅಗತ್ಯವಿಲ್ಲ.

1. ಇಲ್ಲಿಗೆ ಹೋಗಿ [ai.azure.com](https://ai.azure.com) ಮತ್ತು ನಿಮ್ಮ Azure ಖಾತೆಯೊಂದಿಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ.
2. ಆಯ್ಕೆಮಾಡಿ **ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಿ** ಮತ್ತು ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಲು ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ.
3. ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ, ಇಲ್ಲಿಗೆ ಹೋಗಿ **ಬಿಲ್ಡ್** → **ಮಾದರಿಗಳು**, ಬೆಂಬಲಿತ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಅದನ್ನು ನಿಯೋಜಿಸಿ.

### ಹಂತ 2: ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಮಾದರಿ ನಿಯೋಜನೆಯ ಹೆಸರನ್ನು ಪಡೆಯಿರಿ

Microsoft Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿರುವ ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್‌ನಿಂದ:

- **ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್** — ಇಲ್ಲಿಗೆ ಹೋಗಿ **ಅವಲೋಕನ** ಪುಟ ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್ URL ನಕಲಿಸಿ.

![ಪ್ರಾಜೆಕ್ಟ್ ಸಂಪರ್ಕ ಸ್ಟ್ರಿಂಗ್](../../../translated_images/kn/project-endpoint.8cf04c9975bbfbf1.webp)

- **ಮಾದರಿ ನಿಯೋಜನೆಯ ಹೆಸರು** — ಇಲ್ಲಿಗೆ ಹೋಗಿ **ಬಿಲ್ಡ್** → **ಮಾದರಿಗಳು**, ನಿಯೋಜಿಸಿದ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಅದರ ನಿಯೋಜನೆಯ ಹೆಸರನ್ನು ಗಮನಿಸಿ.

### ಹಂತ 3: Azure ಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `az login`

ಚಲಾಯಿಸಿ `az login` ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ **ನಿಮ್ಮ Jupyter ಕರ್ನಲ್ ರನ್ ಆಗುವ ಯಂತ್ರದಲ್ಲಿ ಅಥವಾ Codespace‌ನಲ್ಲಿ**. ಹಂತ 1ರ ಪ್ರಾಜೆಕ್ಟ್ ಹೊಂದಿರುವ ಚಂದಾದಾರಿಕೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.

#### ವೈಯಕ್ತಿಕ Microsoft ಖಾತೆಗಳು

ವೈಯಕ್ತಿಕ Microsoft ಖಾತೆ (ಉದಾಹರಣೆಗೆ `@hotmail.com` ಅಥವಾ `@outlook.com`) Azure ಉಚಿತ ಅಥವಾ ಪೇ-ಆಸ್-ಯು-ಗೋ ಚಂದಾದಾರಿಕೆಯೊಂದಿಗೆ ಈ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಬಳಸಬಹುದು. ನಿಮಗೆ **ಅಗತ್ಯವಿಲ್ಲ** ಕೆಲಸ ಅಥವಾ ಶಾಲೆಯ ಖಾತೆ, ಅಥವಾ ಹೊಸ ಟೆನಂಟ್. ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆ ಈಗಾಗಲೇ Microsoft Entra ಟೆನಂಟ್‌ಗೆ ಸಂಬಂಧಿಸಿದೆ; ಇದನ್ನು ಸಾಮಾನ್ಯವಾಗಿ **ಡೀಫಾಲ್ಟ್ ಡೈರೆಕ್ಟರಿ**. ಎಂದು ಕರೆಯಲಾಗುತ್ತದೆ. ನಿಮಗೆ ಲಭ್ಯವಿರುವ ಮಾದರಿ ನಿಯೋಜನೆ ಮತ್ತು ಕೋಟಾ ಇನ್ನೂ ಅಗತ್ಯವಿದೆ; ಮಾದರಿ ಕರೆಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಬಹುದು.

Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿ, ನಿಮ್ಮ ಚಂದಾದಾರಿಕೆ ಇರುವ ಡೈರೆಕ್ಟರಿಗೆ ಬದಲಾಯಿಸಿ ಮತ್ತು ಇದನ್ನು ನಕಲಿಸಿ **Microsoft Entra ID → ಅವಲೋಕನ → ಟೆನಂಟ್ ID**. CLI ಯಲ್ಲಿ ಈಗಾಗಲೇ ಸರಿಯಾದ ಚಂದಾದಾರಿಕೆ ಆಯ್ಕೆಯಾಗಿದ್ದರೆ, `az account show --query tenantId -o tsv` ಅದೇ ID ನೀಡುತ್ತದೆ. ಕೆಳಗಿನ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಬದಲಾಯಿಸಿ (ಕೋನ ಆವರಣಗಳನ್ನು ಒಳಗೊಂಡಂತೆ):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **ಏಕೆ `az login`?** ಈ ನೋಟ್‌ಬುಕ್‌ಗಳು ಬಳಸುವುದು `AzureCliCredential` ಆದ್ದರಿಂದ ಅವು ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲಿ ಕ್ಯಾಶ್ ಆಗಿರುವ ಮತ್ತೊಂದು ಖಾತೆಯ ಬದಲು, ನೀವು ಆಯ್ಕೆಮಾಡಿದ CLI ಗುರುತನ್ನು ಬಳಸುತ್ತವೆ. ಮಾದರಿ API ಕೀ ಅಗತ್ಯವಿಲ್ಲ. ಸಾಮಾನ್ಯವಾಗಿ, ನೀವು **ಅಗತ್ಯವಿಲ್ಲ** ಪಾಸ್ ಮಾಡಲು `--scope`: SDK ಸೇವೆಗಾಗಿ ಟೋಕನ್ ಅನ್ನು ವಿನಂತಿಸುತ್ತದೆ. Foundry ಆಡಿಯನ್ಸ್‌ಗಾಗಿ ಮತ್ತೆ ಸೈನ್ ಇನ್ ಮಾಡಲು CLI ಸ್ಪಷ್ಟವಾಗಿ ಕೇಳಿದರೆ, ಇದನ್ನು ಬಳಸಿ `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. ಇದನ್ನು ಉಳಿಸಿಕೊಳ್ಳಿ `https://` ಪೂರ್ವಪ್ರತ್ಯಯ.

#### ಕಲಿಯುವವರಿಗೆ ಪ್ರಾಜೆಕ್ಟ್ ಪ್ರವೇಶ ನೀಡಿ

ಈ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಈಗಿರುವ ನಿಯೋಜನೆಯ ವಿರುದ್ಧ ರನ್ ಮಾಡಲು, ಬಳಸಿ **Foundry User** (ಹಿಂದೆ ಕರೆಯಲಾಗುತ್ತಿದ್ದ **Azure AI User**) ಇದರಲ್ಲಿ **Foundry ಪ್ರಾಜೆಕ್ಟ್**, ಅಥವಾ ಅದರ ಪೋಷಕ ಸಂಪನ್ಮೂಲದಿಂದ ಆನುವಂಶಿಕವಾಗಿ ಪಡೆದ ಸಮಾನ ಡೇಟಾ-ಪ್ಲೇನ್ ಅನುಮತಿಗಳು. ಈ ಪಾತ್ರವು ಪ್ರಾಜೆಕ್ಟ್ ಇನ್‌ಫರೆನ್ಸ್ ಮತ್ತು ಏಜೆಂಟ್‌ಗಳ ನಿರ್ಮಾಣಕ್ಕೆ ಬೆಂಬಲ ನೀಡುತ್ತದೆ. Azure ಸಂಪನ್ಮೂಲವನ್ನು ವೀಕ್ಷಿಸುವ ಅಥವಾ ನಿರ್ವಹಿಸುವ ಅನುಮತಿ ಮಾತ್ರದಿಂದ ಡೇಟಾ-ಪ್ಲೇನ್ ಪ್ರವೇಶ ಸಿಗುವುದಿಲ್ಲ. ಹಂತ 1ರಲ್ಲಿ ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸುವುದು ಮತ್ತು ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸುವುದು ಪ್ರತ್ಯೇಕ ಆಡಳಿತಾತ್ಮಕ ಕಾರ್ಯಗಳಾಗಿವೆ.

ಪ್ರಾಜೆಕ್ಟ್‌ನ **ಪ್ರವೇಶ ನಿಯಂತ್ರಣ (IAM)**, ಪಾತ್ರವನ್ನು ಸೇರಿಸುವ ಮೊದಲು ಕಲಿಯುವವರ ಪ್ರವೇಶವನ್ನು ಪರಿಶೀಲಿಸಿ. ಅಗತ್ಯವಿದ್ದರೆ, ಆ ವ್ಯಾಪ್ತಿಯಲ್ಲಿ ಪಾತ್ರಗಳನ್ನು ನಿಯೋಜಿಸುವ ಅನುಮತಿಯಿರುವ ಯಾರನ್ನಾದರೂ ಕೇಳಿ (ಉದಾಹರಣೆಗೆ, ಒಬ್ಬ **ಮಾಲೀಕರನ್ನು** ಅಲ್ಲಿ) ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಲು. ಕಲಿಯುವವರ **ಪ್ರಾಜೆಕ್ಟ್‌ನ ಟೆನಂಟ್‌ನಲ್ಲಿರುವ ಬಳಕೆದಾರ ಆಬ್ಜೆಕ್ಟ್ ID ಬಳಸಿ**, ಅವರ ಇಮೇಲ್, ಟೆನಂಟ್ ID ಅಥವಾ ಚಂದಾದಾರಿಕೆ ID ಅಲ್ಲ. ಸೈನ್ ಇನ್ ಮಾಡಿದ ನಂತರ ಕಲಿಯುವವರು ಇದನ್ನು ಪಡೆಯಬಹುದು `az ad signed-in-user show --query id -o tsv`. ಪ್ರಾಜೆಕ್ಟ್‌ನ ಪೂರ್ಣ Azure ಅನ್ನು ನಕಲಿಸಿ **ಸಂಪನ್ಮೂಲ ID** (ಇಲ್ಲಿ ಕೊನೆಗೊಳ್ಳುವ `/accounts/<account>/projects/<project>`) ಅದರ ಪೋರ್ಟಲ್ ಗುಣಲಕ್ಷಣಗಳಿಂದ; ಇದು **ಅಲ್ಲ** HTTPS ಎಂಡ್‌ಪಾಯಿಂಟ್.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

ಇದರಲ್ಲಿ ಶಿಫಾರಸು ಮಾಡಲಾದ ಸ್ಥಿರ ಪಾತ್ರ ID ಇದು [Microsoft Learn: Foundry ಗಾಗಿ ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣ](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). ಹೊಸ ನಿಯೋಜನೆ ಜಾರಿಗೆ ಬರಲು ಕೆಲವು ನಿಮಿಷಗಳ ಕಾಲಾವಕಾಶ ನೀಡಿ.

### ಹಂತ 4: ನಿಮ್ಮ `.env` ಫೈಲ್ ರಚಿಸಿ

ಉದಾಹರಣೆ ಫೈಲ್ ನಕಲಿಸಿ:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

ತೆರೆಯಿರಿ `.env` ಮತ್ತು ಈ ಎರಡು ಮೌಲ್ಯಗಳನ್ನು ಭರ್ತಿ ಮಾಡಿ:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| ವೇರಿಯಬಲ್ | ಎಲ್ಲಿ ಪಡೆಯುವುದು |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Foundry ಪೋರ್ಟಲ್ → ನಿಮ್ಮ ಪ್ರಾಜೆಕ್ಟ್ → **ಅವಲೋಕನ** ಪುಟ |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Foundry ಪೋರ್ಟಲ್ → **ಬಿಲ್ಡ್** → **ಮಾದರಿಗಳು** → ನಿಮ್ಮ ನಿಯೋಜಿತ ಮಾದರಿಯ ನಿಯೋಜನೆಯ ಹೆಸರು |
| `AZURE_TENANT_ID` (ಐಚ್ಛಿಕ) | ಟೋಕನ್ ವಿನಂತಿಗಳನ್ನು ಪ್ರಾಜೆಕ್ಟ್‌ನ ಡೈರೆಕ್ಟರಿಗೆ ಸೀಮಿತಗೊಳಿಸಲು ಹಂತ 3ರ ಟೆನಂಟ್ ID ಗೆ ಹೊಂದಿಸಿ. ಸಕ್ರಿಯ CLI ಡೈರೆಕ್ಟರಿಯನ್ನು ಬಳಸಲು ಹೊಂದಿಸದೆ ಬಿಡಿ. |

ಹೆಚ್ಚಿನ ಪಾಠಗಳಿಗೆ ಇಷ್ಟೇ ಸಾಕು! ನೋಟ್‌ಬುಕ್‌ಗಳು ನಿಮ್ಮ `az login` ಸೆಷನ್ ಮೂಲಕ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ದೃಢೀಕರಿಸುತ್ತವೆ.

### ಹಂತ 5: Python ಅವಲಂಬನೆಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ

```bash
pip install -r requirements.txt
```

ಮೊದಲು ರಚಿಸಿದ ವರ್ಚುವಲ್ ಪರಿಸರದೊಳಗೆ ಇದನ್ನು ರನ್ ಮಾಡಿ, ನಂತರ ನೋಟ್‌ಬುಕ್‌ನ Jupyter ಕರ್ನಲ್ ಆಗಿ ಆ ಪರಿಸರವನ್ನು ಆಯ್ಕೆಮಾಡಿ.

### ನಿಮ್ಮ ಸೆಟಪ್ ಪರಿಶೀಲಿಸಿ

- [ ] ರನ್ ಮಾಡಿ `az account show` ಕರ್ನಲ್‌ನ ಪರಿಸರದಲ್ಲಿ. ಇದನ್ನು ಪರಿಶೀಲಿಸಿ `tenantId` ಮತ್ತು ಚಂದಾದಾರಿಕೆಯನ್ನು `id` Azure ಪೋರ್ಟಲ್‌ನಲ್ಲಿರುವ Foundry ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ತೋರಿಸಿರುವ ಡೈರೆಕ್ಟರಿ ಮತ್ತು ಚಂದಾದಾರಿಕೆಯೊಂದಿಗೆ ಹೋಲಿಸಿ.
- [ ] ರನ್ ಮಾಡಿ `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. ಟೈಮ್‌ಸ್ಟ್ಯಾಂಪ್ ಕಾಣಿಸಿದರೆ Entra Foundry ಟೋಕನ್ ನೀಡಿದೆ ಎಂದರ್ಥ; ಈ ಪ್ರಶ್ನೆಯು ಟೋಕನ್ ಅನ್ನು ಮುದ್ರಿಸುವುದಿಲ್ಲ. ಇದು **ಅಲ್ಲ** ಪ್ರಾಜೆಕ್ಟ್ ಅನುಮತಿಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ.
- [ ] ಆ ಚಂದಾದಾರಿಕೆಯ Foundry ಸಂಪನ್ಮೂಲ ಮತ್ತು ಪ್ರಾಜೆಕ್ಟ್ ತೆರೆಯಿರಿ. ಇದರೊಂದಿಗೆ ಹೋಲಿಸಿ **ಅವಲೋಕನ → ಪ್ರಾಜೆಕ್ಟ್ ಎಂಡ್‌ಪಾಯಿಂಟ್** ಜೊತೆಗೆ `AZURE_AI_PROJECT_ENDPOINT` ನಿಮ್ಮ `.env`ನಲ್ಲಿ, ಖಾತೆಯ ಹೋಸ್ಟ್‌ನೇಮ್ ಮತ್ತು `/api/projects/<project-name>`ಸೇರಿದಂತೆ. ಅದೇ ಪ್ರಾಜೆಕ್ಟ್‌ನಲ್ಲಿ ನಿಯೋಜನೆಯ ಹೆಸರನ್ನೂ ಪರಿಶೀಲಿಸಿ. URL ಮಾತ್ರದಿಂದ ಚಂದಾದಾರಿಕೆ ಅಥವಾ ಟೆನಂಟ್ ಯಾವುದೆಂದು ಗುರುತಿಸಲಾಗುವುದಿಲ್ಲ.
- [ ] ನಂತರ `az login`, `az account set` ಅಥವಾ ಒಂದು `.env` ಬದಲಾವಣೆಯಾದ ನಂತರ, Jupyter ಕರ್ನಲ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಮೊದಲ ಸೆಲ್‌ನಿಂದ ನೋಟ್‌ಬುಕ್ ರನ್ ಮಾಡಿ. ಪೂರ್ವಪರಿಶೀಲನೆಗಳು ಕಾನ್ಫಿಗರೇಶನ್ ಮತ್ತು ಟೋಕನ್ ಪಡೆಯುವಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ; ಮೊದಲ ಏಜೆಂಟ್ ರನ್ ಸೇವೆಯ ಪ್ರವೇಶವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಸಹಾಯ ಕೇಳುವಾಗ ಟೋಕನ್‌ಗಳನ್ನು ಅಥವಾ ಖಾಸಗಿ ವಿವರಗಳನ್ನು ಮರೆಮಾಡದ ಖಾತೆ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.

## ಐಚ್ಛಿಕ ಸೆಟಪ್: Foundry IQ (Azure AI Search; ಪಾಠಗಳು 5 ಮತ್ತು 16)

ಪಾಠಗಳು 5 ಮತ್ತು 16 ಬಳಸುವುದು **ಮೆಮೊರಿಯಲ್ಲಿನ ಜ್ಞಾನಾಧಾರ** ಡೀಫಾಲ್ಟ್ ಆಗಿ. ಪಾಠ 5 ಎಂದಿಗೂ Search ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸುವುದಿಲ್ಲ. ಎರಡೂ ಹೊಂದಿಸಿದಾಗ ಮಾತ್ರ ಪಾಠ 16 ಈಗಿರುವ ಸೂಚ್ಯಂಕಕ್ಕೆ ಬದಲಾಗುತ್ತದೆ **ಎರಡೂ** `AZURE_SEARCH_SERVICE_ENDPOINT` ಮತ್ತು `AZURE_SEARCH_API_KEY` ಅದು ಸೂಚ್ಯಂಕವನ್ನು ಮಾತ್ರ ಪ್ರಶ್ನಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಬಳಸಿ **ಪ್ರಶ್ನೆ ಕೀ**, ನಿರ್ವಾಹಕ ಕೀ ಅಲ್ಲ. ನೋಡಿ [ಪಾಠ 16ರ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು](../16-deploying-scalable-agents/README.md#prerequisites) ಸೂಚ್ಯಂಕ ಕ್ಷೇತ್ರಗಳಿಗಾಗಿ.

ಕೆಳಗಿನ RBAC ಹಂತಗಳು ಪ್ರತ್ಯೇಕ ಸೂಚ್ಯಂಕ-ರಚನೆ ಮಾರ್ಗದರ್ಶಿ ಮತ್ತು ನಿಮ್ಮದೇ ಕೋಡ್‌ಗೆ ಅನ್ವಯಿಸುತ್ತವೆ. ಪಾಠದ ನೋಟ್‌ಬುಕ್‌ಗಳಿಗೆ ಅವುಗಳನ್ನು ಬಿಟ್ಟುಬಿಡಿ; ಅವು ಪಾಠ 16ರಲ್ಲಿ ಕೀ ಇಲ್ಲದ Search ಅನ್ನು ಸಕ್ರಿಯಗೊಳಿಸುವುದಿಲ್ಲ.

1. **ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ** ನಿಮ್ಮ Search ಸೇವೆಯಲ್ಲಿ:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **ಅಗತ್ಯ ಪಾತ್ರಗಳನ್ನು ನಿಮಗೆ ನೀವೇ ನಿಯೋಜಿಸಿ** (ರಚಿಸಲು/ಸೂಚ್ಯಂಕಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಮತ್ತು ಪ್ರಶ್ನಿಸಲು):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **ಎಂಡ್‌ಪಾಯಿಂಟ್ ಸೇರಿಸಿ** ನಿಮ್ಮ `.env` ಫೈಲ್‌ಗೆ:

| ವೇರಿಯಬಲ್ | ಎಲ್ಲಿ ಪಡೆಯುವುದು |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Azure ಪೋರ್ಟಲ್ → ನಿಮ್ಮ **Azure AI Search** ಸಂಪನ್ಮೂಲ → **ಅವಲೋಕನ** → URL |
| `AZURE_SEARCH_API_KEY` | ಐಚ್ಛಿಕ ಪಾಠ 16 ಏಕೀಕರಣಕ್ಕಾಗಿ: Azure ಪೋರ್ಟಲ್ → ನಿಮ್ಮ Search ಸೇವೆ → **ಸೆಟ್ಟಿಂಗ್‌ಗಳು** → **ಕೀಗಳು** → **ಪ್ರಶ್ನೆ ಕೀಗಳನ್ನು ನಿರ್ವಹಿಸಿ** |

> **ಕೀ ಇಲ್ಲದಿರುವುದು ಏಕೆ?** ನಿರ್ವಾಹಕ ಕೀಗಳು ನಿಮ್ಮ Search ಸೇವೆಗೆ ಪೂರ್ಣ ಬರೆಯುವ ಪ್ರವೇಶ ನೀಡುತ್ತವೆ ಮತ್ತು ಇವುಗಳ ಮೂಲಕ ಸೋರಿಕೆಯಾಗಬಹುದು `.env` ಫೈಲ್‌ಗಳು. RBAC ಬಳಸಿದಾಗ, ನಿಮ್ಮ `az login` ಗುರುತನ್ನು ಬಳಸಲಾಗುತ್ತದೆ — ಕೋರ್ಸ್‌ನ ನೋಟ್‌ಬುಕ್‌ಗಳು ಬಳಸುವ ಅದೇ ಕೀ-ರಹಿತ Entra ID ಮಾದರಿ (ಮೂಲಕ `AzureCliCredential` / `DefaultAzureCredential`). ನೋಡಿ [ಪಾತ್ರಗಳನ್ನು ಬಳಸಿ Azure AI Search ಗೆ ಸಂಪರ್ಕಿಸಿ](https://learn.microsoft.com/azure/search/search-security-rbac).

ಇದನ್ನು ನೋಡಿ [Azure AI Search ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](./AzureSearch.md) Python ಮತ್ತು .NET ನಲ್ಲಿ ಸಂಪೂರ್ಣ ಸೂಚ್ಯಂಕ-ರಚನೆ ಮಾದರಿಗಳಿಗಾಗಿ.

## Azure OpenAI ಅನ್ನು ನೇರವಾಗಿ ಕರೆ ಮಾಡುವ ನೋಟ್‌ಬುಕ್‌ಗಳಿಗೆ ಹೆಚ್ಚುವರಿ ಸೆಟಪ್

ಪಾಠ 2ರ Azure OpenAI ರೂಪಾಂತರ ಮತ್ತು ಪಾಠ 6ರ system-message ನೋಟ್‌ಬುಕ್ ನೇರವಾಗಿ ಕರೆ ಮಾಡುತ್ತವೆ **Azure OpenAI** Foundry project ಮೂಲಕ ಹೋಗದೆ. ಅವುಗಳನ್ನು ಬಳಸುವ ಮಾದರಿಗಳಿಗಾಗಿ ಮಾತ್ರ ಕೆಳಗಿನ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ; ಇವು ಅಗತ್ಯವಿಲ್ಲ `*-python-agent-framework.ipynb`.

| ವೇರಿಯೇಬಲ್ | ಎಲ್ಲಿ ಪಡೆಯುವುದು |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Azure portal → ನಿಮ್ಮ **Azure OpenAI** ಸಂಪನ್ಮೂಲ → **ಕೀಗಳು ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್** → ಎಂಡ್‌ಪಾಯಿಂಟ್ (ಉದಾ. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | ನೀವು ನಿಯೋಜಿಸಿರುವ ಮಾದರಿಯ ಹೆಸರು (ಉದಾ. `gpt-5-mini`) Responses API ಅನ್ನು ಬೆಂಬಲಿಸುವ |
| `AZURE_OPENAI_API_KEY` | key-based ದೃಢೀಕರಣವನ್ನು ಬಳಸಿದಾಗ ಮಾತ್ರ ಐಚ್ಛಿಕ `az login` / Entra ID |

> Responses API ಸ್ಥಿರವಾದ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ, ಆದ್ದರಿಂದ `api-version` ಅಗತ್ಯವಿಲ್ಲ. ಸೈನ್ ಇನ್ ಮಾಡಿ `az login` keyless Entra ID ದೃಢೀಕರಣವನ್ನು ಬಳಸಲು.

## ಪರ್ಯಾಯ ಪೂರೈಕೆದಾರ: MiniMax (OpenAI-ಹೊಂದಾಣಿಕೆಯ)

[MiniMax](https://platform.minimaxi.com/) ದೊಡ್ಡ ಸಂದರ್ಭದ ಮಾದರಿಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ (204K ಟೋಕನ್‌ಗಳವರೆಗೆ) OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಮೂಲಕ. Microsoft Agent Framework‌ನ `OpenAIChatClient` ಯಾವುದೇ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದರಿಂದ, ಬಳಸುವ ಪಾಠಗಳಿಗೆ ನೇರ ಪರ್ಯಾಯವಾಗಿ MiniMax ಅನ್ನು ಬಳಸಬಹುದು `OpenAIChatClient`.

ಈ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ನಿಮ್ಮ `.env` ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ:

| ವೇರಿಯೇಬಲ್ | ಎಲ್ಲಿ ಪಡೆಯುವುದು |
|----------|-----------------|
| `MINIMAX_API_KEY` | [MiniMax Platform](https://platform.minimaxi.com/) → API ಕೀಗಳು |
| `MINIMAX_BASE_URL` | ಬಳಸಿ `https://api.minimax.io/v1` (ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯ) |
| `MINIMAX_MODEL_ID` | ಬಳಸಬೇಕಾದ ಮಾದರಿಯ ಹೆಸರು (ಉದಾ., `MiniMax-M3`) |

**ಉದಾಹರಣೆ ಮಾದರಿಗಳು**: `MiniMax-M3` (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (ವೇಗವಾದ ಪ್ರತಿಕ್ರಿಯೆಗಳು). ಮಾದರಿಗಳ ಹೆಸರುಗಳು ಮತ್ತು ಲಭ್ಯತೆ ಕಾಲಾನಂತರದಲ್ಲಿ ಬದಲಾಗಬಹುದು; ನಿರ್ದಿಷ್ಟ ಮಾದರಿಯ ಪ್ರವೇಶವು ನಿಮ್ಮ ಖಾತೆಯನ್ನು ಅವಲಂಬಿಸಿರಬಹುದು.

ಬಳಸುವ ಕೋಡ್ ಮಾದರಿಗಳು `OpenAIChatClient` (ಉದಾ., ಪಾಠ 14ರ ಹೋಟೆಲ್ ಬುಕಿಂಗ್ ಕಾರ್ಯಪ್ರವಾಹ) ನಿಮ್ಮ MiniMax ಸಂರಚನೆಯನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಪತ್ತೆಹಚ್ಚಿ ಬಳಸುತ್ತವೆ, ಯಾವಾಗ `MINIMAX_API_KEY` ಹೊಂದಿಸಲಾಗಿದೆ.

## ಪರ್ಯಾಯ ಪೂರೈಕೆದಾರ: Novita AI (OpenAI-ಹೊಂದಾಣಿಕೆಯ)

[Novita AI](https://novita.ai/llm-api) ಮುಕ್ತ-ಮೂಲ ಮತ್ತು ಅತ್ಯಾಧುನಿಕ LLMಗಳಿಗಾಗಿ OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಒದಗಿಸುತ್ತದೆ (DeepSeek, Llama, Qwen ಮತ್ತು ಇನ್ನಷ್ಟು). Microsoft Agent Framework‌ನ `OpenAIChatClient` ಯಾವುದೇ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದರಿಂದ, Azure OpenAI ಅಥವಾ OpenAIಗೆ ನೇರ ಪರ್ಯಾಯವಾಗಿ Novita AI ಅನ್ನು ಬಳಸಬಹುದು.

ಈ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ನಿಮ್ಮ `.env` ಫೈಲ್‌ಗೆ ಸೇರಿಸಿ:

| ವೇರಿಯೇಬಲ್ | ಎಲ್ಲಿ ಪಡೆಯುವುದು |
|----------|-----------------|
| `NOVITA_API_KEY` | [Novita AI Dashboard](https://novita.ai/settings/key-management) → API ಕೀಗಳು |
| `NOVITA_BASE_URL` | ಬಳಸಿ `https://api.novita.ai/openai/v1` (ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯ) |
| `NOVITA_MODEL_ID` | ಬಳಸಬೇಕಾದ ಮಾದರಿಯ ಹೆಸರು (ಉದಾ., `moonshotai/kimi-k3`) |

**ಉದಾಹರಣೆ ಮಾದರಿಗಳು**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI ಇತರ ಹಲವು ಮುಕ್ತ-ಮೂಲ ಮಾದರಿ ಕುಟುಂಬಗಳನ್ನೂ ಹೋಸ್ಟ್ ಮಾಡುತ್ತದೆ (Llama, Qwen, GLM ಮತ್ತು ಇನ್ನಷ್ಟು) — ಪ್ರಸ್ತುತ ಲಭ್ಯವಿರುವ ಮಾದರಿಗಳು ಮತ್ತು ಅವುಗಳ ಮಾದರಿ IDಗಳ ಪಟ್ಟಿಗಾಗಿ [Novita AI ಮಾದರಿ ಗ್ರಂಥಾಲಯವನ್ನು](https://novita.ai/llm-api) ಪರಿಶೀಲಿಸಿ.

ಪ್ರಸ್ತುತ ಮಾದರಿಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ `NOVITA_*` ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬಳಸುವುದಿಲ್ಲ. Novita AI ಬಳಸಲು, ನೀವು ಚಲಾಯಿಸುತ್ತಿರುವ ಮಾದರಿಯಲ್ಲಿ `OpenAIChatClient` ರಚಿಸುವಾಗ ಈ ಮೌಲ್ಯಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಒದಗಿಸಿ.

## ಪರ್ಯಾಯ ಪೂರೈಕೆದಾರ: Foundry Local (ಸಾಧನದಲ್ಲೇ ಮಾದರಿಗಳನ್ನು ಚಲಾಯಿಸಿ)

[Foundry Local](https://foundrylocal.ai) ಭಾಷಾ ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ, ನಿರ್ವಹಿಸುವ ಮತ್ತು ಒದಗಿಸುವ ಹಗುರವಾದ ರನ್‌ಟೈಮ್ ಆಗಿದೆ **ಸಂಪೂರ್ಣವಾಗಿ ನಿಮ್ಮ ಸ್ವಂತ ಯಂತ್ರದಲ್ಲಿ** OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಮೂಲಕ — ಕ್ಲೌಡ್ ಅಗತ್ಯವಿಲ್ಲ.

Microsoft Agent Framework‌ನ `OpenAIChatClient` ಯಾವುದೇ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದರಿಂದ, Azure OpenAIಗೆ ಸ್ಥಳೀಯ ಪರ್ಯಾಯವಾಗಿ Foundry Local ಅನ್ನು ಬಳಸಬಹುದು.

**1. Foundry Local ಅನ್ನು ಸ್ಥಾಪಿಸಿ**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಚಲಾಯಿಸಿ** (ಇದರಿಂದ ಸ್ಥಳೀಯ ಸೇವೆಯೂ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Python SDK ಅನ್ನು ಸ್ಥಾಪಿಸಿ** ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪ್ರಾರಂಭಿಸಲು ಬಳಸಲಾಗುತ್ತದೆ:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Microsoft Agent Framework ಅನ್ನು ನಿಮ್ಮ ಸ್ಥಳೀಯ ಮಾದರಿಯತ್ತ ನಿರ್ದೇಶಿಸಿ:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **ಗಮನಿಸಿ:** Foundry Local OpenAI-ಹೊಂದಾಣಿಕೆಯ **Chat Completions** ಎಂಡ್‌ಪಾಯಿಂಟ್ ಒದಗಿಸುತ್ತದೆ. ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿ ಮತ್ತು ಆಫ್‌ಲೈನ್ ಸಂದರ್ಭಗಳಲ್ಲಿ ಇದನ್ನು ಬಳಸಿ. ಸಂಪೂರ್ಣ **Responses API** ವೈಶಿಷ್ಟ್ಯಗಳಿಗಾಗಿ (ಸ್ಥಿತಿಯುತ ಸಂಭಾಷಣೆಗಳು ಇತ್ಯಾದಿ), Azure OpenAI ಅಥವಾ Microsoft Foundry project ಬಳಸಿ.

## ಪಾಠ 8ಕ್ಕೆ ಹೆಚ್ಚುವರಿ ಸೆಟಪ್ (Bing Grounding ಕಾರ್ಯಪ್ರವಾಹ)

ಪಾಠ 8ರ ಷರತ್ತುಬದ್ಧ ಕಾರ್ಯಪ್ರವಾಹದ ಮಾದರಿ ಇದನ್ನು ಬಳಸುತ್ತದೆ **Bing Search ಮೂಲಕ ಗ್ರೌಂಡಿಂಗ್**. ಇದಕ್ಕೆ ನಿಮ್ಮ Foundry project‌ಗೆ ಸಂಪರ್ಕಿತವಾದ ಪ್ರತ್ಯೇಕ, ಶುಲ್ಕದ Bing ಸಂಪನ್ಮೂಲ ಮತ್ತು ಈ ಉಪಕರಣವನ್ನು ಬೆಂಬಲಿಸುವ ಮಾದರಿ ನಿಯೋಜನೆ ಅಗತ್ಯ. ಸಂಪನ್ಮೂಲವನ್ನು ಒದಗಿಸಿ ಸಂಪರ್ಕಿಸಲು project ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ; ದಿನನಿತ್ಯ ನೋಟ್‌ಬುಕ್ ಬಳಸುವವರಿಗೆ ಈಗಿರುವ project ಸಂಪರ್ಕವನ್ನು ಬಳಸುವ ಅನುಮತಿ ಮಾತ್ರ ಬೇಕು. ನೋಡಿ [Bing Search ಪರಿಕರಗಳೊಂದಿಗೆ ಗ್ರೌಂಡಿಂಗ್ ಏಜೆಂಟ್‌ಗಳು](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) ಪ್ರಸ್ತುತ ಸೆಟಪ್ ಹಂತಗಳಿಗಾಗಿ.

ಈ ವೇರಿಯೇಬಲ್ ಅನ್ನು ಇಲ್ಲಿ ಹೊಂದಿಸಿ `.env` ಮಾದರಿಯನ್ನು ಚಲಾಯಿಸಲು ಯೋಜಿಸಿದ್ದರೆ:

| ವೇರಿಯೇಬಲ್ | ಎಲ್ಲಿ ಪಡೆಯುವುದು |
|----------|-----------------|
| `BING_CONNECTION_ID` | ನಿಮ್ಮ Foundry project‌ನಲ್ಲಿ, ತೆರೆಯಿರಿ **ಸಂಪರ್ಕಗಳು**, Bing Search ಸಂಪರ್ಕವನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಅದರ ಸಂಪೂರ್ಣ project ಸಂಪರ್ಕ IDಯನ್ನು ನಕಲಿಸಿ. ನೋಡಿ [Bing Search ಸೆಟಪ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## ದೋಷನಿವಾರಣೆ

### “tenant ವಿರುದ್ಧ ದೃಢೀಕರಣ ವಿಫಲವಾಗಿದೆ” ಅಥವಾ AADSTS ದೋಷಗಳು

project‌ನ directory ಪರಿಶೀಲಿಸಿ, ನಂತರ ಚಲಾಯಿಸಿ `az login --tenant "<tenant-id>"` ಮತ್ತು ಅದರ subscription ಅನ್ನು ಮತ್ತೆ ಆಯ್ಕೆಮಾಡಿ. ನೀವು ಹೊಂದಿಸಿದರೆ `AZURE_TENANT_ID`, ಅದು ಹೊಂದಿಕೆಯಾಗಿರಬೇಕು. ಯಾವುದೇ ಸಂವಾದಾತ್ಮಕ MFA ಅಥವಾ ಸಮ್ಮತಿಯ ಸೂಚನೆಯನ್ನು ಪೂರ್ಣಗೊಳಿಸಿ. ದೋಷ ಮುಂದುವರಿದರೆ, ಅದನ್ನು ಪತ್ತೆಹಚ್ಚಲು ನಿರ್ದಿಷ್ಟ AADSTS ಕೋಡ್ ಬಳಸಿ; ಹೊಸ directory ರಚಿಸಿದರೆ ಈಗಿರುವ project‌ಗೆ ಪ್ರವೇಶ ಸಿಗುವುದಿಲ್ಲ.

### 401 ಅಥವಾ 403 PermissionDenied

ಒಂದು **401** ಸಾಮಾನ್ಯವಾಗಿ ಸೇವೆಯು token ಅನ್ನು ಸ್ವೀಕರಿಸಿಲ್ಲ ಎಂದರ್ಥ: ಸೈನ್-ಇನ್, tenant, project ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು token‌ನ audience ಪರಿಶೀಲಿಸಿ [ನಿಮ್ಮ ಸೆಟಪ್ ಪರಿಶೀಲಿಸಿ](#verify-your-setup). ಒಂದು **403** token ಯಶಸ್ವಿಯಾಗಿ ಪಡೆದ ನಂತರ ಕಾಣಿಸಿಕೊಂಡರೆ, ಸೈನ್ ಇನ್ ಆಗಿರುವ principal‌ಗೆ ಸಾಮಾನ್ಯವಾಗಿ **Foundry User** ಆ project‌ನಲ್ಲಿ ಪಾತ್ರವಿರುವುದಿಲ್ಲ ಎಂದರ್ಥ. ಮತ್ತೆ ಪ್ರಯತ್ನಿಸುವ ಮೊದಲು ಪರಿಣಾಮಕಾರಿ ನಿಯೋಜನೆ, ವ್ಯಾಪ್ತಿ ಮತ್ತು ಅದು ಜಾರಿಗೆ ಬರಲು ಬೇಕಾದ ಸಮಯವನ್ನು ಪರಿಶೀಲಿಸಿ. Azure OpenAI ಮಾದರಿಗೆ ನೇರ ಕರೆ ಯಶಸ್ವಿಯಾದರೆ Foundry Agent Service‌ಗೆ ಪ್ರವೇಶವಿದೆ ಎಂದರ್ಥವಲ್ಲ.

### ಟರ್ಮಿನಲ್ ಕೆಲಸ ಮಾಡುತ್ತದೆ, ಆದರೆ ನೋಟ್‌ಬುಕ್ ಕೆಲಸ ಮಾಡುವುದಿಲ್ಲ

VS Codeನಲ್ಲಿ, ಬಳಸಿ **ಕರ್ನಲ್ ಆಯ್ಕೆಮಾಡಿ** ನೀವು ಸ್ಥಾಪಿಸಿರುವ Python ಪರಿಸರವನ್ನು ಆಯ್ಕೆ ಮಾಡಲು `requirements.txt`. ಖಚಿತವಿಲ್ಲದಿದ್ದರೆ ನೋಟ್‌ಬುಕ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಿ `import sys; print(sys.executable)` . ಸ್ಥಳೀಯ ಟರ್ಮಿನಲ್, ರಿಮೋಟ್ ಕರ್ನಲ್ ಮತ್ತು Codespace‌ಗಳಲ್ಲಿ ಪ್ರತ್ಯೇಕ CLI ಸೆಷನ್‌ಗಳಿರಬಹುದು. ಕರ್ನಲ್ ಚಲಾಯಿಸುವ ಪರಿಸರದಲ್ಲಿ ಸೈನ್ ಇನ್ ಮಾಡಿ, ಹಳೆಯ shell ವೇರಿಯೇಬಲ್‌ಗಳು ಇದನ್ನು ಮೀರಿಸುತ್ತಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ `.env`, ಕರ್ನಲ್ ಮರುಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಮೊದಲ ಸೆಲ್‌ನಿಂದ ಮತ್ತೆ ಚಲಾಯಿಸಿ. VS Code Azure ಖಾತೆಯು `az account show`ಗಿಂತ ಭಿನ್ನವಾಗಿರಬಹುದು; ಈ ನೋಟ್‌ಬುಕ್‌ಗಳು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ನಂತರದದನ್ನು ಬಳಸುತ್ತವೆ.

ಬೇರೆ ಮಾದರಿಯೊಂದು ಬಳಸಿದರೆ `DefaultAzureCredential`, [ಅದರ credential ಸರಪಳಿ](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) CLIಗಿಂತ ಮೊದಲು ಪರಿಸರದಲ್ಲಿ ಸಂರಚಿಸಿದ service principal, managed identity ಅಥವಾ ಕ್ಯಾಶ್ ಮಾಡಿದ VS Code ಗುರುತನ್ನು ಆಯ್ಕೆಮಾಡಬಹುದು. ಯಾವ ಗುರುತಿಗೆ project ಪಾತ್ರವಿದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ. ಸ್ಥಳೀಯ CLI-ಆಧಾರಿತ ಅಭ್ಯಾಸಕ್ಕಾಗಿ, ಉದ್ದೇಶಿಸದ ಗುರುತಿಗೆ ಅನುಮತಿಗಳನ್ನು ನೀಡುವ ಬದಲು `AzureCliCredential` ಬಳಸಿ.

### Windowsನಲ್ಲಿ ಸೈನ್-ಇನ್ ವಿಂಡೋ ವಿಫಲವಾಗುತ್ತದೆ ಅಥವಾ ರಿಮೋಟ್ ಆಗಿ ತೆರೆಯಲಾಗುವುದಿಲ್ಲ

Windows Web Account Manager (WAM) ದೋಷವಿದ್ದರೆ, browser ಮೂಲಕ ಸೈನ್ ಇನ್ ಮಾಡಲು ಪ್ರಯತ್ನಿಸಿ: ಚಲಾಯಿಸಿ `az config set core.enable_broker_on_windows=false`, ನಂತರ `az login --tenant "<tenant-id>"`. WAMಗೆ ಹಿಂತಿರುಗಿಸಲು ಆಯ್ಕೆಯನ್ನು `true` ಗೆ ಹೊಂದಿಸಿ. Codespaces, SSH ಅಥವಾ browser ಇಲ್ಲದ ಮತ್ತೊಂದು ಪರಿಸರಕ್ಕಾಗಿ, ರಿಮೋಟ್ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `az login --tenant "<tenant-id>" --use-device-code` **ಚಲಾಯಿಸಿ** ಮತ್ತು ಅದರ ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. ನೋಡಿ [ಸಂವಾದಾತ್ಮಕ Azure CLI ಸೈನ್-ಇನ್](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### macOSನಲ್ಲಿ SSL ಪ್ರಮಾಣಪತ್ರ ಪರಿಶೀಲನೆ ದೋಷಗಳು

ನೀವು macOS ಬಳಸುತ್ತಿದ್ದರೆ ಮತ್ತು ಈ ರೀತಿಯ ದೋಷ ಎದುರಾದರೆ:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

macOSನಲ್ಲಿ Pythonಗೆ ಸಂಬಂಧಿಸಿದಂತೆ ಇದು ತಿಳಿದಿರುವ ಸಮಸ್ಯೆ; ಇಲ್ಲಿ ಸಿಸ್ಟಮ್ SSL ಪ್ರಮಾಣಪತ್ರಗಳಿಗೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ವಿಶ್ವಾಸ ನೀಡಲಾಗುವುದಿಲ್ಲ. ಕೆಳಗಿನ ಪರಿಹಾರಗಳನ್ನು ಕ್ರಮವಾಗಿ ಪ್ರಯತ್ನಿಸಿ:

**ಆಯ್ಕೆ 1: Python‌ನ Install Certificates ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಿ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**ಆಯ್ಕೆ 2: ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಬಳಸಿ `truststore`**

```bash
pip install truststore
```

ನಂತರ, ಯಾವುದೇ ನೆಟ್‌ವರ್ಕ್ ಕರೆ ಮಾಡುವ ಮೊದಲು ನಿಮ್ಮ ನೋಟ್‌ಬುಕ್ ಅಥವಾ ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಆರಂಭದಲ್ಲಿ ಕೆಳಗಿನದನ್ನು ಸೇರಿಸಿ:

```python
import truststore
truststore.inject_into_ssl()
```

## ಎಲ್ಲಾದರೂ ಸಿಲುಕಿದ್ದೀರಾ?

ಈ ಸೆಟಪ್ ಚಲಾಯಿಸುವಾಗ ಯಾವುದೇ ಸಮಸ್ಯೆಗಳಿದ್ದರೆ, ನಮ್ಮ <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Community Discord‌ಗೆ</a> ಬನ್ನಿ ಅಥವಾ <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">ಸಮಸ್ಯೆಯನ್ನು ದಾಖಲಿಸಿ</a>.

## ಮುಂದಿನ ಪಾಠ

ಈಗ ನೀವು ಈ ಕೋರ್ಸ್‌ನ ಕೋಡ್ ಚಲಾಯಿಸಲು ಸಿದ್ಧರಾಗಿದ್ದೀರಿ. AI ಏಜೆಂಟ್‌ಗಳ ಜಗತ್ತಿನ ಕುರಿತು ಇನ್ನಷ್ಟು ಕಲಿಯುತ್ತಾ ಸಂತೋಷವಾಗಿರಿ! 

[AI ಏಜೆಂಟ್‌ಗಳು ಮತ್ತು ಏಜೆಂಟ್ ಬಳಕೆಯ ಸಂದರ್ಭಗಳ ಪರಿಚಯ](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->