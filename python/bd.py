import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",        
        database="gato_db"
    )

def obtener_o_crear_jugador(uid):
    conn = conectar()
    cur = conn.cursor()

    cur.execute("SELECT puntos FROM jugadores WHERE tarjeta=%s", (uid,))
    row = cur.fetchone()

    if row:
        conn.close()
        return row[0]

    cur.execute("INSERT INTO jugadores (tarjeta, puntos) VALUES (%s, 0)", (uid,))
    conn.commit()
    conn.close()
    return 0

def sumar_puntos(uid, cantidad):
    conn = conectar()
    cur = conn.cursor()

    cur.execute("UPDATE jugadores SET puntos = puntos + %s WHERE tarjeta=%s", (cantidad, uid))
    conn.commit()
    conn.close()
