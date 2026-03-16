Health Management System (Django REST API)
Project Overview

This project is a Clinic / Health Management System built using Django and Django REST Framework.
It allows patients to book appointments, doctors to manage schedules, and doctors to add prescriptions.

Features

Patient registration and login

Doctor management

Appointment booking

Prescription management

Lab report uploads

JWT authentication

Role-based permissions (Doctor / Patient)

Tech Stack

Python

Django

Django REST Framework

PostgreSQL

JWT Authentication

API Modules

User Management

Doctor Management

Appointment System

Prescription Management

Lab Reports

Project Structure

health_management/
│
├── manage.py
├── requirements.txt
├── doctors/
├── patients/
├── appointments/
├── prescriptions/
└── labreports/

Installation

Clone the repository
git clone https://github.com/yourusername/health_Management.git

Navigate to project
cd health_Management

Create virtual environment
python -m venv myenv

Activate environment
source myenv/bin/activate

Install dependencies
pip install -r requirements.txt

Run migrations
python manage.py migrate

Run server
python manage.py runserver

Future Improvements

Payment integration

Email notifications

Appointment reminders

Admin dashboard
