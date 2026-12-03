# main.py
# '두근두근 급식실' 스트림릿 앱 (풍선 배경 + 하트 순위 정렬 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 하얀 풍선 만들기
# 풍선 개수를 바꾸고 싶으면 아래 숫자만 바꾸세요.
풍선_개수 = 14

balloon_html = ""
for i in range(풍선_개수):
    # 풍선마다 위치, 크기, 속도, 시작 시간을 조금씩 다르게 계산합니다.
    # (매번 같은 값이 나오도록 i를 이용한 계산식을 사용했어요.)
    left = (i * 7 + 5) % 95          # 가로 위치 (%)
    size = 30 + (i * 11) % 30        # 풍선 크기 (px)
    duration = 9 + (i * 3) % 8       # 내려오는 데 걸리는 시간 (초)
    delay = -(i * 2) % 12            # 음수 지연: 처음부터 화면에 풍선이 흩어져 있게 함
    balloon_html += (
        f'<div class="balloon" style="left:{left}%; width:{size}px; '
        f'height:{int(size * 1.2)}px; animation-duration:{duration}s, 3s; '
        f'animation-delay:{delay}s, 0s;"></div>'
    )

# 3. CSS로 배경색과 풍선 움직임 꾸미기
# CSS는 웹페이지의 모양을 꾸미는 언어예요.
# @keyframes는 "시간에 따라 어떻게 움직일지"를 정하는 규칙이에요.
css = """
<style>
/* 배경: 연한 하늘색 그라데이션 */
.stApp {
    background: linear-gradient(180deg, #8EC5FC 0%, #E0C3FC 100%);
}

/* 앱 내용이 풍선 위에 보이도록 설정 */
.block-container {
    position: relative;
    z-index: 1;
}

/* 하얀 풍선 모양 */
.balloon {
    position: fixed;
    top: -80px;
    background: white;
    border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
    opacity: 0.85;
    pointer-events: none;   /* 풍선이 버튼 클릭을 방해하지 않게 함 */
    z-index: 0;
    animation-name: fall, sway;
    animation-iteration-count: infinite, infinite;
    animation-timing-function: linear, ease-in-out;
}

/* 풍선 아래 매듭 */
.balloon::after {
    content: "";
    position: absolute;
    bottom: -5px;
    left: 50%;
    transform: translateX(-50%);
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 7px solid white;
}

/* 위에서 아래로 내려오는 움직임 */
@keyframes fall {
    from { top: -80px; }
    to   { top: 105vh; }
}

/* 좌우로 살랑살랑 흔들리는 움직임 */
@keyframes sway {
    0%   { margin-left: -15px; }
    50%  { margin-left: 15px; }
    100% { margin-left: -15px; }
}
</style>
"""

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
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 7. 하트 수 저장 공간 만들기
# session_state는 화면이 새로 실행되어도 값을 기억해 주는 저장소예요.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu
