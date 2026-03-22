import streamlit as st

st.title("📊 Revenue Planning Simulator")

st.sidebar.header("Inputs")

meta = st.sidebar.number_input("Meta de Receita", value=100000)
ticket = st.sidebar.number_input("Ticket Médio", value=500)
conversao = st.sidebar.slider("Taxa de Conversão (%)", 0, 100, 10) / 100
leads = st.sidebar.number_input("Leads por vendedor", value=100)
vendedores = st.sidebar.number_input("Número de vendedores", value=5)

receita = vendedores * leads * conversao * ticket
gap = meta - receita

st.subheader("Resultados")

st.write(f"Receita projetada: R$ {receita:,.2f}")
st.write(f"Gap para meta: R$ {gap:,.2f}")

vendedores_necessarios = meta / (leads * conversao * ticket) if conversao > 0 else 0

st.write(f"Vendedores necessários: {vendedores_necessarios:.1f}")