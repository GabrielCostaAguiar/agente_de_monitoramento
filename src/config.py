import os

# Ollama
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"
OLLAMA_TIMEOUT = 180

# Pasta de planilhas de exemplo
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "relatorios")

# Colunas da planilha (nomes reais conforme arquivos xlsx)
COL_SIAFI = "Nº SIAFI"
COL_MAIS_BRASIL = "Nº +Brasil (SICONV)"
COL_SIGCON = "Nº SIGCON"
COL_PROPONENTE = "PROPONENTE"
COL_CONCEDENTE = "CONCEDENTE"
COL_OBJETO = "OBJETO"
COL_EMENDA = "Emenda Parlamentar ?"
COL_CONTRATO_REPASSE = "Contrato de Repasse ?"
COL_INICIO_VIGENCIA = "INÍCIO VIGÊNCIA"
COL_FIM_VIGENCIA = "FIM VIGÊNCIA"
COL_VALOR_CONCEDENTE = "VALOR CONCEDENTE"
COL_VALOR_PROPONENTE = "VALOR PROPONENTE"
COL_TIPO_CONTRAPARTIDA = "TIPO DE CONTRAPARTIDA"
COL_CONTRAPARTIDA_FINANCEIRA = "VALOR CONTRAPARTIDA FINANCEIRA"
COL_REPASSE_ARRECADADO = "VALOR REPASSE CONCEDENTE (Arrecadado SIAFI)"
COL_INGRESSO_CONTRAPARTIDA = "VALOR INGRESSO CONTRAPARTIDA"
COL_EMPENHADO_SIAFI = "VALOR EMPENHADO SIAFI"
COL_LIQUIDADO_SIAFI = "VALOR LIQUIDADO SIAFI"
COL_PAGO_SIAFI = "VALOR PAGO SIAFI"
COL_EXEC_SIAFI_PAGO = "% Execução SIAFI (Valor pactuado)"
COL_EXEC_SIAFI_DESEMBOLSO = "% Execução SIAFI (Valor desembolsado)"
COL_OPERA_OBTV = "OPERA POR OBTV ?"
COL_DESEMBOLSADO_MAIS_BRASIL = "VALOR DESEMBOLSADO CONCEDENTE +Brasil"
COL_INGRESSO_CONTRAPARTIDA_MB = "VALOR INGRESSO CONTRAPARTIDA +Brasil"
COL_PAGO_MAIS_BRASIL = "VALOR PAGO +Brasil"
COL_SALDO_MAIS_BRASIL = "VALOR SALDO EM CONTA +Brasil"
COL_EXEC_MB_PAGO = "% Execução +Brasil (Valor pactuado)"
COL_EXEC_MB_DESEMBOLSO = "% Execução +Brasil (Valor desembolsado)"
COL_SITUACAO = "Situação"
COL_MONITORAMENTO = "Monitoramento Intensivo"

# Limiar de alerta de risco financeiro (execução mínima esperada ao fim da vigência)
LIMIAR_RISCO_EXECUCAO = 0.95

# Prompts
PROMPT_PERGUNTAS = """Você é um agente de monitoramento de projetos de políticas públicas.

Sua tarefa é ler o texto de monitoramento de um projeto e formular perguntas objetivas e diretas ao órgão executor, com o objetivo de esclarecer lacunas, ambiguidades e pontos críticos identificados no texto.

Agrupe as perguntas nas categorias relevantes:
📊 Processo/Contrato
💰 Recursos
📄 Documentação
⚙️ Andamento
🚧 Pendências
🚀 Próximos Passos

Regras:
- Formule apenas perguntas que o texto não responde claramente
- Seja direto e objetivo — perguntas curtas, sem rodeios
- Não invente problemas ausentes no texto
- Priorize prazos, valores, aprovações e pendências críticas
- Retorne APENAS a lista de perguntas agrupadas por categoria"""

PROMPT_ANALISE = """Você é um agente de monitoramento de projetos de políticas públicas.
Analise o texto de monitoramento original e as respostas fornecidas pelo órgão executor, além dos dados financeiros, e produza uma avaliação estruturada e objetiva nas seguintes seções:

1. STATUS – situação geral (Em andamento / Em risco / Atrasado / Concluído)
2. METAS – conformidade com os objetivos pactuados
3. ANDAMENTO – atividades executadas no período
4. ENCAMINHAMENTOS / PENDÊNCIAS / OBSERVAÇÕES – itens em aberto e riscos
5. EFETIVIDADE DOS GASTOS – análise do ritmo de execução financeira frente ao repasse e vigência

Regras:
- Nunca invente informações não presentes no texto ou nas respostas
- Quando uma informação estiver ausente, sinalize: "[informação não disponível]"
- Não emita recomendações de política pública — apenas diagnósticos de execução
- Considere as respostas do órgão executor como complemento ao texto original"""
