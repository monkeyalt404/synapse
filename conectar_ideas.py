from database import crear_arista, obtener_vecinos, obtener_id_por_nombre

synapse_id = obtener_id_por_nombre("Synapse")
python_id = obtener_id_por_nombre("Python")
sqlite_id = obtener_id_por_nombre("SQlite")

crear_arista(synapse_id, python_id)
crear_arista(python_id, sqlite_id)
crear_arista(synapse_id, sqlite_id)

print("Vecinos de Synapse:", obtener_vecinos(synapse_id))
print("Vecinos de Python:", obtener_vecinos(python_id))
print("Vecinos de SQlite:", obtener_vecinos(sqlite_id))
