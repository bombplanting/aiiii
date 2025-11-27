import streamlit as st
import google.generativeai as genai

# Настройка страницы Streamlit (делаем интерфейс похожим на чат)
st.set_page_config(page_title="Мой AI Помощник", layout="wide")

# Заголовок как у крупных сервисов
st.title("🤖 Мой AI Помощник")
st.caption("Общайтесь с ИИ на любые темы")

# Инициализация Gemini API
# ВАЖНО: Ваш ключ нужно будет вставить вручную при деплое на хостинг
GOOGLE_API_KEY = st.secrets.get("GOOGLE_API_KEY") # Сначала попробуем получить из секретов (для хостинга)
if not GOOGLE_API_KEY:
    GOOGLE_API_KEY = st.sidebar.text_input("Введите ваш Google API Key:", type="password")

if not GOOGLE_API_KEY:
    st.info("Пожалуйста, введите ваш Google API Key в боковой панели, чтобы начать.")
else:
    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')

    # Инициализация истории чата в session_state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Отображение истории чата
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Поле для ввода сообщения пользователя
    if prompt := st.chat_input("Чем я могу помочь?"):
        # Добавляем сообщение пользователя в историю и отображаем его
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Генерируем ответ от ИИ
        with st.chat_message("assistant"):
            with st.spinner("Думаю..."):
                try:
                    # Собираем всю историю диалога для контекста
                    full_context = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages])
                    response = model.generate_content(full_context)
                    response_text = response.text
                except Exception as e:
                    response_text = f"Произошла ошибка: {e}"
                st.markdown(response_text)

        # Добавляем ответ ассистента в историю
        st.session_state.messages.append({"role": "assistant", "content": response_text})