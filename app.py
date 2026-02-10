import streamlit as st
import pandas as pd
import plotly.express as px

st.title("NovaRetail Dashboard")

# -------------------
# 1. IMPORT
# -------------------
leads = pd.read_csv(r"C:\Users\malie\OneDrive\Documents\projet\leads_novaretail.csv")
crm = pd.read_csv(r"C:\Users\malie\OneDrive\Documents\projet\crm_novaretail.csv")
campaign = pd.read_csv(r"C:\Users\malie\OneDrive\Documents\projet\campaign_novaretail.csv")

# -------------------
# 2. NETTOYAGE
# -------------------
leads["date"] = pd.to_datetime(leads["date"])

# filtre octobre
leads = leads[(leads["date"] >= "2025-10-01") & (leads["date"] <= "2025-10-31")]

# doublons
leads = leads.drop_duplicates(subset="lead_id")

# jointure
df = leads.merge(crm, on="lead_id")

st.subheader("Données nettoyées")
st.dataframe(df)

# -------------------
# 3. KPI
# -------------------
campaign["CTR"] = campaign["clicks"] / campaign["impressions"]
campaign["conv_rate"] = campaign["conversions"] / campaign["clicks"]
campaign["CPL"] = campaign["cost"] / campaign["conversions"]

ctr = campaign["clicks"].sum() / campaign["impressions"].sum()
conv = campaign["conversions"].sum() / campaign["clicks"].sum()
cpl = campaign["cost"].sum() / campaign["conversions"].sum()

col1,col2,col3 = st.columns(3)
col1.metric("CTR", round(ctr*100,2))
col2.metric("Conversion", round(conv*100,2))
col3.metric("CPL", round(cpl,2))

# -------------------
# 4. ANALYSE
# -------------------
st.subheader("Statistiques")
st.write(campaign.describe())
st.write(df["status"].value_counts())

# -------------------
# 5. VISUELS
# -------------------
fig1 = px.bar(campaign, x="channel", y="CTR", title="CTR par canal")
st.plotly_chart(fig1)

fig2 = px.bar(campaign, x="channel", y="CPL", title="CPL par canal")
st.plotly_chart(fig2)

fig3 = px.pie(df, names="status", title="Statut leads")
st.plotly_chart(fig3)

fig4 = px.histogram(df, x="sector", color="status")
st.plotly_chart(fig4)

# -------------------
# 6. NOTE METIER
# -------------------
st.subheader("Analyse métier")
st.write("""
Emailing est le canal le plus rentable.
LinkedIn génère des clients qualifiés mais coûteux.
Recommandation : renforcer emailing et cibler finance.
""")

# -------------------
# 7. CARNET TECHNIQUE
# -------------------
st.subheader("Carnet technique")
st.write("""
Nettoyage : conversion dates, suppression doublons.
Jointure : leads + CRM.
Calcul KPI marketing.
""")
