from lector_uid import obtener_uid
from bd import obtener_o_crear_jugador, sumar_puntos
from gato import juego_gato

while True:   # ← EL CICLO INFINITO
    print("\n=== NUEVA PARTIDA ===\n")

    uid = obtener_uid()
    print("Tarjeta detectada:", uid)

    puntos_actuales = obtener_o_crear_jugador(uid)
    print("Puntos actuales:", puntos_actuales)

    resultado = juego_gato()

    if resultado == "X":
        sumar_puntos(uid, 10)
        print("Ganaste +10 puntos!")
    elif resultado == "E":
        sumar_puntos(uid, 5)
        print("Empate +5 puntos!")
    else:
        sumar_puntos(uid, 2)
        print("Perdiste +2 puntos!")

    print("Puntuación actualizada.")

    print("\nPartida terminada. Inserta otra tarjeta para empezar de nuevo.")
    print("------------------------------------------------------------\n")
