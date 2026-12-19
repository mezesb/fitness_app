# Fitness App

Egyszerű Django-alkalmazás edzések és az azokhoz tartozó gyakorlatok
nyilvántartására. A projekt jelenleg tanulási és fejlesztési célú prototípus.

## Funkciók

- Felhasználói regisztráció és bejelentkezés
- Edzések létrehozása, listázása, módosítása és törlése
- Gyakorlatok hozzáadása az edzésekhez, illetve szerkesztése és törlése
- Gyakorlatok adatainak rögzítése: ismétlésszám, sorozatszám, intenzitás és jegyzet
- Edzések és gyakorlat-sablonok kezelése a Django admin felületén

## Technológiák

- Python
- Django 5.1
- MySQL

## Helyi futtatás

### Előfeltételek

- Python 3.10 vagy újabb
- Futó MySQL szerver

### 1. Virtuális környezet létrehozása

Windows PowerShellben, a projekt gyökérmappájában:

```powershell
py -m venv env
.\env\Scripts\Activate.ps1
```

### 2. Függőségek telepítése

```powershell
python -m pip install --upgrade pip
python -m pip install "Django==5.1.2" mysqlclient
```

### 3. Adatbázis beállítása

Hozz létre egy `fitness_app` nevű adatbázist a MySQL szerveren, majd állítsd be
a saját helyi adatbázis-kapcsolatodat a `fitness_app/settings.py` fájl
`DATABASES` részében. A beállítás jelenleg helyi fejlesztéshez készült; ne
használj éles vagy megosztott környezetben forráskódba írt jelszavakat.

### 4. Adatbázis-migrációk futtatása

```powershell
python manage.py migrate
```

### 5. Alkalmazás indítása

```powershell
python manage.py runserver
```

Nyisd meg a [http://127.0.0.1:8000/](http://127.0.0.1:8000/) címet.

### Django admin felület

Admin-fiók létrehozásához futtasd:

```powershell
python manage.py createsuperuser
```

Ezután az admin felület a [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
címen érhető el. Gyakorlat hozzáadása előtt hozz létre legalább egy
gyakorlat-sablont az adminban.

## Fontos jelenlegi korlátozások

- Az edzések még nincsenek felhasználókhoz rendelve, és az edzésnézetek nem
  követelik meg a bejelentkezést. Ezért az alkalmazás jelenlegi állapotában ne
  tárolj benne valódi vagy érzékeny felhasználói adatokat.
- A fejlesztői beállítások között titkos konfigurációs értékek vannak. Ezeket
  később környezeti változókra kell cserélni; ne tölts fel valódi jelszót vagy
  éles `SECRET_KEY`-t a repóba.
- A projekt tesztjei még nincsenek kidolgozva.
