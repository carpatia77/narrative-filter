# Especificação Formal do Algoritmo de Filtragem Narrativa (AFN)

## 1. Princípios Epistêmicos Fundamentais

O AFN repousa sobre quatro pilares normativos inegociáveis:

1. **Soberania do Texto sobre a Imagem:** Ilustrações de capa e diagramas editoriais em publicações de grande porte não são profecias oraculares; são encomendas de arte comercial orientadas por pautas redigidas. O texto âncora precede e comanda a imagem.
2. **Proibição Estrita de Dados Sintéticos e Falsos:** Jamais aceitar citações truncadas, regras de jogos inventadas, datas desfasadas ou atribuições institucionais sem validação em fontes primárias.
3. **Princípio da Navalha de Hanlon-Ockham Editorial:** Se um elemento gráfico pode ser explicado satisfatoriamente por um artigo assinado presente na edição (ex.: telescópio = satélite astronômico chinês Xuntian), a hipótese mística ou conspiratória é nula por definição.
4. **Separação Obrigatória dos Três Níveis de Certeza:**
   - **Certo:** Afirmação verificada linha a linha no documento ou em fonte primária contemporânea.
   - **Provável:** Inferência lógica direta apoiada em múltiplas âncoras textuais.
   - **Suposição (não verificada):** Hipótese de trabalho ou analogia externa desprovida de citação direta no texto analisado.

---

## 2. Detalhamento Operacional das Camadas

```mermaid
flowchart TD
    A[Início: Vetor Informacional / Capa / Relatório] --> L0{L0: Texto Completo Disponível?}
    L0 -- Não --> Stop0[BLOQUEIO: Impossível calibrar sem corpus textual]
    L0 -- Sim --> L1[L1: Mapeamento Nominal Estrito 1:1]
    L1 --> L2[L2: Vetorização Normativa & Enquadramento]
    L2 --> L3[L3: Auditoria de Omissões Estruturais & Descartes]
    L3 --> L4[L4: Isolamento & Cálculo do Residual Epistêmico]
    L4 --> L5{L5: Auto-Ataque Epistêmico Passou?}
    L5 -- Falha --> Rev[Reavaliar L1 e L4 - Reduzir apofenia]
    L5 -- Aprovado --> Rel[Relatório de Calibragem Final Concluído]
```

### Camada L0 — Autenticação de Fonte e Soberania Textual
- **Objetivo:** Garantir a integridade do corpus a ser examinado.
- **Protocolo:**
  - O arquivo deve ser processado eliminando ruídos binários (ex.: strings base64 de imagens embutidas em exports de Markdown/HTML).
  - Contabilizar o volume real de linhas e palavras de texto útil.
  - Se a análise depender exclusivamente de capturas de tela ou boatos de redes sociais sem acesso ao texto integral da publicação, a classificação deve ser imediatamente marcada como **STATUS: DATA_QUALITY_BLOCKED**.

### Camada L1 — Mapeamento Nominal Estrito (1:1)
- **Objetivo:** Vincular cada elemento visual/gráfico a uma pauta redacional formal.
- **Protocolo:**
  - Decompor a capa em uma grade de quadrantes e catalogar cada elemento visual discreto (ícones, personagens, trajes, instrumentos, símbolos matemáticos, cores, arquitetura).
  - Extrair o sumário oficial (*Contents*) e a carta do editor (*Editor's Letter*).
  - Executar busca semântica e literal por termos-chave correspondentes.
  - Classificar cada elemento visual em:
    - **ANCORADO:** Mencionado nominalmente no texto do artigo correspondente.
    - **METÁFORA EDITORIAL:** Representação artística direta de um conceito discutido (ex.: gráficos caindo para crise de títulos da dívida).
    - **RESIDUAL NÃO-ANCORADO:** Sem correspondência explícita no texto da edição.

### Camada L2 — Vetorização Normativa e Enquadramento
- **Objetivo:** Identificar a intenção política, econômica e ideológica do emissor.
- **Protocolo:**
  - Auditar o vocabulário empregado pela publicação para cada tema ancorado:
    - *Tom:* Neutro, prescritivo, irônico, alarmista ou normalizador.
    - *Janela de Overto:* O que o veículo está empurrando para o centro do debate aceitável?
    - *Consenso da Elite:* O que é apresentado como inevitabilidade histórica (ex.: aceleração desregulada de IA versus colapso fiscal)?

### Camada L3 — Auditoria de Omissões Estruturais e Descartes
- **Objetivo:** Rastrear o que o vetor deliberadamente esconde ou tenta neutralizar.
- **Protocolo:**
  - Mapear os temas quentes do ciclo corrente (ex.: revelações de UAPs, desdolarização, acordos de paz alternativos) que a opinião pública discute amplamente.
  - Confrontar essa pauta com o sumário da revista.
  - Identificar citações de **descarte deliberado**: quando o editor menciona o tema apenas para qualificá-lo como "loucura", "irrelevante" ou "improvável" (ex.: *"All that is missing is the aliens. They probably won't appear in 2027"*). O descarte irônico comprova que o tema pressiona a linha editorial a ponto de exigir blindagem expressa.

### Camada L4 — Isolamento e Cálculo do Residual Epistêmico
- **Objetivo:** Circunscrever o terreno exato onde a especulação é metodologicamente admissível.
- **Protocolo:**
  - Isolar os elementos classificados como *RESIDUAL NÃO-ANCORADO*.
  - Calcular a métrica:
    $$RE = 1 - \frac{\text{Elementos Ancorados}}{\text{Total de Elementos Identificados}}$$
  - Se $RE \le 0.15$, o pesquisador está proibido de alegar agendas esotéricas ocultas intencionais da revista: o que não foi ancorado decorre exclusivamente do estilo do ilustrador ou de licença poética visual.

### Camada L5 — Protocolo de Auto-Ataque Epistêmico e Anti-Apofenia
- **Objetivo:** Destruição deliberada de hipóteses de confirmação antes da emissão do relatório final.
- **Protocolo:**
  - O analista deve assumir que sua hipótese preferida está **completamente errada** e formular a explicação alternativa mais sólida e mundana.
  - Identificar os "fatos de dano máximo": dados pontuais (datas, números, mecânicas de jogos, atribuição de equipamentos) que, se falsos, derrubam a costura interpretativa.
  - Submeter cada fato de dano máximo a verificação independente em fontes primárias externas.

---

## 3. Taxonomia de Falácias Hermenêuticas Neutralizadas

| Falácia | Descrição | Contramedida no AFN |
|---|---|---|
| **Alucinação por Fluência** | O modelo de IA gera conexões simbólicas perfeitas baseadas em premissas falsas. | Verificação de fontes em L0 e citação de linhas exatas em L1. |
| **Falácia do Atirador de Texas** | Selecionar um símbolo isolado na capa e conectá-lo a um fato obscuro mundial ignorando os 50 outros símbolos explicados pelo sumário. | Mapeamento integral 1:1 de 100% dos elementos da capa. |
| **Falsa Atribuição Institucional** | Atribuir um projeto/instrumento a uma instituição para encaixar uma narrativa (ex.: chamar o telescópio LUCI de 'telescópio do Vaticano'). | Checagem de propriedade de ativos em consórcios científicos em L5. |
| **Apofenia Retroativa** | Ler cartas de jogos ou ficções antigas como ordens operacionais secretas, ignorando o contexto satírico original. | Auditoria de contexto histórico e regras oficiais do objeto em L5. |
