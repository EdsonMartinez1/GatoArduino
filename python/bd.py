import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="192.168.100.108",   # IP del servidor
        user="root",        # Usuario MySQL
        password="",    # Contraseña MySQL
        database="ClassArcade",   # Base de datos
        port=3306
    )

def obtener_o_crear_jugador(uid):
    conn = conectar()
    cur = conn.cursor()

    # Verificar si el jugador ya existe
    cur.execute("SELECT score FROM Puntos WHERE rf_id=%s", (uid,))
    row = cur.fetchone()

    if row:
        puntos = row[0]
    else:
        puntos = 0
        cur.execute(
            "INSERT INTO Puntos (rf_id, user, score, last_sesion, last_game) "
            "VALUES (%s, %s, %s, NOW(), %s)",
            (uid, "User_"+uid.replace(" ", ""), 0, "Gato")
        )
        conn.commit()

    cur.close()
    conn.close()
    return puntos

def sumar_puntos(uid, puntos):
    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        "UPDATE Puntos SET score = score + %s, last_sesion = NOW(), last_game=%s WHERE rf_id=%s",
        (puntos, "Gato", uid)
    )
    conn.commit()

    cur.close()
    conn.close()
