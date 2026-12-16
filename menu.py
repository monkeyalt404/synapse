import subprocess
import sys

while True:
    print("=== Synapse ===")
    print("1. Buscar una idea")
    print("2. Agregar una idea")
    print("3. Conectar dos ideas")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        subprocess.run([sys.executable, "buscar_idea.py"])
    elif opcion == "2":
        subprocess.run([sys.executable, "capturar_idea.py"])
    elif opcion == "0":
        print("Hasta luego.")
        break
    else:
        print("Opción no reconocida.")
