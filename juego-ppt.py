nombre1 = input("Hola jugador 1 ingresa tu nombre: ")
nombre2 = input("Hola jugador 2 ingresa tu nombre: ")

puntos1 = 0
puntos2 = 0

while puntos1 < 2 and puntos2 < 2:

    jugador1 = input(f"{nombre1}, elegí piedra, papel o tijeras: ").lower()
    jugador2 = input(f"{nombre2}, elegí piedra, papel o tijeras: ").lower()

    if jugador1 == jugador2:
        print("Empate! No suma puntos")

    elif (jugador1 == "piedra" and jugador2 == "tijeras") or \
         (jugador1 == "papel" and jugador2 == "piedra") or \
         (jugador1 == "tijeras" and jugador2 == "papel"):

        puntos1 += 1
        print(f"Gana la ronda {nombre1}")

    else:
        puntos2 += 1
        print(f"Gana la ronda {nombre2}")

    print(f"Marcador: {nombre1} {puntos1} - {nombre2} {puntos2}")
    print("------------------------")

# ganador final
if puntos1 == 2:
    print(f"🏆 Ganador final: {nombre1}")
else:
    print(f"🏆 Ganador final: {nombre2}")