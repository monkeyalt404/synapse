from database import obtener_id_por_nombre, crear_arista

origen = input("Nombre de la primera idea: ")
destino = input("Nombre de la idea que quieres conectar: ")

try:
    origen_id = obtener_id_por_nombre(origen)
    destino_id = obtener_id_por_nombre(destino)

    crear_arista(origen_id, destino_id)
    print(f"Conexión guardada entre '{origen}' y '{destino}'.")
except ValueError as error:
    print(error)
