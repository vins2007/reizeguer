# # Pedir nombres de los candidatos
# candidato1 = input("Ingrese el nombre del candidato 1: ")
# candidato2 = input("Ingrese el nombre del candidato 2: ")

# # Inicializar contadores
# votos1 = 0
# votos2 = 0

# # Preguntar cantidad de votantes
# cantidad_votantes = int(input("Ingrese la cantidad de votantes: "))

# # Pedir votos a cada votante
# for i in range(cantidad_votantes):
#     voto = input("Votante " + str(i+1) + ", por quién vota? ")
    
#     if voto == candidato1:
#         votos1 = votos1 + 1
#     if voto == candidato2:
#         votos2 = votos2 + 1

# # Mostrar resultados
# print("Resultados:")
# print(candidato1, ":", votos1, "votos")
# print(candidato2, ":", votos2, "votos")

# # Determinar ganador
# if votos1 > votos2:
#     print("¡El ganador es", candidato1, "!")
# if votos2 > votos1:
#     print("¡El ganador es", candidato2, "!")
# if votos1 == votos2:
#     print("Hay un empate")
