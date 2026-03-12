# Certificate Generation System

## Overview

This project is a **Certificate Generation System** developed using **Django**.
The system allows administrators to record training details of participants and automatically generate **training certificates in PDF format**.

The certificate includes participant details such as name, company, department, training type, training period, modules completed, and certificate number.

The generated certificate follows a **single-page A4 format with a professional certificate background design**.

---

## Objectives

The objective of this assignment is to:

* Maintain a database of training participants
* Store training details
* Generate certificates automatically
* Download certificates in PDF format
* Display participant records in a tabular dashboard

---

## Features

### 1. Training Record Management

Users can add training records including:

* Participant Name
* Company
* Department
* Training Type
* Training Start Date
* Training End Date
* Modules (for recurrent training)

---

### 2. Dashboard

The system provides a dashboard that displays all training records in a **tabular format**.

Columns include:

* Participant Name
* Company
* Department
* Training Type
* Training Period
* Action (Generate Certificate)

---

### 3. Certificate Generation

For each participant, the system can generate a **certificate in PDF format**.

The certificate includes:

* Certificate Title
* Participant Name
* Training Description
* Training Type
* Company and Department
* Training Duration
* Certificate Number
* Signature placeholders

---

### 4. Automatic Certificate Number

Each certificate is automatically assigned a unique certificate number in the format:

```
TR-00001-2026
```

Where:

* **TR** = Training
* **00001** = Serial number
* **2026** = Year of training

---

## Technologies Used

* Python
* Django Framework
* HTML & CSS
* xhtml2pdf (PDF generation)
* SQLite (Database)

---

## Project Structure

```
certificate_system
│
├── backend
│   ├── participants
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── templates
│   │       ├── participants
│   │       │   ├── list.html
│   │       │   └── add.html
│   │       └── certificate
│   │           └── certificate_template.html
│   │
│   ├── static
│   │   └── certificate
│   │       └── certificate_bg.png
│   │
│   ├── manage.py
│   └── db.sqlite3
│
├── requirements.txt
└── README.md
```

---

## Requirements

All required Python dependencies are listed in **requirements.txt**.

Example dependencies include:

```
Django
xhtml2pdf
```

---

## Installation and Setup

### 1. Clone the repository

```
git clone <repository-url>
```

### 2. Navigate to project folder

```
cd certificate_system/backend
```

### 3. Create virtual environment

```
python -m venv venv
```

### 4. Activate virtual environment

Windows:

```
venv\Scripts\activate
```

### 5. Install dependencies

Instead of installing packages manually, install them using **requirements.txt**:

```
pip install -r requirements.txt
```

### 6. Apply migrations

```
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the development server

```
python manage.py runserver
```

---

## Usage

1. Open browser:

```
http://127.0.0.1:8000
```

2. Click **Add Training Record**

3. Fill training details

4. Save record

5. Click **Generate Certificate**

6. Certificate will download in **PDF format**

---

## Output

The system generates a **professional single-page training certificate** with:

* Background design
* Centered participant name
* Training details
* Certificate number

---

## Conclusion

This project demonstrates how **Django can be used to automate certificate generation systems**.
The system simplifies the process of managing training records and generating professional certificates efficiently.
