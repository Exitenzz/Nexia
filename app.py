import streamlit as st
from google import genai

# --- CONFIGURATION DU SYSTÈME ---
# Colle ta clé API entre les guillemets ci-dessous
API_KEY = "AIzaSyC6nMPyG2oKK95PuTRLnIcSc5M3GP1pLh4"

# Initialisation du client Nexia
try:
    client = genai.Client(api_key=API_KEY)
except:
    st.error("Clé API manquante ou invalide.")

# --- INTERFACE STYLE "GROK/APP" ---
st.set_page_config(page_title="Nexia AI", page_icon="⚡")

st.markdown("""
    <style>
    .stApp { background-color: #ffffff; }
    .stChatFloatingInputContainer { background-color: #f0f2f5; border-radius: 30px; padding: 10px; }
    div[data-testid="stChatMessage"] { 
        border-radius: 20px; 
        margin-bottom: 10px; 
        padding: 15px;
    }
    /* Style Nexia (IA) */
    div[data-testid="stChatMessageContent"]:has(div:contains("Nexia")) {
        background-color: #f0f2f5;
        color: black;
    }
    </style>
""", unsafe_allow_html=True)

# Titre discret
st.markdown("<h1 style='text-align: center; color: #000; letter-spacing: 2px;'>NEXIA</h1>", unsafe_allow_html=True)

# --- LOGIQUE DE MÉMOIRE ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage des messages passés
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- INTERACTION RÉELLE ---
if prompt := st.chat_input("Posez une question à Nexia..."):
    # 1. Afficher le message utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Réponse de Nexia via ton code Gemini
    with st.chat_message("assistant"):
        with st.spinner("Nexia réfléchit..."):
            try:
                # Instruction de personnalité intégrée
                context = f"Tu es Nexia, une IA experte en code et très directe. Réponds à : {prompt}"
                
                response = client.models.generate_content(
                    model="gemini-2.0-flash", 
                    contents=context
                )
                
                full_response = response.text
                st.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"Erreur de connexion : {e}")
