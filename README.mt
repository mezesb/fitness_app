# Maezy Fitness 💪

Edzésnapló webalkalmazás Django alapon. Rögzítsd az edzéseidet, kövesd a fejlődésed.

## Funkciók

- Felhasználói regisztráció és bejelentkezés
- Egyéni edzések létrehozása és szerkesztése
- Edzéssablonok használata
- Előző edzés adatainak megjelenítése szerkesztés közben
- Gyakorlatok és sorozatok kezelése (ismétlések, súly, intenzitás)

## Technológiák

- Python 3.12
- Django 5.x
- Bootstrap 5
- SQLite

## Telepítés és futtatás
```bash
# Repo klónozása
git clone https://github.com/mezesb/fitness_app.git
cd fitness_app

# Virtuális környezet
python -m venv venv
venv\Scripts\activate  # Windows

# Függőségek telepítése
pip install -r requirements.txt

# Adatbázis migráció
python manage.py migrate

# Szerver indítása
python manage.py runserver
```

## Adatmodell

Az alkalmazás háromszintű adatmodellre épül:
**User → Workout → Exercise → ExerciseSet**

Egy felhasználóhoz több edzés tartozhat, egy edzésen belül több gyakorlat, minden gyakorlathoz több sorozat (súly, ismétlés, intenzitás).