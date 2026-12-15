import sqlite3


def conectar():
    con = sqlite3.connect("synapse.db")
    con.execute("PRAGMA foreign_keys = ON")
    return con


def crear_tablas():
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            categoria TEXT,
            contenido TEXT
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS edges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            origen INTEGER NOT NULL,
            destino INTEGER NOT NULL,
            UNIQUE (origen, destino),
            FOREIGN KEY (origen) REFERENCES nodes(id),
            FOREIGN KEY (destino) REFERENCES nodes(id)
        )
    """)
    con.commit()
    con.close()


def agregar_nodo(nombre, categoria, contenido):
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "INSERT OR IGNORE INTO nodes (nombre, categoria, contenido) VALUES (?, ?, ?)",
        (nombre, categoria, contenido),
    )
    con.commit()
    cur.execute("SELECT id FROM nodes WHERE nombre = ?", (nombre,))
    nodo_id = cur.fetchone()[0]
    con.close()
    return nodo_id


def crear_arista(origen, destino):
    origen, destino = sorted((origen, destino))
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "INSERT OR IGNORE INTO edges (origen, destino) VALUES (?, ?)",
        (origen, destino),
    )
    con.commit()
    con.close()


def listar_nodos():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT id, nombre, categoria FROM nodes")
    filas = cur.fetchall()
    con.close()
    return filas


def obtener_id_por_nombre(nombre):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT id FROM nodes WHERE nombre = ?", (nombre,))
    fila = cur.fetchone()
    con.close()

    if fila is None:
        raise ValueError(f"No existe un nodo llamado: {nombre}")

    return fila[0]


def obtener_nodo_por_nombre(nombre):
    con = conectar()
    cur = con.cursor()
    cur.execute(
        "SELECT id, nombre, categoria, contenido FROM nodes WHERE nombre = ?",
        (nombre,),
    )
    fila = cur.fetchone()
    con.close()

    if fila is None:
        raise ValueError(f"No existe un nodo llamado: {nombre}")

    return fila


def obtener_vecinos(nodo_id):
    con = conectar()
    cur = con.cursor()
    cur.execute("""
        SELECT n.id, n.nombre, n.categoria
        FROM nodes n
        JOIN edges e
          ON (e.destino = n.id AND e.origen = ?)
          OR (e.origen = n.id AND e.destino = ?)
    """, (nodo_id, nodo_id))
    filas = cur.fetchall()
    con.close()
    return filas


if __name__ == "__main__":
    crear_tablas()
    print("Tablas creadas")
