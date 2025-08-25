import streamlit as st
import networkx as nx
import plotly.graph_objects as go
import pandas as pd
import numpy as np

# ----------------- GOD KNOWLEDGE TOP -----------------
st.set_page_config(page_title="Agentic Multi-Cloud Architect", layout="wide")
st.title("🤖 Agentic Multi-Cloud Architect Simulator – Azure + GCP + Dataiku")

# ----------------- Sidebar Inputs & Demo -----------------
st.sidebar.header("Agent Input Parameters")
demo = st.sidebar.selectbox("Select Demo Scenario", ["--None--","Simple ML","Heavy Containers","Full Serverless","High Security","AI Intensive","Hybrid Enterprise"])
sliders = {k:5 for k in ["num_services","containers","serverless","ml_complexity","security","ci_cd","dataiku","cost","scalability","ai"]}

# Demo presets
if demo=="Simple ML": sliders.update({"num_services":3,"ml_complexity":4,"dataiku":6,"ci_cd":5})
elif demo=="Heavy Containers": sliders.update({"containers":9,"num_services":6,"serverless":2})
elif demo=="Full Serverless": sliders.update({"serverless":9,"containers":2,"num_services":5})
elif demo=="High Security": sliders.update({"security":10,"ci_cd":8,"num_services":4})
elif demo=="AI Intensive": sliders.update({"ai":9,"ml_complexity":8,"dataiku":7})
elif demo=="Hybrid Enterprise": sliders.update({"num_services":7,"containers":6,"serverless":4,"ai":5,"ml_complexity":6})

st.sidebar.subheader("Customize Parameters")
for k in sliders.keys(): sliders[k]=st.sidebar.slider(k.replace("_"," ").title(),0 if k in ["containers","serverless","dataiku","ai"] else 1,10,sliders[k])

# ----------------- AGENTS -----------------
def architecture_agent(sliders):
    G = nx.DiGraph()
    G.add_node("Cloud Entry")
    for i in range(sliders["num_services"]): G.add_node(f"Service_{i+1}"); G.add_edge("Cloud Entry",f"Service_{i+1}")
    return G

def ml_agent(G,sliders):
    pipeline = ["Dataiku","Ingest","FeatureEng","Train","Deploy","Monitor"]
    for i,n in enumerate(pipeline): G.add_node(n); G.add_edge(pipeline[i-1] if i>0 else "Cloud Entry", n)
    return G

def cicd_agent(G):
    steps=["Repo","Build","Deploy_CICD","Monitor_CICD"]
    for i,n in enumerate(steps): G.add_node(n); G.add_edge(steps[i-1] if i>0 else "Cloud Entry",n)
    return G

def security_agent(G,sliders):
    sec=["Sec_Net","Sec_ID","Sec_Vuln","EndUser"]
    for i,n in enumerate(sec): G.add_node(n); G.add_edge(sec[i-1] if i>0 else "Monitor_CICD",n)
    return G

def ai_agent(sliders):
    return f"AI Integration Level {sliders['ai']}/10, recommended LLM usage simulated"

def fmea_agent(sliders):
    comps=["Service","Dataiku","Ingest","FeatureEng","Train","Deploy","Monitor","CI/CD","Security"]
    fm=["Crash","Pipeline Fail","Data Error","Feature Error","Train Error","Deploy Error","Monitor Fail","CI/CD Error","Sec Misconfig"]
    S=[6+sliders["containers"]//2,7,6,6+sliders["ml_complexity"]//2,7,7,6,8,9-sliders["security"]//2]
    O=[5,4+sliders["dataiku"]//2,5,5,5+sliders["ml_complexity"]//2,4,4,4+sliders["ci_cd"]//3,3+sliders["serverless"]//2]
    D=[5+sliders["ci_cd"]//3,6-sliders["dataiku"]//3,5,5,5,4+sliders["ci_cd"]//2,5,4,5]
    RPN=[s*o*d for s,o,d in zip(S,O,D)]
    return pd.DataFrame({"Component":comps,"Failure Mode":fm,"Severity":S,"Occurrence":O,"Detection":D,"RPN":RPN})

# ----------------- BUILD FULL ARCHITECTURE -----------------
G=architecture_agent(sliders)
G=ml_agent(G,sliders)
G=cicd_agent(G)
G=security_agent(G,sliders)

# ----------------- Plotly Interactive Graph -----------------
pos=nx.spring_layout(G,seed=42)
edge_x,edge_y=[],[]
for e in G.edges():
    x0,y0=pos[e[0]]
    x1,y1=pos[e[1]]
    edge_x+=[x0,x1,None]; edge_y+=[y0,y1,None]
edge_trace=go.Scatter(x=edge_x,y=edge_y,line=dict(width=1,color='#888'),hoverinfo='none',mode='lines')
node_x,node_y,node_text=[],[],[]
for node in G.nodes():
    x,y=pos[node]; node_x.append(x); node_y.append(y); node_text.append(node)
node_trace=go.Scatter(x=node_x,y=node_y,text=node_text,mode='markers+text',hoverinfo='text',
                      marker=dict(color='skyblue',size=30,line_width=2))
fig=go.Figure(data=[edge_trace,node_trace])
fig.update_layout(showlegend=False,hovermode='closest',margin=dict(b=20,l=5,r=5,t=40))
st.subheader("🤖 Agentic Cloud Architecture Diagram")
st.plotly_chart(fig,use_container_width=True)

# ----------------- Architect Explanation -----------------
st.subheader("Architect Explanation by Agentic AI")
st.markdown(f"""
- Services: {sliders['num_services']}, Containers: {sliders['containers']}/10, Serverless: {sliders['serverless']}/10
- ML/Dataiku: {sliders['ml_complexity']}/10, Dataiku Integration: {sliders['dataiku']}/10
- CI/CD Automation: {sliders['ci_cd']}/10
- Security: {sliders['security']}/10
- Cost Efficiency: {sliders['cost']}/10, Scalability: {sliders['scalability']}/10
- AI Integration: {sliders['ai']}/10
- AI Agent Advice: {ai_agent(sliders)}
""")

# ----------------- Real-time FMEA -----------------
st.subheader("Real-time FMEA Analysis")
st.dataframe(fmea_agent(sliders))

# ----------------- UL Footer -----------------
st.markdown("""
### 📜 About UL (Underwriters Laboratories)
1. UL ensures global product and system safety, compliance, and risk mitigation.
2. Multi-cloud architectures must align with UL standards for security, scalability, and governance.
3. Security layers, CI/CD pipelines, and ML/Dataiku workflows simulated follow **UL-compliant thought process**.
4. Production would require real APIs (Dataiku, Terraform, Azure/GCP SDKs, Wiz/Qualys).
""")

# ----------------- COSMIC BLESSING -----------------
st.markdown("**May this knowledge guide architects to build secure, scalable, and intelligent cloud systems.**")
st.markdown("**UL standards and enterprise principles simulated for learning and decision support.**")
