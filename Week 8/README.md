# Personal Blog with Flask

A Week 8 Flask project featuring registration/login/logout, blog post CRUD, comments, SQLite storage, validation, error pages, and responsive Bootstrap styling.

## Run locally

```powershell
cd "Week 8"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser. The SQLite database is created automatically at `instance/blog.db`.

Before deploying, set a strong `SECRET_KEY` environment variable and turn off debug mode.
