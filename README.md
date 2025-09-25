# María Eugenia Bava

## https://github.com/MaEugeniaB/PFO2_Bava_Redes.git

## Instrucciones para correr el programa

### Terminal 1
Iniciar el servidor: python server.py

### Terminal 2
Correr el programa con opciones para el cliente: python client.py

### Menú
Se desplegará un pequeño menú en el que ofrecerá 4 opciones
1. Registar un usuario con nombre y contraseña
2. Iniciar sesión con un usuario ya registrado
3. Ver las tareas que ese usuario tiene asignadas
4. Salir de la ejecución

### ¿Por qué hashear contraseñas?
Las contraseñas en texto plano, si la BD se filtra, las contraseñas se obtienen inmediatamente perdiendo toda la seguridad.
Un hash transforma la contraseña en una secuencia fija (el hash). El hash generado por bcrypt además contiene salt que da un valor aleatorio distinto para cada contraseña que se mezcla con la contraseña antes de hashear. Evita tablas arcoíris y asegura que dos usuarios con la misma contraseña no tengan el mismo hash.

### Ventajas de usar Sqlite en este proyecto
No requiere instalar ni configurar un servidor aparte (como MySQL o PostgreSQL). Es un solo archivo usuario.db que se crea automáticamente. Eso permite poder moverlo, copiarlo o compartirlo fácilmente. Además, Python trae el módulo sqlite3 en la biblioteca estándar. Por otro lado, se integra muy bien con Flask para pruebas rápidas. 