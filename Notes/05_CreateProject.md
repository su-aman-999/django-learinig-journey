# Create Django Project like a Pro and What is Django Project ?

## ↪ What is Django Project ?

- A Django Project **may contain multiple Project Application**, which means a group of Application and files is called as Django Project.
  - Project contains multiple
    Applications.
    - SMS (School Management System)
      - Registration App
      - Fees App
      - Exam App
      - Result App

  - An Application is a Part of Django Project.

## Create Django Project

- **If No Project exists** <br>
  - **Syntax:** `django-admin startproject projectname` <br>
  - **Example:** `django-admin startproject sms`

- **If Project exists** <br>
  - **Syntax:** `django-admin startproject projectname .` <br>
  - **Example:** `django-admin startproject sms .`

- **for run:** `python magane.py runserver`