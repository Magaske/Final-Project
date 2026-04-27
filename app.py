import streamlit as st
from graph import app_graph  # Өзіңіздің AI логикаңыз

st.set_page_config(page_title="AI Travel Planner", page_icon="✈️", layout="centered")


# 1. ДИЗАЙН

css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap');

html, body, [class*="css"], [class*="st-"] {
    font-family: 'Montserrat', sans-serif !important;
}

/* ФОН СУРЕТІ */
.stApp {
    background-image: url("https://images.unsplash.com/photo-1436491865332-7a61a109cc05?q=80&w=2074&auto=format&fit=crop") !important;
    background-size: cover !important;
    background-position: center !important;
    background-attachment: fixed !important;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

/* ОРТАДАҒЫ БЛОКТЫ МӨЛДІР ЕТУ */
.block-container, [data-testid="block-container"] {
    background: transparent !important; 
    padding-top: 3rem !important;
    max-width: 650px !important;
    box-shadow: none !important;
}

/* Мәтіндер анық оқылуы үшін қара түске бояу және жеңіл ақ көлеңке қосу */
h1, p, label {
    color: #111 !important;
    text-shadow: 0px 1px 4px rgba(255, 255, 255, 0.9) !important;
}

/* Input (енгізу) өрістерінің дизайны */
.stTextInput>div>div>input, 
.stNumberInput>div>div>input {
    background-color: rgba(255, 255, 255, 0.95) !important;
    border-radius: 8px !important;
    border: 1px solid #ddd !important;
    color: #000 !important;
}

/* Кнопканың дизайны */
.stButton>button {
    background-color: #ffffff !important;
    color: #000000 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    border: 1px solid #ccc !important;
    padding: 10px 24px !important;
    width: 100% !important;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.1) !important;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #f0f0f0 !important;
    transform: translateY(-2px) !important;
}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

# 2. ИНТЕРФЕЙС


st.markdown("<h1 style='text-align: center;'>✈️ AI Smart Travel Planner</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align: center; font-size: 16px; margin-bottom: 2rem;'>Сіздің жеке жасанды интеллект туристік агентіңіз. Бағытты, күнді және бюджетті енгізіңіз.</p>",
    unsafe_allow_html=True)

destination = st.text_input("Destination", placeholder="Мысалы: Алматы")

col1, col2 = st.columns(2)
with col1:
    days = st.number_input("Days", min_value=1, max_value=30, value=3)
with col2:
    budget = st.text_input("Budget", placeholder="Мысалы: 150 000 теңге")

st.write("")
submit_btn = st.button("Жоспар құру 🚀")

# ==========================================
# 3. ЛОГИКА
# ==========================================
if submit_btn:
    if not destination or not budget:
        st.error("Өтінемін, қала мен бюджетті толтырыңыз!")
    else:
        with st.spinner("Жоспар құрылуда... ⏳"):
            try:
                # "language" параметрі алынып тасталды
                initial_state = {
                    "destination": destination,
                    "days": days,
                    "budget": budget,
                    "research_data": "",
                    "final_plan": {}
                }

                result = app_graph.invoke(initial_state)
                plan = result.get("final_plan", {})

                if plan:
                    st.success("Жоспар дайын! Төменнен көре аласыз.")
                    st.json(plan)
                else:
                    st.error("Қателік кетті, қайта көріңіз.")
            except Exception as e:
                st.error(f"Қате: {e}")