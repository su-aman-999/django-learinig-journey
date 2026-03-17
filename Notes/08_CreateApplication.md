# Create Django Application like Pro

1.  ## Create Project Folder - (ch5)

2.  ## Go inside: `cd ch5`

3.  ## Create Virtual Environment: `virtualenv venv`

4.  ## Activate env: `venv\Scripts\activate`

5.  ## Install Django: `pip install django`

6.  ## Check: `pip freeze`

7.  ## Create Project: `django-admin startproject ch5 .`

8.  ## Run Project `python manage.py runserver`

9.  ## Create Application
    1.  ### Makesure
        1. #### You are in Root Directory or Outer Project Folder
        2. #### Vertual Environment must be **Activate**
    2.  ### Create App `python manage.py startapp application_name`
        1. #### Now, We'll explore what are insede our project folder.

           ```
           jsx
           └── app1
           ├── migrations
           │ └── init.py
           │
           ├── init.py
           ├── admin.py
           ├── apps.py
           ├── models.py
           ├── tests.py
           ├── views.py
           ```

           1. `migrations`: This folder contains `__init__.py` file which means it's a **python pachage**. It also contains all files which are created after running makemigration command.

           2. `__init__.py`: The Folder which contains `__init__.py` file is considerd by Python Package.
           3. `admin.py`: This files is used to register sql tables so we could perform CRUD operation from Admin Application. Admin Application is provided by Django to perform CRUD operation.
           4. `apps.py`: This file is used to config app.
           5. `models.py`: This file is used to create our own model class leter these classes will be converted into database table by Django for our application.
           6. `test.py`: This is files is used to create tests.
           7. `views.py`: This file is used to create view. We write all the business logic related code in this file.

    3.  ### Install Application
        1. #### Go to inner project folder and search `settings.py` ( ch5(outer project folder) -> ch5 (Inner Project Folder) )
           1. ##### Search INSTALLED_APP and **add** `app1` in INSTALLED_APPS Array, We can add multiple applications.
