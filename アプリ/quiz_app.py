import json
import random
import streamlit as st

st.set_page_config(page_title="機械材料学クイズ", page_icon="🧲", layout="centered")

@st.cache_data
def load_questions(path: str = "questions.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

qs = load_questions()

topics = sorted(set(q.get("topic", "その他") for q in qs))

st.title("🧲 機械材料学（鉄鋼材料の製造）クイズ")
st.caption("PDFから抽出した内容を元に、一問一答/選択式で学習できます。")

with st.sidebar:
    st.header("設定")
    mode = st.radio("モード", ["学習（答えを見ながら）", "テスト（選択式のみ採点）"], index=0)
    topic_filter = st.multiselect("トピック", topics, default=topics)
    n = st.slider("出題数", 1, min(30, len(qs)), min(10, len(qs)))
    shuffle = st.checkbox("シャッフル", value=True)
    if st.button("🔄 はじめから"):
        st.session_state.clear()
        st.rerun()

# フィルタ
pool = [q for q in qs if q.get("topic") in topic_filter]
if not pool:
    st.warning("選択したトピックに問題がありません。")
    st.stop()

if "order" not in st.session_state:
    order = pool.copy()
    if shuffle:
        random.shuffle(order)
    st.session_state.order = order[:n]
    st.session_state.idx = 0
    st.session_state.correct = 0
    st.session_state.total_mcq = 0

order = st.session_state.order
idx = st.session_state.idx

progress = (idx) / len(order)
st.progress(progress)
st.write(f"**進捗**: {idx}/{len(order)}")

q = order[idx]
st.subheader(f"Q{idx+1}. {q['question']}")

if mode.startswith("学習"):
    if q.get("type") == "mcq":
        choice = st.radio("選択肢", q.get("choices", []), index=None)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("答えを見る"):
                st.info(f"✅ 正解: **{q['answer']}**")
                if q.get("explanation"):
                    st.caption(q["explanation"])
        with col2:
            if st.button("次へ ▶"):
                st.session_state.idx = min(st.session_state.idx + 1, len(order)-1)
                st.rerun()
    else:
        st.write("（一問一答）")
        if st.button("答えを見る"):
            st.info(q["answer"])
        if st.button("次へ ▶"):
            st.session_state.idx = min(st.session_state.idx + 1, len(order)-1)
            st.rerun()

else:
    # テストモード：MCQのみ
    if q.get("type") != "mcq":
        st.warning("この問題は選択式ではないため、テストモードではスキップします。")
        if st.button("次へ ▶"):
            st.session_state.idx = min(st.session_state.idx + 1, len(order)-1)
            st.rerun()
    else:
        st.session_state.total_mcq += 1
        choice = st.radio("選択肢", q.get("choices", []), index=None)
        if st.button("回答する"):
            if choice == q["answer"]:
                st.success("正解！")
                st.session_state.correct += 1
            else:
                st.error(f"不正解… 正解は **{q['answer']}**")
            if q.get("explanation"):
                st.caption(q["explanation"])
            st.write(f"現在のスコア: {st.session_state.correct}/{st.session_state.total_mcq}")
        if st.button("次へ ▶"):
            st.session_state.idx = min(st.session_state.idx + 1, len(order)-1)
            st.rerun()

# 最後
if idx == len(order) - 1:
    st.divider()
    st.subheader("結果")
    st.write("このセットは最後まで到達しました。")
    if st.session_state.total_mcq > 0:
        st.write(f"**テストスコア（選択式のみ）**: {st.session_state.correct}/{st.session_state.total_mcq}")
    st.caption("問題を増やしたい場合は、PDFを追加でアップしてください。")
