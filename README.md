# Student Directory

Aplicație Django pentru afișarea unei liste de studenți printr-un API REST. Proiectul este folosit la exercițiul de aprofundare pentru cursurile 7 și 8 de Tehnologii Web.

## Cerințe

- Python 3.10 sau o versiune ulterioară
- Django 5.2

## Instalare și pornire

Deschide un terminal în folderul proiectului și creează un mediu virtual.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### macOS / Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Serverul pornește la <http://127.0.0.1:8000/>.

## API

| Metodă | Adresă | Descriere |
| --- | --- | --- |
| `GET` | `/api/students/` | Returnează lista studenților în format JSON. |
| `GET` | `/api/students/<id>/` | Returnează datele unui student. Ruta este de completat în exercițiu. |
| `GET` | `/api/health/` | Verifică starea serviciului. Ruta este de completat în exercițiu. |

Lista inițială este disponibilă la <http://127.0.0.1:8000/api/students/>. În proiectul inițial, rutele pentru detaliile studentului și verificarea stării, precum și restricția metodei GET, sunt cerințe de implementat.

## Verificare

Rulează verificările Django și testele aplicației cu:

```sh
python manage.py check
python manage.py test students
```

## Structura proiectului

```text
.
├── config/       # Configurația proiectului Django și rutele principale
├── students/     # Aplicația pentru datele și rutele studenților
├── manage.py     # Utilitarul de administrare Django
└── requirements.txt
```

Datele studenților sunt fictive și sunt păstrate în lista Python `STUDENTS`; nu sunt salvate în baza SQLite. Cheia `SECRET_KEY` din configurație este demonstrativă și destinată rulării locale.
