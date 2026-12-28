import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="Healthy Line - Your Health, Your Journey", page_icon="🌿", layout="wide")

DATA_FILE = "health_data.csv"

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Date", "Steps", "Water", "Sleep", "Screen Time"])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

def ring_card(title, value_text, goal_text, pct, color, bg_color="#E5E7EB"):
    pct_clamped = max(0.0, min(float(pct), 1.0))
    radius = 52
    circumference = 2 * 3.14159265 * radius
    dash_offset = circumference * (1 - pct_clamped)
    pct_label = int(round(pct_clamped * 100))

    return f"""
    <div style="
        background:#FFFFFF;
        border:1px solid #E5E7EB;
        border-radius:20px;
        padding:18px 14px;
        text-align:center;
        box-shadow:0 4px 14px rgba(0,0,0,0.04);
    ">
        <div style="font-weight:700;font-size:15px;color:#111827;margin-bottom:10px;">{title}</div>
        <div style="position:relative;width:130px;height:130px;margin:0 auto;">
            <svg width="130" height="130" viewBox="0 0 130 130">
                <circle cx="65" cy="65" r="{radius}" fill="none" stroke="{bg_color}" stroke-width="12" />
                <circle cx="65" cy="65" r="{radius}" fill="none" stroke="{color}" stroke-width="12"
                        stroke-linecap="round"
                        stroke-dasharray="{circumference:.2f}"
                        stroke-dashoffset="{dash_offset:.2f}"
                        transform="rotate(-90 65 65)" />
            </svg>
            <div style="
                position:absolute;top:50%;left:50%;
                transform:translate(-50%,-50%);
                line-height:1.2;
            ">
                <div style="font-size:18px;font-weight:800;color:#111827;">{value_text}</div>
                <div style="font-size:12px;font-weight:600;color:{color};">{pct_label}%</div>
            </div>
        </div>
        <div style="font-size:12px;color:#6B7280;margin-top:10px;">{goal_text}</div>
    </div>
    """

def sport_bird_svg(mood="happy"):
    brow = '<path d="M36 42 L50 47" stroke="#0F172A" stroke-width="3" stroke-linecap="round"/>' if mood == "coach" else ""
    return f"""
    <svg width="96" height="96" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
        <!-- Headband -->
        <path d="M24 38 Q50 22 76 38" fill="none" stroke="#EF4444" stroke-width="8" stroke-linecap="round"/>
        <!-- Body -->
        <ellipse cx="52" cy="60" rx="28" ry="25" fill="#38BDF8"/>
        <!-- Belly -->
        <ellipse cx="58" cy="66" rx="16" ry="15" fill="#E0F2FE"/>
        <!-- Wing -->
        <path d="M30 56 Q16 64 28 74 Q38 72 42 63 Z" fill="#0284C7"/>
        <!-- Beak -->
        <polygon points="78,52 95,58 78,65" fill="#F59E0B"/>
        <!-- Eye -->
        <circle cx="64" cy="48" r="6" fill="#FFFFFF"/>
        <circle cx="66" cy="48" r="3" fill="#0F172A"/>
        {brow}
        <!-- Feet -->
        <path d="M44 84 L40 94 M44 84 L48 94 M60 84 L56 94 M60 84 L64 94" stroke="#EA580C" stroke-width="3" stroke-linecap="round"/>
    </svg>
    """

BIRD_QUESTIONS = [
    {
        "topic": "الماء والترطيب",
        "question": "كم كوب ماء شربت حتى الآن منذ استيقاظك؟",
        "options": ["أقل من كوبين", "3–5 أكواب", "6 أكواب أو أكثر"],
        "tip": "نصيحة كابتن ريشة: زِد كوباً واحداً قبل كل وجبة لتقترب بسهولة من هدف اللترات."
    },
    {
        "topic": "الحركة والخطوات",
        "question": "هل قمت بجولة مشي سريعة لمدة 10 دقائق اليوم؟",
        "options": ["لا بعد", "نعم، مرة واحدة", "نعم، أكثر من مرة"],
        "tip": "نصيحة كابتن ريشة: المشي بعد الغداء أو العشاء يرفع الخطوات ويحسّن الهضم."
    },
    {
        "topic": "الإحماء والمرونة",
        "question": "هل مدّدت رقبتك وكتفيك أثناء الجلوس الطويل؟",
        "options": ["نسيت اليوم", "قليلاً", "نعم، بانتظام"],
        "tip": "نصيحة كابتن ريشة: 60 ثانية تمدد كل ساعة تمنع الشد العضلي."
    },
    {
        "topic": "النوم والشاشة",
        "question": "ما خطتك لهاتفك قبل النوم الليلة؟",
        "options": ["سأبقيه بجانبي", "سأفعّل الوضع الليلي فقط", "سأبعده قبل النوم بـ 45 دقيقة"],
        "tip": "نصيحة كابتن ريشة: تقليل الشاشات مساءً يساعدك على نوم أعمق."
    },
]

if "goals" not in st.session_state:
    st.session_state.goals = {
        "Steps": 8000,
        "Water": 2.5,
        "Sleep": 8.0,
        "Screen Time": 3.0
    }
if "name" not in st.session_state:
    st.session_state.name = "Mohammed Jehad"
if "bird_q_idx" not in st.session_state:
    st.session_state.bird_q_idx = 0
if "bird_answers" not in st.session_state:
    st.session_state.bird_answers = {}

df = load_data()

with st.sidebar:
    st.title("Healthy Line 🌿")
    st.caption("Your Health, Your Journey")
    st.markdown("**MAIN MENU**")
    page = st.radio(
        "Menu",
        ["Home", "Charts", "Healthy Choice", "Summary"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("**PERSONAL**")
    personal_page = st.radio(
        "Personal",
        ["None", "Profile", "Settings"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.caption("Produced by: **Mohammed Jehad**")

active_page = personal_page if personal_page != "None" else page

if active_page == "Home":
    st.title(f"Welcome to Healthy Line 🌱 {st.session_state.name}")
    st.write("Take care of your health one day at a time. Track your daily habits, understand your progress and make healthy choices.")
    st.markdown("---")

    # شخصية العصفور الرياضي (كابتن ريشة)
    q_data = BIRD_QUESTIONS[st.session_state.bird_q_idx]
    with st.container(border=True):
        b_col1, b_col2 = st.columns([1, 4])
        with b_col1:
            st.markdown(
                f"<div style='display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:6px;'>"
                f"{sport_bird_svg('coach')}"
                f"<span style='font-weight:700;color:#0284C7;font-size:14px;'>كابتن ريشة</span>"
                f"<span style='color:#64748B;font-size:12px;'>{q_data['topic']}</span>"
                f"</div>",
                unsafe_allow_html=True,
            )
        with b_col2:
            st.markdown(f"### سؤال اليوم: {q_data['question']}")
            prev_choice = st.session_state.bird_answers.get(q_data["topic"], q_data["options"][0])
            choice = st.radio(
                "اختر إجابتك:",
                q_data["options"],
                index=q_data["options"].index(prev_choice) if prev_choice in q_data["options"] else 0,
                horizontal=True,
                key=f"bird_radio_{st.session_state.bird_q_idx}"
            )
            btn_col1, btn_col2, btn_col3 = st.columns([1.2, 1.2, 2.6])
            with btn_col1:
                if st.button("تأكيد الإجابة", key="confirm_bird"):
                    st.session_state.bird_answers[q_data["topic"]] = choice
                    st.success(f"تم تسجيل إجابتك ({choice}). {q_data['tip']}")
            with btn_col2:
                if st.button("السؤال التالي 🐦", key="next_bird"):
                    st.session_state.bird_q_idx = (st.session_state.bird_q_idx + 1) % len(BIRD_QUESTIONS)
                    st.rerun()

    st.subheader("Today's Health Overview")
    today_str = str(date.today())
    today_data = df[df["Date"] == today_str]

    if not today_data.empty:
        row = today_data.iloc[-1]
        steps, water, sleep, screen = int(row["Steps"]), float(row["Water"]), float(row["Sleep"]), float(row["Screen Time"])
    else:
        steps, water, sleep, screen = 0, 0.0, 0.0, 0.0

    goals = st.session_state.goals
    steps_pct = steps / goals["Steps"] if goals["Steps"] else 0
    water_pct = water / goals["Water"] if goals["Water"] else 0
    sleep_pct = sleep / goals["Sleep"] if goals["Sleep"] else 0
    screen_pct = screen / goals["Screen Time"] if goals["Screen Time"] else 0

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            ring_card("Footsteps 👣", f"{steps:,}", f"Goal: {goals['Steps']:,}", steps_pct, "#22C55E", "#DCFCE7"),
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            ring_card("Water 💧", f"{water} L", f"Goal: {goals['Water']} L", water_pct, "#0EA5E9", "#E0F2FE"),
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            ring_card("Sleep 😴", f"{sleep} h", f"Goal: {goals['Sleep']} h", sleep_pct, "#8B5CF6", "#EDE9FE"),
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            ring_card("Screen Time 📱", f"{screen} h", f"Limit: {goals['Screen Time']} h", screen_pct, "#F97316", "#FFEDD5"),
            unsafe_allow_html=True,
        )

    st.markdown("### Log Today's Habits")
    with st.form("log_form"):
        col1, col2 = st.columns(2)
        with col1:
            in_date = st.date_input("Date", value=date.today())
            in_steps = st.number_input("Footsteps", min_value=0, max_value=100000, value=steps, step=500)
            in_water = st.number_input("Water Intake (Liters)", min_value=0.0, max_value=15.0, value=water, step=0.25)
        with col2:
            in_sleep = st.number_input("Sleep Time (Hours)", min_value=0.0, max_value=24.0, value=sleep, step=0.5)
            in_screen = st.number_input("Screen Time (Hours)", min_value=0.0, max_value=24.0, value=screen, step=0.5)

        if st.form_submit_button("Save Today's Data"):
            new_row = pd.DataFrame([{
                "Date": str(in_date),
                "Steps": in_steps,
                "Water": in_water,
                "Sleep": in_sleep,
                "Screen Time": in_screen
            }])
            df = df[df["Date"] != str(in_date)]
            df = pd.concat([df, new_row], ignore_index=True).sort_values("Date")
            save_data(df)
            st.success("تم حفظ بياناتك بنجاح!")
            st.rerun()

elif active_page == "Charts":
    st.title("Charts & Progress 📈")
    if df.empty:
        st.info("لا توجد بيانات بعد. قم بتسجيل بياناتك من صفحة Home.")
    else:
        chart_df = df.set_index("Date")
        st.subheader("Footsteps")
        st.bar_chart(chart_df["Steps"])
        st.subheader("Water Intake (L)")
        st.line_chart(chart_df["Water"])
        st.subheader("Sleep Time vs Screen Time (h)")
        st.line_chart(chart_df[["Sleep", "Screen Time"]])

elif active_page == "Healthy Choice":
    st.title("Healthy Choice 🌿")
    st.write("* **Water intake:** اشرب كوب ماء عند الاستيقاظ وقبل كل وجبة للوصول لهدفك اليومي.")
    st.write("* **Footsteps:** المشي 10–15 دقيقة بعد كل وجبة يرفع عدد خطواتك بسهولة.")
    st.write("* **Sleep time:** ثبّت موعد النوم والاستيقاظ، وتجنّب الكافيين قبل النوم بـ 6 ساعات.")
    st.write("* **Screen time:** أبعد الهاتف عن السرير قبل النوم بـ 45–60 دقيقة.")
    if st.session_state.bird_answers:
        st.markdown("### إجاباتك مع كابتن ريشة 🐦")
        for topic, ans in st.session_state.bird_answers.items():
            st.write(f"- **{topic}:** {ans}")

elif active_page == "Summary":
    st.title("Summary 📋")
    if df.empty:
        st.info("لا توجد بيانات لعرض الملخص.")
    else:
        st.dataframe(df, use_container_width=True)
        st.download_button(
            "Download CSV",
            df.to_csv(index=False).encode("utf-8"),
            "health_data.csv",
            "text/csv"
        )
        st.subheader("Averages (المتوسط اليومي)")
        a1, a2, a3, a4 = st.columns(4)
        a1.metric("Avg Steps", f"{df['Steps'].mean():,.0f}")
        a2.metric("Avg Water (L)", f"{df['Water'].mean():.2f}")
        a3.metric("Avg Sleep (h)", f"{df['Sleep'].mean():.1f}")
        a4.metric("Avg Screen (h)", f"{df['Screen Time'].mean():.1f}")

elif active_page == "Profile":
    st.title("Profile 👤")
    new_name = st.text_input("Your Name", value=st.session_state.name)
    if st.button("Update Profile"):
        st.session_state.name = new_name
        st.success("تم تحديث الاسم!")

elif active_page == "Settings":
    st.title("Settings ⚙️")
    st.subheader("Daily Goals")
    g_steps = st.number_input("Steps Goal", min_value=1000, max_value=50000, value=st.session_state.goals["Steps"], step=500)
    g_water = st.number_input("Water Goal (L)", min_value=0.5, max_value=10.0, value=st.session_state.goals["Water"], step=0.25)
    g_sleep = st.number_input("Sleep Goal (h)", min_value=4.0, max_value=12.0, value=st.session_state.goals["Sleep"], step=0.5)
    g_screen = st.number_input("Max Screen Time (h)", min_value=0.5, max_value=16.0, value=st.session_state.goals["Screen Time"], step=0.5)

    if st.button("Save Goals"):
        st.session_state.goals = {
            "Steps": g_steps,
            "Water": g_water,
            "Sleep": g_sleep,
            "Screen Time": g_screen
        }
        st.success("تم حفظ الأهداف اليومية!")

st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#6B7280;font-size:13px;'>Healthy Line &copy; 2026 | Produced by <b>Mohammed Jehad</b></div>",
    unsafe_allow_html=True
)