# Checklist de Execução — AFN

Utilize esta lista de verificação passo a passo para cada nova publicação analisada. Não avance para a fase seguinte enquanto todos os critérios da fase atual não estiverem marcados como cumpridos.

---

## Fase 0: Preparação e Integridade Documental
- [ ] O corpus textual completo da edição está em posse do analista (sem depender de sumários de terceiros ou paywalls parciais).
- [ ] O arquivo foi descompactado e higienizado (blobs base64, artefatos gráficos e CSS descartados).
- [ ] A contagem de palavras e linhas úteis foi registrada no relatório.
- [ ] A imagem da capa analisada foi obtida em alta resolução diretamente do canal oficial do veículo.

## Fase 1: Mapeamento Nominal Estrito (L1)
- [ ] Todos os elementos visuais discretos foram isolados e listados em tabela.
- [ ] A carta do editor (*Editor's Letter*) foi lida integralmente.
- [ ] O sumário temático oficial (*Contents*) foi mapeado.
- [ ] Cada elemento visual recebeu uma das três classificações:
  - `[ANCORADO]` (nomeado explicitamente no texto)
  - `[METÁFORA EDITORIAL]` (representação conceitual de um artigo assinado)
  - `[RESIDUAL]` (sem correspondência documental)
- [ ] O número da linha ou da página de cada âncora textual foi catalogado.

## Fase 2: Vetorização e Enquadramento (L2)
- [ ] Foi identificado o tom geral da publicação para os principais temas (prescritivo, alarmista, normalizador, irônico).
- [ ] Foram isoladas as "inevitabilidades projetadas" (as teses que a revista quer consolidar como fatos consumados).

## Fase 3: Auditoria de Omissões e Descartes (L3)
- [ ] Foi elaborada a lista de tópicos de alta pressão pública no ano/semestre corrente.
- [ ] Foram identificados os tópicos omitidos silenciosamente.
- [ ] Foram identificados os temas que sofreram "descarte retórico/irônico" explícito pelo editor.

## Fase 4: Cálculo do Residual (L4)
- [ ] A taxa de ancoragem ($TA$) foi calculada: $\frac{\text{Elementos Ancorados}}{\text{Total de Elementos}}$.
- [ ] O residual epistêmico ($RE = 1 - TA$) foi calculado.
- [ ] Classificação do residual:
  - $RE \le 0.15$: **Capa Ordinária Autoexplicativa.** Proibida hipótese de agenda oculta.
  - $0.15 < RE \le 0.35$: **Margem Semiótica Válida.** Residual restrito a aspectos estilísticos.
  - $RE > 0.35$: **Falha de Mapeamento.** Retornar à Fase 1 e reler o texto.

## Fase 5: Protocolo de Auto-Ataque (L5)
- [ ] Foi formulada a hipótese nula mais cética possível contra a tese do analista.
- [ ] Todo fato de apoio externo (datas históricas, instrumentos, empresas, cartas de jogos) foi checado em fonte primária independente.
- [ ] Foram eliminadas todas as suposições fantasiadas de fatos (aplicar marcadores: *Certo*, *Provável*, *Suposição*).
- [ ] A primeira frase do relatório final entrega o veredito direto sem preâmbulos protelatórios.
