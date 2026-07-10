import streamlit as st

def cargar_estilos():

    st.markdown("""
<style>

/* ============================================================
   IMPORTAR FUENTE
============================================================ */

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"]{
    font-family:'Poppins',sans-serif;
}

/* ============================================================
   FONDO
============================================================ */

.stApp{

    background:
    linear-gradient(
        135deg,
        #0F172A,
        #111827,
        #1E293B
    );

}

/* ============================================================
   SIDEBAR
============================================================ */

section[data-testid="stSidebar"]{

    background:#111827;
    border-right:1px solid #334155;

}

/* ============================================================
   TÍTULOS
============================================================ */

h1,h2,h3{

    color:white;
    font-weight:600;

}

/* ============================================================
   TARJETAS
============================================================ */

.card{

    background:rgba(30,41,59,.75);

    backdrop-filter:blur(18px);

    border-radius:20px;

    padding:25px;

    border:1px solid rgba(255,255,255,.08);

    box-shadow:
        0 8px 25px rgba(0,0,0,.35);

    transition:.35s;

}

.card:hover{

    transform:translateY(-5px);

    box-shadow:
        0 20px 40px rgba(37,99,235,.25);

}

/* ============================================================
   BOTONES
============================================================ */

.stButton>button{

    width:100%;

    background:#2563EB;

    color:white;

    border:none;

    border-radius:12px;

    padding:12px;

    font-size:16px;

    font-weight:600;

    transition:.35s;

}

.stButton>button:hover{

    background:#1D4ED8;

    transform:scale(1.03);

}

/* ============================================================
   INPUTS
============================================================ */

.stNumberInput,
.stTextInput{

    border-radius:12px;

}

/* ============================================================
   DATAFRAME
============================================================ */

[data-testid="stDataFrame"]{

    border-radius:15px;

    overflow:hidden;

    border:1px solid #334155;

}

/* ============================================================
   MÉTRICAS
============================================================ */

div[data-testid="metric-container"]{

    background:#1E293B;

    border-radius:18px;

    padding:15px;

    border:1px solid #334155;

    box-shadow:0px 8px 20px rgba(0,0,0,.25);

}

/* ============================================================
   SCROLL
============================================================ */

::-webkit-scrollbar{

    width:10px;

}

::-webkit-scrollbar-thumb{

    background:#2563EB;

    border-radius:20px;

}

::-webkit-scrollbar-track{

    background:#111827;

}

</style>
""", unsafe_allow_html=True)