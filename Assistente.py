import streamlit as st
import pandas as pd

st.set_page_config(page_title="DADOS QUE IMPULSIONAM AI", layout="wide")

st.title(" IMPULSIONE SEU NEGÓCIO COM AI")
st.subheader("Transformando métricas em decisões inteligentes")

df = pd.read_csv("dados.csv")

st.header("📊 Dashboard")

st.dataframe(df)

# Métricas gerais
total_vendas = df["Vendas"].sum()
total_cliques = df["Cliques"].sum()
media_conversao = df["Conversao"].mean()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total de Vendas", f"{total_vendas:,}")

with col2:
    st.metric("Total de Cliques", f"{total_cliques:,}")

with col3:
    st.metric("Conversão Média", f"{media_conversao:.1f}%")

# Gráfico
st.header("Comparativo de Vendas")
st.bar_chart(df.set_index("Produto")["Vendas"])

produto_top = df.loc[df["Vendas"].idxmax()]
produto_baixo = df.loc[df["Vendas"].idxmin()]
melhor_conv = df.loc[df["Conversao"].idxmax()]

st.header("Destaques")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Mais Vendido", produto_top["Produto"])

with col2:
    st.metric("Menor Venda", produto_baixo["Produto"])

with col3:
    st.metric("Melhor Conversão", melhor_conv["Produto"])

st.header(" Insights da IA")

st.success(
    f"{produto_top['Produto']} lidera as vendas. Considere aumentar os investimentos em divulgação."
)

st.info(
    f"{melhor_conv['Produto']} possui a melhor taxa de conversão ({melhor_conv['Conversao']}%)."
)

st.warning(
    f"{produto_baixo['Produto']} está com desempenho abaixo dos demais. Avalie promoções ou ajustes na estratégia."
)

st.header("Recomendações")

st.write(f"✅ Escalar campanhas do {produto_top['Produto']}")
st.write(f"✅ Estudar o que torna o {melhor_conv['Produto']} mais eficiente")
st.write(f"✅ Revisar estratégia de marketing do {produto_baixo['Produto']}")

