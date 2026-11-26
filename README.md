# Narrative Filter Algorithm (AFN)
### Algoritmo de Filtragem Narrativa & Protocolo de Ancoragem Epistêmica

O **Algoritmo de Filtragem Narrativa (AFN)** é uma metodologia formal e rigorosa desenvolvida para auditoria, decodificação e calibração de publicações de referência, documentos de consenso e capas de veículos geopolíticos (ex.: *The Economist — The World Ahead*, relatórios do WEF, *Foreign Affairs*, *Time*).

O objetivo central do AFN é **eliminar a apofenia**, erradicar alucinações hermenêuticas e separar objetivamente o **sinal editorial emitido pelo vetor** do **ruído interpretativo gerado pelo analista ou por modelos de linguagem (LLMs)**.

---

## 🧭 O Problema Epistêmico

Quando analistas ou modelos de inteligência artificial tentam decodificar símbolos visuais ou editoriais de veículos de elite, incorrem comumente em uma assimetria cognitiva fatal:

1. **Apofenia e Viés de Confirmação:** A mente humana (e os LLMs instruídos sem âncora textual) busca padrões ocultos e os encontra invariavelmente, mesmo no ruído estatístico.
2. **Confiança por Fluência:** Modelos de linguagem tecem narrativas esotéricas impecáveis com base em premissas falsas, inventando citações, regras de jogos (ex.: cartas INWO), atribuições errôneas de instrumentos científicos (ex.: telescópios) e conexões cinematográficas fictícias.
3. **Inversão Hermenêutica:** Julgar a capa ou a mensagem pelo repertório prévio do observador, antes de confrontá-la integralmente com o texto explícito publicado pelo emissor.

> **Regra Áurea do AFN:** *Nenhum símbolo de capa ou declaração periférica pode ser interpretado como esotérico, oculto ou conspiratório enquanto não for exaustivamente confrontado com o texto integral emitido pela própria publicação.*

---

## 🏛️ Arquitetura do Algoritmo (Camadas L0 a L5)

O AFN opera como um pipeline sequencial de sentido único, com barreiras de contenção (gates) em cada transição:

```
[ L0: Autenticação de Fonte & Soberania Textual ]
                       ↓
[ L1: Mapeamento Nominal Estrito (1:1) ]
                       ↓
[ L2: Vetorização Normativa & Enquadramento ]
                       ↓
[ L3: Auditoria de Omissões Estruturais ]
                       ↓
[ L4: Isolamento & Cálculo do Residual Epistêmico ]
                       ↓
[ L5: Protocolo de Auto-Ataque & Anti-Apofenia ]
```

### Resumo das Camadas:

| Camada | Denominação | Pergunta Central | Critério de Parada |
|---|---|---|---|
| **L0** | **Soberania Textual** | O texto completo e integral está disponível para auditoria? | Se não há texto completo, **interrompa**. Proibida análise sobre capas soltas. |
| **L1** | **Mapeamento Nominal** | Cada elemento visual ou símbolo possui correspondente nominal no texto? | Extração do índice e mapeamento 1:1 com verificação literal de termos. |
| **L2** | **Enquadramento** | Como a publicação qualifica o tema (tom, urgência, agência)? | Separação entre fato verificado, consenso projetado e metáfora retórica. |
| **L3** | **Auditoria de Omissões** | Quais temas de alta pressão pública foram silenciados ou descartados? | Rastreamento de descartes explícitos (ex.: negação irônica) e silêncios seletivos. |
| **L4** | **Cálculo do Residual** | O que sobrou da imagem/conteúdo que não possui âncora textual alguma? | O residual deve ser pequeno (≤ 15%). Se for grande, a Camada 1 falhou. |
| **L5** | **Auto-Ataque Epistêmico** | Minha leitura alternativa resiste ao teste da hipótese nula mais cética? | Exposição da tese a contra-argumentos, verificando fontes primárias de terceiros. |

---

## 📐 A Métrica do Residual Epistêmico

O índice de aderência editorial de uma interpretação é definido por:

$$\text{Taxa de Ancoragem} (TA) = \frac{\text{Elementos Visuais Ancorados Literalmente}}{\text{Total de Elementos Visuais Relevantes}}$$

$$\text{Residual Epistêmico} (RE) = 1 - TA$$

- **Se $RE \le 0.15$ (15%):** A publicação é autoexplicativa. A suposta "camada oculta" é primariamente uma metáfora gráfica da redação (ex.: *crystal ball* = previsão estatística de IA).
- **Se $0.15 < RE \le 0.35$:** Há margem legítima para semiótica residual (escolhas estéticas do ilustrador, duplos sentidos diplomáticos).
- **Se $RE > 0.35$:** **Erro de metodologia do analista.** O texto não foi lido suficientemente, ou o analista está forçando hipóteses descoladas da realidade documental.

---

## 📁 Estrutura deste Repositório

```
narrative-filter/
├── README.md                      # Este manifesto e visão geral
├── docs/
│   ├── METHODOLOGY.md             # Especificação formal exaustiva das 6 camadas
│   ├── CASE_STUDY_ECONOMIST_2027.md# Estudo de caso seminal: The Economist 2027
│   └── CHECKLIST.md               # Roteiro rápido de execução para analistas
├── templates/
│   ├── ANALYSIS_TEMPLATE.md       # Template padrão para novos relatórios
│   └── CALIBRATION_MATRIX.md      # Matriz tabular de calibragem simbólica
└── tools/
    └── scanner.py                 # Utilitário CLI para varredura textual de dumps
```

---

## 🚀 Como Utilizar

1. **Clone o repositório:**
   ```bash
   git clone git@github.com:carpatia77/narrative-filter.git
   cd narrative-filter
   ```

2. **Leia a especificação metodológica:**
   Consulte [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md) antes de iniciar qualquer avaliação semiótica ou geopolítica.

3. **Inicie uma análise usando o template:**
   Copie [`templates/ANALYSIS_TEMPLATE.md`](templates/ANALYSIS_TEMPLATE.md) para seu diretório de trabalho e preencha as camadas L0 a L5 rigorosamente.

4. **Automatize a varredura primária:**
   Use o scanner Python em `tools/scanner.py` para extrair linhas úteis e clusters temáticos a partir de arquivos brutos (Markdown/TXT extraídos de PDFs):
   ```bash
   python tools/scanner.py --file caminho/do/documento.md --keywords "ai,space,defense,debt"
   ```

---

## 🛡️ Licença & Ética de Pesquisa

Este projeto é disponibilizado sob a licença MIT. Desenvolvido para pesquisadores de inteligência de fontes abertas (OSINT), analistas geopolíticos e pesquisadores de mídia que recusam a ficcionalização e exigem rigor empírico irrestrito em suas conclusões.
