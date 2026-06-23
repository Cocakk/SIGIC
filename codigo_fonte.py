import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'auxiliares'))

from grafo import Grafo
from simulacoes import Simulador
from dados import MODULOS
from relatorios import GeradorRelatorios

def exibir_menu():
    print("\n" + "="*50)
    print("       SIGIC - GERENCIAMENTO DA INFRAESTRUTURA")
    print("="*50)
    print("1. Visualizar Rede da Colônia (Lista e Matriz)")
    print("2. Consultar Módulos (Status e Consumo)")
    print("3. Calcular Rota Mais Eficiente (Dijkstra)")
    print("4. Executar Varredura de Conexões (BFS/DFS)")
    print("5. Avançar Ciclo Operacional (+1 Turno)")
    print("6. Provocar Evento Aleatório (Crise/Sustentabilidade)")
    print("7. Emitir Relatório de Sustentabilidade ESG")
    print("8. Sair do Sistema")
    print("="*50)

def main():
    grafo = Grafo()
    simulador = Simulador(grafo)
    relatorios = GeradorRelatorios(grafo, simulador)    # Executa uma recalibragem inicial dos consumos
    simulador.recalcular_consumos()

    while True:
        simulador.mostrar_status()
        exibir_menu()
        
        opcao = input("Escolha uma funcionalidade (1-8): ").strip()
        
        if opcao == "1":
            print("\n--- MAPA COMPUTACIONAL DAS CONEXÕES ---")
            grafo.mostrar_rede()
            grafo.mostrar_matriz()
            
        elif opcao == "2":
            print("\n--- CONSULTA DE MÓDULOS ---")
            for i, mod in enumerate(grafo.vertices):
                print(f"{i} - {mod}")
            
            nome = input("\nDigite o nome do módulo exatamente como listado: ").strip()
            if nome in MODULOS:
                dados = MODULOS[nome]
                print(f"\n[Ficha Técnica: {nome}]")
                print(f"  - Status Atual: {dados['status']}")
                print(f"  - Consumo Energético: {dados['consumo']} kW (Base: {dados['consumo_base']} kW)")
                print(f"  - Prioridade Operacional: Nível {dados['prioridade']}")
                print(f"  - Capacidade de Armazenamento: {dados['armazenamento']} unidades")
                print(f"  - Em Reparo: {'Sim' if dados['em_reparo'] else 'Não'}")
            else:
                print("Módulo não encontrado! Verifique a grafia.")
                
        elif opcao == "3":
            print("\n--- OTIMIZAÇÃO DE ROTAS (DIJKSTRA) ---")
            origem = input("Módulo de Origem (Ex: Armazenamento de Energia): ").strip()
            destino = input("Módulo de Destino (Ex: Centro Médico): ").strip()
            
            if origem in grafo.vertices and destino in grafo.vertices:
                caminho, distancia = grafo.dijkstra(origem, destino)
                if distancia == float('inf'):
                    print(f"Não há caminho disponível entre {origem} e {destino}! Rede interrompida.")
                else:
                    print(f"\nRota mais eficiente: {' -> '.join(caminho)}")
                    print(f"Custo/Distância de Distribuição: {distancia} metros.")
                    # Ligando com o modelo matemático de perdas:
                    perda_estimada = distancia * 0.05 * MODULOS[destino]['consumo']
                    print(f"Perda estimada na transmissão (Efeito Joule): {perda_estimada:.2f} kW")
            else:
                print("Um ou ambos os módulos digitados não existem.")
                
        elif opcao == "4":
            print("\n--- EXPLORAÇÃO DA REDE ---")
            inicio = input("Defina o módulo inicial para varredura: ").strip()
            if inicio in grafo.vertices:
                print(f"\n Varredura em Largura (BFS - Módulos por proximidade):")
                print(" -> ".join(grafo.bfs(inicio)))
                print(f"\n Varredura em Profundidade (DFS - Linhas de transmissão profundas):")
                print(" -> ".join(grafo.dfs(inicio)))
            else:
                print("Módulo inválido.")
                
        elif opcao == "5":
            # Avança o tempo na colônia resolvendo eventos e reparos
            simulador.avancar_ciclo()
            # Garante que a matriz de adjacência reflita mudanças se conexões caírem/voltarem
            grafo.atualizar_matriz()
            input("\nPressione Enter para continuar...")
            
        elif opcao == "6":
            simulador.gerar_evento_aleatorio()
            grafo.atualizar_matriz()
            input("\nPressione Enter para continuar...")

        elif opcao == "7":
            print("\n--- AUDITORIA DE GOVERNANÇA E SUSTENTABILIDADE (ESG) ---")
            relatorios.emitir_balanco_energetico()
            relatorios.emitir_alertas_operacionais()
            relatorios.analisar_gargalos_infraestrutura()
            input("\nPressione Enter para continuar...")
            
        elif opcao == "8":
            print("\nEncerrando SIGIC. Governança Aurora Siger salva no log local. Até logo, Comandante!")
            break
        else:
            print("Opção inválida! Digite um número de 1 a 7.")

if __name__ == "__main__":
    main()