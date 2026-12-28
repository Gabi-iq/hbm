import streamlit as st
from utils import content_manager as cm, editor, styles
from utils.components import t, show, paper, title, petals, awards, envelopes, gallery

s = st.session_state
params = st.query_params
editing = params.get("edit") == "1"
preview = editing and s.get("admin") and s.get("preview")
content = editor.draft() if preview else cm.read(cm.CONTENT)
st.set_page_config(page_title=content["site_title"] or "Подарок", page_icon="💐")

def num(name, top):
    try:
        return max(0, min(int(params.get(name, 0)), top))
    except ValueError:
        return 0

def go(stage, q=0):
    s.pop("choice", None)
    s.pop("opened", None)
    params.update(s=str(stage), q=str(q))
    st.rerun()

def next_button(label, stage):
    if st.button(label, key="next"):
        go(stage)

def quiz():
    i = num("q", 5)
    qs = content["questions"]
    title("Секретный квест")
    show(f'<div class="center">Пройдено: {i}/5<div class="flowers">{" ".join(t(q["letter"]) if n < i else "♡" for n, q in enumerate(qs))}</div></div>')
    st.progress(i / 5)
    if i == 5:
        paper("Все буквы собраны! Составь из них пароль и введи ниже.")
        entered = st.text_input("Секретный пароль")
        if st.button("Открыть открытку"):
            norm = lambda x: x.strip().upper().replace("Ё", "Е")
            if norm(entered) == norm("".join(q["letter"] for q in qs)):
                go(2)
            st.error("Почти! Посмотри на буквы ещё раз 💛")
        return
    q = qs[i]
    paper(f'Вопрос {i+1} из 5<div class="big">{t(q["question"])}</div>')
    right = s.get("choice") == (i, q["correct"])
    for j, option in enumerate(q["options"]):
        if st.button(option or f"Вариант {j+1}", key=f"o{i}{j}", disabled=right):
            s.choice = (i, j)
            st.rerun()
    if right:
        paper(f'✨ Верно! Твоя буква:<div class="big">{t(q["letter"])}</div>')
        if st.button("Дальше"):
            go(1, i + 1)
    elif s.get("choice", (None,))[0] == i:
        paper("Ой, не совсем! Но я всё равно тебя люблю. Попробуй ещё раз 🌷")

def site():
    styles.apply(content)
    stage = num("s", 6)
    if preview and st.button("Вернуться в редактор"):
        s.preview = False
        st.rerun()
    if stage == 0:
        petals()
        show('<div class="flowers">✿ 💌 ✿</div>')
        title(content["welcome_title"])
        paper(t(content["welcome_text"]), "big")
        next_button("Начать приключение", 1)
    elif stage == 1:
        quiz()
    elif stage == 2:
        petals()
        c = content["card"]
        paper(f'<div class="flowers">❀ ✿ ❀</div><h1>{t(c["title"])}</h1><div class="big">{t(c["text"])}</div><p><i>{t(c["signature"])}</i></p><div class="flowers">✿ ❀ ✿</div>')
        if s.get("opened"):
            paper(t(c["letter"]), "big")
            next_button("Перейти к церемонии", 3)
        elif st.button("Открыть моё письмо"):
            s.opened = True
            st.rerun()
    elif stage == 3:
        title("MAMA AWARDS")
        show('<p class="center">Торжественная церемония. Нажимай на карточки.</p>')
        awards(content["awards"])
        next_button("К секретным конвертам", 4)
    elif stage == 4:
        title("Пять секретных конвертов")
        envelopes(content["envelopes"])
        next_button("К нашим воспоминаниям", 5)
    elif stage == 5:
        title("Галерея воспоминаний")
        gallery(content["photos"])
        next_button("Дальше", 6)
    else:
        petals()
        f = content["final"]
        title(f["title"])
        show(f'<p class="center">{t(f["intro"])}</p>')
        paper(t(f["letter"]), "big")
        next_button("Пройти ещё раз", 0)

if editing and not preview:
    editor.render()
else:
    site()
