import streamlit as st
import requests

st.title("🤖 Мой личный ИИ-помощник в интернете")
st.write("Я работаю в облаке, знаю всё и готов общаться с кем угодно!")

# 1. Память чата
if "chat_history" not in st.session_state:
    st.session_state.cache_history = []

# 2. Показываем прошлые сообщения
for message in st.session_state.cache_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 3. Ввод сообщения
if user_input := st.chat_input("Спроси меня о чем угодно..."):
    st.session_state.cache_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 4. Отправляем в бесплатный интернет-ИИ (Hugging Face)
    with st.chat_message("assistant"):
        with st.spinner("ИИ думает..."):
            try:
                # Собираем контекст для модели
                messages = []
                for msg in st.session_state.cache_history:
                    messages.append({"role": msg["role"], "content": msg["content"]})

                # Делаем запрос к бесплатной интернет-модели Qwen
                API_URL = "https://huggingface.co"
                response = requests.post(
                    API_URL,
                    json={"messages": messages, "max_tokens": 500},
                    headers={"Content-Type": "application/json"}
                )
                
                # Забираем чистый текст ответа
                result = response.json()
                ai_text = result["choices"][0]["message"]["content"]

                st.markdown(ai_text)
                st.session_state.cache_history.append({"role": "assistant", "content": ai_text})
                
            except Exception:
                st.error("Ошибка подключения к интернет-ИИ. Попробуй еще раз чуть позже!")