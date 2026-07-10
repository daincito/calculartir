import streamlit as st

#=====================================================
# TARJETA
#=====================================================

# def tarjeta(titulo, valor, icono="", color="#2563EB"):

#     st.markdown(f"""
#     <div style="
#         background:linear-gradient(145deg,#1E293B,#111827);
#         border-left:6px solid {color};
#         border-radius:18px;
#         padding:18px;
#         margin-bottom:10px;
#         box-shadow:0 8px 25px rgba(0,0,0,.25);
#         min-height:135px;
#     ">

#         <div style="
#             font-size:18px;
#             color:#CBD5E1;
#             font-weight:500;
#         ">

#             {icono} {titulo}

#         </div>

#         <div style="
#             margin-top:18px;
#             font-size:32px;
#             color:white;
#             font-weight:bold;
#         ">

#             {valor}

#         </div>

#     </div>

#     """, unsafe_allow_html=True)

def tarjeta(titulo, valor, icono="", color="#2563EB"):

    html = f"""
<div style="background:linear-gradient(145deg,#1E293B,#111827);
border-left:6px solid {color};
border-radius:18px;
padding:18px;
margin-bottom:10px;
box-shadow:0 8px 25px rgba(0,0,0,.25);
min-height:135px;">

<div style="font-size:18px;color:#CBD5E1;font-weight:500;">
{icono} {titulo}
</div>

<div style="
margin-top:18px;
font-size:32px;
color:white;
font-weight:bold;
height:80px;
display:flex;
align-items:center;
">
{valor}
</div>

</div>
"""

    st.markdown(html, unsafe_allow_html=True)