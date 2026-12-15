from database import obtener_nodo_por_nombre, obtener_vecinos

while True:
    nombre_buscado = input(
        "¿Qué idea quieres buscar? (o escribe 'salir'): "
    ).strip()

    if nombre_buscado.lower() == "salir":
        print("Cerrando el buscador.")
        break

    if not nombre_buscado:
        print("Escribe el nombre de una idea.")
        continue

    try:
        nodo = obtener_nodo_por_nombre(nombre_buscado)
        nodo_id, nombre, categoria, contenido = nodo

        print(f"\nNombre: {nombre}")
        print(f"ID: {nodo_id}")
        print(f"Categoría: {categoria}")
        print(f"Descripción: {contenido}")
        print("Vecinos:", obtener_vecinos(nodo_id))
    except ValueError as error:
        print(error)
