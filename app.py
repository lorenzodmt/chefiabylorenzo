import streamlit as st
import google.generativeai as genai

# --- CONFIGURAÇÃO DA API ---
# Recomendo usar o modelo 3.1 Flash que vimos antes para evitar o erro 404
genai.configure(api_key=st.secrets["general"]["api_key"])
model = genai.GenerativeModel('models/gemini-3.1-flash-lite-preview')

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="ChefIA", page_icon="🍲")
st.title("👩‍🍳 ChefIA: Sua Receita Inteligente")
st.markdown("Descubra receitas baseadas nos ingredientes que você tem e no seu humor.")

# --- INTERFACE ---
with st.sidebar:
    st.header("Preferências")
    ingredientes = st.multiselect(
        "Ingredientes disponíveis:",
        ["Arroz", "Frango", "Tomate", "Batata", "Feijão", "Ovos", "Queijo"]
    )
    restricoes = st.multiselect(
        "Restrições alimentares:",
        ["Vegetariano", "Vegano", "Sem glúten", "Sem lactose"]
    )
    mood = st.text_area(
        "Descreva seu estado de espírito ou contexto:",
        placeholder="Ex: Quero algo rápido para o jantar."
    )
    botao_recomendar = st.button("Buscar Receitas")

# --- PROCESSAMENTO ---
if botao_recomendar:
    if not mood:
        st.warning("Por favor, descreva o que você deseja comer!")
    else:
        with st.spinner("Analisando receitas..."):
            prompt = f"""
            Você é um chef especialista.
            Sugira 3 receitas usando {', '.join(ingredientes) if ingredientes else 'ingredientes básicos'}.
            Considere as restrições: {', '.join(restricoes) if restricoes else 'Nenhuma'}.
            O usuário descreveu o contexto como: '{mood}'.
            Para cada receita, forneça: Nome, tempo de preparo e uma frase curta explicando porque combina.
            """
            
            try:
                response = model.generate_content(prompt)
                st.success("Aqui estão minhas sugestões:")
                st.markdown("---")
                st.write(response.text)
                
                # --- FEEDBACK ---
                st.markdown("### Deixe seu feedback:")
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button("👍 Gostei"):
                        with open("feedback.csv", "a", encoding="utf-8") as f:
                            f.write(f"{mood},{ingredientes},{restricoes},Gostei\n")
                        st.success("Obrigado pelo seu feedback!")
                        
                with col2:
                    if st.button("👎 Não gostei"):
                        with open("feedback.csv", "a", encoding="utf-8") as f:
                            f.write(f"{mood},{ingredientes},{restricoes},Não gostei\n")
                        st.info("Feedback registrado. Vamos melhorar!")
                        
            except Exception as e:
                st.error(f"Erro ao conectar com a IA: {e}")