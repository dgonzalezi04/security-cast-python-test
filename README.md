# PYTHON SCREENING TEST

Este proyecto implementa un sistema para gestionar un catálogo de libros utilizando Python, SQLite y SQLAlchemy,

La aplicación expone una API REST desarrollada con FastAPI que permite realizar operaciones básicas sobre un catálogo de libros, incluyendo creación, consulta, búsqueda y eliminación.

El objetivo es demostrar buenas prácticas de desarrollo backend, incluyendo una estructura correctaa del código, el uso de un ORM para interactuar con la base de datos, validación de datos con Pydantic, pruebas automatizadas y documentación automática de la API.

# DESCRIPCIÓN GENERAL DEL PROYECTO

La aplicación permite administrar un catálogo de libros almacenado en una base de datos SQLite.

A través de la API se pueden realizar las siguientes operaciones:

- Crear nuevos libros.

- Consultar todos los libros almacenados.

- Buscar libros por título o autor
.
- Eliminar libros por su identificador.

El proyecto está organizado siguiendo una separación clara de responsabilidades:

## Capa de base de datos
Contiene la configuración de conexión y los modelos de SQLAlchemy.

## Capa de lógica de negocio
Incluye las funciones encargadas de gestionar las operaciones sobre los libros.

## Capa de API
Expone los endpoints REST utilizando FastAPI.

## Capa de pruebas
Incluye pruebas unitarias que verifican el correcto funcionamiento de la lógica del sistema.

# FUNCIONALIDADES PRINCIPALES

El sistema soporta las siguientes funcionalidades:

- Agregar un nuevo libro al catálogo.

- Obtener todos los libros registrados.

- Buscar libros por título o autor.

- Eliminar libros por su ID.

- Persistencia de datos mediante SQLite.

- API REST implementada con FastAPI.

- Validación de datos con Pydantic.

- Pruebas automatizadas utilizando pytest.

- Documentación interactiva de la API mediante Swagger.

# ESTRUCTURA DEL PROYECTO

El proyecto está organizado de la siguiente manera:

### security-cast-python-test

### Carpeta app
Contiene el código principal de la aplicación.

### init.py
Inicializa el módulo de la aplicación.

### database.py
Define a conexión a la base de datos y la gestión de sesiones.

### models.py
Define los modelos de SQLAlchemy que representan las tablas en la base de datos.

### schemas.py
Define los esquemas de validación de datos utilizando Pydantic.

### book_manager.py
Contiene la lógica de negocio para crear, consultar, buscar y eliminar libros.

### main.py
Archivo principal donde se define la aplicación FastAPI y los endpoints de la API.

### Carpeta tests
Contiene las pruebas unitarias del sistema.

### test_book_manager.py
Pruebas que verifican el funcionamiento de la lógica de gestión de libros.

## Otros archivos del proyecto

### requirements.txt
Lista de dependencias necesarias para ejecutar el proyecto.

### run_example.py
Script de ejemplo que demuestra cómo utilizar el módulo de gestión de libros sin utilizar la API.

### README.md
Documento con la explicación general del proyecto.

# INSTALACIÓN

- Clonar el repositorio o descargar el proyecto.

- Crear un entorno virtual ejecutando el siguiente comando:

`python -m venv venv`

- Activar el entorno virtual.

### En Windows:

`venv\Scripts\activate`

### En Mac o Linux:

`source venv/bin/activate`

- Instalar las dependencias del proyecto:

`pip install -r requirements.txt`

# EJECUCIÓN DE LA API

Para iniciar el servidor de la API ejecutar el siguiente commando:

`uvicorn app.main:app --reload`

Una vez iniciado el servidor, la API estará disponible en la siguiente dirección:

`http://127.0.0.1:8000`

# DOCUMENTACIÓN DE LA API

FastAPI genera automáticamente documentación interactiva de la API.

Swagger UI se encuentra disponible en:

`http://127.0.0.1:8000/docs`

Desde esta interfaz es posible visualizar y probar todos los endpoints disponibles.

# ENDPOINTS DISPONIBLES

### GET /
Permite verificar que la API está funcionando correctamente.

### GET /books
Retorna la lista completa de libros almacenados.

### POST /books
Permite crear un nuevo libro en el catálogo.

### GET /books/search
Permite buscar libros por título o autor.

### DELETE /books/{book_id}
Permite eliminar un libro específico utilizandosu identificador.

# EJECUTAR EL SCRIPT DE EJEMPLO

El proyecto incluye un script que demuestra el uso del sistema sin necesidad de utilizar la API.

Para ejecutarlo utilizar el siguiente comando:

`python run_example.py`

Este script demuestra cómo:

- Crear liros.

- Listar libros.

- Buscar libros.

- Eliminar registros.

# EJECUTAR PRUEBAS

Para ejecutar las pruebas unitarias del proyecto utilizar el siguiente comando:

`python -m pytest -v`

Las pruebas verifican:

- Creación correcta de libros.

- Búsqueda por título o autor.

- Eliminación de registtros.

- Validaciones de datos.

# TECNOLOGÍAS UTILIZADAS

- Python.
- FastAPI.
- SQLAlchemy.
- SQLite.
- Pydantic.
- Pytest.
- Uvicorn.

# AUTOR

David González Idárraga.

# FECHA

11/03/2026