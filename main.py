# main.py
# '두근두근 급식실' 스트림릿 앱 (에러 수정 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 하얀 풍선 만들기
# 풍선 개수를 바꾸고 싶으면 아래 숫자만 바꾸세요.
balloon_count = 14

balloon_html = ""
for i in range(balloon_count):
    # 풍선마다 위치, 크기, 속도, 시작 시간을 조금씩 다르게 계산합니다.
    left = (i * 7 + 5) % 95          # 가로 위치 (%)
    size = 30 + (i * 11) % 30        # 풍선 크기 (px)
    duration = 9 + (i * 3) % 8       # 내려오는 데 걸리는 시간 (초)
    delay = -((i * 2) % 12)          # 음수 지연: 처음부터 풍선이 흩어져 있게 함
    balloon_html += (
        f'<div class="balloon" style="left:{left}%;width:{size}px;'
        f'height:{int(size * 1.2)}px;animation-duration:{duration}s,3s;'
        f'animation-delay:{delay}s,0s;"></div>'
    )

# 3. CSS로 배경과 풍선 움직임 꾸미기
# 주의: st.markdown 안의 HTML/CSS에는 빈 줄을 넣지 마세요. (빈 줄이 있으면 코드로 보일 수 있어요)
css = (
    "<style>"
    ".stApp{background:linear-gradient(180deg,#8EC5FC 0%,#E0C3FC 100%);}"
    ".block-container{position:relative;z-index:1;}"
    # 한 줄 안의 그림/글자/버튼을 세로 가운데로 맞춤
    "[data-testid='stHorizontalBlock']{align-items:center;}"
    ".balloon{position:fixed;top:-80px;background:white;"
    "border-radius:50% 50% 50% 50% / 60% 60% 40% 40%;"
    "opacity:0.85;pointer-events:none;z-index:0;"
    "animation-name:fall,sway;animation-iteration-count:infinite,infinite;"
    "animation-timing-function:linear,ease-in-out;}"
    ".balloon::after{content:'';position:absolute;bottom:-5px;left:50%;"
    "transform:translateX(-50%);border-left:5px solid transparent;"
    "border-right:5px solid transparent;border-top:7px solid white;}"
    "@keyframes fall{from{top:-80px;}to{top:105vh;}}"
    "@keyframes sway{0%{margin-left:-15px;}50%{margin-left:15px;}100%{margin-left:-15px;}}"
    "</style>"
)

# CSS와 풍선을 화면에 적용 (HTML을 넣으려면 unsafe_allow_html=True가 필요해요)
st.markdown(css + balloon_html, unsafe_allow_html=True)

# 4. 앱 제목
st.title("두근두근 급식실")

# 5. 날짜 안내
st.subheader("12월 3일(목) 점심 메뉴")

# 6. 메뉴 이름과 그림 주소를 짝지어 저장 (딕셔너리)
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greats
