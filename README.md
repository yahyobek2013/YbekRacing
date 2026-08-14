# YbekRacing — Django

## Ishga tushirish

Windows:
1. ZIPni chiqaring.
2. Terminalni YbekRacing papkasida oching.
3.
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
4. Chrome: http://127.0.0.1:8000/

Admin:
```bash
python manage.py createsuperuser
```
Keyin http://127.0.0.1:8000/admin/

## O‘yin
Django template ichida ishlaydi. 120 bosqich, 51 mashina, coin, gaz/tormoz, chap/o‘ng boshqaruv, tilt, ovoz, pause/restart/menu/next mavjud.

Bu test versiyasi; Play Market uchun keyinchalik Android AAB paketini alohida tayyorlash kerak.
