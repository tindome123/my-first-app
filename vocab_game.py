```python
import time
import streamlit as st

st.title("⏱️ เกมเติมศัพท์จับเวลา")

words = [
    ("ข้อ 1: An a _ _ l e 🍎", "apple"),
    ("ข้อ 2: Cats love to eat f _ s h 🐟", "fish"),
    ("ข้อ 3: G r e e n  A p p l e 🍏", "green apple"),
    ("ข้อ 4: B a n a n a 🍌", "banana"),
    ("ข้อ 5: O r a n g e 🍊", "orange"),
    ("ข้อ 6: L e m o n 🍋", "lemon"),
    ("ข้อ 7: G r a p e s 🍇", "grapes"),
    ("ข้อ 8: S t r a w b e r r y 🍓", "strawberry"),
    ("ข้อ 9: B l u e b e r r y 🫐", "blueberry"),
    ("ข้อ 10: W a t e r m e l o n 🍉", "watermelon")
]

if "answers" not in st.session_state:
    st.session_state.answers = [""] * 10

def reset_game():
    st.session_state.answers = [""] * 10
    st.session_state.start = time.time()
    st.session_state.is_ended = False

@st.dialog("📊 สรุปผลการเล่นเกม")
def show_result():
    st.balloons()
    score = 0

    for i, (question, correct) in enumerate(words):
        answer = st.session_state.answers[i].strip().lower()

        if answer == correct:
            st.success(f"ข้อ {i+1}: ถูกต้อง ✅")
            score += 1
        else:
            st.error(f"ข้อ {i+1}: คำตอบคือ {correct}")

    st.info(f"🏆 คะแนนรวม: {score}/10")

    if score == 10:
        st.success("🎉 You win!")
    else:
        st.error("You lose!")

st.button("🎮 เริ่มเล่นเกม", on_click=reset_game)

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    time_left = int(30 - (time.time() - st.session_state.start))

    if time_left > 0:
        st.error(f"⏳ เหลือเวลา: {time_left} วินาที")
    else:
        st.session_state.is_ended = True
        st.rerun()

st.divider()

for i, (question, correct) in enumerate(words):
    st.session_state.answers[i] = st.text_input(
        question,
        value=st.session_state.answers[i],
        key=f"answer_{i}"
    )

if "start" in st.session_state and not st.session_state.get("is_ended", False):
    if st.button("📥 ส่งคำตอบ"):
        st.session_state.is_ended = True
        st.rerun()

    time.sleep(1)
    st.rerun()

if st.session_state.get("is_ended", False):
    show_result()

st.divider()
st.write("นายติณห์ ปัญญาดี เลขที่ 15 ม.4/5")
```

