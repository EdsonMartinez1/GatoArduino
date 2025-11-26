def juego_gato():
    tablero = [" "] * 9
    turno = "X"

    combinaciones = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]

    def mostrar():
        print(f"""
        {tablero[0]} | {tablero[1]} | {tablero[2]}
        ---------
        {tablero[3]} | {tablero[4]} | {tablero[5]}
        ---------
        {tablero[6]} | {tablero[7]} | {tablero[8]}
        """)

    for _ in range(9):
        mostrar()
        move = int(input(f"Turno de {turno} (0-8): "))
        if tablero[move] != " ":
            continue
        tablero[move] = turno

        for a,b,c in combinaciones:
            if tablero[a] == tablero[b] == tablero[c] == turno:
                return turno

        turno = "O" if turno == "X" else "X"

    return "E"
