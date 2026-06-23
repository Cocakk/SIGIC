# Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia (SIGIC)
### Colônia Aurora Siger — Missão Marte 2026

Este repositório contém a implementação do **SIGIC (Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia)**, um software desenvolvido em Python para modelar, simular e otimizar a distribuição de recursos e monitoramento de energia na colônia marciana *Aurora Siger*.

O projeto foi construído modelando a infraestrutura operacional através da **Teoria dos Grafos**, mapeando os módulos vitais como vértices e suas linhas de transmissão como arestas ponderadas, integrando algoritmos de busca, modelagem matemática multiplicativa de consumo e diretrizes de governança sustentável (ESG).

---

## 👥 Integrantes (FIAP - Ciência da Computação)
* **Pedro Elias** – RM 570487
* **Gabriel de Leão da Rocha** – RM 571330

---

## 📁 Estrutura do Projeto (.zip)

A entrega do projeto está estritamente organizada conforme as exigências do enunciado:

```text
📂 fase4.zip
 ├── 📄 codigo_fonte.py                # Arquivo principal de execução com o Menu Interativo
 ├── 📄 rede_colonia.pdf                # Diagrama visual e mapa computacional da rede
 ├── 📄 documentacao_complementar.pdf  # Relatório técnico descritivo do projeto (Justificativas e Matemática)
 ├── 📄 link_video.txt                  # Link para a apresentação e demonstração prática no YouTube
 └── 📂 arquivos_auxiliares/            # Módulos e scripts de suporte
      ├── 📄 dados.py                  # Banco de dados inicial (MÓDULOS) e constantes
      ├── 📄 grafo.py                  # Implementação da estrutura de Grafos (Matriz, Lista e Algoritmos)
      ├── 📄 simulacoes.py              # Lógica de cálculo do consumo dinâmico e eventos de crise
      └── 📄 relatorios.py              # Formatação de saídas visuais e logs para o usuário
```

---

## 🛰️ Topologia da Rede (Modelagem em Grafos)

A infraestrutura da colônia foi modelada como um **Grafo Não-Direcionado e Ponderado** contendo 8 módulos operacionais. Os pesos das arestas representam a distância física e a atenuação de transporte.

### Estrutura de Conexões e Justificativas:
1. **Habitação (Hub Central):** Conecta-se diretamente à *Agricultura* (peso 3), ao *Centro Médico* (peso 4) e ao *Centro de Controle* (peso 5) para minimizar o tempo de resposta ao suporte à vida.
2. **Segregação Laboratorial:** O *Laboratório Científico* conecta-se ao *Centro Médico* (peso 3) e ao *Centro de Controle* (peso 4), garantindo isolamento biológico sem perder rotas rápidas de contingência.
3. **Malha de Comando:** O *Centro de Controle* conecta-se à *Comunicação* (peso 2) buscando a menor latência possível para o envio de telemetria à Terra.
4. **Gargalo Proposital (Ponto Único de Falha):** O módulo de *Armazenamento de Energia* foi conectado **exclusivamente** à *Agricultura* (peso 2) como uma vulnerabilidade arquitetônica intencional para auditoria e teste do plano de contingência do relatório ESG.

---

## 🧠 Algoritmos e Estruturas de Dados

### Estruturas de Dados Nativas Utilizadas:
* **Dicionários (`dict`):** Busca em tempo constante $O(1)$ para consulta instantânea de status, consumo e prioridades dos módulos.
* **Listas (`list`):** Utilizadas para a matriz de adjacência bidimensional e caminhos ordenados.
* **Tuplas (`tuple`):** Armazenamento imutável das arestas fixas, prevenindo colisões de memória.
* **Filas e Min-Heaps (`collections.deque` e `heapq`):** Otimização de operações estruturais. `deque` garante inserções/remoções em $O(1)$ na **BFS** e `heapq` otimiza o extrator de custo do **Dijkstra** para complexidade $O(\log V)$.

### Algoritmos de Redes Implementados:
* **Busca em Largura (BFS):** Exploração sistemática por níveis para análise de conectividade e contagem de saltos.
* **Busca em Profundidade (DFS):** Rastreamento de caminhos profundos e caminhos alternativos de contingência.
* **Algoritmo de Dijkstra:** Determinação exata da rota de menor custo energético e menor distância entre qualquer par de módulos da colônia.

---

## 🧮 Modelagem Matemática de Consumo

O fenômeno simulado calcula o **Consumo Energético Total Instantâneo** da colônia sob estressores e eventos de crise em tempo real, utilizando a função:

$$C_{total}(j) = C_{base}(j) \times \prod_{i=1}^{n} M_i(j)$$

Onde:
* $C_{total}(j)$: Consumo total do módulo $j$ em kW.
* $C_{base}(j)$: Carga nominal de operação do módulo.
* $M_i(j)$: Multiplicadores de impacto baseados em vizinhança ou falhas diretas (ex: uma falha em um módulo reduz o consumo próprio para $0.50$ e sobrecarrega os vizinhos ativos em $+5\%$, multiplicando por $1.05$).

### Otimização Computacional:
Em caso de risco de *Blackout* (Consumo Total > Geração Renovável Atual), o sistema ordena os módulos por ordem crescente de **Prioridade Operacional** e executa um corte de carga linear nos módulos não vitais (Prioridade $< 5$), preservando a integridade dos sistemas vitais de nível 5 (*Habitação, Centro de Controle, Centro Médico e Armazenamento de Energia*).

---

##  🌱 Governança e Sustentabilidade ESG
* **Eficiência do Smart Grid:** O sistema redireciona superávits energéticos das matrizes eólica e solar diretamente para as células de combustível do *Armazenamento de Energia*.
* **Mitigação Preventiva:** Algoritmos de análise de rede geram alertas automáticos de expansão urbana espacial baseando-se no estrangulamento de caminhos críticos e isolamento de nós.

---

## 🚀 Como Executar o Sistema

O sistema foi desenvolvido utilizando estritamente a biblioteca padrão do Python, **não necessitando de nenhuma instalação externa** via `pip`.

1. Certifique-se de ter o Python 3.10 ou superior instalado.
2. Descompacte o arquivo `fase4.zip`.
3. Navegue até a pasta raiz e execute o arquivo principal:

```bash
python codigo_fonte.py
```

### Funcionalidades do Menu Interativo:
Ao iniciar, o terminal abrirá uma interface textual amigável permitindo:
1. **Visualizar Mapa Computacional:** Exibe a Lista de Adjacência e a Matriz de Adjacência da colônia de forma legível.
2. **Consultar Módulo:** Exibe os dados em tempo real (Consumo, Status, Nível de Armazenamento e Prioridade).
3. **Calcular Rota Mínima (Dijkstra):** Permite escolher a origem e o destino (Ex: Enviar energia do *Armazenamento* até o *Centro Médico*) e retorna o caminho exato e o custo.
4. **Simular Eventos de Crise:** Dispara falhas e calcula o impacto multiplicativo matemático do consumo na colônia e as sugestões de corte de carga.

---
*Este projeto faz parte da Atividade Integradora da Graduação em Ciência da Computação da FIAP, Junho de 2026.*