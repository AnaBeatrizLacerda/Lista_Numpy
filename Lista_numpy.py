#EXERCÍCIO 1
import numpy as np
temperaturas = np.random.uniform(20, 80, 30)
temp_max = np.max(temperaturas)
temp_min = np.min(temperaturas)
temp_media = np.mean(temperaturas)
criticas = temperaturas[temperaturas > 75]
qtd_criticas = criticas.size
print(f"Temp Máxima: {temp_max}°C")
print(f"Temp Mínima: {temp_min}°C")
print(f"Temp Média Mensal: {temp_media}°C")
print(f"Quantidade de vezes que excedeu 75°C: {qtd_criticas}")
print(f"Leituras Críticas: {criticas}")

#EXERCÍCIO 2
import numpy as np
matriz = np.random.randint(-10, 11, (3, 3))
print(F"Matriz Original: \n"
      F"{matriz}")
soma_principal = matriz.diagonal().sum()
soma_secundaria = np.fliplr(matriz).diagonal().sum()
print(f"\nSoma Principal: {soma_principal}")
print(f"Soma Secundária: {soma_secundaria}")
matriz[matriz < 0] = 0
print(F"\nMatriz Filtrada: \n"
      F"{matriz}")

#EXERCÍCIO 3
import numpy as np
dados = np.random.randint(1, 101, 10)
min = dados.min()
max = dados.max()
dados_normalizados = (dados - min) / (max - min)
print(f"Dados Originais: {dados}")
print(f"\nDados Normalizados: {dados_normalizados}")

#EXERCÍCIO 4
import numpy as np
producao = np.random.randint(50, 201, (4, 3))
print(f"Matriz de Produção: ")
print(producao)
total_maquinas = producao.sum(axis=1)
total_turnos = producao.sum(axis=0)
maquina_destaque = np.argmax(total_maquinas)
print(f"\nProdução total por máquina: {total_maquinas}")
print(f"Produção total por turno: {total_turnos}")
print(f"Máquina com maior produtividade: Máquina {maquina_destaque}")

#EXERCÍCIO 5
import numpy as np
drone_a = np.random.uniform(0, 10, 3)
drone_b = np.random.uniform(0, 10, 3)
distancia = np.linalg.norm(drone_b - drone_a)
print(f"Coordenadas Drone A: {drone_a}")
print(f"Coordenadas Drone B: {drone_b}")
print(f"Distância entre drones: {distancia:.2f} metros")
if distancia < 2.5:
    print("\nALERTA DE COLISÃO")


#EXERCÍCIO 6
import numpy as np
imagem = np.random.randint(0, 256, (8, 8))
centro = imagem[2:6, 2:6]
media_central = centro.mean()
print(imagem)
print(f"\nRegião Central:\n{centro}")
print(f"\nMédia de Interesse: {media_central}")
if media_central > 120:
    print("STATUS: Engrenagem centralizada e detectada.")
else:
    print("STATUS: Área vazia ou peça desalinhada.")
























