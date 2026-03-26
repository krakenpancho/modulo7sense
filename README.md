# Alke Wallet - Django Fintech App

Plataforma de billetera digital para Alke Financial, desarrollada utilizando el framework web Django, orientada a gestionar clientes, cuentas y transacciones interactivas para el Módulo #7.

## Arquitectura y Estructura del Proyecto

* `websolutions_platform/`: Centro del proyecto de Django que maneja el enrutamiento primario general, la configuración de base de datos relacional y configuración nativa alojada en `settings.py`. Estructura construida en base escalable.
* `gestion/`: Aplicación principal que expone los tres modelos de negocio solicitados (`Cliente`, `Cuenta`, `Transaccion`), e integra la carga procedimental de control lógico mediante vistas (`views.py`) con formato de control CRUD sobre clases heredadas de protección mediante Mixins.

## Requisitos y Configuración BD

El proyecto se empodera usando la base de datos ligera **SQLite** (`db.sqlite3`), la cual es versátil para el entorno de desarrollo y validación visual.
Si deseas montar la aplicación utilizando **PostgreSQL** para un entorno de simulación productivo estricto, encontrarás los lineamientos dentro del fichero de `settings.py` comentados en el apartado `DATABASES`.

## Ejecución Lógica e Interacción

### 1. Inicialización
Activa de forma segura el entorno de desarrollo Python e instala todos los módulos nativos:
```bash
python -m venv .venv

# En Windows
.venv\Scripts\Activate.ps1
# En Linux/iOS
source .venv/bin/activate

pip install django
```

Tras crear el entorno, aplica las migraciones y sincronizaciones estructurales hacia el control de tablas provisto en la DB:
```bash
python manage.py makemigrations gestion
python manage.py migrate
```

### 2. Consultas Directas Iterativas
Como complemento del requerimiento orgánico del proyecto, se ha construido el archivo `demo_consultas.py` adjuntando en la carpeta raíz del framework que ejecuta internamente secuencias SQL. 
Aquí podrás comprobar que las inserciones ORM de Django, comandos parametrizados `.raw()` y Cursores nativos funcionan. Pruébalo ejecutando:
```bash
python demo_consultas.py
```

### 3. Pruebas Unitarias Integradas
Hemos dotado al sistema de validaciones estructurales unitarias localizadas el set de pruebas `gestion/tests.py`. Las consultas ratifican la funcionalidad básica de las tres clases de modelos de forma automatizada.
```bash
python manage.py test gestion
```

### 4. Servidor y Visualización (Interface Frontend)
Nuestro *Front-end* está acoplado utilizando el CDN oficial de Bootstrap 5 en plantillas HTML iterativas. Lánzalo activando tu host local:
```bash
python manage.py runserver
```

**Interacción con la Plataforma:**
1. Abre tu **navegador web favorito** (Chrome, Firefox, Edge, etc.).
2. Ingresa a la URL del servidor local: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
3. Interactúa fluidamente con la interfaz web gráfica para la creación, edición, visualización de listados y la anulación de registros en Alke Wallet.

*Importante:* Para poder navegar de forma protegida por la plataforma o acceder al panel de control (`http://127.0.0.1:8000/admin`), primero necesitas generar un **superusuario** en tu terminal (para obtener credenciales del `LoginRequiredMixin`), y luego usar esos accesos para iniciar sesión en la web:
```bash
python manage.py createsuperuser
```
