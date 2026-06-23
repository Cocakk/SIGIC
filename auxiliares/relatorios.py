# relatorios.py
from dados import MODULOS, ENERGIA

class GeradorRelatorios:
    def __init__(self, grafo, simulador):
        self.grafo = grafo
        self.simulador = simulador  # Conexao direta com o simulador da colonia

    def emitir_balanco_energetico(self):
        """Analisa a geracao vs consumo e a sustentabilidade da colonia (ESG)"""
        geracao_total = ENERGIA["solar"] + ENERGIA["eolica"]
        consumo_total = self.grafo.consumo_total()
        saldo = geracao_total - consumo_total
        
        print("\n" + "="*45)
        print("     RELATORIO DE SUSTENTABILIDADE ENERGETICA")
        print("="*45)
        print(f"Geracao Renovavel Total : {geracao_total:.2f} kW")
        print(f"   |- Solar  : {ENERGIA['solar']:.2f} kW")
        print(f"   |- Eolica : {ENERGIA['eolica']:.2f} kW")
        print(f"Consumo Atual da Base   : {consumo_total:.2f} kW")
        
        print("-"*45)
        if saldo >= 0:
            print(f"STATUS: SUPERAVIT ENERGETICO de {saldo:.2f} kW")
            print("Sugestao ESG: Direcionar excesso para o Armazenamento de Energia.")
        else:
            print(f"STATUS: DEFICIT ENERGETICO de {abs(saldo):.2f} kW")
            print("Alerta ESG: Acionar protocolos de racionamento nos modulos de menor prioridade!")
            self.recomendar_cortes_prioridade()
        print("="*45)

    def emitir_alertas_operacionais(self):
        """Varre os eventos e estados dos modulos para reportar anomalias e reparos em tempo real"""
        print("\n" + "="*45)
        print("          ALERTAS E ANOMALIAS DA BASE")
        print("="*45)
        
        alertas_encontrados = False

        # 1. Leitura correta da estrutura de dicionarios de eventos_ativos do teu simulacoes.py
        if hasattr(self.simulador, 'eventos_ativos') and self.simulador.eventos_ativos:
            for ev in self.simulador.eventos_ativos:
                alertas_encontrados = True
                tipo = ev.get("tipo")
                ciclos = ev.get("ciclos_restantes")
                
                if tipo == "tempestade":
                    print(f"ALERTA: Tempestade Marciana ativa (Recuperacao estimada: {ciclos} ciclo(s))")
                    print("   |- Impacto: Eficiencia solar reduzida a 60% | Eficiencia eolica aumentada a 140%")
                elif tipo == "emergencia_medica":
                    print(f"ALERTA: Emergencia Medica ativa (Recuperacao estimada: {ciclos} ciclo(s))")
                    print("   |- Impacto: Centro Medico com consumo elevado (+50%)")
                    print("   |- Mitigacao ESG: Habitacao (-10%) e Lab. Cientifico (-20%) operando em modo economico")
                elif tipo == "erro_comunicacao":
                    print(f"ALERTA: Erro de Comunicacao ativo (Recuperacao estimada: {ciclos} ciclo(s))")
                    print(f"   |- Impacto: Linha de transmissao entre [{ev.get('origem')}] e [{ev.get('destino')}] interrompida")
                elif tipo == "crescimento":
                    print(f"ALERTA: Expansao/Crescimento da Colonia (Ciclos restantes: {ciclos})")
                    print("   |- Impacto: Carga operacional em todos os modulos aumentada em +10%")

        # 2. Varre os modulos para detetar avarias e reparos locais
        for nome, dados in MODULOS.items():
            if dados.get("em_reparo"):
                alertas_encontrados = True
                print(f"AVISO: Modulo [{nome}] operando com capacidade reduzida devido a avaria")
                print(f"   |- Status Atual: {dados['status']}")
                print(f"   |- Reparacao em andamento: Conclusao em {dados['ciclos_reparo']} ciclo(s)")
                print("   |- Impacto na vizinhanca: Modulos operacionais absorveram +5% de carga para suporte")

        if not alertas_encontrados:
            print("SISTEMAS ESTAVEIS: Nenhuma anomalia ou evento critico detetado.")
        print("="*45)

    def recomendar_cortes_prioridade(self):
        """Identifica quais modulos podem sofrer mitigacao com base na prioridade"""
        print("\nPlano de Contingencia (Priorizacao de Sistemas Criticos):")
        modulos_ordenados = sorted(MODULOS.items(), key=lambda x: x[1]["prioridade"])
        
        for nome, dados in modulos_ordenados:
            if dados["prioridade"] < 5 and dados["status"] == "Ativo":
                print(f"   -> [Corte Recomendado] Modulo: {nome} (Prioridade {dados['prioridade']} | Consumo: {dados['consumo']} kW)")

    def analisar_gargalos_infraestrutura(self):
        """Metricas de rede: identifica modulos isolados ou vulneraveis"""
        print("\n" + "="*45)
        print("     ANALISE DE EFICIENCIA OPERACIONAL DA REDE")
        print("="*45)
        
        modulos_criticos = []
        for modulo in self.grafo.vertices:
            vizinhos = self.grafo.obter_vizinhos(modulo)
            grau = len(vizinhos)
            
            if grau == 1:
                modulos_criticos.append((modulo, vizinhos[0]))
            elif grau == 0:
                print(f"ALERTA CRITICO: O modulo [{modulo}] encontra-se COMPLETAMENTE ISOLADO da rede de distribuicao!")

        if modulos_criticos:
            print("Pontos Criticos de Conexao Detetados (Vulnerabilidade de Rede):")
            for mod, dependencia in modulos_criticos:
                print(f"   |- O modulo [{mod}] depende exclusivamente da sua conexao com [{dependencia}].")
            print("\nRecomendacao de Engenharia de Infraestrutura:")
            print("   Criar rotas redundantes para estes modulos para evitar colapso por ponto unico de falha.")
        else:
            print("Topologia Segura: Nao foram detetados pontos unicos de falha na rede atual.")
        print("="*45)