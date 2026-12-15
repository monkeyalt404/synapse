from database import crear_tablas, agregar_nodo, listar_nodos

crear_tablas()

nombre = input("Nombre de la idea: ")
categoria = input("Categoría: ")
contenido = input("Descripción: ")

nodo_id = agregar_nodo(nombre, categoria, contenido)

print(f"\nIdea guardada con ID {nodo_id}")
print("Ideas en tu grafo:", listar_nodos())
