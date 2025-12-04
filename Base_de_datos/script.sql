import mysql.connector
from datetime import datetime

def conectar():
    return mysql.connector.connect(
        host="192.168.100.108",
        user="KFCESPACIO",
        password="mazther123",
        database="ClassArcade",
        port=3306
    )

# Obtener jugador, y si no existe, crearlo
def obtener_o_crear_jugador(uid):
    conn = conectar()
    cur = conn.cursor()

    # Buscar jugador por UID
    cur.execute("SELECT score FROM Puntos WHERE rf_id=%s", (uid,))
    row = cur.fetchone()

    if row:
        puntos = row[0]
    else:
        puntos = 0
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cur.execute("""
            INSERT INTO Puntos (rf_id, user, score, last_sesion, last_game)
            VALUES (%s, %s, %s, %s, %s)
        """, (uid, f"User_{uid[-4:]}", 0, now, "GatoGame"))
        conn.commit()

    cur.close()
    conn.close()
    return puntos

# Sumar puntos y actualizar últimos datos
def sumar_puntos(uid, puntos):
    conn = conectar()
    cur = conn.cursor()

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cur.execute("""
        UPDATE Puntos 
        SET score = score + %s,
            last_sesion = %s,
            last_game = %s
        WHERE rf_id=%s
    """, (puntos, now, "GatoGame", uid))

    conn.commit()
    cur.close()
    conn.close()
 