# main.py
# '두근두근 급식실' 스트림릿 앱 (크리스마스 배경 + 눈송이 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🎄")

# 2. 눈송이 만들기
# 눈송이 개수를 바꾸고 싶으면 아래 숫자만 바꾸세요.
snow_count = 40

snow_html = ""
for i in range(snow_count):
    # 눈송이마다 위치, 크기, 속도, 시작 시간을 조금씩 다르게 계산합니다.
    left = (i * 13 + 3) % 100          # 가로 위치 (%)
    size = 6 + (i * 5) % 10            # 눈송이 크기 (px)
    duration = 8 + (i * 7) % 9         # 내려오는 데 걸리는 시간 (초)
    delay = -((i * 3) % 14)            # 음수 지연: 처음부터 눈이 흩어져 있게 함
    snow_html += (
        '<div class="snow" style="left:{}%;width:{}px;height:{}px;'
        'animation-duration:{}s;animation-delay:{}s;"></div>'
    ).format(left, size, size, duration, delay)

# 3. 별 만들기 (밤하늘에 반짝이는 작은 점)
star_count = 25
star_html = ""
for i in range(star_count):
    left = (i * 17 + 7) % 100          # 가로 위치 (%)
    top = (i * 11 + 4) % 45            # 세로 위치 (%) - 하늘 윗부분에만
    size = 2 + (i % 3)                 # 별 크기 (px)
    delay = -((i * 2) % 5)             # 반짝이는 시작 시간
    star_html += (
        '<div class="star" style="left:{}%;top:{}%;width:{}px;height:{}px;'
        'animation-delay:{}s;"></div>'
    ).format(left, top, size, size, delay)

# 4. 크리스마스 트리 만들기 (삼각형 3개 + 기둥 + 별 장식)
tree_html = (
    '<div class="tree" style="left:6%;">'
    '<div class="tree-star"></div>'
    '<div class="tri t1"></div><div class="tri t2"></div><div class="tri t3"></div>'
    '<div class="trunk"></div></div>'
    '<div class="tree small" style="right:6%;">'
    '<div class="tree-star"></div>'
    '<div class="tri t1"></div><div class="tri t2"></div><div class="tri t3"></div>'
    '<div class="trunk"></div></div>'
)

# 5. 달과 눈 쌓인 언덕
scenery_html = '<div class="moon"></div><div class="hill hill1"></div><div class="hill hill2"></div>'

# 6. CSS로 배경 꾸미기
# 주의: st.markdown 안의 HTML/CSS에는 빈 줄을 넣지 마세요. (빈 줄이 있으면 코드로 보일 수 있어요)
css = (
    "<style>"
    # 배경: 깊은 밤하늘 그라데이션 (위는 진한 남색, 아래는 청록빛)
    ".stApp{background:linear-gradient(180deg,#0B1D3A 0%,#16365F 60%,#1F4E79 100%);}"
    # 글자가 보이도록 내용 영역을 반투명 흰색 카드로 만들기
    ".block-container{position:relative;z-index:5;background:rgba(255,255,255,0.88);"
    "border-radius:18px;padding:2rem 2rem 3rem 2rem;margin-top:1rem;}"
    # 눈송이
    ".snow{position:fixed;top:-20px;background:white;border-radius:50%;"
    "opacity:0.9;pointer-events:none;z-index:3;"
    "animation-name:snowfall;animation-iteration-count:infinite;"
    "animation-timing-function:linear;}"
    "@keyframes snowfall{from{top:-20px;}to{top:102vh;}}"
    # 별
    ".star{position:fixed;background:#FFF6B0;border-radius:50%;"
    "pointer-events:none;z-index:1;"
    "animation-name:twinkle;animation-duration:3s;"
    "animation-iteration-count:infinite;}"
    "@keyframes twinkle{0%{opacity:0.2;}50%{opacity:1;}100%{opacity:0.2;}}"
    # 달
    ".moon{position:fixed;top:6%;right:12%;width:70px;height:70px;"
    "background:#FFF9D6;border-radius:50%;box-shadow:0 0 30px 10px rgba(255,249,214,0.5);"
    "pointer-events:none;z-index:1;}"
    # 눈 쌓인 언덕 (화면 아래쪽)
    ".hill{position:fixed;bottom:-60px;background:#F4F9FF;border-radius:50%;"
    "pointer-events:none;z-index:2;}"
    ".hill1{left:-10%;width:70%;height:160px;}"
    ".hill2{right:-10%;width:70%;height:130px;background:#E6F0FA;}"
    # 크리스마스 트리
    ".tree{position:fixed;bottom:40px;width:120px;height:170px;"
    "pointer-events:none;z-index:2;}"
    ".tree.small{transform:scale(0.75);transform-origin:bottom right;}"
    ".tri{position:absolute;left:50%;margin-left:-50px;width:0;height:0;"
    "border-left:50px solid transparent;border-right:50px solid transparent;"
    "border-bottom:60px solid #1B7F3B;}"
    ".t1{top:0px;transform:scale(0.6);}"
    ".t2{top:35px;transform:scale(0.8);}"
    ".t3{top:70px;}"
    ".trunk{position:absolute;bottom:0;left:50%;margin-left:-10px;"
    "width:20px;height:30px;background:#6B4226;}"
    ".tree-star{position:absolute;top:-14px;left:50%;margin-left:-8px;"
    "width:16px;height:16px;background:#FFD700;border-radius:50%;"
    "box-shadow:0 0 12px 4px rgba(255,215,0,0.8);z-index:3;}"
    "</style>"
)

# CSS와 그림 요소를 화면에 적용 (HTML을 넣으려면 unsafe_allow_html=True가 필요해요)
st.markdown(css + star_html + scenery_html + tree_html + snow_html, unsafe_allow_html=True)

# 7. 앱 제목
st.title("🎄 두근두근 급식실")

# 8. 날짜 안내
st.subheader("12월 3일(목) 점심 메뉴")

# 9. 원산지 기본 안내 문구
# 실제 원산지는 학교 급식 식단표(나이스, 학교 홈페이지)를 보고 아래 문구를 직접 바꿔 주세요.
# 예) "쌀: 국내산, 고등어: 노르웨이산"
origin_default = "학교 급식 식단표에서 확인 후 입력"

# 10. 메뉴 정보를 저장 (딕셔너리 안에 딕셔너리)
# image: 그림 주소 / english: 영어 이름 / ingredients: 재료 / origin: 원산지
menu_info = {
    "친환경잡곡밥": {
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
        "english": "Eco-friendly Multigrain Rice",
        "ingredients": "쌀, 현미, 보리, 찹쌀, 검정콩 등 잡곡",
        "origin": origin_default,
    },
    "꿀호떡": {
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
        "english": "Honey Hotteok (Sweet Pancake)",
        "ingredients": "밀가루, 꿀, 설탕, 견과류, 이스트",
        "origin": origin_default,
    },
    "설렁탕": {
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
        "english": "Seolleongtang (Ox Bone Soup)",
        "ingredients": "소뼈(사골), 소고기, 대파, 당면, 소금",
        "origin": origin_default,
    },
    "고등어무조림": {
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
        "english": "Braised Mackerel with Radish",
        "ingredients": "고등어, 무, 대파, 간장, 고춧가루, 마늘",
        "origin": origin_default,
    },
    "시금치나물": {
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
        "english": "Seasoned Spinach",
        "ingredients": "시금치, 마늘, 간장, 참기름, 깨",
        "origin": origin_default,
    },
    "미트볼데리야끼볶음": {
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
        "english": "Stir-fried Teriyaki Meatballs",
        "ingredients": "미트볼(다진 고기), 양파, 파프리카, 데리야끼소스",
        "origin": origin_default,
    },
    "배추김치": {
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
        "english": "Napa Cabbage Kimchi",
        "ingredients": "배추, 무, 고춧가루, 마늘, 생강, 젓갈",
        "origin": origin_default,
    },
}

# 11. 하트 수 저장 공간 만들기
# session_state는 화면이 새로 실행되어도 값을 기억해 주는 저장소예요.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_info}


# 12. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 늘립니다.
    st.session_state["hearts"][menu_name] += 1


# 13. 하트가 많은 순서대로 메뉴 이름 정렬하기
# 하트 수에 마이너스(-)를 붙이면 큰 수가 앞으로 와요(내림차순).
def get_neg_heart(menu_name):
    return -st.session_state["hearts"][menu_name]


sorted_names = sorted(menu_info.keys(), key=get_neg_heart)


# 14. 등수 계산하기
# '나보다 하트가 많은 메뉴의 개수 + 1'이 내 등수예요.
# 하트 수가 같으면 같은 등수가 돼요. (처음에는 모두 0개라서 전부 1등이에요.)
def get_rank(menu_name):
    my_hearts = st.session_state["hearts"][menu_name]
    more_count = 0
    for other in menu_info:
        if st.session_state["hearts"][other] > my_hearts:
            more_count += 1
    return more_count + 1


# 15. 정렬된 순서대로 한 줄씩 보여 주기 (그림 / 등수·이름 / 하트 버튼)
for menu in sorted_names:
    info = menu_info[menu]
    rank = get_rank(menu)
    col_image, col_name, col_button = st.columns([1, 2, 1])

    # 왼쪽 칸: 메뉴 그림
    with col_image:
        st.image(info["image"], width=100)

    # 가운데 칸: 등수 + 한국어 이름 + 영어 이름
    with col_name:
        st.markdown("🏆 **{}등**".format(rank))
        st.markdown("**{}**".format(menu))
        st.caption(info["english"])

    # 오른쪽 칸: 하트 버튼 (버튼에 현재 하트 수가 보임)
    with col_button:
        st.button(
            "❤️ {}".format(st.session_state["hearts"][menu]),
            key="button_" + menu,        # 버튼마다 서로 다른 이름표(key)
            on_click=add_heart,          # 눌렀을 때 실행할 함수
            args=(menu,),                # 함수에 넘겨줄 값(메뉴 이름)
        )

    # 재료와 원산지는 펼침 상자 안에 넣어서 화면이 깔끔하게 보이게 해요.
    with st.expander("{} 재료·원산지 보기".format(menu)):
        st.write("**재료:** " + info["ingredients"])
        st.write("**원산지:** " + info["origin"])
