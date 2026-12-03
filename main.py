# main.py
# '두근두근 급식실' 스트림릿 앱 (등수 + 재료 + 원산지 추가 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 빨간 풍선 만들기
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
        '<div class="balloon" style="left:{}%;width:{}px;height:{}px;'
        'animation-duration:{}s;animation-delay:{}s;"></div>'
    ).format(left, size, int(size * 1.2), duration, delay)

# 3. CSS로 배경과 풍선 움직임 꾸미기
# 주의: st.markdown 안의 HTML/CSS에는 빈 줄을 넣지 마세요.
css = (
    "<style>"
    ".stApp{background:#FFF8F0;}"
    ".balloon{position:fixed;top:-80px;background:#E53935;"
    "border-radius:50% 50% 50% 50% / 60% 60% 40% 40%;"
    "opacity:0.85;pointer-events:none;z-index:0;"
    "animation-name:fall;animation-iteration-count:infinite;"
    "animation-timing-function:linear;}"
    ".balloon::after{content:'';position:absolute;bottom:-6px;left:50%;"
    "margin-left:-5px;border-left:5px solid transparent;"
    "border-right:5px solid transparent;border-top:8px solid #E53935;}"
    "@keyframes fall{from{top:-80px;}to{top:105vh;}}"
    "</style>"
)

# CSS와 풍선을 화면에 적용
st.markdown(css + balloon_html, unsafe_allow_html=True)

# 4. 앱 제목
st.title("두근두근 급식실")

# 5. 날짜 안내
st.subheader("12월 3일(목) 점심 메뉴")

# 6. 원산지 기본 안내 문구
# 실제 원산지는 학교 급식 식단표(나이스, 학교 홈페이지)를 보고 아래 문구를 직접 바꿔 주세요.
# 예) "쌀: 국내산, 고등어: 노르웨이산"
origin_default = "학교 급식 식단표에서 확인 후 입력"

# 7. 메뉴 정보를 저장 (딕셔너리 안에 딕셔너리)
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

# 8. 하트 수 저장 공간 만들기
# session_state는 화면이 새로 실행되어도 값을 기억해 주는 저장소예요.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_info}


# 9. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 늘립니다.
    st.session_state["hearts"][menu_name] += 1


# 10. 하트가 많은 순서대로 메뉴 이름 정렬하기
# 하트 수에 마이너스(-)를 붙이면 큰 수가 앞으로 와요(내림차순).
def get_neg_heart(menu_name):
    return -st.session_state["hearts"][menu_name]


sorted_names = sorted(menu_info.keys(), key=get_neg_heart)


# 11. 등수 계산하기
# '나보다 하트가 많은 메뉴의 개수 + 1'이 내 등수예요.
# 하트 수가 같으면 같은 등수가 돼요. (처음에는 모두 0개라서 전부 1등이에요.)
def get_rank(menu_name):
    my_hearts = st.session_state["hearts"][menu_name]
    more_count = 0
    for other in menu_info:
        if st.session_state["hearts"][other] > my_hearts:
            more_count += 1
    return more_count + 1


# 12. 정렬된 순서대로 한 줄씩 보여 주기 (그림 / 등수·이름 / 하트 버튼)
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
