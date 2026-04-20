import os
import streamlit as st
import pandas as pd
import requests
from datetime import date
from config import (
    OLLAMA_URL, MODEL, OLLAMA_TIMEOUT, LIMIAR_RISCO_EXECUCAO,
    PROMPT_PERGUNTAS, PROMPT_ANALISE, DATA_DIR,
    COL_MONITORAMENTO, COL_PROPONENTE, COL_OBJETO,
    COL_VALOR_CONCEDENTE, COL_PAGO_SIAFI,
    COL_INICIO_VIGENCIA, COL_FIM_VIGENCIA,
)


def listar_planilhas() -> dict[str, str]:
    """Retorna {nome_exibição: caminho_absoluto} das planilhas em DATA_DIR."""
    if not os.path.isdir(DATA_DIR):
        return {}
    return {
        f: os.path.join(DATA_DIR, f)
        for f in sorted(os.listdir(DATA_DIR))
        if f.endswith((".xlsx", ".xls"))
    }


@st.cache_data(show_spinner=False)
def carregar_planilha(caminho: str) -> pd.DataFrame:
    return pd.read_excel(caminho)


def calcular_efetividade(valor_repasse: float, data_inicio: date, data_fim: date, valor_executado: float) -> dict:
    hoje = date.today()
    meses_decorridos = max((hoje.year - data_inicio.year) * 12 + (hoje.month - data_inicio.month), 1)
    meses_restantes = max((data_fim.year - hoje.year) * 12 + (data_fim.month - hoje.month), 0)
    taxa_execucao = (valor_executado / valor_repasse * 100) if valor_repasse > 0 else 0
    ritmo_atual = valor_executado / meses_decorridos if meses_decorridos > 0 else 0
    ritmo_necessario = (valor_repasse - valor_executado) / meses_restantes if meses_restantes > 0 else 0
    projecao = valor_executado + (ritmo_atual * meses_restantes)
    return {
        "taxa_execucao": round(taxa_execucao, 1),
        "ritmo_atual_mensal": round(ritmo_atual, 2),
        "ritmo_necessario_mensal": round(ritmo_necessario, 2),
        "projecao_encerramento": round(projecao, 2),
        "meses_restantes": meses_restantes,
        "em_risco": projecao < valor_repasse * LIMIAR_RISCO_EXECUCAO,
    }


def chamar_ollama(system_prompt: str, user_prompt: str) -> str:
    payload = {"model": MODEL, "prompt": f"{system_prompt}\n\n{user_prompt}", "stream": False}
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=OLLAMA_TIMEOUT)
        response.raise_for_status()
        return response.json().get("response", "Sem resposta do modelo.")
    except requests.exceptions.ConnectionError:
        return "Erro: Ollama não está em execução. Inicie com `ollama serve`."
    except Exception as e:
        return f"Erro ao chamar o modelo: {e}"


def formatar_contexto_financeiro(efetividade: dict, valor_repasse: float, valor_executado: float) -> str:
    return f"""
Dados financeiros do projeto:
- Valor do repasse (VALOR CONCEDENTE): R$ {valor_repasse:,.2f}
- Valor pago (VALOR PAGO SIAFI): R$ {valor_executado:,.2f}
- Taxa de execução: {efetividade['taxa_execucao']}%
- Ritmo atual (média mensal): R$ {efetividade['ritmo_atual_mensal']:,.2f}
- Ritmo necessário para zerar saldo: R$ {efetividade['ritmo_necessario_mensal']:,.2f}
- Projeção ao fim da vigência: R$ {efetividade['projecao_encerramento']:,.2f}
- Meses restantes: {efetividade['meses_restantes']}
- Em risco de saldo residual: {"SIM ⚠️" if efetividade['em_risco'] else "NÃO ✅"}
"""


def extrair_dados_financeiros(linha: pd.Series) -> tuple[float, float, date | None, date | None]:
    valor_repasse = float(linha.get(COL_VALOR_CONCEDENTE, 0) or 0)
    valor_executado = float(linha.get(COL_PAGO_SIAFI, 0) or 0)
    try:
        inicio = pd.to_datetime(linha.get(COL_INICIO_VIGENCIA)).date()
        fim = pd.to_datetime(linha.get(COL_FIM_VIGENCIA)).date()
    except Exception:
        inicio, fim = None, None
    return valor_repasse, valor_executado, inicio, fim


def main():
    st.set_page_config(page_title="Agente de Monitoramento", page_icon="🔍", layout="wide")
    st.title("🔍 Agente de Monitoramento de Políticas Públicas")

    # ── SELEÇÃO DE FONTE ──────────────────────────────────────────────
    planilhas_disponiveis = listar_planilhas()

    fonte = st.radio(
        "Fonte da planilha:",
        ["📁 Usar planilha da pasta data/relatorios", "⬆️ Fazer upload de arquivo"],
        horizontal=True,
    )

    df = None

    if fonte.startswith("📁"):
        if not planilhas_disponiveis:
            st.warning("Nenhuma planilha encontrada em `data/relatorios/`. Coloque arquivos .xlsx lá ou use o upload.")
        else:
            nome_selecionado = st.selectbox(
                "Selecione a planilha:",
                list(planilhas_disponiveis.keys()),
            )
            caminho = planilhas_disponiveis[nome_selecionado]
            with st.spinner(f"Carregando {nome_selecionado}..."):
                df = carregar_planilha(caminho)
            st.success(f"**{nome_selecionado}** — {len(df)} linha(s) carregada(s)")
    else:
        arquivo = st.file_uploader("Carregue a planilha (.xlsx)", type=["xlsx", "xls"])
        if arquivo:
            df = pd.read_excel(arquivo)
            st.success(f"**{arquivo.name}** — {len(df)} linha(s) carregada(s)")

    if df is None:
        st.info("Selecione ou carregue uma planilha para começar.")
        return

    if COL_MONITORAMENTO not in df.columns:
        st.error(f"Coluna '{COL_MONITORAMENTO}' não encontrada. Verifique o arquivo.")
        return

    # ── SELEÇÃO DE PROJETO ────────────────────────────────────────────
    df_com_texto = df[df[COL_MONITORAMENTO].notna() & (df[COL_MONITORAMENTO].astype(str).str.strip() != "")]
    st.caption(f"{len(df_com_texto)} projeto(s) com texto de monitoramento de {len(df)} linhas")

    opcoes = df_com_texto.apply(
        lambda r: f"{r.get(COL_PROPONENTE, 'Sem proponente')} — {str(r.get(COL_OBJETO, ''))[:70]}",
        axis=1,
    ).tolist()

    projeto_idx = st.selectbox("Selecione o projeto para analisar:", range(len(opcoes)), format_func=lambda i: opcoes[i])
    linha = df_com_texto.iloc[projeto_idx]

    with st.expander("📋 Dados brutos do projeto selecionado"):
        st.dataframe(linha.to_frame().T, use_container_width=True)

    st.subheader("📝 Texto de Monitoramento Intensivo")
    st.text_area("Conteúdo da coluna:", value=str(linha.get(COL_MONITORAMENTO, "")), height=200, disabled=True)

    st.divider()

    # ── FASE 1: PERGUNTAS ─────────────────────────────────────────────
    st.subheader("📊 Fase 1 — Perguntas ao Órgão Executor")

    if st.button("🔎 Gerar Perguntas de Monitoramento", type="secondary"):
        with st.spinner("Identificando lacunas e formulando perguntas..."):
            perguntas = chamar_ollama(
                PROMPT_PERGUNTAS,
                f"TEXTO DE MONITORAMENTO:\n{linha.get(COL_MONITORAMENTO, '')}",
            )
        st.session_state["perguntas_geradas"] = perguntas

    if "perguntas_geradas" in st.session_state:
        st.markdown(st.session_state["perguntas_geradas"])

        st.divider()

        # ── FASE 2: RESPOSTAS + ANÁLISE ───────────────────────────────
        st.subheader("💬 Fase 2 — Respostas do Órgão Executor")
        respostas_texto = st.text_area(
            "Cole aqui as respostas fornecidas pelo órgão executor:",
            height=200,
            placeholder="Ex:\n- O termo aditivo foi aprovado em 10/03/2025.\n- O processo licitatório foi iniciado em 15/03/2025...",
        )

        if st.button("🚀 Gerar Análise Final", type="primary"):
            valor_repasse, valor_executado, inicio, fim = extrair_dados_financeiros(linha)

            efetividade = {}
            contexto_financeiro = ""
            if valor_repasse > 0 and inicio and fim:
                efetividade = calcular_efetividade(valor_repasse, inicio, fim, valor_executado)
                contexto_financeiro = formatar_contexto_financeiro(efetividade, valor_repasse, valor_executado)
            else:
                contexto_financeiro = "(Dados financeiros ou datas de vigência ausentes — análise de efetividade não calculada)"

            respostas_bloco = (
                f"\n\nRESPOSTAS DO ÓRGÃO EXECUTOR:\n{respostas_texto}"
                if respostas_texto.strip()
                else "\n\nRESPOSTAS DO ÓRGÃO EXECUTOR: [não fornecidas]"
            )

            user_prompt = (
                f"Analise o texto de monitoramento e as respostas e gere a avaliação estruturada.\n\n"
                f"{contexto_financeiro}"
                f"\nTEXTO DE MONITORAMENTO INTENSIVO:\n{linha.get(COL_MONITORAMENTO, '')}"
                f"{respostas_bloco}"
            )

            with st.spinner("Gerando análise final..."):
                resposta = chamar_ollama(PROMPT_ANALISE, user_prompt)

            st.divider()
            st.subheader("📊 Análise Final Estruturada")

            if efetividade.get("em_risco"):
                st.error("⚠️ Alerta: risco de saldo residual ao fim da vigência com o ritmo atual de execução.")

            st.markdown(resposta)

            if efetividade:
                st.divider()
                st.subheader("📈 Painel Financeiro")
                m1, m2, m3, m4 = st.columns(4)
                m1.metric("Taxa de Execução", f"{efetividade['taxa_execucao']}%")
                m2.metric("Ritmo Atual/Mês", f"R$ {efetividade['ritmo_atual_mensal']:,.0f}")
                m3.metric("Ritmo Necessário/Mês", f"R$ {efetividade['ritmo_necessario_mensal']:,.0f}")
                m4.metric("Projeção Final", f"R$ {efetividade['projecao_encerramento']:,.0f}")


if __name__ == "__main__":
    main()
