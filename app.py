import streamlit as st
import requests

st.title("🤖 Мой личный ИИ-помощник")
st.write("Я работаю прямо на твоем ПК, знаю всё и помню наш диалог!")

# 1. Память чата
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 2. Показываем прошлые сообщения
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 3. Поле для ввода вопроса
if user_input := st.chat_input("Спроси меня о чем угодно..."):
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 4. Отправляем запрос в Олламу
    with st.chat_message("assistant"):
        with st.spinner("ИИ думает..."):
            try:
                response = requests.post(
                    "http://localhost:11434/api/chat",
                    json={
                        "model": "qwen2.5:3b", 
                        "messages": st.session_state.chat_history,
                        "stream": False
                    }
                )
                ai_text = response.json()["message"]["content"]
                st.markdown(ai_text)
                st.session_state.chat_history.append({"role": "assistant", "content": ai_text})
                
            except Exception:
                st.error("Ошибка: Проверь, запущен ли сервер Ollama!")