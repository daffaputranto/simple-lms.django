# 🎓 Simple LMS Django

## 📌 Deskripsi

Simple Learning Management System (LMS) yang dibangun menggunakan Django ORM.
Project ini mencakup manajemen user dengan role, course, lesson, enrollment, serta tracking progress belajar.

---

## 🎯 Features

* 🔐 Custom User (Admin, Instructor, Student)
* 🗂️ Category dengan hierarchy (parent-child)
* 📚 Course & Lesson management
* 📝 Enrollment system
* 📊 Progress tracking (lesson completion)
* ⚡ Query optimization (select_related & prefetch_related)
* 🛠️ Django Admin interface lengkap

---

## 🧱 Database Models

### 👤 User

* Custom user model dengan role:

  * Admin
  * Instructor
  * Student

### 🗂️ Category

* Mendukung nested category (self-referencing)

### 📚 Course

* Relasi ke Instructor & Category

### 🎬 Lesson

* Memiliki urutan (ordering)
* Relasi ke Course

### 📝 Enrollment

* Relasi Student dan Course
* Unique constraint (tidak bisa daftar 2x)

### 📊 Progress

* Tracking penyelesaian lesson oleh student

---

## ⚡ Query Optimization

### ❌ Tanpa Optimasi (N+1 Problem)

```python
courses = Course.objects.all()
for c in courses:
    print(c.instructor.username)
```

**Query Count:** 6

---

### ✅ Dengan Optimasi

```python
courses = Course.objects.select_related('instructor')
```

**Query Count:** 1

---

### 📈 Kesimpulan

Penggunaan `select_related` dapat mengurangi jumlah query secara signifikan dan menghindari N+1 problem.

---

## 🛠️ Django Admin Features

* List display informatif
* Search functionality
* Filter berdasarkan category & tanggal
* Inline Lesson dalam Course

---

## 📦 Setup Project

### 1. Clone Repository

```bash
git clone <URL_REPOSITORY>
cd simple-lms.django
```

### 2. Buat Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install django
```

### 4. Migration

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Buat Superuser

```bash
python manage.py createsuperuser
```

### 6. Jalankan Server

```bash
python manage.py runserver
```

Akses:

```
http://127.0.0.1:8000/admin
```

---

## 📁 Struktur Project

```
simple-lms.django/
│
├── lms/
│   ├── models.py
│   ├── admin.py
│   ├── demo_queries.py
│   └── fixtures/
│
├── lms_project/
├── manage.py
```

---

## 📦 Fixtures

Contoh data awal tersedia di:

```
lms/fixtures/initial_data.json
```

Load data:

```bash
python manage.py loaddata initial_data.json
```

---

## 🧪 Query Demo

Jalankan:

```bash
python manage.py shell
```

```python
from lms.demo_queries import *
without_optimization()
with_optimization()
```

---

## ✅ Kriteria yang Dipenuhi

| Kriteria             | Status |
| -------------------- | ------ |
| Models & Relasi      | ✅      |
| Query Optimization   | ✅      |
| Django Admin         | ✅      |
| Migration & Fixtures | ✅      |
| Dokumentasi          | ✅      |

---

## 🚀 Teknologi

* Python
* Django
* SQLite

---

## 👨‍💻 Author

**MUHAMMAD DAFFA TRI PUTRANTO**
NIM: **A11.2023.14884**
