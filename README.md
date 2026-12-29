# Proyecto de gestión de empleados en Django
Proyecto básico para practicar Django, basado en la creación de un sistema de registro de empleados.
Basado en el curso [Curso Django y Django rest framework de básico a profesional](https://www.udemy.com/course/curso-profesional-de-programacion-web-con-python-y-django/).

Se utiliza PostgreSQL como base de datos y se añade seguridad utilizando dotenv para proteger las variables de entorno.
Como editor de texto se utiliza Django CKEditor 5. Para el diseño se emplea Foundation.

Conceptos utilizados:
- Creación de entornos de trabajo
- Organización de aplicaciones
- Patrón de diseño Modelo-Vista-Template
- Bases de datos: PostgreSQL
- El administrador de Django
- Aplicaciones de terceros
- Vistas basadas en clases
- Formularios en Django
- Archivos estáticos en Django
- Cuadrículas en Foundation

## Entorno con venv
- Creación del entorno
```bash
python -m venv entorno
```

- Activación del entorno
```bash
source entorno/bin/activate
```

- Instalación de Django
```bash
pip install django
```

- Instalación de todos los requisitos
```bash
pip install -r requirements.txt
```

- Variables de entorno
Crear archivo `.env` con las variables de entorno indicadas en `.env.template`.

## Creación del proyecto
- Creación del proyecto
```bash
django-admin startproject empleado
```

- Creación de una aplicación (al nivel de manage.py)
```bash
python manage.py startapp <nombre_app>
```

- Creación de una aplicación (en la carpeta applications)
```bash
django-admin startapp <nombre_app>
```

## Gestión de modelos
- Ejecución de la migración
```bash
python manage.py makemigrations
```

- Aplicación de la migración a la base de datos
```bash
python manage.py migrate
```

- Creación del superusuario
```bash
python manage.py createsuperuser
```

## Ejecución del proyecto
- Ejecución del proyecto (cambiando entorno en manage.py)
```bash
python manage.py runserver
```

- Ejecución de un entorno concreto
```bash
python manage.py runserver --settings=empleado.settings.local
```