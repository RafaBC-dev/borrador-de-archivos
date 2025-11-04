import os
import sys
import time

print("Script basico para borrar archivos de forma permanente")

#Preguntar ruta carpeta
target_path = input("Introduzca ruta de la carpeta (ej: Escritorio/Pruebas):")
target_path = os.path.expanduser(target_path) #Expande el atajo '~' a la ruta completa

#Validar ruta
if not os.path.isdir(target_path):
    print(f"\nError: la ruta '{target_path}' no existe o no es una carpeta.")
    print("Asegúrate de escribir la ruta correctamente (mayúsculas/minúsculas).")
    sys.exit()

#Preguntamos extension
extension = input("¿Qué extensión de archivos quieres borrar? (ej: .txt, .log, .tmp): ")

#Validamos ortografía extension
if not extension.startswith('.'):
    print("Error: La extensión debe empezar con un '.' (ej: '.txt')")
    sys.exit() #paramos el script

#Buscamos archivos y los guardamos en una lista para no borrarlos directamente
archivos_a_borrar = []
print(f"\nBuscando archivos '{extension}' dentro de '{target_path}'...")
time.sleep(0.5)

""" 
#Con listdir() -> 'escaneo superficial'
for nombre_archivo in os.listdir(target_path):
    #Une "target_path" + "nombre_archivo" para crear el path completo ej: "Escritorio/Pruebas/prueba.txt"
    path_completo = os.path.join(target_path, nombre_archivo)  
    #comprobacion de que es un archivo y termina en la extension correcta
    if os.path.isfile(path_completo) and nombre_archivo.endswith(extension):
        archivos_a_borrar.append(path_completo) 
"""

#Mejor con os.walk() -> 'escaneo' profundo directorio
for root, dirs, files in os.walk(target_path):
    for nombre_archivo in files:
        if nombre_archivo.endswith(extension):
            # Construimos la ruta completa
            path_completo = os.path.join(root, nombre_archivo)
            archivos_a_borrar.append(path_completo)
            

#Mostramos los resultados de la búsqueda
if not archivos_a_borrar:
    print(f"No se encontraron archivos '{extension}'>>> Cerrando script...")
    time.sleep(1.5)
    sys.exit()
else:
    print(f"Se encontraron {len(archivos_a_borrar)} archivos!:")

for path_completo in archivos_a_borrar:
    print(f" -> {path_completo}")

# Visualmente queda pro
print("-" * 30)


# Creamos la opción de seleccionar si quiere eliminarlos o no

#Preparo la situación en la que el usuario pulse manualmente salir del script (normalmente ctrl + c)
try: 
    respuesta = input(f"¿Estas seguro de que quieres borrar estos {len(archivos_a_borrar)} archivos? [y/n]: ")
except KeyboardInterrupt:
    print("\nOperacion cancelada manualmente por el usuario.")
    time.sleep(0.5)
    sys.exit()

#Aquí hago los dos casos
if respuesta.lower() == 'y':
    print("\nBorrando...")
    time.sleep(0.5)
    
    for path_completo in archivos_a_borrar:
        try:
            os.remove(path_completo)
            print(f" [BORRADO] {path_completo}")
        except OSError as e: #Si diera algún error, aparecería esto en vez de petar
            print(f"  [ERROR] No se pudo borrar {path_completo}: {e}")
            
    print("\n¡Limpieza completada!")
    
elif respuesta.lower() == 'n' :
    print("\nOperación cancelada. No se ha borrado nada.")
else:
    print(f"\nRespuesta '{respuesta}' no reconocida. Operación cancelada por seguridad.")

print("Proceso de borrado completado.")
input("Presiona Enter para salir...")
