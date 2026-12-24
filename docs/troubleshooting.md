# Troubleshooting

- **`py` is not recognised:** install Python 3.11 or 3.12 from [python.org](https://www.python.org/downloads/) and enable the Python Launcher.
- **Neither Python 3.11 nor 3.12 is found:** run `py -0p` to list installed interpreters, install one supported version, and rerun `setup.bat`.
- **PowerShell blocks activation:** activation is not required; use `start.bat` or `.venv\Scripts\python.exe` directly.
- **Package installation fails:** check internet access, then run `.venv\Scripts\python.exe -m pip install -r requirements.txt` from the project folder.
- **Port 8501 is occupied:** run `.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502` and open `http://localhost:8502`.
- **Browser does not open automatically:** copy the local URL printed in the terminal.
- **Dependency issues:** install all packages from `requirements.txt`, then rerun `test.bat`.

- **Git commit says identity is unknown:** run `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`, then rerun `publish_github.bat`.
- **Git push is rejected:** confirm that the GitHub repository is empty, that the remote URL is correct, and that GitHub authentication is configured.
