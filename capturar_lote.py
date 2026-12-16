from database import crear_tablas, agregar_nodo

crear_tablas()
cantidad = 0

print("Agrega ideas una por una.")
print("Deja el nombre vacío y presiona Enter para terminar.")

while True:
    nombre = input("\nNombre de la idea (vacío para terminar): ").strip()

    if not nombre:
        break

    categoria = input("Categoría: ").strip()
    contenido = input("Descripción: ").strip()

    nodo_id = agregar_nodo(nombre, categoria, contenido)
    cantidad += 1
    print(f"Idea procesada con ID {nodo_id}")

print(f"Lote terminado. Ideas procesadas: {cantidad}")
