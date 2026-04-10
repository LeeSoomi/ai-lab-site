import streamlit as st
import base64
from pathlib import Path

st.set_page_config(page_title="AI 오류 분석실", layout="wide", initial_sidebar_state="collapsed")


def img_to_base64(path: str) -> str:
    try:
        data = Path(path).read_bytes()
        return base64.b64encode(data).decode()
    except Exception:
        return ""


# ─── 전체 스타일 ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;600;700;900&family=JetBrains+Mono:wght@400;600&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #f4f6fa !important;
    font-family: 'Noto Sans KR', sans-serif;
}

[data-testid="stAppViewContainer"] > .main > .block-container {
    max-width: 1160px;
    padding: 2rem 2rem 5rem;
}

/* ── 히어로 헤더 ── */
.hero-wrap {
    background: linear-gradient(135deg, #0f1c3f 0%, #1a3a6b 60%, #0d4fa8 100%);
    border-radius: 20px;
    padding: 40px 48px 36px;
    margin-bottom: 36px;
    position: relative;
    overflow: hidden;
}
.hero-wrap::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 280px; height: 280px;
    background: rgba(255,255,255,0.04);
    border-radius: 50%;
}
.hero-wrap::after {
    content: '';
    position: absolute;
    bottom: -40px; left: 200px;
    width: 180px; height: 180px;
    background: rgba(255,255,255,0.03);
    border-radius: 50%;
}
.hero-badge {
    display: inline-block;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.2);
    color: #a8c8ff;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    padding: 5px 14px;
    border-radius: 20px;
    margin-bottom: 14px;
    text-transform: uppercase;
}
.hero-title {
    color: #ffffff;
    font-size: 2.4rem;
    font-weight: 900;
    margin: 0 0 10px;
    letter-spacing: -0.02em;
    line-height: 1.2;
}
.hero-title span {
    color: #60a5fa;
}
.hero-desc {
    color: #94b8e8;
    font-size: 1.02rem;
    line-height: 1.8;
    max-width: 700px;
    margin: 0;
}

/* ── 섹션 헤더 ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 36px 0 20px;
}
.section-icon {
    width: 40px; height: 40px;
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.2rem;
    flex-shrink: 0;
}
.section-icon.red  { background: #fef2f2; }
.section-icon.green { background: #f0fdf4; }
.section-icon.blue { background: #eff6ff; }
.section-icon.purple { background: #faf5ff; }
.section-title {
    font-size: 1.35rem;
    font-weight: 800;
    color: #0f172a;
    margin: 0;
}
.section-sub {
    font-size: 0.88rem;
    color: #64748b;
    margin: 2px 0 0;
}

/* ── 오류 사례 카드 ── */
.err-card {
    background: #fff;
    border-radius: 18px;
    border: 1.5px solid #e2e8f0;
    padding: 24px;
    box-shadow: 0 2px 12px rgba(15,28,63,0.06);
    transition: box-shadow 0.2s;
    height: 100%;
}
.err-card:hover { box-shadow: 0 6px 24px rgba(15,28,63,0.12); }

.err-card-header {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    margin-bottom: 16px;
}
.err-num {
    background: #fee2e2;
    color: #dc2626;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 6px;
    white-space: nowrap;
    margin-top: 2px;
}
.err-card-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #1e293b;
    margin: 0;
}

.img-pair {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-bottom: 14px;
}
.img-box {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    overflow: hidden;
    text-align: center;
}
.img-box img { width: 100%; object-fit: cover; display: block; }
.img-box-caption {
    font-size: 0.78rem;
    color: #94a3b8;
    padding: 7px 8px;
    border-top: 1px solid #f1f5f9;
}

/* ── Streamlit 이미지 확대 버튼 강조 ── */
/* 확대 버튼 컨테이너 위치 잡기 */
[data-testid="stImage"] {
    position: relative;
}
/* 확대 아이콘 버튼 */
[data-testid="stImage"] button,
[data-testid="stFullScreenFrame"] > button {
    opacity: 1 !important;
    background: #1d4ed8 !important;
    border-radius: 8px !important;
    padding: 5px !important;
    width: 30px !important;
    height: 30px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.25) !important;
    border: 2px solid rgba(255,255,255,0.8) !important;
    transition: background 0.15s, transform 0.15s !important;
}
[data-testid="stImage"] button:hover,
[data-testid="stFullScreenFrame"] > button:hover {
    background: #1e40af !important;
    transform: scale(1.12) !important;
}
/* 아이콘 색상을 흰색으로 */
[data-testid="stImage"] button svg,
[data-testid="stFullScreenFrame"] > button svg {
    fill: white !important;
    stroke: white !important;
    width: 16px !important;
    height: 16px !important;
}
/* 평소에도 살짝 보이게 (기존엔 hover 시에만 나타남) */
[data-testid="stFullScreenFrame"] > button {
    visibility: visible !important;
}

.err-result {
    background: #fffbeb;
    border-left: 4px solid #f59e0b;
    border-radius: 0 10px 10px 0;
    padding: 12px 14px;
    margin-bottom: 12px;
}
.err-result-label {
    font-size: 0.78rem;
    font-weight: 700;
    color: #b45309;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.err-result-text {
    font-size: 0.93rem;
    color: #78350f;
    margin: 0;
}

/* 오류 원인 태그 */
.tag-row { display: flex; gap: 6px; flex-wrap: wrap; margin: 10px 0; }
.tag {
    font-size: 0.76rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 20px;
    display: inline-flex;
    align-items: center;
    gap: 4px;
}
.tag-pattern { background: #fce7f3; color: #9d174d; }
.tag-shape   { background: #ede9fe; color: #5b21b6; }
.tag-overlap { background: #fee2e2; color: #991b1b; }
.tag-line    { background: #dbeafe; color: #1e40af; }

.err-explain {
    font-size: 0.90rem;
    color: #475569;
    line-height: 1.7;
    margin: 0;
}

/* ── 성공 사례 그리드 ── */
.good-grid-3 {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin-bottom: 16px;
}
.good-grid-2 {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
    margin-bottom: 28px;
}
.good-card {
    background: #fff;
    border: 1.5px solid #dcfce7;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(16,185,129,0.06);
    transition: transform 0.2s, box-shadow 0.2s;
}
.good-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(16,185,129,0.14);
}
.good-img-wrap {
    height: 200px;
    display: flex; align-items: center; justify-content: center;
    background: #f8fafc;
    overflow: hidden;
}
.good-img-wrap img {
    max-width: 100%; max-height: 100%;
    object-fit: contain;
}
.good-card-body { padding: 12px 14px 14px; }
.good-card-title {
    font-size: 0.9rem;
    font-weight: 600;
    color: #1e293b;
    margin-bottom: 8px;
}
.good-badge {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #dcfce7;
    color: #166534;
    font-size: 0.80rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 20px;
}
.conf-bar-wrap {
    background: #f1f5f9;
    border-radius: 6px;
    height: 6px;
    margin-top: 8px;
    overflow: hidden;
}
.conf-bar {
    height: 100%;
    border-radius: 6px;
    background: linear-gradient(90deg, #22c55e, #16a34a);
}

/* ── 구분선 ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #e2e8f0, transparent);
    margin: 32px 0;
}

/* ── 퀴즈 섹션 ── */
.quiz-wrap {
    background: linear-gradient(135deg, #eff6ff, #f5f3ff);
    border: 1.5px solid #c7d2fe;
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 24px;
}
.quiz-q {
    font-size: 1.05rem;
    font-weight: 700;
    color: #1e3a8a;
    margin-bottom: 18px;
}
.quiz-q::before {
    content: '🤔 ';
}

/* ── 정리 카드 ── */
.summary-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-top: 16px;
}
.summary-card {
    background: #fff;
    border-radius: 14px;
    padding: 18px;
    border: 1.5px solid #e2e8f0;
    text-align: center;
}
.summary-icon { font-size: 1.8rem; margin-bottom: 8px; }
.summary-title {
    font-size: 0.88rem;
    font-weight: 700;
    color: #1e293b;
    margin-bottom: 6px;
}
.summary-text {
    font-size: 0.82rem;
    color: #64748b;
    line-height: 1.6;
}

/* ── Streamlit 라디오 스타일 오버라이드 ── */
div[data-testid="stRadio"] > label {
    font-size: 1rem;
    font-weight: 600;
    color: #1e293b;
    margin-bottom: 10px;
    display: block;
}
div[data-testid="stRadio"] > div {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

/* 버튼 */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #1d4ed8, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    font-family: 'Noto Sans KR', sans-serif !important;
    padding: 10px 28px !important;
    font-size: 0.95rem !important;
    transition: all 0.2s !important;
    box-shadow: 0 2px 8px rgba(37,99,235,0.3) !important;
}
div[data-testid="stButton"] > button:hover {
    background: linear-gradient(135deg, #1e40af, #1d4ed8) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 14px rgba(37,99,235,0.4) !important;
}

/* 성공/정보 박스 */
div[data-testid="stAlert"] {
    border-radius: 12px !important;
    font-family: 'Noto Sans KR', sans-serif !important;
}

@media (max-width: 900px) {
    .good-grid-3, .good-grid-2, .summary-grid {
        grid-template-columns: 1fr;
    }
    .hero-title { font-size: 1.7rem; }
}
</style>
""", unsafe_allow_html=True)


# ─── 히어로 헤더 ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-badge">STEP 2 / AI 체험 실습</div>
    <div class="hero-title">AI <span>오류 분석실</span></div>
    <p class="hero-desc">
        같은 컵이라도 무늬, 배경, 재질, 각도, 물체 개수에 따라 AI의 인식 결과와 확률이 달라질 수 있습니다.
        아래 실제 사례를 통해 AI가 어떤 시각적 특징 때문에 헷갈렸는지, 그리고 왜 그런 현상이 일어나는지 살펴보세요.
    </p>
</div>
""", unsafe_allow_html=True)


# ─── 헷갈린 사례 ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-header">
    <div class="section-icon red">⚠️</div>
    <div>
        <div class="section-title">헷갈린 사례 비교</div>
        <div class="section-sub">AI가 잘못 인식하거나 확률이 낮게 나온 실제 사례입니다</div>
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("""
    <div class="err-card">
        <div class="err-card-header">
            <span class="err-num">사례 01</span>
            <p class="err-card-title">복잡한 무늬와 반복 구조가 있는 컵</p>
        </div>
    """, unsafe_allow_html=True)

    inner1, inner2 = st.columns(2, gap="small")
    with inner1:
        st.image("case1.jpg", caption="복잡한 무늬 컵", use_container_width=True)
    with inner2:
        st.image("case1_result.png", caption="예측 결과", use_container_width=True)

    st.markdown("""
        <div class="err-result">
            <div class="err-result-label">📊 분석 결과</div>
            <p class="err-result-text">컵이 아니라 <b>공(Ball)</b>으로 더 강하게 인식되었습니다.</p>
        </div>
        <div class="tag-row">
            <span class="tag tag-pattern">🔵 반복 무늬</span>
            <span class="tag tag-overlap">🔴 겹친 물체</span>
            <span class="tag tag-shape">🟣 형태 혼동</span>
        </div>
        <p class="err-explain">
            컵 자체보다 반복된 둥근 무늬와 겹쳐 보이는 구조가 더 강하게 감지되었습니다.
            AI는 전체 의미를 이해하기보다 <b>눈에 띄는 시각 패턴을 통계적으로 매칭</b>하기 때문에
            이런 혼동이 발생합니다.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="err-card">
        <div class="err-card-header">
            <span class="err-num">사례 02</span>
            <p class="err-card-title">선 그림이 있는 머그컵</p>
        </div>
    """, unsafe_allow_html=True)

    inner1, inner2 = st.columns(2, gap="small")
    with inner1:
        st.image("case2.jpg", caption="선 그림 머그컵", use_container_width=True)
    with inner2:
        st.image("case2_result.png", caption="예측 결과", use_container_width=True)

    st.markdown("""
        <div class="err-result">
            <div class="err-result-label">📊 분석 결과</div>
            <p class="err-result-text">컵으로 인식했지만 <b>확률이 낮고</b>, 가위와도 비슷하게 흔들렸습니다.</p>
        </div>
        <div class="tag-row">
            <span class="tag tag-line">🔷 검은 선 윤곽</span>
            <span class="tag tag-shape">🟣 클래스 혼동</span>
        </div>
        <p class="err-explain">
            컵의 실제 형태보다 검은 선 윤곽과 반복된 곡선이 더 강하게 추출되었습니다.
            결과적으로 컵으로 인식하긴 했지만 <b>다른 클래스와의 확률 차이가 줄어드는</b> 현상이 나타났습니다.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ─── 성공 사례 ────────────────────────────────────────────────────────────────
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-header">
    <div class="section-icon green">✅</div>
    <div>
        <div class="section-title">잘 인식된 다양한 컵 사례</div>
        <div class="section-sub">재질과 형태가 달라도 공통 특징을 학습해 잘 분류된 사례입니다</div>
    </div>
</div>
""", unsafe_allow_html=True)

# 성공 케이스 데이터
good_cases = [
    ("case3a.jpg", "금속 컵",        "컵으로 높게 인식",    88),
    ("case3b.jpg", "유리컵 여러 개", "컵으로 매우 높게 인식", 96),
    ("case3c.jpg", "테이크아웃 컵",  "컵으로 매우 높게 인식", 94),
    ("case3d.jpg", "커피잔",         "컵으로 높게 인식",    85),
    ("case3e.jpg", "분홍 컵",        "컵으로 높게 인식",    87),
]


def good_card_html(img_path, title, result, conf):
    img_b64 = img_to_base64(img_path)
    img_tag = (
        f'<img src="data:image/jpeg;base64,{img_b64}" alt="{title}">'
        if img_b64 else
        f'<div style="color:#94a3b8;font-size:0.9rem;">이미지 없음</div>'
    )
    return f"""
<div class="good-card">
    <div class="good-img-wrap">{img_tag}</div>
    <div class="good-card-body">
        <div class="good-card-title">{title}</div>
        <span class="good-badge">✔ {result}</span>
        <div class="conf-bar-wrap">
            <div class="conf-bar" style="width:{conf}%"></div>
        </div>
    </div>
</div>"""


row1_html = '<div class="good-grid-3">' + "".join(
    good_card_html(*c) for c in good_cases[:3]
) + "</div>"

row2_html = '<div class="good-grid-2">' + "".join(
    good_card_html(*c) for c in good_cases[3:]
) + "</div>"

st.markdown(row1_html + row2_html, unsafe_allow_html=True)


# ─── 퀴즈 ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-header">
    <div class="section-icon blue">💡</div>
    <div>
        <div class="section-title">생각해보기</div>
        <div class="section-sub">지금까지 본 사례를 바탕으로 판단해보세요</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="quiz-wrap">', unsafe_allow_html=True)
st.markdown('<div class="quiz-q">AI가 같은 컵도 다르게 인식하는 가장 큰 이유는 무엇일까요?</div>', unsafe_allow_html=True)

answer = st.radio(
    "",
    options=[
        "가) AI가 컵이라는 단어 뜻을 완전히 이해하고 있기 때문",
        "나) 컵은 항상 똑같은 모양이 아니기 때문만",
        "다) 배경, 각도, 무늬, 재질 같은 입력 조건이 달라지기 때문",
    ],
    index=None,          # 아무것도 선택되지 않은 상태로 시작
    label_visibility="collapsed"
)
st.markdown('</div>', unsafe_allow_html=True)

if st.button("정답 확인하기 →"):
    if answer is None:
        st.warning("⬆️ 먼저 하나를 선택해주세요!")
    elif "다)" in answer:
        st.success("🎉 정답입니다! AI는 입력 이미지에서 보이는 시각 특징을 바탕으로 확률적으로 판단합니다.")
        st.info(
            "💬 **핵심 원리**: AI는 사람처럼 의미를 이해하는 것이 아니라, "
            "이미지에서 보이는 특징이 학습 데이터와 얼마나 비슷한지를 계산하여 예측합니다. "
            "따라서 같은 컵이라도 조건이 달라지면 인식 결과와 확률이 달라질 수 있습니다."
        )
    else:
        st.error("❌ 아쉽네요! 다시 생각해보세요. 조건이 달라지면 AI가 추출하는 특징도 달라집니다.")



# ─── 정리 ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="section-header">
    <div class="section-icon purple">📋</div>
    <div>
        <div class="section-title">핵심 정리</div>
        <div class="section-sub">오늘 배운 내용을 정리해봅시다</div>
    </div>
</div>
<div class="summary-grid">
    <div class="summary-card">
        <div class="summary-icon">🔍</div>
        <div class="summary-title">AI는 특징으로 판단합니다</div>
        <div class="summary-text">
            정답을 아는 것이 아니라, 학습한 특징과 입력 이미지가
            얼마나 비슷한지를 계산하여 확률로 예측합니다.
        </div>
    </div>
    <div class="summary-card">
        <div class="summary-icon">🖼️</div>
        <div class="summary-title">단순할수록 잘 인식합니다</div>
        <div class="summary-text">
            배경이 단순하고 형태가 잘 보일수록 인식 확률이 높아집니다.
            복잡한 무늬나 겹침은 오인식의 원인이 됩니다.
        </div>
    </div>
    <div class="summary-card">
        <div class="summary-icon">⚖️</div>
        <div class="summary-title">AI도 실수합니다</div>
        <div class="summary-text">
            완벽한 AI는 없습니다. 오류 원인을 이해하는 것이
            더 좋은 AI를 만드는 첫걸음입니다.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)