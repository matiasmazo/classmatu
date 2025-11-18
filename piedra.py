import random

print("¡Bienvenido a Piedra, Papel o Tijera!")
print("Escribe 'salir' para terminar el juego.\n")

puntaje_jugador = 0
puntaje_computador = 0

while True:
    eleccion_jugador = input("Elige piedra, papel, tijera o 'salir': ").lower()

    if eleccion_jugador == "salir":
        break

    if eleccion_jugador not in ["piedra", "papel", "tijera"]:
        print("Opción inválida. Intenta de nuevo.\n")
        continue

    eleccion_computador = random.choice(["piedra", "papel", "tijera"])
    print("Tú elegiste:", eleccion_jugador)
    print("El computador eligió:", eleccion_computador)

    if eleccion_jugador == eleccion_computador:
        print("Empate.\n")
    elif (eleccion_jugador == "piedra" and eleccion_computador == "tijera") or \
         (eleccion_jugador == "papel" and eleccion_computador == "piedra") or \
         (eleccion_jugador == "tijera" and eleccion_computador == "papel"):
        print("¡Ganaste esta ronda!\n")
        puntaje_jugador += 1
    else:
        print("Perdiste esta ronda.\n")
        puntaje_computador += 1

    print("Puntaje → Tú:", puntaje_jugador, "| Computador:", puntaje_computador)
    print("-" * 30)

print("\nJuego terminado.")
print("Puntaje final → Tú:", puntaje_jugador, "| Computador:", puntaje_computador)
