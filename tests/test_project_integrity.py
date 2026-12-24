from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_required_delivery_files_exist():
    required = [
        "app.py", "requirements.txt", "README.md", ".gitignore",
        "setup.bat", "start.bat", "test.bat",
        "src/qrng/quantum.py", "src/qrng/analysis.py", "src/qrng/exports.py",
        "docs/architecture.md", "docs/theory.md", "reports/final_project_report.md",
        ".github/workflows/tests.yml",
    ]
    assert all((PROJECT_ROOT / item).is_file() for item in required)


def test_gitignore_excludes_secrets_and_environments():
    content = (PROJECT_ROOT / ".gitignore").read_text(encoding="utf-8")
    assert ".env" in content
    assert ".venv/" in content
    assert "__pycache__/" in content
