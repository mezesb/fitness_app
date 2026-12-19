# Maezy Fitness

Django-alapú edzésnapló, amellyel edzéseket, gyakorlatokat és az egyes
gyakorlatok sorozatait rögzítheted, és nyomon követheted a korábbi teljesítményedet.

## Funkciók

- Regisztráció, bejelentkezés és kijelentkezés
- Saját edzések létrehozása, megtekintése, szerkesztése és törlése
- Edzéssablonok használata, valamint gyakorlat-sablonok kezelése
- Gyakorlatonkénti sorozatok rögzítése ismétlésszámmal, súllyal és intenzitással
- Korábbi, azonos gyakorlathoz tartozó edzésadatok megjelenítése szerkesztéskor
- Django admin felület az edzések, gyakorlatok és sablonok kezeléséhez

## Technológiák

- Python 3.10+
- Django 5.x
- SQLite helyi fejlesztéshez
- Bootstrap 5, `django-crispy-forms` és `crispy-bootstrap5`

## Helyi futtatás

### Előfeltétel

Telepített Python 3.10 vagy újabb.

### 1. Virtuális környezet létrehozása

A projekt gyökérmappájában, Windows PowerShellben:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Függőségek telepítése

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Adatbázis előkészítése

```powershell
python manage.py migrate
```

Az alkalmazás SQLite adatbázist használ; a migráció létrehozza a szükséges
adatbázis-táblákat.

### 4. Alkalmazás indítása

```powershell
python manage.py runserver
```

Nyisd meg a [http://127.0.0.1:8000/](http://127.0.0.1:8000/) címet, majd
regisztrálj egy felhasználót.

### Django admin

Adminisztrátori fiók létrehozásához futtasd:

```powershell
python manage.py createsuperuser
```

Az admin felület a [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
címen érhető el. Az edzéssablonok és gyakorlat-sablonok itt kezelhetők.

## Adatmodell

Egy felhasználóhoz több edzés tartozik. Az edzések gyakorlatokat, a gyakorlatok
pedig sorozatokat tartalmaznak. Egy sorozatnál az ismétlésszám, a súly és az
intenzitás rögzíthető. Az edzések gyakorlat- és edzéssablonból is létrehozhatók.

## Fejlesztési megjegyzések

- A projekt fejlesztési beállításokkal készült. A `SECRET_KEY` jelenleg a
  forráskódban található, a `DEBUG` be van kapcsolva; éles telepítés előtt ezeket
  biztonságosan konfigurálni kell.
- A projekt automatizált tesztjei még nincsenek kidolgozva.
