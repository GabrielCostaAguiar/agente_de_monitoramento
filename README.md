# 🔍 Agente de Monitoramento de Projetos de Políticas Públicas

Agente de IA Generativa que analisa relatórios de andamento de projetos de políticas públicas, estruturando as informações em **Status**, **Metas**, **Andamento**, **Encaminhamentos/Pendências/Observações** e **Efetividade dos Gastos**.

---

## 💡 O Que é o Agente?

O agente lê e interpreta relatórios de execução de programas públicos e extrai informações-chave de forma estruturada, permitindo acompanhamento claro do progresso, identificação de pendências, análise de conformidade com as metas pactuadas e avaliação da efetividade do planejamento financeiro ao longo da vigência do instrumento.

---

## 🏗️ Estrutura de Análise

O agente organiza cada relatório nas seguintes dimensões:

### 📌 Status
Situação geral do instrumento jurídico ou termo de compromisso, podendo ser classificado como:

- **Em andamento dentro do prazo**
- **Em risco**
- **Atrasado**
- **Concluído**

> **Exemplo:** Para este termo de compromisso está previsto o repasse de recursos ao programa Ensino Médio em Tempo Integral do Governo Federal (EMTI).

---

### 🎯 Metas
Obrigações e objetivos pactuados no instrumento, com indicadores, valores previstos e resultados alcançados.

| Meta | Indicador | Meta Prevista | Resultado Atual | Situação |
|------|-----------|---------------|-----------------|----------|
| Executar recursos do FNDE em manutenção de escolas EMTI | % de execução orçamentária | 100% | Em execução | Em andamento |

---

### 📈 Andamento
Ações realizadas e o estado atual de execução do projeto, com percentual de execução e resultados alcançados por atividade.

> **Exemplo:**
> - Finalizado o projeto para melhoria da infraestrutura tecnológica nas escolas, com aquisição de Chromebooks.
> - Gastos mensais de água e luz de 112 escolas do fomento, com execução média mensal de R$ 4,5 milhões.
> - Finalizado o pagamento da folha dos diretores das escolas de EMTI.
> - Seis laboratórios adquiridos e entregues ainda em 2024.
> - Firmado o contrato nº 9459886/2025 (publicado em 15/04/2025) para aquisição de 32.195 notebooks educacionais Chromebook, distribuídos para 1.097 escolas no segundo semestre de 2025.
> - Novo processo para aquisição de mais 145 laboratórios instruído pela SEE/MG, totalizando R$ 13.130.573,60, com contrato publicado em julho de 2025.
> - Processo de aquisição dos laboratórios finalizado — laboratórios entregues e pagos.

---

### ⚠️ Encaminhamentos / Pendências / Observações
Ações não concluídas, restrições externas, riscos identificados e contexto histórico relevante.

> **Exemplo:**
> - Evento Formativo para Diretores e equipe administrativa e repactuação do saldo residual para o novo programa Tempo Integral **não foram autorizados pelo MEC**.
> - Processo licitatório de formação de gestores iniciado, porém **não finalizado** — declinou após abertura. Substituído por novo processo para aquisição de material educativo de educação financeira, com contrato publicado em 16/09/2025.
> - Instrumento formalizado em anos anteriores, com execução continuada, **sem histórico orçamentário antes de 2023**, pois os recursos de fonte 36 não eram vinculados aos instrumentos jurídicos no SIAFI.

---

### 💰 Efetividade dos Gastos
Com base no **valor total do repasse** e na **vigência do instrumento** (extraídos da planilha de acompanhamento), o agente calcula e avalia a efetividade do planejamento financeiro do projeto.

A análise considera:

- **Taxa de execução acumulada:** percentual do valor repassado já executado em relação ao total previsto
- **Ritmo médio de execução:** valor executado por mês versus o ritmo necessário para cumprir o instrumento dentro da vigência
- **Projeção de encerramento:** estimativa de execução ao fim da vigência com base no ritmo atual
- **Alerta de risco financeiro:** identificação automática quando o ritmo de execução indica risco de devolução de saldo ou descumprimento de metas

> **Exemplo de avaliação:**
> - Valor do repasse: R$ 54.000.000,00
> - Vigência: 01/01/2023 a 31/12/2025 (36 meses)
> - Execução acumulada até out/2025: R$ 46.800.000,00 (86,7%)
> - Ritmo necessário para zerar o saldo: R$ 3.600.000,00/mês
> - Ritmo atual: R$ 4.500.000,00/mês
> - **Avaliação:** execução dentro do planejado — projeção indica encerramento sem saldo residual.

---

## 📋 Modelo de Relatório Periódico

O agente é alimentado por relatórios estruturados no seguinte formato:

**1. Identificação do Projeto**
- Nome do Projeto / Órgão Responsável / Período de Referência / Data do Envio

**2. Status Geral** — situação atual com justificativa

**3. Metas** — tabela com indicadores, metas previstas e resultados

**4. Andamento das Atividades** — descrição, percentual de execução e resultado de cada atividade

**5. Encaminhamentos** — ações a realizar a partir do monitoramento

**6. Pendências** — itens que precisam de resolução para continuidade

**7. Observações Gerais** — mudanças de contexto, riscos e boas práticas

**8. Responsável pelo Preenchimento** — nome, cargo e contato

---

## 🏛️ Arquitetura

| Componente | Tecnologia |
|------------|------------|
| Interface principal | HTML/CSS/JS gerado com IA — servido por [`server.py`](src/server.py) |
| Interface alternativa | Streamlit (`app.py`) |
| LLM | Ollama (modelo local `llama3`) |
| Dados | Planilhas Excel em `data/relatorios/` |

---

## 🖥️ Interface Web (recomendada)

A interface principal é um **single-page app em HTML dark mode**, gerado com auxílio de IA generativa. Ela inclui:

- Sidebar de navegação com 6 seções
- Carregamento automático das planilhas da pasta `data/relatorios/`
- Fluxo guiado em 4 etapas com indicador de progresso
- Painel financeiro com métricas calculadas automaticamente
- Integração direta com a API do Ollama via JavaScript

> A interface [`index.html`](src/index.html) foi inteiramente construída com IA generativa (Claude), sem uso de frameworks front-end externos além do SheetJS para leitura de planilhas Excel no navegador.

---

## 📁 Estrutura do Projeto

```
├── data/
│   └── relatorios/                # Planilhas .xlsx de monitoramento
│
├── docs/                          # Documentação completa
│   ├── 01-documentacao-agente.md  # Caso de uso e persona
│   ├── 02-base-conhecimento.md    # Estratégia de dados e colunas
│   ├── 03-prompts.md              # System prompts e exemplos
│   ├── 04-metricas.md             # Avaliação de qualidade
│   └── 05-pitch.md                # Apresentação do projeto
│
└── src/
    ├── index.html                 # Interface web (gerada com IA)
    ├── server.py                  # Servidor HTTP que serve o HTML e expõe API das planilhas
    ├── app.py                     # Interface alternativa em Streamlit
    └── config.py                  # Constantes, colunas e prompts
```

---

## 🚀 Como Executar

### 1. Instalar Ollama e baixar o modelo

```bash
# Baixar em: ollama.com
# No PowerShell, após instalar:
$env:PATH += ";$env:LOCALAPPDATA\Programs\Ollama"
ollama pull llama3
```

> O Ollama sobe automaticamente em background após a instalação no Windows. Se precisar iniciar manualmente com CORS liberado para o HTML:
> ```powershell
> $env:OLLAMA_ORIGINS = "*"; ollama serve
> ```

### 2. Instalar Dependências Python

```bash
pip install streamlit pandas requests openpyxl
```

### 3. Opção A — Interface Web (recomendada)

```bash
python src/server.py
```

O navegador abre automaticamente em `http://localhost:8080/index.html`. As planilhas de `data/relatorios/` já aparecem no seletor.

### 3. Opção B — Interface Streamlit

```bash
streamlit run src/app.py
```

---

## 📊 Métricas de Avaliação

| Métrica | Objetivo |
|---------|----------|
| Assertividade | O agente extrai corretamente as informações do relatório? |
| Completude | Todas as dimensões (Status, Metas, Andamento, Pendências, Efetividade) foram preenchidas? |
| Coerência | As informações extraídas estão alinhadas com o documento original? |
| Efetividade Financeira | A análise de ritmo de execução está correta em relação ao repasse e vigência? |
| Segurança | O agente evita inferências não suportadas pelo texto (anti-alucinação)? |

---

## 🎬 Diferenciais

- **Estruturado:** Organiza qualquer relatório nas cinco dimensões padronizadas
- **Financeiramente inteligente:** Avalia efetividade dos gastos cruzando execução com repasse e vigência
- **Rastreável:** Cada informação extraída é vinculada ao trecho original do relatório
- **100% Local:** Roda com Ollama, sem enviar dados sensíveis para APIs externas
- **Seguro:** Estratégias de anti-alucinação documentadas — o agente não inventa dados

---

## 📝 Documentação Completa

Toda a documentação técnica, estratégias de prompt e casos de teste estão disponíveis na pasta [`docs/`](docs/).
