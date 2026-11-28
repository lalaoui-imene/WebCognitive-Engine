
import streamlit as st

# ============================================================
# WEBCOGNITIVE ENGINE - APPLICATION PRINCIPALE
# ============================================================

st.set_page_config(
    page_title="WebCognitive Engine",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DESIGN GLOBAL - THEME CLAIR
# ============================================================

st.markdown(
    """
    <style>

    /* Fond principal */

    .stApp {
        background-color: #F8FAFC !important;
        color: #0F172A !important;
    }

    [data-testid="stHeader"] {
        background-color: #F8FAFC !important;
    }

    /* Barre latérale */

    [data-testid="stSidebar"],
    [data-testid="stSidebar"] > div,
    [data-testid="stSidebarContent"] {
        background-color: #EFF6FF !important;
        color: #0F172A !important;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid #CBD5E1 !important;
    }

    /* Textes de la navigation */

    [data-testid="stSidebarNav"] a,
    [data-testid="stSidebarNav"] p,
    [data-testid="stSidebarNav"] span {
        color: #0F172A !important;
    }

    /* Titre du menu */

    [data-testid="stSidebarNav"] {
        color: #1E40AF !important;
    }

    /* Page sélectionnée */

    [data-testid="stSidebarNav"] a[aria-current="page"] {
        background-color: #DBEAFE !important;
        border-radius: 9px;
    }

    [data-testid="stSidebarNav"] a[aria-current="page"] span {
        color: #1D4ED8 !important;
        font-weight: 700 !important;
    }

    /* Survol des pages */

    [data-testid="stSidebarNav"] a:hover {
        background-color: #E0EDFF !important;
        border-radius: 9px;
    }

    /* Titres */

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #0F172A !important;
    }

    /* Icônes de la barre latérale */

    [data-testid="stSidebar"] svg {
        color: #334155 !important;
    }

    /* Séparateurs */

    [data-testid="stSidebar"] hr {
        border-color: #CBD5E1 !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# NAVIGATION
# ============================================================

assistant = st.Page(
    "interface.py",
    title="Assistant scientifique",
    icon="🧠",
    default=True
)

analyse = st.Page(
    "dashboard.py",
    title="Analyse du corpus",
    icon="📊"
)

navigation = st.navigation(
    {
        "WEBCOGNITIVE ENGINE": [
            assistant,
            analyse
        ]
    },
    position="sidebar"
)

navigation.run()
