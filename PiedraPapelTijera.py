nombre1 = input("Como se llamara el jugador1?: ")
nombre2 = input("Como se llamara el jugador2?: ")



jugador1 = input("Hola jugador1 Que eliges ? piedra, papel o tijera ?: ")
jugador2 = input("Hola jugador2 Que eliges ? piedra, papel o tijera ?: ")   



condicon1 = jugador1 == "piedra" and jugador2 == "tijera"
condicion2 = jugador1 == "tijera" and jugador2 == "papel"
condicion3 = jugador1 == "papel" and jugador2 == "piedra"

if jugador1 == jugador2:
    print("Ha sido un empate")
    
elif condicon1 or condicion2 or condicion3:
    print("Ha ganado", nombre1)
else:
    print("Ha ganado", nombre2)
