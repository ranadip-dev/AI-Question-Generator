# Deployment Guide: AI Question Generator

Since the **AI Question Generator** is a terminal-based CLI application, "deployment" typically refers to packaging it for distribution or running it in an isolated environment. 

Here are the three best ways to deploy and distribute this application:

---

## Method 1: Docker Container (Recommended for Cloud/Isolation)

Docker allows you to run the application in an isolated environment without worrying about Python versions or local dependencies. We have included a `Dockerfile` for this purpose.

### 1. Build the Docker Image
Run this command in the project root:
```bash
docker build -t ai-question-generator .
```

### 2. Run the Docker Container
Because this is an interactive CLI app, you must run it with the `-it` (interactive tty) flags. You should also pass your Groq API key via environment variables and map the `output/` volume so saved files persist on your host machine.

```bash
docker run -it \
  -e GROQ_API_KEY=your_actual_api_key_here \
  -v $(pwd)/output:/app/output \
  ai-question-generator
```

*(Windows PowerShell users: replace `$(pwd)/output` with `${PWD}\output`)*

---

## Method 2: Standalone Executable via PyInstaller (Best for End-Users)

If you want to distribute the app to users who **do not have Python installed**, you can compile it into a standalone executable (`.exe` for Windows, or binary for macOS/Linux) using `PyInstaller`.

### 1. Install PyInstaller
Ensure your virtual environment is active, then run:
```bash
pip install pyinstaller
```

### 2. Build the Executable
Run the following command to bundle the app into a single file:
```bash
pyinstaller --onefile --name "AI-Question-Generator" app.py
```

### 3. Locate the Executable
- The standalone executable will be generated inside the `dist/` folder.
- **Windows:** `dist\AI-Question-Generator.exe`
- **macOS/Linux:** `dist/AI-Question-Generator`

### 4. Run the Executable
Users can simply double-click the file or run it from their terminal. 
> **Note:** The user must still have a `.env` file in the same directory as the executable, or set the `GROQ_API_KEY` as a system environment variable.

---

## Method 3: Cloud Virtual Machine (VPS / EC2 / DigitalOcean)

If you want to run this constantly on a remote server via SSH.

### 1. SSH into your Server
```bash
ssh user@your-server-ip
```

### 2. Clone and Setup
```bash
git clone https://github.com/ayanmca2026/AI-Question-Generator.git
cd AI-Question-Generator
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Add API Key
```bash
echo "GROQ_API_KEY=your_actual_api_key_here" > .env
```

### 4. Run Application
```bash
python3 app.py
```

---

## Updating Deployment

If you make code changes and want to update your deployment:
- **Docker:** Re-run the `docker build -t ai-question-generator .` command.
- **PyInstaller:** Re-run the `pyinstaller --onefile ...` command.
- **Cloud VM:** Run `git pull origin main` and restart the app.
