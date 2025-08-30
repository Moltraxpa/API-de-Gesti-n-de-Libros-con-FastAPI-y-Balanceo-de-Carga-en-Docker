# API de Gestión de Libros con FastAPI y Balanceo de Carga en Docker

Este proyecto es una aplicación escalable de FastAPI para gestionar una base de datos de libros utilizando el ORM SQLModel y PostgreSQL. Incluye contenedorización con Docker con múltiples instancias de la aplicación y un balanceador de carga Nginx para alta disponibilidad.

## Características
- Operaciones CRUD para libros (crear, leer, actualizar, eliminar).
- Filtrado por año y categoría.
- Integración con base de datos PostgreSQL.
- Configuración de Docker Compose con balanceo de carga vía Nginx.

## Arquitectura
- **API**: Construida con FastAPI, definida en [app.py](app.py).
- **Modelos**: Modelo de libro en [models.py](models.py).
- **Base de Datos**: Configurada en [config.py](config.py) con SQLModel.
- **Docker**: Configuración multi-servicio en [docker-compose.yml](docker-compose.yml), incluyendo configuración de Nginx en [nginx/nginx.conf](nginx/nginx.conf).

## Configuración
1. Asegúrate de que Docker y Docker Compose estén instalados.
2. Clona el repositorio y navega al directorio del proyecto.
3. Ejecuta `docker-compose up --build` para iniciar los servicios.
4. Accede a la API en `http://localhost` (balanceada entre instancias de la aplicación).

## Endpoints de la API
- `GET /`: Endpoint raíz.
- `POST /books/`: Crear un libro.
- `GET /books/`: Listar todos los libros.
- `GET /books/{id}`: Obtener un libro específico.
- `PUT /books/{id}`: Actualizar un libro.
- `DELETE /books/{id}`: Eliminar un libro.
- `GET /books/filter/?desde_anio={year}`: Filtrar por año.
- `GET /books/filter/category/?categoria={category}`: Filtrar por categoría.

## Dependencias
- FastAPI
- SQLModel
- PostgreSQL
- Nginx

Para más detalles, consulta