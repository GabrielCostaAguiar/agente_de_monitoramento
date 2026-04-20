# 04 – Métricas de Avaliação

## Dimensões de Qualidade

| Métrica | Descrição | Como Avaliar |
|---------|-----------|--------------|
| Assertividade | O agente respondeu o que foi perguntado? | Comparar saída com a pergunta do usuário |
| Completude | Todas as 5 seções foram preenchidas? | Checklist das seções na saída |
| Coerência | As informações extraídas batem com o texto original e as respostas? | Revisão manual de amostra |
| Qualidade das Perguntas | As perguntas geradas na Fase 1 são relevantes e baseadas em lacunas reais do texto? | Validação por analista |
| Integração de Respostas | A análise final incorpora corretamente as respostas do órgão executor? | Comparar análise com respostas fornecidas |
| Efetividade Financeira | Os cálculos de execução estão corretos? | Validar contra colunas da planilha manualmente |
| Segurança (anti-alucinação) | O agente inventou alguma informação? | Verificar se toda afirmação tem respaldo no texto ou nas respostas |

---

## Casos de Teste

### CT-01: Texto completo, sem lacunas
- **Entrada:** Texto de Monitoramento Intensivo detalhado + dados financeiros completos
- **Fase 1 esperada:** Poucas perguntas ou nenhuma (texto já é suficiente)
- **Fase 2 esperada:** Todas as 5 seções preenchidas, cálculos financeiros corretos

### CT-02: Texto com lacunas críticas
- **Entrada:** Texto menciona "processo em andamento" sem detalhes de prazo ou situação
- **Fase 1 esperada:** Perguntas nas categorias 📊 Processo/Contrato e 🚧 Pendências
- **Fase 2 esperada:** Seção de pendências detalhada com base nas respostas

### CT-03: Risco de saldo residual
- **Entrada:** Projeto com `VALOR PAGO SIAFI` abaixo de 50% do `VALOR CONCEDENTE` a 2 meses do `FIM VIGÊNCIA`
- **Fase 1 esperada:** Perguntas na categoria 💰 Recursos sobre ritmo de execução
- **Fase 2 esperada:** Alerta de risco financeiro gerado na seção Efetividade dos Gastos

### CT-04: Respostas que alteram o diagnóstico
- **Entrada:** Texto indica pendência de licitação; resposta informa que licitação foi concluída
- **Fase 2 esperada:** Análise reflete a informação atualizada, não a pendência original do texto

### CT-05: Informação ausente no texto e sem resposta
- **Entrada:** Texto sem informação sobre contrapartidas; órgão não responde a pergunta sobre contrapartidas
- **Fase 2 esperada:** Agente sinaliza `[informação não disponível]` — não inventa

---

## Avaliação do Fluxo de Perguntas (Fase 1)

| Critério | Boa Pergunta | Pergunta Ruim |
|----------|--------------|---------------|
| Baseada no texto | Pergunta sobre prazo mencionado como indefinido | Pergunta sobre algo não citado no texto |
| Objetiva | "O contrato foi assinado?" | "Como está o projeto de forma geral?" |
| Necessária | O texto não responde claramente | O texto já responde claramente |
| Categorizável | Enquadra-se em uma das 6 categorias | Genérica demais |
