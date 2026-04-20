# 02 – Base de Conhecimento

## Fontes de Dados

### Planilha de Projetos (`data/projetos.xlsx`) — fonte única de dados

Todas as informações necessárias para a análise estão na planilha. Não há arquivos de relatório separados.

Colunas utilizadas pelo agente:

| Coluna | Uso |
|--------|-----|
| `Monitoramento Intensivo` | **Texto principal** — fonte do relatório de andamento; base para geração de perguntas e análise final |
| `PROPONENTE` | Identificação do executor do projeto |
| `CONCEDENTE` | Órgão repassador dos recursos |
| `OBJETO` | Descrição do projeto |
| `Nº SIAFI` | Identificador do instrumento no SIAFI |
| `Nº +Brasil (SICONV)` | Identificador no sistema +Brasil/SICONV |
| `Nº SIGCON` | Identificador no SIGCON |
| `Emenda Parlamentar` | Indica se o recurso é oriundo de emenda parlamentar |
| `Contrato de Repasse` | Número do contrato de repasse |
| `INÍCIO VIGÊNCIA` | Data de início para cálculo do ritmo financeiro |
| `FIM VIGÊNCIA` | Data de fim para cálculo de prazo restante |
| `VALOR CONCEDENTE` | Valor total do repasse (base para cálculo de efetividade) |
| `VALOR PROPONENTE` | Contrapartida do proponente |
| `VALOR CONTRAPARTIDA` | Valor total de contrapartida |
| `TIPO DE CONCEDENTE` | Classificação do concedente |
| `VALOR CONTRAPARTIDA FINANCEIRA` | Contrapartida em recursos financeiros |
| `VALOR REPASSE CONCEDENTE (Arrecadado-SIAFI)` | Valor efetivamente arrecadado no SIAFI |
| `VALOR INGRESSO CONTRAPARTIDA` | Ingresso de contrapartida registrado |
| `VALOR EMPENHADO SIAFI` | Valor empenhado no SIAFI |
| `VALOR LIQUIDADO SIAFI` | Valor liquidado no SIAFI |
| `VALOR PAGO SIAFI` | **Valor já executado/pago** — usado no cálculo de efetividade |
| `% Execução SIAFI (Valor pacheado)` | Percentual de execução pelo valor pago |
| `% Execução SIAFI (Valor desembolsado)` | Percentual de execução pelo valor desembolsado |
| `OPERA POR ORTU` | Indica operação por Ordem de Transferência |
| `VALOR REEMBOLSADO CONCEDENTE +Brasil` | Valor reembolsado via plataforma +Brasil |
| `VALOR INGRESSO CONTRAPARTIDA +Brasil` | Ingresso de contrapartida no +Brasil |
| `VALOR PAGO +Brasil` | Valor pago registrado no +Brasil |
| `VALOR SALDO +Brasil (Valor pacheado)` | Saldo disponível no +Brasil |
| `% Execução +Brasil (Valor pacheado)` | Percentual de execução no +Brasil |
| `% Execução +Brasil (Valor desembolsado)` | Percentual de execução desembolsado no +Brasil |
| `Situação` | Status registrado na planilha (complementa a análise) |
| `Monitoramento Intensivo` | Texto narrativo do monitoramento — **entrada principal do agente** |

---

## Fluxo de Dados em Duas Fases

### Fase 1 — Geração de Perguntas
```
Monitoramento Intensivo (texto)
        ↓
  Agente identifica lacunas
        ↓
  Perguntas por categoria:
  📊 Processo/Contrato | 💰 Recursos | 📄 Documentação
  ⚙️ Andamento | 🚧 Pendências | 🚀 Próximos Passos
```

### Fase 2 — Análise Final
```
Monitoramento Intensivo (texto original)
        +
Respostas do órgão executor
        +
Dados financeiros da planilha
        ↓
  Análise estruturada em 5 dimensões
  + Painel de Efetividade dos Gastos
```

---

## Cálculos de Efetividade

| Indicador | Fórmula |
|-----------|---------|
| Taxa de execução acumulada | `VALOR PAGO SIAFI / VALOR CONCEDENTE * 100` |
| Ritmo necessário | `(VALOR CONCEDENTE - VALOR PAGO SIAFI) / meses_restantes` |
| Ritmo atual | `VALOR PAGO SIAFI / meses_decorridos` |
| Projeção de encerramento | `VALOR PAGO SIAFI + (ritmo_atual * meses_restantes)` |
| Alerta de risco | quando `projeção < VALOR CONCEDENTE * 0.95` |
