import streamlit as st
from groq import Groq
import fitz  # PyMuPDF
import os
from dotenv import load_dotenv

load_dotenv()

# ─── Configuration ────────────────────────────────────────────────────────────
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

st.set_page_config(
    page_title="PDF Summarizer AI",
    page_icon="📄",
    layout="centered"
)

# ─── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stButton>button {
        background: linear-gradient(135deg, #7c3aed, #a78bfa);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 12px 30px;
        font-size: 1.1rem;
        font-weight: 600;
        width: 100%;
    }
    .summary-box {
        background: rgba(124,58,237,0.08);
        border: 1px solid rgba(124,58,237,0.3);
        border-radius: 15px;
        padding: 25px;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown("<h1 style='text-align:center'>📄✨ PDF Summarizer AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray'>Résumez vos documents PDF avec l'intelligence artificielle</p>", unsafe_allow_html=True)
st.divider()

# ─── Upload ───────────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("📤 Importe ton fichier PDF", type=["pdf"])

# ─── Options ──────────────────────────────────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    language = st.selectbox("🌍 Langue du résumé", [
        "français", "anglais", "arabe", "espagnol"
    ])
with col2:
    style = st.selectbox("📝 Style du résumé", [
        "détaillé", "court et concis", "académique", "simplifié pour un débutant"
    ])

# ─── Fonctions ────────────────────────────────────────────────────────────────
def extract_text(pdf_file):
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text[:15000], len(doc)

def generate_summary(text, language, style):
    prompt = f"""Tu es un expert en analyse de documents techniques.

Voici le contenu du document :

{text}

Fais un résumé {style} en {language} avec :
- le sujet principal
- les points clés
- les données importantes
- une conclusion
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=2000
    )
    return response.choices[0].message.content

# ─── Bouton principal ─────────────────────────────────────────────────────────
if uploaded_file:
    st.success(f"✅ Fichier chargé : **{uploaded_file.name}**")

    if st.button("✨ Générer le résumé"):
        with st.spinner("🤖 Groq AI analyse votre document..."):
            try:
                text, num_pages = extract_text(uploaded_file)

                if not text.strip():
                    st.error("❌ Impossible d'extraire le texte de ce PDF.")
                else:
                    summary = generate_summary(text, language, style)
                    st.divider()
                    st.markdown(f"**📄 Nombre de pages :** {num_pages}")
                    st.markdown("### 📊 Résumé généré")
                    st.markdown(f"<div class='summary-box'>{summary}</div>",
                                unsafe_allow_html=True)
                    st.download_button(
                        label="💾 Télécharger le résumé",
                        data=summary,
                        file_name="resume.txt",
                        mime="text/plain"
                    )
            except Exception as e:
                st.error(f"❌ Erreur : {str(e)}")
else:
    st.info("👆 Commence par importer un fichier PDF")