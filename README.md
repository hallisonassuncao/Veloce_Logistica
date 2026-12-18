# Veloce Logística Inteligente – Full Stack (Django REST + Dashboard)

**Projeto:** Painel Operacional e API REST com Motor Preditivo de Manutenção de Frotas

## Como Executar Localmente (PowerShell)

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations frota
python manage.py migrate
python manage.py test frota
python manage.py runserver
```

- **Front-end (Dashboard):** `http://127.0.0.1:8000/`
- **Swagger API Docs:** `http://127.0.0.1:8000/api/docs/`
- **Django Admin:** `http://127.0.0.1:8000/admin/`
