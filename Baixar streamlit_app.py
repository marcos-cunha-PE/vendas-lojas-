import pandas as pd
import streamlit as st

st.set_page_config(page_title="Vendas por Estado", page_icon="📊", layout="wide")
st.title("📊 Painel de Vendas por Estado")
st.caption("Análise demonstrativa baseada nos valores de vendas do projeto vendas-lojas-.")

# Valores presentes no projeto original no GitHub.
dados = {
    "Estado": ["PE", "SP", "RJ", "BA", "MG", "SP", "PE", "BA", "SP", "RJ"],
    "Valor da venda": [80.0, 180.0, 150.0, 250.0, 80.0, 220.0, 150.0, 180.0, 250.0, 80.0],
}
df = pd.DataFrame(dados)

estados = sorted(df["Estado"].unique())
selecionados = st.multiselect("Filtrar por estado", estados, default=estados)
filtrado = df[df["Estado"].isin(selecionados)]

faturamento = filtrado["Valor da venda"].sum()
col1, col2, col3 = st.columns(3)
col1.metric("Faturamento total", f"R$ {faturamento:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
col2.metric("Quantidade de vendas", len(filtrado))
col3.metric("Estados selecionados", len(selecionados))

st.subheader("Faturamento por estado")
if filtrado.empty:
    st.info("Selecione pelo menos um estado para visualizar os resultados.")
else:
    resumo = (filtrado.groupby("Estado", as_index=False)["Valor da venda"]
              .sum().sort_values("Valor da venda", ascending=False))
    st.bar_chart(resumo.set_index("Estado"))
    st.subheader("Resumo por estado")
    st.dataframe(resumo, use_container_width=True, hide_index=True)

st.subheader("Vendas individuais")
st.dataframe(filtrado.reset_index(drop=True), use_container_width=True, hide_index=True)
st.download_button("Baixar vendas filtradas (CSV)", filtrado.to_csv(index=False).encode("utf-8-sig"),
                   file_name="vendas_filtradas.csv", mime="text/csv")
