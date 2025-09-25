import requests
import webbrowser
from bs4 import BeautifulSoup

BASE_URL = "http://127.0.0.1:5000"

session = requests.Session()

def registrar(usuario, contrasena):
    url = f"{BASE_URL}/registro"
    data = {"usuario": usuario, "contraseña": contrasena}
    r = session.post(url, json=data)
    try:
        print("Registro:", r.status_code, r.json())
    except Exception:
        print("Error en la respuesta:", r.text)

def login(usuario, contrasena):
    url = f"{BASE_URL}/login"
    data = {"usuario": usuario, "contraseña": contrasena}
    r = session.post(url, json=data)
    try:
        print("Login:", r.status_code, r.json())
    except Exception:
        print("Error en la respuesta:", r.text)

def tareas():
    url = f"{BASE_URL}/tareas"
    r = session.get(url)
    if r.status_code == 200:
        with open("tareas.html", "w", encoding="utf-8") as f:
            f.write(r.text)
        webbrowser.open("tareas.html")
        print("Página de tareas abierta en el navegador ")
    else:
        print("Error:", r.status_code, r.text)

if __name__ == "__main__":
    while True:
        print("\n=== Opciones ===")
        print("1. Registrar usuario")
        print("2. Iniciar sesión")
        print("3. Ver tareas")
        print("4. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            usuario = input("Usuario: ")
            contrasena = input("Contraseña: ")
            registrar(usuario, contrasena)

        elif opcion == "2":
            usuario = input("Usuario: ")
            contrasena = input("Contraseña: ")
            login(usuario, contrasena)

        elif opcion == "3":
            tareas()

        elif opcion == "4":
            print("Saliendo del cliente...")
            break

        else:
            print("Opción no válida, intenta de nuevo.")
