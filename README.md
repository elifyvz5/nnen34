# sabuha-flask

Basit ama **prod‑hazır** Flask starter: `GET /health`, `POST /echo`, pytest, pre-commit, GitHub Actions CI, Docker.

## 🚀 Hızlı Başlangıç
```bash
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -r requirements.txt
flask --app app run --debug
# veya
python run.py
```

Swagger yok; basit JSON endpointleri var:
- `GET /health` → `{"status":"ok"}`
- `POST /echo`  → `{"echo":"...mesaj..."}`

## ✅ Test
```bash
pytest -q
```

## 🐳 Docker
```bash
docker build -t sabuha-flask .
docker run -p 8000:8000 sabuha-flask
```

## 📁 Yapı
```text
sabuha-flask/
├─ app/
│  ├─ __init__.py
│  └─ routes.py
├─ tests/
│  └─ test_app.py
├─ .github/workflows/ci.yml
├─ .pre-commit-config.yaml
├─ Dockerfile
├─ requirements.txt
├─ run.py
└─ CONTRIBUTING.md
```

## 🤝 Katkı
Lütfen `CONTRIBUTING.md` dosyasına bak.
