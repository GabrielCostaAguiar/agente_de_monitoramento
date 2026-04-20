# 05 – Pitch

## Problema

Gestores públicos monitoram dezenas de projetos simultaneamente. Relatórios de monitoramento são heterogêneos e frequentemente incompletos. Identificar o que está faltando, formular as perguntas certas e consolidar respostas exige horas de trabalho manual — e ainda assim o resultado fica sujeito a interpretações inconsistentes.

## Solução

Um agente de IA que opera em duas fases:

**Fase 1 — Diagnóstico de lacunas:** lê o texto de Monitoramento Intensivo da planilha e formula automaticamente as perguntas que o órgão executor precisa responder, organizadas por tema (processo, recursos, documentação, andamento, pendências, próximos passos).

**Fase 2 — Análise consolidada:** relê o texto original com as respostas recebidas e produz análise estruturada em 5 dimensões, incluindo cálculo automático de efetividade dos gastos com base no repasse e na vigência do instrumento.

## Diferenciais

- **Fluxo de perguntas e respostas:** o agente não apenas analisa — ele identifica o que está faltando e direciona o órgão executor para completar as informações
- **Estrutura padronizada:** qualquer texto de monitoramento vira um relatório de 5 dimensões
- **Inteligência financeira:** cruza `VALOR PAGO SIAFI` com `VALOR CONCEDENTE` e vigência para detectar risco de devolução de saldo
- **Fonte única:** usa a própria planilha de acompanhamento — sem necessidade de relatórios separados
- **100% local:** roda com Ollama, sem expor dados públicos sensíveis a APIs externas
- **Anti-alucinação:** o agente sinaliza quando uma informação está ausente, nunca inventa

## Impacto Esperado

- Redução de horas de análise manual por equipe de monitoramento
- Padronização das perguntas de monitoramento entre diferentes projetos e programas
- Detecção precoce de projetos em risco financeiro ou de execução
- Ciclo de monitoramento mais rápido: texto → perguntas → respostas → análise final
