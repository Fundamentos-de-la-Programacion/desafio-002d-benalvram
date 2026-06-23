import random
banco_preguntas = [
    {"pregunta": "Cual es la capital de Chile?", "respuesta": "Santiago"},
    {"pregunta": "Cuanto es 7 por 8?", "respuesta": "56"},
    {"pregunta": "Que palabra clave define una funcion en Python?", "respuesta": "def"},
    {"pregunta": "Cual es el simbolo del resto (modulo) en Python?", "respuesta": "%"},
    {"pregunta": "Que tipo de dato es 3.14?", "respuesta": "float"},
    {"pregunta": "Cuantos colores tiene el arcoiris?", "respuesta": "7"},
    {"pregunta": "Que funcion muestra texto en pantalla en Python?", "respuesta": "print"},
    {"pregunta": "Cual es el oceano que limita con Chile?", "respuesta": "Pacifico"},
]
def mostrar_pregunta(pregunta):
    print(pregunta)
def normalizar(texto):
    respuesta_usuario = input("Respuesta: ").lower().strip()
def es_correcta(respuesta_usuario, respuesta_correcta):
    normalizar()
    if respuesta_usuario == repuesta_correcta:
        puntos += 1
        return True
    else:
        return False
def jugar_ronda(jugador, banco, n):
    mostrar_pregunta(pregunta)
    es_correcta(respuesta_usuario, respuesta_correcta)
def mostrar_ranking(jugadores):
    print("=== RANKING FINAL ===")
    jugadores
def main():
    print("=== JUEGO DE TRIVIA POR RONDAS ===")
    preguntas_por_ronda = 5
    try:
        cant_jugadores = int(input("¿Cuántos jugadores van a jugar?: "))
    except ValueError:
        print("Entrada invalida. Se asume 1 jugador.")
        cant_jugadores = 1
    jugadores = []
    numero = 1
    while numero <= cant_jugadores:
            nombre = input(f"\nNombre del jugador {numero}: ")
            numero = numero + 1
    jugar_ronda(jugador, banco, n)
    mostrar_ranking(jugadores)
    print("\nGracias por jugar!")
main()
# Nose que mas hacer, solo se que no funciona
