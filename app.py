# Carolina Lucas Dophe
# A01702450

import requests

# Configuración de Backendless
APP_ID = "DA2F88A9-CAE4-466F-B337-F6CE2D9EDCA2"  # ID de tu aplicación
REST_KEY = "D2C056C4-D63B-497C-A00C-83A027C2871C"  # Clave REST de tu app
BASE_URL = f"https://api.backendless.com/{APP_ID}/{REST_KEY}/data/Usuarios"  # URL base para la tabla Usuarios

# https://api.backendless.com/DA2F88A9-CAE4-466F-B337-F6CE2D9EDCA2/D2C056C4-D63B-497C-A00C-83A027C2871C/data/Usuarios  

# ===========================
# Función para obtener todos los usuarios (GET)
# ===========================
def obtener_usuarios():
    # Se hace una petición GET al endpoint de Backendless
    response = requests.get(BASE_URL)
    
    # Imprimir estado de la petición y datos devueltos
    print("\n Obtener usuarios:")
    print(response.status_code, response.json())
    
    # Devolver la lista de usuarios como JSON
    return response.json()

# ===========================
# Función para crear un usuario (POST) con id incremental
# ===========================
def crear_usuario(nombre, correo):
    # Obtener todos los usuarios existentes para calcular el siguiente id
    usuarios = obtener_usuarios()
    
    # Calcular el máximo id actual y sumar 1. Si no hay usuarios, empeiza desde 1
    if usuarios:
        max_id = max([u.get("id", 0) for u in usuarios])
    else:
        max_id = 0
    siguiente_id = max_id + 1

    # Crear el usuario con id incremental y otros campos
    data = {"id": siguiente_id, "nombre": nombre, "correo": correo}
    response = requests.post(BASE_URL, json=data)
    
    # Imprimir el estado y el usuario creado
    print("\n Crear usuario:")
    print(response.status_code, response.json())
    
    # Devolver el JSON del usuario creado (incluye objectId generado por Backendless)
    return response.json()

# ===========================
# Función para actualizar un usuario (PUT)
# ===========================
def actualizar_usuario(object_id, nuevo_nombre):
    # Backendless requiere objectId para identificar el registro exacto
    url = f"{BASE_URL}/{object_id}"
    
    # Actualiza el nombre en este ejemplo
    data = {"nombre": nuevo_nombre}
    response = requests.put(url, json=data)
    
    # Imprimir estado y usuario actualizado
    print("\n Actualizar usuario:")
    print(response.status_code, response.json())
    
    # Devolver JSON actualizado
    return response.json()

# ===========================
# Función para eliminar un usuario (DELETE)
# ===========================
def eliminar_usuario(object_id):
    # Backendless requiere objectId para eliminar el registro exacto
    url = f"{BASE_URL}/{object_id}"
    response = requests.delete(url)
    
    # Imprimir estado de eliminación
    print("\n Eliminar usuario:")
    print(response.status_code)
    
    return response.status_code

# ===========================
# Ejecución de ejemplo
# ===========================
if __name__ == "__main__":

    # 1 Crear usuarios Carolina y Víctor
    caro = crear_usuario("Carolina", "caro@example.com")
    victor = crear_usuario("Víctor", "victor@example.com")

    # 2 Actualizar "Víctor" a "Victor" usando el objectId generado al crearlo
    usuarios = obtener_usuarios()
    if 'victor' in locals() and "objectId" in victor:
        actualizar_usuario(victor["objectId"], "Victor")

    # 3 Eliminar a "Alfredo" no creado desde el código
    usuarios = obtener_usuarios()
    alfredo = next((u for u in usuarios if u["nombre"] == "Alfredo"), None)
    if alfredo:
        eliminar_usuario(alfredo["objectId"])
    else:
        print("No se encontró el usuario Alfredo")

    # 5 Mostrar cómo queda la tabla al final
    obtener_usuarios()