# Sistema de Punto de Venta - Mariscos El Muelle

Sistema de punto de venta (POS) para una pescadería local, desarrollado con Django y desplegado con Docker.

# 1. Descarga del Repositorio

# Para clonar el proyecto en tu computadora, ejecuta el siguiente comando en tu terminal:

git clone https://github.com/23303001-sketch/sistema-pos-pescaderia.git
cd sistema-pos-pescaderia

# 2. Despliegue con Docker Compose
2.1 Variables de entorno y configuración en docker-compose.yml
El archivo docker-compose.yml define dos servicios: backend (Django) y db (MariaDB).

# Ubicación de las variables que puedes cambiar:

yaml
services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile
    image: utmart_backend:latest
    container_name: utmart_backend          # ← Cambia si ya existe un contenedor con este nombre
    ports:
      - "8080:8000"                         # ← Cambia el puerto izquierdo (ej. 8081) si el 8080 está en uso
    environment:
      - DEBUG=1
      - PYTHONUNBUFFERED=1
    depends_on:
      - db
    restart: unless-stopped

  db:
    image: mariadb:11
    container_name: utmart_db               # ← Cambia si ya existe un contenedor con este nombre
    ports:
      - "3306:3306"                         # ← Cambia el puerto izquierdo (ej. 3307) si el 3306 está en uso
    environment:
      MYSQL_ROOT_PASSWORD: root123
      MYSQL_DATABASE: pos_pescaderia
      MYSQL_USER: utmart_user
      MYSQL_PASSWORD: utmart_pass
      MARIADB_AUTO_UPGRADE: "1"
    volumes:
      - mariadb_data:/var/lib/mysql
    restart: unless-stopped

volumes:
  mariadb_data:
Nota: Si ya tienes contenedores usando los mismos puertos o nombres, cámbialos en las líneas indicadas.

# 2.2 Construcción de imágenes y despliegue
Construir las imágenes:

docker-compose build
# Levantar los servicios en segundo plano:

docker-compose up -d
# Verificar que los contenedores están corriendo:

docker-compose ps
Salida esperada:

text
NAME            IMAGE                   STATUS         PORTS
utmart_backend  utmart_backend:latest   Up 2 minutes   0.0.0.0:8080->8000/tcp
utmart_db       mariadb:11              Up 2 minutes   0.0.0.0:3306->3306/tcp
🐬 3. Exportación e Importación de la Base de Datos
3.1 Exportar la base de datos (para compartir)
Desde phpMyAdmin:

# Abre tu navegador y ve a http://localhost:8080/phpmyadmin/ (o el puerto que hayas configurado).

# Selecciona la base de datos pos_pescaderia.

# Ve a la pestaña "Exportar".

# Selecciona el formato SQL y haz clic en "Continuar".

# Guarda el archivo .sql en tu computadora.

# Desde la terminal (con Docker):

docker exec utmart_db mysqldump -u root -proot123 pos_pescaderia > backup.sql
3.2 Importar la base de datos (para el profesor o para otro entorno)
Desde phpMyAdmin:

# Crea una base de datos vacía (ej. pos_pescaderia).

# Ve a la pestaña "Importar".

# Selecciona el archivo .sql y haz clic en "Continuar".

# Desde la terminal (con Docker):

docker exec -i utmart_db mysql -u root -proot123 pos_pescaderia < backup.sql

# 4. Login y Acceso a las Rutas
4.1 Credenciales de acceso
Campo	Valor
Usuario	admin
Contraseña	admin123
4.2 Acceder a la aplicación
Abre tu navegador y ve a: http://localhost:8080 (o el puerto que configuraste).

# Inicia sesión con las credenciales anteriores.

# 4.3 Rutas disponibles
Ruta	Descripción
/	Login
/dashboard/	Panel de control
/productos/	Lista de productos
/inventario/	Inventario
/pos/	Punto de Venta
/ventas/	Historial de ventas
/usuarios/	Lista de usuarios

# Comandos útiles
docker-compose logs backend	Ver logs del backend
docker-compose logs db	Ver logs de la base de datos
docker-compose down	Detener los contenedores
docker-compose up -d --build	Reconstruir y levantar en segundo plano
Autores
# 23303001-sketch - Desarrollo de interfaz y lógica

# Descarga del Contenedor

# Opción 1: Desde GitHub (construir la imagen)

git clone https://github.com/23303001-sketch/sistema-pos-pescaderia.git
cd sistema-pos-pescaderia
docker-compose up -d

# Opción 2: Desde Docker Hub (descarga directa)
# Descargar la imagen
docker pull TU_USUARIO_DOCKER/utmart_backend:latest

# Ejecutar el contenedor
docker run -it -p 8080:8000 TU_USUARIO_DOCKER/utmart_backend:latest
