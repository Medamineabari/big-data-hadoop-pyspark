import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Amazon Reviews Dashboard", page_icon="🛍️", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("/home/thinkpad/Reviews.csv", on_bad_lines="skip", engine="python")
    df = df[df["Score"].astype(str).str.match("^[1-5]$")]
    df["Score"] = df["Score"].astype(int)
    df["Date"] = pd.to_datetime(df["Time"], unit="s", errors="coerce")
    df["Annee"] = df["Date"].dt.year
    return df.dropna(subset=["ProductId", "UserId", "Score"])

df = load_data()

st.title("🛍️ Amazon Fine Food Reviews — Dashboard")
st.markdown("**Dataset :** 568 454 avis | **Cluster :** Hadoop 3 DataNodes | **Analyse :** PySpark")
st.divider()

col1, col2, col3, col4 = st.columns(4)
col1.metric("📝 Total Avis", f"{len(df):,}")
col2.metric("⭐ Note Moyenne", f"{df['Score'].mean():.2f} / 5")
col3.metric("🛒 Produits uniques", f"{df['ProductId'].nunique():,}")
col4.metric("👥 Reviewers uniques", f"{df['UserId'].nunique():,}")
st.divider()

st.subheader("⭐ KPI 1 — Distribution des notes")
dist = df["Score"].value_counts().sort_index().reset_index()
dist.columns = ["Note", "Nombre Avis"]
col1, col2 = st.columns([2, 1])
with col1:
    fig1 = px.bar(dist, x="Note", y="Nombre Avis", color="Note", color_continuous_scale="Blues", title="Nombre d avis par note")
    st.plotly_chart(fig1, use_container_width=True)
with col2:
    fig2 = px.pie(dist, values="Nombre Avis", names="Note", title="Repartition des notes")
    st.plotly_chart(fig2, use_container_width=True)
st.divider()

st.subheader("🏆 KPI 2 — Top produits les mieux notes")
top_prod = df.groupby("ProductId").agg(Note_Moyenne=("Score","mean"), Nombre_Avis=("Score","count")).reset_index()
top_prod = top_prod[top_prod["Nombre_Avis"] >= 50].sort_values("Note_Moyenne", ascending=False).head(10)
top_prod["Note_Moyenne"] = top_prod["Note_Moyenne"].round(2)
fig3 = px.bar(top_prod, x="ProductId", y="Note_Moyenne", color="Note_Moyenne", color_continuous_scale="Teal", title="Top 10 produits les mieux notes")
st.plotly_chart(fig3, use_container_width=True)
st.divider()

st.subheader("👥 KPI 3 — Top reviewers les plus actifs")
top_users = df.groupby("UserId").agg(Nombre_Avis=("Score","count"), Note_Moyenne=("Score","mean")).reset_index()
top_users = top_users.sort_values("Nombre_Avis", ascending=False).head(10)
top_users["Note_Moyenne"] = top_users["Note_Moyenne"].round(2)
fig4 = px.bar(top_users, x="UserId", y="Nombre_Avis", color="Note_Moyenne", color_continuous_scale="Oranges", title="Top 10 reviewers")
st.plotly_chart(fig4, use_container_width=True)
st.divider()

st.subheader("📈 Analyse prospective — Evolution par annee")
annee = df.groupby("Annee").agg(Nombre_Avis=("Score","count"), Note_Moyenne=("Score","mean")).reset_index().dropna()
annee["Note_Moyenne"] = annee["Note_Moyenne"].round(2)
col1, col2 = st.columns(2)
with col1:
    fig5 = px.line(annee, x="Annee", y="Nombre_Avis", markers=True, title="Nombre d avis par annee", color_discrete_sequence=["#1F4E79"])
    fig5.update_traces(line_width=3, marker_size=8)
    st.plotly_chart(fig5, use_container_width=True)
with col2:
    fig6 = px.line(annee, x="Annee", y="Note_Moyenne", markers=True, title="Note moyenne par annee", color_discrete_sequence=["#2E75B6"])
    fig6.update_traces(line_width=3, marker_size=8)
    fig6.update_yaxes(range=[1, 5])
    st.plotly_chart(fig6, use_container_width=True)
st.divider()

st.subheader("🐘 Etat du cluster Hadoop")
col1, col2, col3 = st.columns(3)
col1.metric("NameNode", "Active", "healthy")
col2.metric("DataNodes", "3 Live", "+datanode3 ajoute")
col3.metric("Capacite HDFS", "2.95 TB", "3 noeuds")
