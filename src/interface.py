
import asyncio
import html
from pathlib import Path

import httpx
import streamlit as st


# ============================================================
# CONFIGURATION
# ============================================================

API_URL = "http://127.0.0.1:8000/ask"


# ============================================================
# DESIGN CLAIR ET LISIBLE
# ============================================================

st.markdown(
    """
<style>

:root {
    color-scheme: light;
    --fond: #F8FAFC;
    --sidebar: #EFF6FF;
    --carte: #FFFFFF;
    --bordure: #CBD5E1;
    --bleu: #2563EB;
    --texte: #0F172A;
    --secondaire: #475569;
}

/* FOND PRINCIPAL */

html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #F8FAFC !important;
    color: #0F172A !important;
}

[data-testid="stHeader"] {
    background: #F8FAFC !important;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 6rem;
}

h1, h2, h3, h4, p {
    color: #0F172A;
}

/* BARRE LATERALE */

[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {
    background: #EFF6FF !important;
    color: #0F172A !important;
}

[data-testid="stSidebar"] {
    border-right: 1px solid #CBD5E1 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] a {
    color: #0F172A !important;
}

.sidebar-brand {
    padding: 12px 0 18px;
}

[data-testid="stSidebar"] .sidebar-brand-name {
    font-size: 1.45rem;
    font-weight: 800;
    color: #0F172A !important;
}

[data-testid="stSidebar"] .sidebar-brand-name span {
    color: #2563EB !important;
}

[data-testid="stSidebar"] .sidebar-subtitle {
    color: #475569 !important;
    font-size: 0.83rem;
    margin-top: 6px;
}

[data-testid="stSidebar"] .sidebar-section {
    color: #1E40AF !important;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin: 22px 0 12px;
}

[data-testid="stSidebar"] .sidebar-panel {
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 15px;
}

[data-testid="stSidebar"] .sidebar-stat {
    color: #2563EB !important;
    font-size: 2rem;
    font-weight: 800;
}

[data-testid="stSidebar"] .sidebar-stat-label {
    color: #334155 !important;
    font-size: 0.85rem;
    margin-top: 6px;
}

[data-testid="stSidebar"] .sidebar-format {
    color: #1E40AF !important;
    font-size: 0.8rem;
    margin-top: 14px;
}

/* ARCHITECTURE RAG */

[data-testid="stSidebar"] .architecture-line {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    padding: 9px 0;
    border-bottom: 1px solid #CBD5E1 !important;
    font-size: 0.84rem;
}

[data-testid="stSidebar"] .architecture-line:last-child {
    border-bottom: none !important;
}

[data-testid="stSidebar"] .architecture-name {
    color: #334155 !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] .architecture-value {
    color: #0F172A !important;
    font-weight: 700 !important;
    text-align: right;
}

/* EN-TETE */

.hero {
    background: linear-gradient(
        120deg,
        #DBEAFE 0%,
        #EFF6FF 55%,
        #FFFFFF 100%
    );
    border: 1px solid #BFDBFE;
    border-radius: 24px;
    padding: 32px 35px;
    margin-bottom: 28px;
}

.hero-label {
    display: inline-block;
    background: #DBEAFE;
    border: 1px solid #93C5FD;
    color: #1E40AF !important;
    padding: 7px 13px;
    border-radius: 50px;
    font-size: 0.77rem;
    font-weight: 700;
    margin-bottom: 18px;
}

.hero-title {
    color: #0F172A !important;
    font-size: clamp(1.8rem, 4vw, 2.7rem);
    font-weight: 800;
    line-height: 1.25;
    margin-bottom: 14px;
}

.hero-title span {
    color: #2563EB !important;
}

.hero-description {
    color: #334155 !important;
    font-size: 0.97rem;
    line-height: 1.8;
    max-width: 750px;
}

/* ACCUEIL */

.welcome-card {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 24px;
}

.welcome-title {
    color: #0F172A !important;
    font-size: 1.15rem;
    font-weight: 700;
    margin-bottom: 10px;
}

.welcome-description {
    color: #475569 !important;
    font-size: 0.92rem;
    line-height: 1.75;
}

.section-label {
    color: #1E40AF !important;
    font-size: 1rem;
    font-weight: 700;
    margin: 18px 0 14px;
}

/* BOUTONS */

div.stButton > button {
    background: #2563EB !important;
    color: #FFFFFF !important;
    border: 1px solid #1D4ED8 !important;
    border-radius: 13px !important;
    padding: 12px 15px !important;
    min-height: 60px;
    white-space: normal !important;
    transition: all 0.2s ease;
}

div.stButton > button *,
[data-testid="stSidebar"] div.stButton > button * {
    color: #FFFFFF !important;
}

div.stButton > button:hover {
    background: #1E40AF !important;
    border-color: #1E40AF !important;
}

[data-testid="stSidebar"] div.stButton > button {
    background: #2563EB !important;
    color: #FFFFFF !important;
    min-height: 48px;
}

[data-testid="stSidebar"] div.stButton > button:hover {
    background: #1E40AF !important;
}

/* CONVERSATION */

[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    color: #0F172A !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 19px !important;
    padding: 18px 20px !important;
    margin-bottom: 17px !important;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4,
[data-testid="stChatMessage"] td,
[data-testid="stChatMessage"] th {
    color: #0F172A !important;
    line-height: 1.8;
}

[data-testid="stChatMessage"] a {
    color: #1D4ED8 !important;
}

[data-testid="stChatMessageAvatarUser"] {
    background: #2563EB !important;
    color: #FFFFFF !important;
}

[data-testid="stChatMessageAvatarAssistant"] {
    background: #1E40AF !important;
    color: #FFFFFF !important;
}

/* SOURCES SCIENTIFIQUES */

[data-testid="stExpander"] {
    background: #EFF6FF !important;
    color: #0F172A !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 15px !important;
    overflow: hidden;
    margin-top: 16px;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {
    color: #1E40AF !important;
    font-weight: 650;
}

[data-testid="stExpander"] [data-testid="stCaptionContainer"] p {
    color: #475569 !important;
}

.source-card {
    background: #FFFFFF !important;
    border: 1px solid #BFDBFE;
    border-radius: 15px;
    padding: 18px 20px;
    margin: 14px 0;
}

.source-card-title {
    color: #0F172A !important;
    font-size: 0.94rem;
    font-weight: 700;
    line-height: 1.6;
    overflow-wrap: anywhere;
    margin-bottom: 13px;
}

.source-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 15px;
}

.source-tag {
    display: inline-block;
    background: #DBEAFE !important;
    border: 1px solid #93C5FD;
    border-radius: 7px;
    color: #1E40AF !important;
    padding: 5px 10px;
    font-size: 0.76rem;
    font-weight: 600;
}

.source-excerpt-label {
    color: #1D4ED8 !important;
    font-size: 0.79rem;
    font-weight: 700;
    margin-bottom: 10px;
}

.source-excerpt {
    color: #334155 !important;
    font-size: 0.89rem;
    line-height: 1.8;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    border-top: 1px solid #CBD5E1;
    padding-top: 13px;
}

/* BARRE DE QUESTION */

[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
[data-testid="stChatInputContainer"] {
    background: #F8FAFC !important;
}

[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #2563EB !important;
    border-radius: 17px !important;
}

[data-testid="stChatInput"] [data-baseweb="textarea"] {
    background: #FFFFFF !important;
}

[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    caret-color: #0F172A !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
}

[data-testid="stChatInput"] button {
    background: #DBEAFE !important;
    color: #2563EB !important;
}

/* INFORMATIONS */

[data-testid="stAlert"] {
    background: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p {
    color: #1E3A8A !important;
}

[data-testid="stSpinner"] p {
    color: #334155 !important;
}

/* PIED DE PAGE */

.footer-note {
    color: #475569 !important;
    font-size: 0.79rem;
    line-height: 1.7;
    text-align: center;
    margin-top: 25px;
}

[data-testid="stSidebar"] .sidebar-footer {
    color: #475569 !important;
    font-size: 0.75rem;
    line-height: 1.7;
    margin-top: 18px;
}

hr {
    border-color: #CBD5E1 !important;
}

/* ADAPTATION AUX PETITS ECRANS */

@media (max-width: 768px) {
    .hero {
        padding: 23px 20px;
    }

    .block-container {
        padding-top: 1rem;
    }
}

</style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# FONCTION POUR AFFICHER LE HTML SANS ERREUR
# ============================================================

def afficher_html(contenu):
    """
    Affiche un bloc HTML sans indentation susceptible
    d'être interprétée comme un bloc de code Markdown.
    """
    st.markdown(
        contenu.strip(),
        unsafe_allow_html=True,
    )


# ============================================================
# COMMUNICATION ASYNCHRONE AVEC FASTAPI
# ============================================================

async def interroger_api(question):

    async with httpx.AsyncClient(timeout=300.0) as client:

        reponse = await client.post(
            API_URL,
            json={"question": question},
        )

        reponse.raise_for_status()

        return reponse.json()


# ============================================================
# HISTORIQUE DES CONVERSATIONS
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ============================================================
# IDENTIFICATION DU FORMAT
# ============================================================

def obtenir_format(document):

    extension = Path(document).suffix.lower()

    if extension == ".pdf":
        return "PDF", "📕"

    if extension in {".html", ".htm"}:
        return "HTML", "🌐"

    if extension == ".docx":
        return "DOCX", "📝"

    return "Document", "📄"


# ============================================================
# AFFICHAGE DES SOURCES SCIENTIFIQUES
# ============================================================

def afficher_sources(sources):

   
    if not sources:
        return

    with st.expander(
        f"📚 Consulter les sources scientifiques ({len(sources)})"
    ):

        st.caption(
            "Ces passages ont été retrouvés par recherche "
            "sémantique et reranking. Ils constituent le "
            "contexte documentaire transmis au modèle. "
            "Tous ne sont pas nécessairement cités dans la réponse."
        )

        for source in sources:

            numero = source.get("numero", "?")

            document = str(
                source.get("document") or "Document inconnu"
            )

            extrait = str(
                source.get("extrait") or ""
            )

            chunk_id = source.get("chunk_id", "?")

            numero_page = source.get("numero_page")

            format_document, icone = obtenir_format(document)

            # Sécurisation des textes HTML

            numero_html = html.escape(str(numero))

            document_html = html.escape(document)

            chunk_html = html.escape(str(chunk_id))

            extrait_html = html.escape(
                extrait if extrait else "Extrait indisponible."
            )

            # Construction des étiquettes

            tags = [
                f'<span class="source-tag">'
                f'{html.escape(format_document)}'
                f'</span>'
            ]

            if (
                format_document == "PDF"
                and numero_page is not None
            ):

                page_html = html.escape(str(numero_page))

                tags.append(
                    f'<span class="source-tag">'
                    f'Page {page_html}'
                    f'</span>'
                )

            tags.append(
                f'<span class="source-tag">'
                f'Chunk {chunk_html}'
                f'</span>'
            )

            # Construction de la carte documentaire

            carte_html = (
                '<div class="source-card">'
                '<div class="source-card-title">'
                f'{icone} Source {numero_html} — {document_html}'
                '</div>'
                '<div class="source-tags">'
                f'{"".join(tags)}'
                '</div>'
                '<div class="source-excerpt-label">'
                'EXTRAIT SCIENTIFIQUE'
                '</div>'
                '<div class="source-excerpt">'
                f'{extrait_html}'
                '</div>'
                '</div>'
            )

            afficher_html(carte_html)


# ============================================================
# BARRE LATERALE
# ============================================================

with st.sidebar:

    afficher_html(
        '<div class="sidebar-brand">'
        '<div class="sidebar-brand-name">'
        '🧠 Web<span>Cognitive</span>'
        '</div>'
        '<div class="sidebar-subtitle">'
        'Scientific Knowledge Assistant'
        '</div>'
        '</div>'
    )

    afficher_html(
        '<div class="sidebar-section">'
        'Corpus scientifique'
        '</div>'
    )

    afficher_html(
        '<div class="sidebar-panel">'
        '<div class="sidebar-stat">35</div>'
        '<div class="sidebar-stat-label">'
        'Documents scientifiques indexés'
        '</div>'
        '<div class="sidebar-format">'
        'PDF · HTML · DOCX'
        '</div>'
        '</div>'
    )

    afficher_html(
        '<div class="sidebar-section">'
        'Architecture RAG'
        '</div>'
    )

    architecture = [
        ("Base vectorielle", "ChromaDB"),
        ("Embeddings", "MiniLM"),
        ("Reranking", "Cross-Encoder"),
        ("Modèle LLM", "Qwen 2.5"),
        ("Exécution locale", "Ollama"),
        ("API", "FastAPI"),
    ]

    lignes_architecture = ""

    for nom, valeur in architecture:

        lignes_architecture += (
            '<div class="architecture-line">'
            '<span class="architecture-name">'
            f'{html.escape(nom)}'
            '</span>'
            '<span class="architecture-value">'
            f'{html.escape(valeur)}'
            '</span>'
            '</div>'
        )

    afficher_html(
        '<div class="sidebar-panel">'
        f'{lignes_architecture}'
        '</div>'
    )

    afficher_html(
        '<div class="sidebar-section">'
        'Conversation'
        '</div>'
    )

    if st.button(
        "✦ Nouvelle conversation",
        use_container_width=True,
        key="nouvelle_conversation",
    ):

        st.session_state.messages = []

        st.rerun()

    afficher_html(
        '<div class="sidebar-footer">'
        'WebCognitive Engine'
        '<br>'
        'Projet universitaire · RAG local'
        '</div>'
    )


# ============================================================
# EN-TETE PRINCIPAL
# ============================================================

afficher_html(
    '<div class="hero">'
    '<div class="hero-label">'
    '✦ ASSISTANT SCIENTIFIQUE · RAG LOCAL'
    '</div>'
    '<div class="hero-title">'
    'Explorez la médecine<br>'
    '<span>de demain.</span>'
    '</div>'
    '<div class="hero-description">'
    'Découvrez comment les jumeaux numériques '
    'transforment le diagnostic, le suivi et les '
    'traitements médicaux. Interrogez un corpus '
    'scientifique grâce à une intelligence artificielle '
    'locale et consultez les sources documentaires '
    'de chaque réponse.'
    '</div>'
    '</div>'
)


# ============================================================
# QUESTIONS SUGGEREES
# ============================================================

question_suggeree = None

if not st.session_state.messages:

    afficher_html(
        '<div class="welcome-card">'
        '<div class="welcome-title">'
        '✨ Bienvenue dans WebCognitive Engine'
        '</div>'
        '<div class="welcome-description">'
        'Posez une question sur les jumeaux numériques '
        'en médecine. L’assistant recherche les passages '
        'pertinents dans le corpus, génère une réponse '
        'et affiche les références scientifiques utilisées '
        'comme contexte.'
        '</div>'
        '</div>'
    )

    afficher_html(
        '<div class="section-label">'
        '💡 Pour commencer, essayez une question'
        '</div>'
    )

    exemples = [
        "Qu'est-ce qu'un jumeau numérique en médecine ?",
        "Comment améliorer la médecine personnalisée ?",
        "Quelles sont les limites des jumeaux numériques ?",
    ]

    colonnes = st.columns(3, gap="medium")

    for index, (colonne, exemple) in enumerate(
        zip(colonnes, exemples)
    ):

        with colonne:

            if st.button(
                exemple,
                use_container_width=True,
                key=f"exemple_{index}",
            ):

                question_suggeree = exemple


# ============================================================
# AFFICHAGE DE L'HISTORIQUE
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["contenu"])

        if message["role"] == "assistant":

            afficher_sources(
                message.get("sources", [])
            )


# ============================================================
# BARRE DE SAISIE
# ============================================================

question_saisie = st.chat_input(
    "Posez votre question sur les jumeaux numériques..."
)

question = question_suggeree or question_saisie


# ============================================================
# TRAITEMENT D'UNE NOUVELLE QUESTION
# ============================================================

if question:

    st.session_state.messages.append({
        "role": "user",
        "contenu": question,
    })

    with st.chat_message("user"):

        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Recherche des documents et génération "
            "de la réponse..."
        ):

            try:

                resultat = asyncio.run(
                    interroger_api(question)
                )

                reponse = resultat.get(
                    "reponse",
                    "Aucune réponse générée.",
                )

                sources = resultat.get(
                    "sources",
                    [],
                )

                st.markdown(reponse)

                afficher_sources(sources)

            except httpx.ConnectError:

                reponse = (
                    "Impossible de joindre l'API FastAPI. "
                    "Vérifiez que le serveur est démarré "
                    "sur http://127.0.0.1:8000."
                )

                sources = []

                st.error(reponse)

            except httpx.HTTPStatusError as erreur:

                reponse = (
                    f"Erreur de l'API : "
                    f"{erreur.response.status_code}"
                )

                sources = []

                st.error(reponse)

            except httpx.TimeoutException:

                reponse = (
                    "Le traitement a dépassé le délai autorisé. "
                    "Réessayez dans quelques instants."
                )

                sources = []

                st.error(reponse)

            except Exception as erreur:

                reponse = (
                    f"Erreur inattendue : {erreur}"
                )

                sources = []

                st.error(reponse)

    st.session_state.messages.append({
        "role": "assistant",
        "contenu": reponse,
        "sources": sources,
    })


# ============================================================
# PIED DE PAGE
# ============================================================

afficher_html(
    '<div class="footer-note">'
    'WebCognitive Engine · Intelligence artificielle locale'
    '<br>'
    'Les réponses sont générées automatiquement à partir '
    'd’un corpus scientifique. Vérifiez les sources '
    'avant toute utilisation médicale.'
    '</div>'
)
