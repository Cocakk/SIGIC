import heapq
from collections import deque
from dados import MODULOS

# (origem, destino, peso)
ARESTAS = [
    ("Habitação", "Agricultura", 3),
    ("Habitação", "Centro Médico", 4),
    ("Habitação", "Centro de Controle", 5),

    ("Agricultura", "Armazenamento de Energia", 2),
    ("Agricultura", "Produção de Oxigênio", 4),

    ("Centro Médico", "Laboratório Científico", 3),

    ("Centro de Controle", "Laboratório Científico", 4),
    ("Centro de Controle", "Comunicação", 2),

    ("Produção de Oxigênio", "Comunicação", 5)
]


class Grafo:

    def __init__(self):

        self.lista_adjacencia = {}

        for modulo in MODULOS:
            self.lista_adjacencia[modulo] = {}

        for origem, destino, peso in ARESTAS:

            self.lista_adjacencia[origem][destino] = peso
            self.lista_adjacencia[destino][origem] = peso

        self.vertices = list(MODULOS.keys())

        self.matriz_adjacencia = self.criar_matriz()

    def criar_matriz(self):

        tamanho = len(self.vertices)

        matriz = [
            [0 for _ in range(tamanho)]
            for _ in range(tamanho)
        ]

        for origem in self.lista_adjacencia:

            indice_origem = self.vertices.index(origem)

            for destino, peso in self.lista_adjacencia[origem].items():

                indice_destino = self.vertices.index(destino)

                matriz[indice_origem][indice_destino] = peso

        return matriz

    def mostrar_rede(self):

        print("\n=== REDE DA COLÔNIA ===\n")

        for modulo, conexoes in self.lista_adjacencia.items():

            print(f"{modulo}")

            for destino, peso in conexoes.items():

                print(
                    f"   -> {destino} "
                    f"(distância {peso})"
                )

            print()

    def mostrar_matriz(self):

        print("\n=== MATRIZ DE ADJACÊNCIA ===\n")

        print("Índices:")

        for i, vertice in enumerate(self.vertices):
            print(f"{i} - {vertice}")

        print("\nMatriz:\n")

        for linha in self.matriz_adjacencia:
            print(linha)

    def bfs(self, inicio):

        visitados = set()
        fila = deque([inicio])

        visitados.add(inicio)

        ordem_visita = []

        while fila:

            atual = fila.popleft()

            ordem_visita.append(atual)

            for vizinho in self.lista_adjacencia[atual]:

                if vizinho not in visitados:

                    visitados.add(vizinho)

                    fila.append(vizinho)

        return ordem_visita
    
    def dfs(self, inicio):

        visitados = set()
        ordem_visita = []

        def visitar(modulo):

            visitados.add(modulo)

            ordem_visita.append(modulo)

            for vizinho in self.lista_adjacencia[modulo]:

                if vizinho not in visitados:

                    visitar(vizinho)

        visitar(inicio)

        return ordem_visita
    

    def dijkstra(self, origem, destino):

        distancias = {}

        for vertice in self.vertices:
            distancias[vertice] = float("inf")

        distancias[origem] = 0

        anteriores = {}

        fila_prioridade = [(0, origem)]

        while fila_prioridade:

            distancia_atual, vertice_atual = heapq.heappop(
                fila_prioridade
            )

            if vertice_atual == destino:
                break

            for vizinho, peso in self.lista_adjacencia[
                vertice_atual
            ].items():

                nova_distancia = (
                    distancia_atual + peso
                )

                if nova_distancia < distancias[vizinho]:

                    distancias[vizinho] = nova_distancia

                    anteriores[vizinho] = vertice_atual

                    heapq.heappush(
                        fila_prioridade,
                        (nova_distancia, vizinho)
                    )

        caminho = []

        atual = destino

        while atual:

            caminho.append(atual)

            atual = anteriores.get(atual)

        caminho.reverse()

        return caminho, distancias[destino]
    

    def obter_vizinhos(self, modulo):

        return list(
            self.lista_adjacencia[modulo].keys()
        )
    
    def consumo_total(self):

        total = 0

        for modulo in MODULOS.values():

            total += modulo["consumo"]

        return total


    def remover_conexao(
    self,
    origem,
    destino
):

        if destino in self.lista_adjacencia[origem]:
            del self.lista_adjacencia[origem][destino]

        if origem in self.lista_adjacencia[destino]:
            del self.lista_adjacencia[destino][origem]

    def adicionar_conexao(
    self,
    origem,
    destino,
    peso
):

        self.lista_adjacencia[origem][destino] = peso
        self.lista_adjacencia[destino][origem] = peso
    def atualizar_matriz(self):

        self.matriz_adjacencia = (
            self.criar_matriz()
        )