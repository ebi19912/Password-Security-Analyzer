# 🔐 SafeKey: Password Security Analyzer & Dataset Pipeline

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458.svg)](https://pandas.pydata.org/)
[![Security](https://img.shields.io/badge/Security-Password%20Analysis-red.svg)](#)
[![Dataset](https://img.shields.io/badge/Dataset-ML--Ready-green.svg)](#)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](#)

> **SafeKey (Password Security Analyzer)** is an efficient data engineering and security analysis pipeline designed to categorize password strength across large-scale wordlists and generate clean, labeled datasets for Machine Learning models and cybersecurity benchmarking.

---

## 🌐 Language Navigation / ناوبری زبان
- [English Documentation](#-english-documentation)
- [مستندات فارسی](#-مستندات-فارسی-persian-documentation)

---

# 🇬🇧 English Documentation

## 📖 Overview

In modern cybersecurity and machine learning workflows, training robust password strength estimators and credential-stuffing defense mechanisms requires vast, high-quality, and properly categorized datasets.

**SafeKey** provides an end-to-end pipeline to:
1. Ingest raw credential leaks, dictionary dumps, and wordlists (e.g., SecLists, Cain, sktorrent, usernames, subdomains, etc.).
2. Apply automated heuristic categorization to classify passwords into **Weak (0)**, **Medium (1)**, and **Strong (2)**.
3. Merge, validate schemas, and deduplicate millions of records across multiple CSV sources into unified, ML-ready benchmark datasets.

---

## ✨ Key Features

- ⚡ **Automated Heuristic Labeling Engine**: Efficient character-entropy and complexity analysis assessing character classes (lowercase, uppercase, digits, special characters) and consecutive repetition patterns.
- 🗂️ **Massive Dataset Support**: Built to process multi-gigabyte lists containing millions of passwords (such as `1000000-password-seclists.txt`).
- 🧹 **Deduplication & Data Orchestration**: Unified merge pipeline with pandas that validates column integrity (`Password`, `Label`) and purges duplicate entries.
- 🤖 **Machine Learning Ready**: Produces standardized CSV datasets ideal for training classifiers (Random Forest, XGBoost, Neural Networks, NLP transformers) on password strength prediction.
- 🧩 **Extensible & Lightweight**: Zero complex external dependencies for labeling (`csv` built-in) and standard `pandas` for dataset aggregation.

---

## 🏷️ Password Labeling Logic

The labeling engine in [`made_label.py`](made_label.py) implements the following heuristic rules:

| Label | Classification | Criteria & Logic |
| :---: | :--- | :--- |
| **`0`** | **Weak** | • Length is strictly **less than 8 characters** (`len < 8`), OR<br>• Password consists of **only a single character type** (pure lowercase, pure uppercase, pure digits, or pure symbols). |
| **`1`** | **Medium** | • Length $\ge 8$ with **2 or 3 mixed character types**, OR<br>• Meets all 4 character types but contains **adjacent repeating characters** (e.g., `pass123$$`, `aa`, `11`). |
| **`2`** | **Strong** | • Length $\ge 8$, AND<br>• Contains **all 4 character classes**: Lowercase (`a-z`), Uppercase (`A-Z`), Digits (`0-9`), and Symbols/Punctuation (`!@#$%^&*...`), AND<br>• Contains **NO consecutive duplicate characters**. |

---

## 📂 Project Structure

```plaintext
Password-Security-Analyzer/
│
├── made_label.py                   # Heuristic password labeling script
├── merge.py                        # Dataset merging and deduplication engine
├── made label.ini                  # Configuration/backup script
│
├── 1000000-password-seclists.txt   # SecLists 1M password dump
├── 38650-password-sktorrent.csv    # Sktorrent password leaks (CSV)
├── 38650-password-sktorrent.txt    # Sktorrent password leaks (TXT)
├── 38650-username-sktorrent.csv    # Sktorrent usernames
├── 7-more-passwords.txt / .csv     # Additional brute-force lists
├── 8-more-passwords.txt / .csv     # Additional brute-force lists
├── cain.txt / cain.csv             # Cain & Abel wordlist
├── data.csv                        # Benchmark password strength dataset
├── indo-cities.txt / .csv          # Indonesian city names dataset
├── us-cities.txt / .csv            # US city names dataset
├── subdomains-10000.txt / .csv     # Common subdomain list
├── usernames.txt / .csv            # Common username wordlist
│
└── README.md                       # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.8+**
- **pandas** (required for dataset merging)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/Password-Security-Analyzer.git
   cd Password-Security-Analyzer
   ```

2. **(Optional) Create and activate a virtual environment:**
   ```bash
   # Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # Linux / macOS
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install required dependencies:**
   ```bash
   pip install pandas
   ```

---

## 💻 Usage

### 1. Labeling Raw Password Wordlists (`made_label.py`)

Transform any newline-separated `.txt` wordlist into a labeled `.csv` file:

```python
from made_label import process_passwords

input_txt = "1000000-password-seclists.txt"
output_csv = "1000000-password-seclists.csv"

process_passwords(input_txt, output_csv)
```

Run directly from the terminal:
```bash
python made_label.py
```

### 2. Merging & Deduplicating Datasets (`merge.py`)

Aggregate multiple labeled CSV datasets into a single, deduplicated master dataset:

```python
from merge import merge_csv_files

input_files = [
    "7-more-passwords.csv",
    "8-more-passwords.csv",
    "38650-password-sktorrent.csv",
    "cain.csv",
    "usernames.csv",
    "indo-cities.csv",
    "us-cities.csv"
]

output_file = "merged_passwords.csv"
merge_csv_files(input_files, output_file)
```

Run directly from the terminal:
```bash
python merge.py
```

---

## 🔬 Use Cases

- **Machine Learning Classification**: Train supervised learning models (e.g., Random Forest, Logistic Regression, XGBoost, or character-level LSTMs/Transformers) to evaluate password strength.
- **Cybersecurity & Red Teaming**: Audit credential strengths, generate targeted wordlists, and analyze common password patterns across real-world data breaches.
- **Identity & Access Management (IAM)**: Benchmark custom enterprise password complexity rules against real-world human-generated credentials.

---

<br>

---

# 🇮🇷 مستندات فارسی (Persian Documentation)

## 📖 معرفی پروژه

در حوزه‌های امنیت سایبری و یادگیری ماشین، آموزش مدل‌های ارزیابی استحکام رمز عبور و مقابله با حملات نفوذ (مانند Credential Stuffing و Brute-Force) نیازمند دیتاست‌های بسیار بزرگ، برچسب‌گذاری‌شده و استاندارد است.

پروژه **SafeKey (تحلیل‌گر امنیت رمز عبور)** یک خط‌لوله (Pipeline) مهندسی داده و تحلیل امنیتی است که داده‌های خام نشت رمز عبور، لیست کلمات دیکشنری و اسامی کاربری را دریافت کرده، آن‌ها را بر اساس قوانین ابتکاری (Heuristic) ارزیابی و برچسب‌گذاری می‌کند و سپس در یک پایگاه داده یکپارچه، بدون افزونگی و آماده برای هوش مصنوعی تجمیع می‌نماید.

---

## ✨ قابلیت‌های کلیدی

- ⚡ **موتور برچسب‌گذاری خودکار**: تحلیل آنتروپی، طول، تنوع کاراکترها (حروف کوچک، حروف بزرگ، ارقام و علائم خاص) و بررسی الگوهای تکرار متوالی کاراکترها.
- 🗂️ **پشتیبانی از کلان‌داده**: توانایی پردازش روان فایل‌های متنی با میلیون‌ها ردیف رمز عبور (مانند لیست‌های میلیونی SecLists).
- 🧹 **ادغام هوشمند و حذف داده‌های تکراری**: اعتبارسنجی ساختار ستون‌ها (`Password` و `Label`)، اتصال چند منبع داده و پاک‌سازی ردیف‌های تکراری با استفاده از کتابخانه `pandas`.
- 🤖 **آماده برای یادگیری ماشین (ML-Ready)**: تولید فایل‌های ساختاریافته CSV برای آموزش انواع الگوریتم‌های طبقه‌بندی (مانند Random Forest، SVM، شبکه‌های عصبی و ترنسفورمرها).
- 🪶 **سبک و مستقل**: بدون نیاز به پکیج‌های حجیم برای برچسب‌گذاری (استفاده از کتابخانه داخلی `csv`) و استفاده استاندارد از `pandas` برای عملیات تجمیع.

---

## 🏷️ منطق و قوانین برچسب‌گذاری رمزهای عبور

موتور ارزیابی در اسکریپت [`made_label.py`](made_label.py) برچسب‌های امنیتی را طبق قوانین زیر تعیین می‌کند:

| برچسب (Label) | سطح امنیت | معیارها و منطق بررسی |
| :---: | :--- | :--- |
| **`0`** | **ضعیف (Weak)** | • طول رمز عبور **کمتر از ۸ کاراکتر** باشد (`len < 8`)، یا<br>• تمام رمز تنها از **یک نوع کاراکتر** تشکیل شده باشد (فقط حروف کوچک، فقط حروف بزرگ، فقط عدد، یا فقط علامت). |
| **`1`** | **متوسط (Medium)** | • طول $\ge 8$ به همراه ترکیب **۲ یا ۳ نوع کاراکتر** مختلف، یا<br>• شامل هر ۴ دسته کاراکتر باشد اما **کاراکترهای تکراری پشت سر هم** داشته باشد (مانند `aa`، `11`، `$$`). |
| **`2`** | **قوی (Strong)** | • طول $\ge 8$ کاراکتر، **و**<br>• شامل **هر ۴ دسته کاراکتر**: حروف کوچک (`a-z`)، حروف بزرگ (`A-Z`)، ارقام (`0-9`) و نمادها (`!@#$%^&*...`)، **و**<br>• **فاقد هرگونه کاراکتر تکراری متوالی**. |

---

## 📂 ساختار فایل‌های پروژه

```plaintext
Password-Security-Analyzer/
│
├── made_label.py                   # اسکریپت برچسب‌گذاری ابتکاری رمز عبور
├── merge.py                        # اسکریپت ادغام و حذف داده‌های تکراری
├── made label.ini                  # فایل پیکربندی و نسخه پشتیبان اسکریپت
│
├── 1000000-password-seclists.txt   # دیکشنری یک میلیون رمز عبور SecLists
├── 38650-password-sktorrent.csv    # لیست افشا شده sktorrent (فرمت CSV)
├── 38650-password-sktorrent.txt    # لیست افشا شده sktorrent (فرمت TXT)
├── 38650-username-sktorrent.csv    # لیست نام‌های کاربری sktorrent
├── 7-more-passwords.txt / .csv     # لیست‌های رمز عبور تکمیلی
├── 8-more-passwords.txt / .csv     # لیست‌های رمز عبور تکمیلی
├── cain.txt / cain.csv             # لیست واژگان نرم‌افزار Cain & Abel
├── data.csv                        # دیتاست معیار ارزیابی استحکام رمز عبور
├── indo-cities.txt / .csv          # دیکشنری نام شهرهای اندونزی
├── us-cities.txt / .csv            # دیکشنری نام شهرهای آمریکا
├── subdomains-10000.txt / .csv     # لیست ۱۰ هزار ساب‌دامین رایج
├── usernames.txt / .csv            # لیست نام‌های کاربری متداول
│
└── README.md                       # مستندات کامل پروژه
```

---

## 🚀 راهنمای راه‌اندازی و نصب

### پیش‌نیازها

- **Python نسخه ۳.۸ یا بالاتر**
- کتابخانه **pandas** (جهت ادغام فایل‌های CSV)

### مراحل نصب

۱. **کلون کردن مخزن:**
   ```bash
   git clone https://github.com/your-username/Password-Security-Analyzer.git
   cd Password-Security-Analyzer
   ```

۲. **(اختیاری) ساخت و فعال‌سازی محیط مجازی (Virtual Environment):**
   ```bash
   # در ویندوز (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # در لینوکس / مک
   python3 -m venv venv
   source venv/bin/activate
   ```

۳. **نصب وابستگی‌ها:**
   ```bash
   pip install pandas
   ```

---

## 💻 نحوه استفاده

### ۱. برچسب‌گذاری فایل‌های متنی خام (`made_label.py`)

برای تبدیل هر فایل دیکشنری متنی (`.txt`) به فایل ساختاریافته برچسب‌دار (`.csv`):

```python
from made_label import process_passwords

input_txt = "1000000-password-seclists.txt"
output_csv = "1000000-password-seclists.csv"

process_passwords(input_txt, output_csv)
```

یا اجرای مستقیم فایل:
```bash
python made_label.py
```

### ۲. ادغام دیتاست‌ها و حذف رکوردهای تکراری (`merge.py`)

برای ترکیب چندین فایل CSV تولیدشده و حذف داده‌های تکراری بر اساس ستون `Password`:

```python
from merge import merge_csv_files

input_files = [
    "7-more-passwords.csv",
    "8-more-passwords.csv",
    "38650-password-sktorrent.csv",
    "cain.csv",
    "usernames.csv",
    "indo-cities.csv",
    "us-cities.csv"
]

output_file = "merged_passwords.csv"
merge_csv_files(input_files, output_file)
```

یا اجرای مستقیم فایل:
```bash
python merge.py
```

---

## 🎯 کاربردهای پروژه

- **یادگیری ماشین و علوم داده**: آموزش مدل‌های رگرسیون و طبقه‌بندی برای تخمین هوشمند قدرت رمز عبور بدون نیاز به چک‌کردن دستی قواعد.
- **تیم‌های امنیت و تست نفوذ (Red Teaming)**: ارزیابی دیتابیس‌های لو رفته، تحلیل رفتاری کاربران در انتخاب رمز عبور و ساخت دیکشنری‌های هدفمند.
- **سامانه‌های احراز هویت (IAM)**: اعتبارسنجی قوانین سخت‌گیری رمز عبور در برابر رفتار واقعی کاربران.

---

## 📄 License / مجوز

این پروژه تحت مجوز MIT منتشر شده است. استفاده، تغییر و توسعه آن برای مقاصد آموزشی، پژوهشی و تجاری آزاد است.
