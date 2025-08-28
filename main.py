import random
import streamlit as st

class PlayerCard:
    def __init__(self, name, atk, def_):
        self.name = name
        self.atk = atk
        self.def_ = def_

    def __str__(self):
        return f"{self.name} (공격력: {self.atk} / 수비력: {self.def_})"

card_pool = [
    PlayerCard("노시환", 7, 6),
    PlayerCard("채은성", 9, 5),
    PlayerCard("하주석", 6, 7),
    PlayerCard("문현빈", 8, 6),
    PlayerCard("김태연", 5, 6),
    PlayerCard("이진영", 7, 7),
    PlayerCard("김인환", 5, 4),
    PlayerCard("최재훈", 6, 9),
    PlayerCard("리베라토", 7, 8),
    PlayerCard("폰세", 5, 9),
    PlayerCard("류현진", 8, 10),
    PlayerCard("김서현", 6, 7),
    PlayerCard("박상원", 7, 8),
    PlayerCard("한승혁", 5, 6)
]

def reset_game():
    random.shuffle(card_pool)
    st.session_state.user_cards = card_pool[:5]
    st.session_state.com_cards = card_pool[5:10]
    st.session_state.user_score = 0
    st.session_state.com_score = 0
    st.session_state.round = 0

def computer_choose_card(com_cards, user_card):
    candidates = [card for card in com_cards if card.def_ >= user_card.atk]
    if candidates:
        chosen = max(candidates, key=lambda c: c.atk)
    else:
        chosen = max(com_cards, key=lambda c: c.atk)
    com_cards.remove(chosen)
    return chosen

if 'user_cards' not in st.session_state:
    reset_game()

st.title("🟠 한화 이글스 카드 배틀 게임 (컴퓨터 AI 업그레이드)")

if st.button("게임 초기화"):
    reset_game()
    st.experimental_rerun()

if st.session_state.round < 5:
    st.write(f"### 라운드 {st.session_state.round + 1}")
    user_card_names = [str(card) for card in st.session_state.user_cards]
    choice = st.selectbox("사용할 카드를 선택하세요", options=range(len(user_card_names)), format_func=lambda x: user_card_names[x])

    if st.button("카드 내기"):
        user_card = st.session_state.user_cards.pop(choice)
        com_card = computer_choose_card(st.session_state.com_cards, user_card)

        st.write(f"👤 당신: {user_card}")
        st.write(f"💻 컴퓨터: {com_card}")

        if user_card.atk > com_card.def_:
            st.session_state.user_score += 1
            st.write("✅ 당신이 공격 성공!")
        else:
            st.write("❌ 공격 실패!")

        if com_card.atk > user_card.def_:
            st.session_state.com_score += 1
            st.write("💻 컴퓨터 공격 성공!")
        else:
            st.write("😀 컴퓨터 공격 실패!")

        st.write(f"📊 현재 점수 => 당신: {st.session_state.user_score} | 컴퓨터: {st.session_state.com_score}")
        st.session_state.round += 1

else:
    st.write("🏁 게임 종료!")
    if st.session_state.user_score > st.session_state.com_score:
        st.write(f"🎉 당신 승리! {st.session_state.user_score} : {st.session_state.com_score}")
    elif st.session_state.user_score < st.session_state.com_score:
        st.write(f"😞 컴퓨터 승리! {st.session_state.com_score} : {st.session_state.user_score}")
    else:
        st.write(f"🤝 무승부! {st.session_state.user_score} : {st.session_state.com_score}")
