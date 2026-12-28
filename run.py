"""Нажмите ▶ в VS Code: установит зависимости (если нужно) и откроет сайт."""
import importlib.util
import subprocess
import sys
from pathlib import Path

folder = Path(__file__).resolve().parent
if importlib.util.find_spec("streamlit") is None:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(folder / "requirements.txt")])
subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py", "--server.showEmailPrompt=false"], cwd=folder)
