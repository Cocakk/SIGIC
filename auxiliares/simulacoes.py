import random

from dados import MODULOS
from dados import ENERGIA


class Simulador:

    def __init__(self, grafo):

        self.grafo = grafo
        self.ciclo = 0
        self.eventos_ativos = []

    # ==========================================
    # UTILITÁRIOS
    # ==========================================

    def recalcular_consumos(self):

        for modulo in MODULOS.values():

            consumo = modulo["consumo_base"]

            for modificador in modulo["modificadores"]:

                consumo *= modificador

            modulo["consumo"] = round(
                consumo,
                2
            )

    def adicionar_modificador(
        self,
        modulo,
        valor
    ):

        MODULOS[modulo]["modificadores"].append(
            valor
        )

    def remover_modificador(
        self,
        modulo,
        valor
    ):

        if valor in MODULOS[modulo]["modificadores"]:

            MODULOS[modulo]["modificadores"].remove(
                valor
            )

    # ==========================================
    # CICLOS
    # ==========================================

    def avancar_ciclo(self):

        self.ciclo += 1

        print(
            f"\n=== CICLO {self.ciclo} ==="
        )

        self.processar_eventos_ativos()

        self.processar_reparos()

        self.recalcular_consumos()

    # ==========================================
    # STATUS
    # ==========================================

    def mostrar_status(self):

        print(
            "\n===== STATUS DA COLÔNIA ====="
        )

        print(
            f"Ciclo: {self.ciclo}"
        )

        print(
            f"Solar: {ENERGIA['solar']}"
        )

        print(
            f"Eólica: {ENERGIA['eolica']}"
        )

        print(
            f"Consumo total: "
            f"{self.grafo.consumo_total()}"
        )

        print("\nMódulos:")

        for nome, dados in MODULOS.items():

            print(
                f"- {nome} | "
                f"Consumo: {dados['consumo']} | "
                f"Status: {dados['status']}"
            )

    # ==========================================
    # EVENTOS
    # ==========================================

    def gerar_evento_aleatorio(self):

        eventos = [
    "tempestade",
    "falha_modulo",
    "erro_comunicacao",
    "emergencia_medica",
    "crescimento_colonia"
    ]

        evento = random.choice(
            eventos
        )

        self.executar_evento(evento)

    def executar_evento(
        self,
        evento
    ):

        if evento == "tempestade":

            self.tempestade_marciana()

        elif evento == "falha_modulo":

            self.falha_modulo()

        elif evento == "emergencia_medica":

            self.emergencia_medica()

        elif evento == "crescimento_colonia":

            self.crescimento_colonia()
        elif evento == "erro_comunicacao":

            self.erro_comunicacao()

    # ==========================================
    # TEMPESTADE
    # ==========================================

    def tempestade_marciana(self):

        print(
            "\nEvento: Tempestade Marciana"
        )

        ENERGIA["solar"] = round(
            ENERGIA["solar"] * 0.6,
            2
        )

        ENERGIA["eolica"] = round(
            ENERGIA["eolica"] * 1.4,
            2
        )

        self.eventos_ativos.append(
            {
                "tipo": "tempestade",
                "ciclos_restantes": 2
            }
        )

        print(
            f"Solar: {ENERGIA['solar']}"
        )

        print(
            f"Eólica: {ENERGIA['eolica']}"
        )

    # ==========================================
    # FALHA DE MÓDULO
    # ==========================================

    def falha_modulo(self):

        modulo = random.choice(
            list(MODULOS.keys())
        )

        print(
            f"\nEvento: Falha em {modulo}"
        )

        MODULOS[modulo]["status"] = "Falha"

        MODULOS[modulo]["em_reparo"] = True

        MODULOS[modulo]["ciclos_reparo"] = 1

        self.adicionar_modificador(
            modulo,
            0.5
        )

        for nome in MODULOS:

            if nome != modulo:

                self.adicionar_modificador(
                    nome,
                    1.05
                )

        self.recalcular_consumos()


    # erro comunicação´

    def erro_comunicacao(self):

        modulos_validos = []

        for modulo in self.grafo.lista_adjacencia:

            if len(
                self.grafo.lista_adjacencia[
                    modulo
                ]
            ) > 0:

                modulos_validos.append(
                    modulo
                )

        origem = random.choice(
            modulos_validos
        )

        destino = random.choice(
            list(
                self.grafo.lista_adjacencia[
                    origem
                ].keys()
            )
        )

        peso = (
            self.grafo
            .lista_adjacencia
            [origem]
            [destino]
        )

        print(
            f"\nEvento: Erro de Comunicação "
            f"entre {origem} e {destino}"
        )

        self.grafo.remover_conexao(
            origem,
            destino
        )

        self.eventos_ativos.append(
            {
                "tipo":
                "erro_comunicacao",

                "origem":
                origem,

                "destino":
                destino,

                "peso":
                peso,

                "ciclos_restantes":
                1
            }
        )

    # ==========================================
    # EMERGÊNCIA MÉDICA
    # ==========================================

    def emergencia_medica(self):

        print("\nEvento: Emergência Médica")

        self.adicionar_modificador(
            "Centro Médico",
            1.5)

        self.adicionar_modificador(
            "Laboratório Científico",
            0.8
        )

        self.adicionar_modificador(
            "Habitação",
            0.9
        )

        self.eventos_ativos.append(
            {
                "tipo": "emergencia_medica",
                "ciclos_restantes": 2
            }
        )

        self.recalcular_consumos()

    # ==========================================
    # CRESCIMENTO DA COLÔNIA
    # ==========================================

    def crescimento_colonia(self):

        print(
            "\nEvento: Crescimento da Colônia"
        )

        self.eventos_ativos.append(
            {
                "tipo": "crescimento",
                "ciclos_restantes": 3
            }
        )

        for nome in MODULOS:

            self.adicionar_modificador(
                nome,
                1.10
            )

        self.recalcular_consumos()

    # ==========================================
    # EVENTOS ATIVOS
    # ==========================================

    def processar_eventos_ativos(self):

        eventos_remover = []

        for evento in self.eventos_ativos:

            evento["ciclos_restantes"] -= 1

            if evento["ciclos_restantes"] <= 0:

                if evento["tipo"] == "crescimento":

                    for nome in MODULOS:

                        self.remover_modificador(
                            nome,
                            1.10
                        )

                    print(
                        "\nCrescimento da colônia encerrado."
                    )

                elif evento["tipo"] == "emergencia_medica":

                    self.remover_modificador(
                        "Centro Médico",
                        1.5
                    )

                    self.remover_modificador(
                        "Laboratório Científico",
                        0.8
                    )

                    self.remover_modificador(
                        "Habitação",
                        0.9
                    )

                    print(
                        "\nEmergência médica encerrada."
                    )

                elif evento["tipo"] == "tempestade":

                    ENERGIA["solar"] = ENERGIA["solar_base"]
                    ENERGIA["eolica"] = ENERGIA["eolica_base"]

                    print(
                        "\nTempestade encerrada."
                    )

                elif evento["tipo"] == "erro_comunicacao":

                    self.grafo.adicionar_conexao(
                        evento["origem"],
                        evento["destino"],
                        evento["peso"]
                    )

                    print(
                        "\nComunicação restaurada "
                        f"entre {evento['origem']} "
                        f"e {evento['destino']}"
                    )

                eventos_remover.append(
                    evento
                )

        for evento in eventos_remover:

            self.eventos_ativos.remove(
                evento
            )

        self.recalcular_consumos()
#reparos

    def processar_reparos(self):

        for nome, modulo in MODULOS.items():

            if modulo["em_reparo"]:

                modulo[
                    "ciclos_reparo"
                ] -= 1

                if (
                    modulo[
                        "ciclos_reparo"
                    ] <= 0
                ):

                    modulo[
                        "status"
                    ] = "Ativo"

                    modulo[
                        "em_reparo"
                    ] = False

                    modulo[
                        "modificadores"
                    ].clear()

                    for (
                        outro_nome,
                        outro_modulo
                    ) in MODULOS.items():

                        if (
                            outro_nome != nome
                            and 1.05 in outro_modulo[
                                "modificadores"
                            ]
                        ):

                            outro_modulo[
                                "modificadores"
                            ].remove(
                                1.05
                            )

                    self.recalcular_consumos()

                    print(
                        f"\n{nome} reparado."
                    )