# Blog

Un blog simple développé avec **Django 6.0**.

## Fonctionnalités

- **Page d'accueil** – Page de bienvenue
- **Articles** – Liste des articles avec titre, contenu et date de publication
- **Contact** – Page de contact
- **Administration** – Interface d’administration Django (`/admin/`)

## Structure du projet

```
blog/
├── articles/          # Application Django "articles"
│   ├── templates/
│   └── ...
├── blog/              # Configuration du projet
│   ├── settings.py
│   └── urls.py
├── templates/         # Templates globaux
│   ├── template_base.html
│   ├── home.html
│   └── contact.html
├── manage.py
└── db.sqlite3
```

## Prérequis

- Python 3.10 ou supérieur
- Django 6.0

## Installation

1. **Cloner ou naviguer vers le projet**
   ```bash
   cd blog
   ```

2. **Créer un environnement virtuel (recommandé)**
   ```bash
   python -m venv venv
   ```

3. **Activer l'environnement virtuel**
   - Windows (PowerShell) : `.\venv\Scripts\Activate.ps1`
   - Windows (CMD) : `.\venv\Scripts\activate.bat`
   - Linux/Mac : `source venv/bin/activate`

4. **Installer Django**
   ```bash
   pip install django
   ```

5. **Appliquer les migrations (si nécessaire)**
   ```bash
   python manage.py migrate
   ```

6. **Lancer le serveur de développement**
   ```bash
   python manage.py runserver
   ```

7. **Accéder au site**
   - Site : http://127.0.0.1:8000/
   - Admin : http://127.0.0.1:8000/admin/

## Utilisation

| URL | Description |
|-----|-------------|
| `/` | Page d'accueil |
| `/articles/` | Liste des articles |
| `/contact/` | Page de contact |
| `/admin/` | Interface d'administration |

## Créer un superutilisateur (admin)

Pour accéder à l'interface d'administration, créez un compte superutilisateur :

```bash
python manage.py createsuperuser
```

## Technologies

- **Python** – Langage de programmation
- **Django 6.0** – Framework web
- **SQLite** – Base de données
