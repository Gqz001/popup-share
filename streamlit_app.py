import streamlit as st
import random

# 套餐文字内容（可直接修改）
POPUP_TEXTS = [
    "联通29元=190G+300分钟",
    "电信29元=185G通用流量",
    "29元=140G+100分钟+4年会员",
    "30.1元=120G+600分钟（长期）",
    "广电29元=192G全国流量",
    "广电28元=350G通用+定向",
    "联通29.9元=310G+100分钟+4年会员",
    "需要请滴滴我",
    "私信办理更快捷",
    "限时优惠，手慢无",
    "正规套餐，官方可查"
]

# 颜色库
BG_COLORS = [
    "#FF4444", "#44DD44", "#4444FF", "#FFFF44",
    "#FF44FF", "#44FFFF", "#FF9944", "#AA44FF"
]

# 初始化状态
if "show_cards" not in st.session_state:
    st.session_state.show_cards = False

# 页面样式（适配手机）
st.set_page_config(page_title="流量套餐优惠", layout="centered")
st.title("📶 流量套餐优惠合集")
st.subheader("点击按钮查看所有优惠", divider="rainbow")

# 显示按钮
if st.button("✨ 显示全部套餐", type="primary", use_container_width=True):
    st.session_state.show_cards = True

# 弹出套餐卡片（慢节奏，清晰可见）
if st.session_state.show_cards:
    col1, col2 = st.columns(2)  # 两列布局，适配手机
    cols = [col1, col2]
    card_count = 0  # 计数，控制卡片数量

    # 生成40个卡片，逐个显示（间隔0.1秒，不拥挤）
    for _ in range(40):
        text = random.choice(POPUP_TEXTS)
        bg_color = random.choice(BG_COLORS)
        text_color = "black" if bg_color in ["#FFFF44", "#44FFFF"] else "white"

        # 交替放在两列
        with cols[card_count % 2]:
            st.markdown(
                f"""
                <div style="background-color:{bg_color};color:{text_color};padding:18px;border-radius:12px;margin-bottom:12px;text-align:center;font-size:15px;font-weight:bold;">
                    {text}
                </div>
                """,
                unsafe_allow_html=True
            )
        card_count += 1
        st.rerun()  # 逐个显示，不瞬间铺满