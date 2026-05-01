import streamlit as st

# 1. 페이지 설정
st.set_page_config(page_title="LED 조명 권장 와트 계산기", page_icon="💡", layout="centered")

# 2. 커스텀 CSS (카드형 UI 및 2열 그리드 유지)
st.markdown("""
<style>
    .header-container { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 20px; }
    .title-text { font-size: 22px; font-weight: bold; color: #333; margin: 0; }
    .summary-text { font-size: 16px; color: #555; text-align: right; }
    .summary-value { font-size: 20px; font-weight: bold; color: #111; }
    
    .grid-container { display: grid; grid-template-columns: repeat(2, 1fr); gap: 15px; margin-bottom: 20px; }
    
    .room-card {
        background-color: #f4f6f9;
        border-radius: 12px;
        padding: 25px 15px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    .room-icon { font-size: 32px; margin-bottom: 10px; }
    .room-title { font-size: 16px; color: #555; margin-bottom: 8px; font-weight: 500; }
    .room-watt { font-size: 26px; font-weight: bold; color: #111; margin-bottom: 5px; }
    .room-lux { font-size: 13px; color: #888; }
    
    .disclaimer { text-align: center; font-size: 12px; color: #888; margin-bottom: 30px; }
</style>
""", unsafe_allow_html=True)

# 3. 데이터 입력 (평수 슬라이더)
pyeong = st.slider("아파트/주택 전체 평수 (평)", min_value=10, max_value=80, value=30, step=1)

# 4. 공간별 와트(W) 계산 로직 (8개 공간)
living_w = int(pyeong * 4.5)
master_w = int(pyeong * 1.8)
kids_w   = int(pyeong * 2.0)
kitchen_w = int(pyeong * 1.5)
bath_w   = 20 if pyeong < 30 else 30
veranda_w = 15
entrance_w = 15  # 현관은 일반적으로 15W 센서등
utility_w = 20   # 다용도실은 세탁/수납 확인을 위해 20W 권장

# 총 전력 합산
total_watt = living_w + master_w + kids_w + kitchen_w + bath_w + veranda_w + entrance_w + utility_w

# 5. 상단 헤더 렌더링
st.markdown(f"""
<div class="header-container">
    <div class="title-text">LED 조명 권장 와트(W) 계산기</div>
    <div class="summary-text">
        전체 평수: <span class="summary-value">{pyeong}평</span> &nbsp;&nbsp;|&nbsp;&nbsp; 
        총 권장 전력: <span class="summary-value">{total_watt}W</span>
    </div>
</div>
""", unsafe_allow_html=True)

# 6. 8개 공간 카드 그리드 렌더링
st.markdown(f"""
<div class="grid-container">
    <div class="room-card">
        <div class="room-icon">🛋️</div>
        <div class="room-title">거실 권장</div>
        <div class="room-watt">{living_w}W</div>
        <div class="room-lux">권장 조도: 300~400 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🛏️</div>
        <div class="room-title">안방 권장</div>
        <div class="room-watt">{master_w}W</div>
        <div class="room-lux">권장 조도: 150~200 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🧸</div>
        <div class="room-title">아이방 권장</div>
        <div class="room-watt">{kids_w}W</div>
        <div class="room-lux">권장 조도: 300~500 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🍽️</div>
        <div class="room-title">주방 권장</div>
        <div class="room-watt">{kitchen_w}W</div>
        <div class="room-lux">권장 조도: 300~400 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🛁</div>
        <div class="room-title">욕실 권장</div>
        <div class="room-watt">{bath_w}W</div>
        <div class="room-lux">권장 조도: 150~200 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🪴</div>
        <div class="room-title">베란다 권장</div>
        <div class="room-watt">{veranda_w}W</div>
        <div class="room-lux">권장 조도: 100~150 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🚪</div>
        <div class="room-title">현관 권장</div>
        <div class="room-watt">{entrance_w}W</div>
        <div class="room-lux">권장 조도: 100~150 lx</div>
    </div>
    <div class="room-card">
        <div class="room-icon">🧺</div>
        <div class="room-title">다용도실 권장</div>
        <div class="room-watt">{utility_w}W</div>
        <div class="room-lux">권장 조도: 150~200 lx</div>
    </div>
</div>
<div class="disclaimer">본 계산 결과는 평균적인 LED 효율 기준이며, 설치 환경에 따라 차이가 있을 수 있습니다.</div>
""", unsafe_allow_html=True)

# 7. 하단 스토어 연결 버튼
st.link_button("🛒 우리 집에 딱 맞는 조명 구매하러 가기 (스토어 이동)", "https://smartstore.naver.com", use_container_width=True)