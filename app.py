import streamlit as st
from google import genai
import os
import json
import random
from dotenv import load_dotenv

#===========================
# 1. Configurações iniciais
#===========================
#load_dotenv(".env")
api_key = st.secrets["GEMINI_API_KEY"]
#client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
client = genai.Client(api_key=api_key)
st.set_page_config(page_title="Der Satz-Ingenieur")

#===============================
# 2. Banco de dados de desafios
#===============================
herausforderungen = [
    {"nomen": "Großvater", "verb": "heiraten", "bild": "großvater.png"},
    {"nomen": "Altenpfleger", "verb": "helfen", "bild": "altenpfleger.jpeg"},
    {"nomen": "Bäcker", "verb": "gründen", "bild": "backer.jpg"},
    {"nomen": "Journalist", "verb": "schreiben", "bild": "journalist.jpeg"},
    #{"nomen": "Programmierer", "verb": "", "bild": "programmierer.jpg"},
    {"nomen": "Deutsch", "verb": "lernen", "bild": "deutsch.png"},
    {"nomen": "Haus", "verb": "kaufen", "bild": "haus.jpg"},
    {"nomen": "Maurer", "verb": "bauen", "bild": "maurer.png"},
    {"nomen": "Lehrer", "verb": "studieren", "bild": "lehrer.jpg"},
    {"nomen": "Äpfel", "verb": "essen", "bild": "apfel.jpeg"},
    {"nomen": "Buch", "verb": "lesen", "bild": "buch.jpeg"},
    {"nomen": "Frage", "verb": "fragen", "bild": "frage.png"},
    {"nomen": "Fußball", "verb": "spiele", "bild": "fußball.jpeg"},
    {"nomen": "Kuchen", "verb": "backen", "bild": "kuchen.jpeg"},  
]

#=================================
# 3. Função que conversa com a IA
#=================================
def richtiger_satz(nomen, verb, benutzersatz):
    model = "gemini-2.5-flash"

    prompt = f"""
    Você é um professor de alemão nível A1.
    O aluno deve escrever uma frase em alemão no PERFEKT (passado) usando:
    - Substantivo: {nomen}
    - Verbo: {verb}
    
    O substantivo não precisa necessariamente ser o sujeito da frase. Releve erros no uso da letra maiúscula.
    
    Frase do aluno: "{benutzersatz}"

    Analise a frase do aluno. Retorne APENAS um JSON com este formato exato, sem crases ou markdown:
    {{
        "is_correct": true/false,
        "feedback": "Explicação didática em Português (Brasil) do erro ou Elogio",
        "correction": "A frase correta em alemão",
        "tokens": [
            {{"text": "Ich", "type": "OTHER"}},
            {{"text": "habe", "type": "VERB_AUX"}},
            {{"text": "den", "type": "AKK"}},
            {{"text": "Apfel", "type": "NOUN"}},
            {{"text": "gegessen", "type": "VERB_PARTIZIP"}}
        ]
    }}
    Use os tipos: NOM (Artikel Nominativ), NOUN (substantivo), VERB_AUX (haben/sein), VERB_PARTIZIP, AKK (Artikel Akkusativ), DAT (Artikel Dativ), OTHER.
    """

    try:
        response = client.models.generate_content(model=model, contents=prompt)
        # Limpeza para garantir que pegamos só o JSON caso a IA mande texto extra
        texto_limpo = response.text.replace("```json", "").replace("```", "")
        return json.loads(texto_limpo)
    except Exception as e:
        print(f"\n\nERRO REAL DA API: {e}\n\n") 
        return {"error": str(e)}
    
#===========================================
# 4. Gerenciamento de Estado (Session State)
#===========================================

if 'desafio_atual' not in st.session_state:
    st.session_state.desafio_atual = random.choice(herausforderungen)

def novo_desafio():
    st.session_state.desafio_atual = random.choice(herausforderungen)
    st.session_state.resultado = None # Limpa o resultado anterior
    st.session_state.frase_usuario = "" # Limpa a frase do usuário

#================================
# 5. Interface Gráfica (Frontend)
#================================
st.title("🇩🇪🛠️ Der Satz-Ingenieur")
st.write("### Construa a frase correta no **Perfekt** (Passado)!")

# Colunas para organizar layout
col1, col2 = st.columns([1, 2])

desafio = st.session_state.desafio_atual

with col1:
    # Tenta mostrar a imagem, se não achar mostra aviso
    caminho_img = os.path.join("assets", desafio['bild'])
    if os.path.exists(caminho_img):
        st.image(caminho_img, width=205)
    else:
        st.warning(f"Imagem não encontrada: {caminho_img}")

with col2:
    st.info(f"Substantiv: **{desafio['nomen']}**")
    st.info(f"Verb: **{desafio['verb']}**")

# Input do usuário
frase = st.text_input("Ihr Satz:", placeholder="Schreiben Sie hier...", key="frase_usuario")

if st.button("überprüfen", type="primary"):
    if frase:
        with st.spinner("Der Satz Ingenieur analysiert..."):
            resultado = richtiger_satz(desafio['nomen'], desafio['verb'], frase)
            st.session_state.resultado = resultado
    else:
        st.warning("Escreva uma frase primeiro!")

#========================================
# 6. Exibição do Resultado (Highlighting)
#========================================
if 'resultado' in st.session_state and st.session_state.resultado:
    res = st.session_state.resultado
    
    if "error" in res:
        st.error("Erro ao conectar com a IA. Tente novamente.")
    else:
        st.write("---")
        if res['is_correct']:
            st.success("✅ Richtig!")
        else:
            st.error("❌ Falsch!")
            st.write(f"**Correção:** {res['correction']}")
        
        st.write(f"**Feedback:** {res['feedback']}")
        
        # Montagem visual da frase colorida
        html_output = ""
        cores = {
            "NOM": "#1E90FF",       # Azul
            "NOUN": "#228B22",      # Verde
            "VERB_AUX": "#FFA200",  # Laranja
            "VERB_PARTIZIP": "#DC1414", # Vermelho
            "OTHER": "#000000",      # Preto
            "AKK": "#982EE4",       # Roxo
            "DAT": "#6C4617",       # Marrom
        }
        
        st.write("### Análise Estrutural:")
        html_str = "<p style='font-size:20px;'>"
        for token in res['tokens']:
            cor = cores.get(token['type'], "black")
            # Verifica modo escuro/claro do streamlit (texto preto padrão pode sumir no dark mode)
            # Para simplificar, usaremos background color ou cores vivas.
            html_str += f"<span style='color:{cor}; font-weight:bold;'>{token['text']} </span>"
        html_str += "</p>"
        
        st.markdown(html_str, unsafe_allow_html=True)
        
        # Legenda
        st.caption("Legenda: 🔵 Nominativo | 🟣 Acusativo | 🟤 Dativo | 🟢 Substantivo | 🔴 Partizip II | 🟠 Verbo Auxiliar")

st.write("---")
st.button("Próximo Desafio ➡️",on_click=novo_desafio)