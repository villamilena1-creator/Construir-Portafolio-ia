import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="PortafolioIA",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Tema oscuro completo ──────────────────────────────────────
st.markdown("""
<style>
  #MainMenu, footer, header {visibility:hidden;}
  .stApp { background-color: #06090F; }
  .block-container { padding: 0 2rem 2rem; }

  /* Tabs */
  div[data-testid="stTabs"] {
    background: #0D1421;
    border-bottom: 1px solid #1E2D45;
    padding: 0 1rem;
  }
  div[data-testid="stTabs"] button {
    font-size: 13px; font-weight: 600;
    color: #4A6280 !important;
    padding: 14px 20px;
    border-bottom: 2px solid transparent !important;
  }
  div[data-testid="stTabs"] button:hover { color: #E8EDF5 !important; }
  div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #3B82F6 !important;
    border-bottom: 2px solid #3B82F6 !important;
    background: transparent !important;
  }

  /* Botones */
  div[data-testid="stButton"] button {
    background: #0D1421 !important;
    border: 1.5px solid #1E2D45 !important;
    color: #E8EDF5 !important;
    border-radius: 10px !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    transition: all .2s !important;
    padding: 10px 16px !important;
  }
  div[data-testid="stButton"] button:hover {
    border-color: #3B82F6 !important;
    color: #3B82F6 !important;
    background: rgba(59,130,246,0.08) !important;
  }

  /* Botón primario (calcular) */
  div[data-testid="stButton"] button[kind="primary"] {
    background: linear-gradient(135deg,#3B82F6,#2563EB) !important;
    border: none !important;
    color: white !important;
    font-weight: 700 !important;
  }
  div[data-testid="stButton"] button[kind="primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 8px 24px rgba(59,130,246,0.3) !important;
    color: white !important;
  }

  /* Métricas */
  div[data-testid="metric-container"] {
    background: #0D1421 !important;
    border: 1px solid #1E2D45 !important;
    border-radius: 12px !important;
    padding: 16px !important;
  }
  div[data-testid="metric-container"] label { color: #4A6280 !important; font-size:11px !important; text-transform:uppercase; letter-spacing:.8px; }
  div[data-testid="metric-container"] div[data-testid="stMetricValue"] { color: #E8EDF5 !important; font-size:22px !important; font-weight:700 !important; }
  div[data-testid="metric-container"] div[data-testid="stMetricDelta"] { color: #10B981 !important; }

  /* Selectbox / inputs */
  div[data-baseweb="select"] { background: #0D1421 !important; }
  div[data-baseweb="select"] > div { background: #0D1421 !important; border-color: #1E2D45 !important; color: #E8EDF5 !important; border-radius: 9px !important; }
  input[data-baseweb="input"] { background: #0D1421 !important; border-color: #1E2D45 !important; color: #E8EDF5 !important; }
  div[data-testid="stNumberInput"] input { background: #0D1421 !important; color: #E8EDF5 !important; border-color: #1E2D45 !important; border-radius:9px !important; }

  /* Slider */
  div[data-testid="stSlider"] div[data-baseweb="slider"] div { background: #3B82F6 !important; }

  /* Progress bar */
  div[data-testid="stProgressBar"] > div > div { background: linear-gradient(90deg,#3B82F6,#06B6D4) !important; }
  div[data-testid="stProgressBar"] > div { background: #1E2D45 !important; border-radius:4px !important; }

  /* Expander */
  details { background: #0D1421 !important; border: 1px solid #1E2D45 !important; border-radius:10px !important; }
  details summary { color: #8FA3C0 !important; font-size:13px !important; }

  /* Dataframe */
  div[data-testid="stDataFrame"] { border: 1px solid #1E2D45 !important; border-radius:10px !important; overflow:hidden; }

  /* Success / info */
  div[data-testid="stAlert"] { border-radius:10px !important; }

  /* Texto general */
  p, span, label, div { color: #E8EDF5; }
  h1,h2,h3,h4,h5 { color: #E8EDF5 !important; }

  /* Separador */
  hr { border-color: #1E2D45 !important; }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#06090F 0%,#0D1B35 100%);
  padding:28px 32px 20px;margin:0 -2rem 0;
  border-bottom:1px solid #1E2D45;">
  <div style="display:flex;align-items:center;gap:14px;margin-bottom:6px">
    <span style="font-size:30px;font-weight:900;color:#E8EDF5;letter-spacing:-1.5px;font-family:Georgia,serif">
      Portafolio<span style="color:#3B82F6">IA</span>
    </span>
    <span style="font-size:11px;color:#06B6D4;background:rgba(6,182,212,0.1);
      border:1px solid rgba(6,182,212,0.25);padding:3px 10px;border-radius:20px;
      font-family:monospace;letter-spacing:1.5px">MARKOWITZ</span>
    <span style="font-size:11px;color:#06B6D4;background:rgba(6,182,212,0.1);
      border:1px solid rgba(6,182,212,0.25);padding:3px 10px;border-radius:20px;
      font-family:monospace;letter-spacing:1.5px">MONTE CARLO</span>
    <span style="margin-left:auto;font-size:11px;color:#4A6280;font-family:monospace">
      ● 15 activos &nbsp;·&nbsp; 6 clases &nbsp;·&nbsp; datos sintéticos
    </span>
  </div>
  <p style="color:#4A6280;font-size:13px;margin:0">
    Optimización de portafolios con IA · Diplomado IA Financiera 2025
  </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

# ── Datos ─────────────────────────────────────────────────────
ACTIVOS = pd.DataFrame([
  dict(id="ECO", nombre="Ecopetrol",            clase="Acciones BVC",  ret=14.2, vol=28.0, div=6.8,  beta=1.32, sharpe=0.31),
  dict(id="GRU", nombre="Grupo Nutresa",         clase="Acciones BVC",  ret=11.8, vol=19.0, div=3.2,  beta=0.81, sharpe=0.67),
  dict(id="BAR", nombre="Bancolombia Pref.",     clase="Acciones BVC",  ret=13.2, vol=22.0, div=5.5,  beta=0.95, sharpe=0.35),
  dict(id="ISA", nombre="ISA",                   clase="Acciones BVC",  ret=10.9, vol=16.0, div=4.1,  beta=0.72, sharpe=0.31),
  dict(id="SPY", nombre="SPDR S&P 500",          clase="ETFs",          ret=12.6, vol=17.0, div=1.3,  beta=1.00, sharpe=0.42),
  dict(id="QQQ", nombre="Invesco QQQ (Nasdaq)",  clase="ETFs",          ret=18.9, vol=24.0, div=0.6,  beta=1.18, sharpe=0.58),
  dict(id="VWO", nombre="Vanguard Emergentes",   clase="ETFs",          ret=9.8,  vol=21.0, div=2.8,  beta=1.05, sharpe=0.23),
  dict(id="GLD", nombre="SPDR Gold",             clase="ETFs",          ret=8.3,  vol=14.0, div=0.0,  beta=-0.02,sharpe=0.21),
  dict(id="TES", nombre="TES Colombia 2030",     clase="Bonos",         ret=11.8, vol=6.0,  div=11.8, beta=-0.10,sharpe=1.05),
  dict(id="COB", nombre="Bono Corp. Col.",        clase="Bonos",         ret=13.4, vol=8.0,  div=13.4, beta=0.05, sharpe=0.74),
  dict(id="UST", nombre="US Treasury 10Y",       clase="Bonos",         ret=4.3,  vol=5.0,  div=4.3,  beta=-0.15,sharpe=-0.24),
  dict(id="BTC", nombre="Bitcoin",               clase="Criptomonedas", ret=61.2, vol=72.0, div=0.0,  beta=1.45, sharpe=0.78),
  dict(id="ETH", nombre="Ethereum",              clase="Criptomonedas", ret=49.8, vol=81.0, div=0.0,  beta=1.52, sharpe=0.55),
  dict(id="FIR", nombre="FIC Inmobiliario Col.", clase="Finca Raíz",    ret=9.7,  vol=10.0, div=7.2,  beta=0.48, sharpe=0.42),
  dict(id="VNQ", nombre="VNQ REIT USA",          clase="Finca Raíz",    ret=8.8,  vol=18.0, div=3.8,  beta=0.82, sharpe=0.18),
])

PERFILES = {
  "conservador": dict(
    label="Conservador", emoji="🟡", color="#F59E0B",
    ret=10.8, vol=8.3, sharpe=0.63, mc_p10=134, mc_p50=186, mc_p90=264, prob=91.2,
    desc="Preservar el capital. Horizonte < 3 años. Baja tolerancia a pérdidas.",
    pesos={"TES Colombia 2030":35,"Bono Corp. Col.":25,"US Treasury 10Y":15,
           "FIC Inmobiliario Col.":10,"SPDR S&P 500":8,"SPDR Gold":5,"Bancolombia Pref.":2}
  ),
  "moderado": dict(
    label="Moderado", emoji="🔵", color="#3B82F6",
    ret=12.4, vol=14.4, sharpe=0.48, mc_p10=128, mc_p50=219, mc_p90=412, prob=87.6,
    desc="Equilibrio entre crecimiento y seguridad. Horizonte 3-7 años.",
    pesos={"SPDR S&P 500":20,"Bancolombia Pref.":12,"Grupo Nutresa":10,
           "TES Colombia 2030":18,"Bono Corp. Col.":12,"FIC Inmobiliario Col.":10,
           "Invesco QQQ (Nasdaq)":8,"SPDR Gold":6,"ISA":4}
  ),
  "agresivo": dict(
    label="Agresivo", emoji="🟣", color="#8B5CF6",
    ret=20.9, vol=29.3, sharpe=0.53, mc_p10=87, mc_p50=426, mc_p90=1820, prob=79.3,
    desc="Maximizar retornos con alta volatilidad. Horizonte > 7 años.",
    pesos={"Invesco QQQ (Nasdaq)":22,"Ecopetrol":12,"SPDR S&P 500":15,
           "Bitcoin":10,"Ethereum":6,"Grupo Nutresa":8,
           "Bancolombia Pref.":8,"Bono Corp. Col.":8,"VNQ REIT USA":7,"Vanguard Emergentes":4}
  )
}

PREGUNTAS = [
  dict(q="⏱️  ¿Cuánto tiempo planeas mantener tu inversión sin tocarla?",
       opts=["Menos de 1 año","Entre 1 y 3 años","Entre 3 y 7 años","Más de 7 años"],
       pts=[0,1,2,3]),
  dict(q="📉  Si tu portafolio cae un 20% en un mes, ¿qué harías?",
       opts=["Vendo todo para no perder más","Espero a que se recupere",
             "Analizo antes de decidir","Compro más, es una oportunidad"],
       pts=[0,1,2,3]),
  dict(q="💰  ¿Qué % de tus ingresos mensuales puedes destinar a inversión?",
       opts=["Menos del 5%","Entre el 5% y 15%","Más del 15%"],
       pts=[0,1,3]),
  dict(q="📚  ¿Cuál es tu experiencia previa en inversiones?",
       opts=["Ninguna, apenas empiezo","Básica, conozco algunos productos",
             "Intermedia, he invertido antes","Avanzada, manejo portafolios"],
       pts=[0,1,2,3]),
  dict(q="🚨  ¿Necesitas disponer de este dinero en los próximos 12 meses?",
       opts=["Sí, es posible que lo necesite","Tal vez, no estoy seguro",
             "No, es dinero que puedo dejar invertido"],
       pts=[0,1,3]),
]

PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#0D1421",
    font_color="#E8EDF5",
    font_family="sans-serif",
)
GRID = dict(gridcolor="#1E2D45", zerolinecolor="#1E2D45")

# ── Tabs ──────────────────────────────────────────────────────
t1, t2, t3, t4 = st.tabs([
    "🤖  Diagnóstico de Perfil",
    "📊  Dashboard de Mercado",
    "🧮  Calculadora",
    "📦  Universo de Activos",
])

# ════════════════════════════════════════════════════════════
# TAB 1 — WIZARD
# ════════════════════════════════════════════════════════════
with t1:
    if "wstep"  not in st.session_state: st.session_state.wstep  = 0
    if "wscore" not in st.session_state: st.session_state.wscore = 0
    if "wresp"  not in st.session_state: st.session_state.wresp  = []

    step = st.session_state.wstep

    # Header de la sección
    st.markdown("""
    <div style="background:#0D1421;border:1px solid #1E2D45;border-radius:14px;
      padding:20px 24px;margin-bottom:20px">
      <div style="display:flex;align-items:center;gap:12px;margin-bottom:6px">
        <div style="width:40px;height:40px;border-radius:50%;
          background:linear-gradient(135deg,#3B82F6,#8B5CF6);
          display:flex;align-items:center;justify-content:center;font-size:20px">🤖</div>
        <div>
          <div style="font-weight:700;font-size:15px;color:#E8EDF5">Diagnóstico de Perfil de Riesgo</div>
          <div style="font-size:12px;color:#4A6280;font-family:monospace">
            5 preguntas · Motor local · Sin API · 100% gratis
          </div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(step / len(PREGUNTAS),
                text=f"Pregunta {min(step+1, len(PREGUNTAS))} de {len(PREGUNTAS)}")
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    if step < len(PREGUNTAS):
        p = PREGUNTAS[step]
        st.markdown(f"<h3 style='color:#E8EDF5;margin-bottom:16px'>{p['q']}</h3>",
                    unsafe_allow_html=True)
        cols = st.columns(2)
        for i, opt in enumerate(p["opts"]):
            if cols[i % 2].button(opt, key=f"w{step}_{i}", use_container_width=True):
                st.session_state.wscore += p["pts"][i]
                st.session_state.wresp.append(opt)
                st.session_state.wstep += 1
                st.rerun()

        if st.session_state.wresp:
            st.markdown("<hr style='border-color:#1E2D45;margin:20px 0'>", unsafe_allow_html=True)
            st.markdown("<p style='color:#4A6280;font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:.8px'>Respuestas anteriores</p>", unsafe_allow_html=True)
            for j, r in enumerate(st.session_state.wresp):
                st.markdown(
                    f"<div style='background:#0D1421;border:1px solid #1E2D45;border-radius:8px;"
                    f"padding:10px 14px;margin-bottom:6px;font-size:13px'>"
                    f"<span style='color:#4A6280'>{PREGUNTAS[j]['q']}</span><br>"
                    f"<span style='color:#10B981'>✅ {r}</span></div>",
                    unsafe_allow_html=True
                )
    else:
        sc   = st.session_state.wscore
        pkey = "conservador" if sc<=4 else "moderado" if sc<=9 else "agresivo"
        p    = PERFILES[pkey]

        badge_colors = {"conservador":"#F59E0B","moderado":"#3B82F6","agresivo":"#8B5CF6"}
        bc = badge_colors[pkey]
        st.markdown(f"""
        <div style="background:#0D1421;border:1px solid {bc}44;border-left:4px solid {bc};
          border-radius:12px;padding:20px 24px;margin-bottom:20px">
          <div style="font-size:11px;color:{bc};font-family:monospace;font-weight:700;
            text-transform:uppercase;letter-spacing:1px;margin-bottom:6px">Perfil detectado</div>
          <div style="font-size:26px;font-weight:900;color:#E8EDF5;margin-bottom:4px">
            {p['emoji']} {p['label']}
          </div>
          <div style="font-size:13px;color:#8FA3C0">{p['desc']}</div>
        </div>
        """, unsafe_allow_html=True)

        c1,c2,c3,c4 = st.columns(4)
        c1.metric("Retorno Anual",   f"{p['ret']}%",  "esperado")
        c2.metric("Volatilidad",     f"{p['vol']}%",  "anual")
        c3.metric("Sharpe Ratio",    str(p['sharpe']), "RF=5.5%")
        c4.metric("P50 Monte Carlo", f"${p['mc_p50']}M", "en 10 años")

        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

        col_alloc, col_mc = st.columns(2)
        with col_alloc:
            fig = go.Figure(go.Bar(
                x=list(p["pesos"].values()), y=list(p["pesos"].keys()),
                orientation="h", marker_color=bc,
                text=[f"{v}%" for v in p["pesos"].values()],
                textposition="outside", textfont=dict(color="#E8EDF5")
            ))
            fig.update_layout(**PLOT_LAYOUT, height=300, title="📊 Asignación sugerida",
                margin=dict(l=0,r=60,t=40,b=0),
                xaxis=dict(visible=False, **GRID),
                yaxis=dict(autorange="reversed", **GRID))
            st.plotly_chart(fig, use_container_width=True)

        with col_mc:
            fig2 = go.Figure()
            for esc, val, color in [
                ("P10 Pesimista", p["mc_p10"], "#EF4444"),
                ("P50 Esperado",  p["mc_p50"], bc),
                ("P90 Optimista", p["mc_p90"], "#10B981")
            ]:
                fig2.add_bar(name=esc, x=[esc], y=[val], marker_color=color,
                             text=[f"${val}M"], textposition="outside",
                             textfont=dict(color="#E8EDF5"))
            fig2.update_layout(**PLOT_LAYOUT, height=300, title="🎲 Monte Carlo — $100M COP · 10 años",
                margin=dict(l=0,r=0,t=40,b=0), barmode="group",
                xaxis=dict(**GRID), yaxis=dict(title="$M COP", **GRID),
                legend=dict(orientation="h", y=-0.2, font_size=11))
            st.plotly_chart(fig2, use_container_width=True)

        with st.expander("📋 Ver todas tus respuestas"):
            for j, r in enumerate(st.session_state.wresp):
                st.markdown(f"**{PREGUNTAS[j]['q']}**  \n✅ {r}")

        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        if st.button("↺  Repetir diagnóstico"):
            st.session_state.wstep  = 0
            st.session_state.wscore = 0
            st.session_state.wresp  = []
            st.rerun()

# ════════════════════════════════════════════════════════════
# TAB 2 — DASHBOARD
# ════════════════════════════════════════════════════════════
with t2:
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Activos analizados",  "15",    "6 clases")
    c2.metric("Mejor retorno",       "61.2%", "Bitcoin")
    c3.metric("Menor volatilidad",   "5.0%",  "US Treasury")
    c4.metric("Mejor Sharpe",        "1.05",  "TES Colombia")
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        fig = px.scatter(ACTIVOS, x="vol", y="ret", color="clase", size=[16]*15,
            hover_name="nombre", text="id",
            color_discrete_map={"Acciones BVC":"#1D4ED8","ETFs":"#0891B2",
                                 "Bonos":"#059669","Criptomonedas":"#9333EA","Finca Raíz":"#B45309"})
        fig.update_traces(textposition="top center", textfont_size=9)
        fig.update_layout(**PLOT_LAYOUT, height=340, title="📊 Retorno vs Volatilidad",
            margin=dict(l=0,r=0,t=40,b=0),
            xaxis=dict(title="Volatilidad (%)", **GRID),
            yaxis=dict(title="Retorno (%)", **GRID),
            legend=dict(font_size=11, bgcolor="rgba(0,0,0,0)"))
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        vols = np.linspace(5, 80, 60)
        rets = 5.5 + (vols/80)*18 + np.sin(vols/8)*1.2
        fig2 = go.Figure()
        fig2.add_scatter(x=vols, y=rets, mode="lines", name="Frontera Eficiente",
                         line=dict(color="#3B82F6", width=2.5))
        for pk, pd_ in PERFILES.items():
            fig2.add_scatter(x=[pd_["vol"]], y=[pd_["ret"]],
                mode="markers+text", name=pd_["label"],
                marker=dict(size=13, color=pd_["color"]),
                text=[pd_["emoji"]+" "+pd_["label"]],
                textposition="top center", textfont=dict(size=11))
        fig2.update_layout(**PLOT_LAYOUT, height=340, title="📐 Frontera Eficiente — Markowitz",
            margin=dict(l=0,r=0,t=40,b=0),
            xaxis=dict(title="Volatilidad (%)", **GRID),
            yaxis=dict(title="Retorno (%)", **GRID),
            legend=dict(font_size=11, bgcolor="rgba(0,0,0,0)"))
        st.plotly_chart(fig2, use_container_width=True)

    col_c, col_d = st.columns(2)
    with col_c:
        pm = PERFILES["moderado"]
        fig3 = go.Figure(go.Pie(
            labels=list(pm["pesos"].keys()), values=list(pm["pesos"].values()),
            hole=0.45, textinfo="label+percent",
            marker=dict(colors=["#1D4ED8","#0891B2","#059669","#9333EA","#B45309",
                                  "#3B82F6","#06B6D4","#10B981","#F59E0B"])
        ))
        fig3.update_layout(**PLOT_LAYOUT, height=320,
            title="💰 Asignación Perfil Moderado",
            margin=dict(l=0,r=0,t=40,b=0), showlegend=False)
        st.plotly_chart(fig3, use_container_width=True)

    with col_d:
        mc_df = pd.DataFrame([
            dict(Perfil="Conservador",Escenario="P10 Pesimista",Valor=134),
            dict(Perfil="Conservador",Escenario="P50 Esperado", Valor=186),
            dict(Perfil="Conservador",Escenario="P90 Optimista",Valor=264),
            dict(Perfil="Moderado",   Escenario="P10 Pesimista",Valor=128),
            dict(Perfil="Moderado",   Escenario="P50 Esperado", Valor=219),
            dict(Perfil="Moderado",   Escenario="P90 Optimista",Valor=412),
            dict(Perfil="Agresivo",   Escenario="P10 Pesimista",Valor=87),
            dict(Perfil="Agresivo",   Escenario="P50 Esperado", Valor=426),
            dict(Perfil="Agresivo",   Escenario="P90 Optimista",Valor=1820),
        ])
        fig4 = px.bar(mc_df, x="Perfil", y="Valor", color="Escenario", barmode="group",
            color_discrete_map={"P10 Pesimista":"#EF4444","P50 Esperado":"#3B82F6","P90 Optimista":"#10B981"})
        fig4.update_layout(**PLOT_LAYOUT, height=320,
            title="🎲 Monte Carlo — $100M COP · 10 años",
            margin=dict(l=0,r=0,t=40,b=0),
            xaxis=dict(**GRID), yaxis=dict(title="$M COP", **GRID),
            legend=dict(font_size=11, bgcolor="rgba(0,0,0,0)", orientation="h", y=-0.2))
        st.plotly_chart(fig4, use_container_width=True)

# ════════════════════════════════════════════════════════════
# TAB 3 — CALCULADORA
# ════════════════════════════════════════════════════════════
with t3:
    col_form, col_res = st.columns([1,2])
    with col_form:
        st.markdown("<h4 style='color:#E8EDF5;margin-bottom:16px'>⚙️ Parámetros</h4>",
                    unsafe_allow_html=True)
        perfil_sel = st.selectbox("Perfil de Riesgo",
                                  ["🟡 Conservador","🔵 Moderado","🟣 Agresivo"])
        capital   = st.number_input("Capital Inicial (COP)", 1_000_000, 5_000_000_000,
                                    50_000_000, step=1_000_000, format="%d")
        horizonte = st.slider("Horizonte (años)", 1, 30, 10)
        aporte_m  = st.number_input("Aportación Mensual (COP)", 0, 50_000_000,
                                    500_000, step=100_000, format="%d")
        calcular  = st.button("⚡  Calcular Proyección", type="primary",
                               use_container_width=True)

    with col_res:
        if calcular:
            pkey = perfil_sel.split()[-1].lower()
            p    = PERFILES[pkey]
            r    = p["ret"] / 100
            vals = [capital]
            for _ in range(horizonte):
                vals.append(vals[-1]*(1+r) + aporte_m*12)
            final = vals[-1]

            st.markdown(f"""
            <div style="background:#0D1421;border:1px solid {p['color']}44;
              border-left:4px solid {p['color']};border-radius:12px;
              padding:18px 22px;margin-bottom:16px">
              <div style="font-size:11px;color:{p['color']};font-family:monospace;
                text-transform:uppercase;letter-spacing:1px;margin-bottom:4px">
                Valor proyectado — {p['label']}
              </div>
              <div style="font-size:32px;font-weight:900;color:#E8EDF5">
                ${final/1e6:,.1f}M COP
              </div>
              <div style="font-size:12px;color:#4A6280;margin-top:2px">
                en {horizonte} años · capital ${capital/1e6:.1f}M + aportes ${aporte_m*12/1e6:.2f}M/año
              </div>
            </div>
            """, unsafe_allow_html=True)

            cc1,cc2,cc3 = st.columns(3)
            cc1.metric("Retorno Anual", f"{p['ret']}%")
            cc2.metric("Volatilidad",   f"{p['vol']}%")
            cc3.metric("Sharpe",        str(p["sharpe"]))
            st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

            fig = go.Figure()
            fig.add_scatter(
                x=list(range(horizonte+1)), y=[v/1e6 for v in vals],
                mode="lines+markers", line=dict(color=p["color"], width=2.5),
                marker=dict(size=5, color=p["color"]),
                fill="tozeroy", fillcolor=p["color"]+"22", name="Valor esperado"
            )
            fig.update_layout(**PLOT_LAYOUT, height=300,
                title="📈 Trayectoria del Capital",
                margin=dict(l=0,r=0,t=40,b=0),
                xaxis=dict(title="Año", **GRID),
                yaxis=dict(title="Valor ($M COP)", **GRID))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.markdown("""
            <div style="background:#0D1421;border:1px solid #1E2D45;border-radius:12px;
              padding:60px 32px;text-align:center;margin-top:20px">
              <div style="font-size:48px;margin-bottom:14px">📈</div>
              <div style="font-size:18px;font-weight:700;color:#E8EDF5;margin-bottom:8px">
                Tu proyección aparecerá aquí
              </div>
              <div style="font-size:13px;color:#4A6280">
                Configura los parámetros y haz clic en <strong style="color:#3B82F6">Calcular Proyección</strong>
              </div>
            </div>
            """, unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════
# TAB 4 — UNIVERSO DE ACTIVOS
# ════════════════════════════════════════════════════════════
with t4:
    clase_f = st.selectbox("Filtrar por clase",
                           ["Todas"] + sorted(ACTIVOS["clase"].unique().tolist()))
    df_show = ACTIVOS if clase_f=="Todas" else ACTIVOS[ACTIVOS["clase"]==clase_f]
    st.markdown(f"<p style='color:#4A6280;font-size:12px;margin-bottom:8px'>"
                f"{len(df_show)} activos · datos sintéticos · RF = 5.5% (TES Colombia 2025)</p>",
                unsafe_allow_html=True)
    st.dataframe(
        df_show.rename(columns={
            "id":"ID","nombre":"Nombre","clase":"Clase",
            "ret":"Retorno %","vol":"Volatilidad %",
            "div":"Dividendo %","beta":"Beta","sharpe":"Sharpe"
        }).set_index("ID"),
        use_container_width=True, height=480,
        column_config={
            "Retorno %":     st.column_config.ProgressColumn("Retorno %",     min_value=0, max_value=65),
            "Volatilidad %": st.column_config.ProgressColumn("Volatilidad %", min_value=0, max_value=85),
            "Sharpe":        st.column_config.NumberColumn("Sharpe", format="%.2f"),
            "Beta":          st.column_config.NumberColumn("Beta",   format="%.2f"),
        }
    )
