## Project Setup  
[cmd]
django-admin startproject campus_events
python3 manage.py startapp events_app

## Usage : Migrations 
[cmd]
python manage.py makemigrations
python manage.py migrate

## Usage : Superuser Creation
[cmd]
python manage.py createsuperuser

You can login with http://127.0.0.1:8000/admin using username and password as 'vicky'

## Run the server
[cmd]
python manage.py runserver

The server is now in DEBUG=False for allowing customized error messages

## Brief Explanation for Files 
campus_events: the whole project name 
-- urls.py:
    manage the url patterns for the whole project

events_app: the app to manage the campus events
-- migrations:
    the setup of database
-- templates:
    the templates layout for events and categories
-- admin.py
    the admin portal page managing admin's actions
-- app.py
    the events_app configuration
-- models.py
    the model for events and categories
-- urls.py:
    the url patterns for the app, render the functions
-- view.py:
    the logic for each function, render the html tempates

## Declaration of Originality
This is solely done by student 23342002
