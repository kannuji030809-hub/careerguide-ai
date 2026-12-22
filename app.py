import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

st.set_page_config(page_title="CareerGuide AI | Explore your future", page_icon="🧭", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&display=swap');
html,body,[class*="css"]{font-family:'Space Grotesk',sans-serif}
.stApp{background:#080a08;color:#f4f5f0}
[data-testid="stHeader"]{background:#080a08}
.block-container{max-width:1320px;padding:1.5rem 2.5rem 4rem}
h1,h2,h3{color:#f4f5f0!important;letter-spacing:-.045em}
p,label,.stMarkdown{color:#c4c8bd}
.cg-topbar{border-bottom:1px solid #242920;padding:10px 0 22px}
.cg-brand{color:#e8ede2;font-size:1rem;letter-spacing:.06em}
.cg-brand span{color:#b7ff37}
.cg-pill{background:#b7ff37;color:#10140b;border:0;font-size:.68rem}
.cg-hero{background:#080a08;border:1px solid #242920;border-radius:4px;padding:54px 48px;margin:22px 0 30px;box-shadow:none;min-height:390px;position:relative}
.cg-hero:after{content:'';position:absolute;width:420px;height:420px;right:3%;top:-15px;border-radius:48% 52% 58% 42%;background:radial-gradient(ellipse at 40% 35%,#f4ffe4 0%,#b7ff37 9%,#6b9d28 20%,#152015 44%,transparent 70%);filter:drop-shadow(0 0 35px #7fba3440);transform:rotate(-28deg);opacity:.9}
.cg-hero:before{content:'✳';position:absolute;z-index:1;right:12%;top:8%;font-size:15rem;color:#f6ffe9;text-shadow:0 0 18px #b7ff37,0 0 60px #b7ff37;transform:rotate(18deg);opacity:.72}
.cg-hero h1{color:#f4f5f0!important;font-size:clamp(2.5rem,5vw,4.6rem)!important;line-height:1.02;max-width:650px;font-weight:600}
.cg-hero h1 em{color:#b7ff37;font-style:normal}
.cg-hero p{color:#a7ada0!important;max-width:500px;font-size:.95rem}
.cg-eyebrow{color:#b7ff37;letter-spacing:.16em}
.cg-metrics{max-width:600px;position:relative;z-index:2}
.cg-metric{border:1px solid #30382b;background:#10140e;border-radius:3px;color:#dce4d1}
.cg-section{background:#10120f;border:1px solid #292e25;border-radius:4px;padding:26px;margin:16px 0;box-shadow:none}
.cg-section-title{color:#f1f4eb;font-size:1.35rem}
.cg-section-sub{color:#939b8c}
[data-testid="stSidebar"]{background:#10120f;border-right:1px solid #252b20}
[data-testid="stSidebar"] *{color:#e2e7d9!important}
[data-testid="stSidebar"] input,[data-testid="stSidebar"] [data-baseweb="input"]{background:#1b2017!important;border-color:#363d2e!important}
.stButton>button,.stDownloadButton>button{background:#b7ff37;color:#11150b;border:0;border-radius:3px;font-weight:700;box-shadow:none}
.stButton>button:hover,.stDownloadButton>button:hover{background:#c9ff68;color:#11150b}
[data-testid="stSlider"] [role="slider"]{background:#b7ff37}
[data-testid="stDataFrame"]{border:1px solid #2d3328;border-radius:4px}
[data-testid="stExpander"]{background:#10120f;border:1px solid #2a3025;border-radius:4px}
.cg-foot{color:#7b8372;border-top:1px solid #252b20;margin-top:32px;padding-top:20px}
@media(max-width:800px){.block-container{padding:1rem}.cg-hero{padding:30px 22px;min-height:460px}.cg-hero:after{width:250px;height:250px;right:-5%;top:190px}.cg-hero:before{font-size:8rem;right:10%;top:210px}.cg-hero h1{font-size:2.4rem!important}}
</style>
""", unsafe_allow_html=True)

DATA = Path(__file__).parent / "data" / "onet"

RIASEC = ["Realistic", "Investigative", "Artistic", "Social", "Enterprising", "Conventional"]
RIASEC_DESC = {
    "Realistic": "Practical, hands-on, tools, machines, making or building",
    "Investigative": "Science, research, logic, analysis and solving problems",
    "Artistic": "Creative expression, design, writing, media and visual ideas",
    "Social": "Teaching, helping, healthcare, advising and teamwork",
    "Enterprising": "Leadership, business, persuading, organizing and entrepreneurship",
    "Conventional": "Structured work, details, data, records and systems"
}

# Subject choices are connected to actual O*NET Knowledge names where available.
SUBJECT_KNOWLEDGE = {
    "Mathematics": ["Mathematics", "Mathematics and Science", "Statistics", "Computers and Electronics"],
    "Physics": ["Physics", "Engineering and Technology", "Computers and Electronics"],
    "Chemistry": ["Chemistry", "Biology", "Engineering and Technology"],
    "Biology": ["Biology", "Medicine and Dentistry", "Therapy and Counseling"],
    "Computer Science / Informatics": ["Computers and Electronics", "Engineering and Technology", "Telecommunications"],
    "English / Languages": ["English Language", "Foreign Language", "Communications and Media"],
    "Economics / Business": ["Economics and Accounting", "Administration and Management", "Sales and Marketing"],
    "Art / Design": ["Fine Arts", "Design", "Communications and Media"],
    "Psychology": ["Psychology", "Therapy and Counseling", "Sociology and Anthropology"],
    "History / Political Science": ["History and Archeology", "Law and Government", "Sociology and Anthropology"]
}
STRENGTH_TRAITS = {
    "Logical / mathematical thinking": ["Investigative", "Conventional"],
    "Science / experiments": ["Investigative", "Realistic"],
    "Writing / communication": ["Artistic", "Social"],
    "Creativity / design": ["Artistic"],
    "Helping / teamwork": ["Social"],
    "Leadership / persuasion": ["Enterprising", "Social"],
    "Technology / coding": ["Investigative", "Realistic"],
    "Planning / detail": ["Conventional", "Enterprising"]
}
HOBBY_TRAITS = {
    "Building, fixing, robotics": ["Realistic"],
    "Science experiments, puzzles": ["Investigative"],
    "Drawing, music, writing, design": ["Artistic"],
    "Volunteering, mentoring, helping": ["Social"],
    "Debate, organizing events, business": ["Enterprising"],
    "Planning, spreadsheets, organizing": ["Conventional"],
    "Coding, gaming, technology": ["Investigative", "Realistic"],
    "Sports, fitness, outdoor activities": ["Realistic", "Social"]
}
WORK_TRAITS = {
    "People-focused / collaborative": ["Social", "Enterprising"],
    "Independent / deep-focus work": ["Investigative", "Conventional"],
    "Hands-on / practical work": ["Realistic"],
    "Creative / flexible environment": ["Artistic"],
    "Business / leadership environment": ["Enterprising"],
    "Structured / organized environment": ["Conventional"]
}

# Illustrative India salary ranges (₹ lakh/year), based on role-level salary guides.
# These are broad estimates, not guaranteed pay; update this CSV from verified sources
# before public launch. Roles without a close title match are marked "Not available".
INDIA_SALARY = {
    "Software Engineer": (6, 12, 12, 25),
    "Data Scientist": (6, 15, 15, 35),
    "AI/ML Engineer": (6.5, 9.5, 9.5, 24),
    "Front-End Developer": (5, 10, 10, 20),
    "Back-End Developer": (6, 12, 12, 25),
    "Web Developer": (5, 10, 10, 22),
    "Data Analyst": (4, 8, 8, 15),
    "Cybersecurity Analyst": (5, 10, 10, 20),
    "Systems Analyst": (5, 10, 10, 22),
    "Cloud Engineer": (5.5, 10, 10, 20),
    "Mechanical Engineer": (3.5, 7, 7, 14),
    "Civil Engineer": (3, 6, 6, 12),
    "Electrical Engineer": (3.5, 7, 7, 14),
    "Accountant": (3, 6, 6, 12),
    "Financial Analyst": (4, 8, 8, 16),
    "Marketing Specialist": (3.5, 7, 7, 15),
    "Graphic Designer": (3, 6, 6, 12),
    "Teacher": (3, 6, 6, 12),
    "Registered Nurse": (2.5, 5.5, 5.5, 10),
}
def salary_for_title(title):
    title = str(title).lower()
    for role, values in INDIA_SALARY.items():
        if role.lower() in title or title in role.lower():
            return values
    # Broad occupation family fallbacks, intentionally conservative and clearly approximate.
    if any(x in title for x in ["software", "programmer", "developer", "computer", "web"]):
        return (4, 10, 10, 22)
    if any(x in title for x in ["engineer", "engineering"]):
        return (3, 7, 7, 15)
    if any(x in title for x in ["analyst", "data", "statistic"]):
        return (4, 9, 9, 20)
    if any(x in title for x in ["teacher", "instructor", "education"]):
        return (3, 6, 6, 12)
    if any(x in title for x in ["nurse", "health", "medical", "therapist"]):
        return (2.5, 6, 6, 15)
    return (None, None, None, None)

@st.cache_data
def load_profiles():
    interest_file = DATA / "career_interest_types.csv"
    df = pd.read_csv(interest_file)
    df = df[(df["Scale ID"] == "OI") & (df["Element Name"].isin(RIASEC))].copy()
    df["Data Value"] = pd.to_numeric(df["Data Value"], errors="coerce")
    profiles = df.pivot_table(
        index=["O*NET-SOC Code", "Title"], columns="Element Name",
        values="Data Value", aggfunc="mean"
    ).reset_index()
    for trait in RIASEC:
        if trait not in profiles.columns:
            profiles[trait] = 0.0
    profiles = profiles.dropna(subset=RIASEC).copy()

    # FIX: Knowledge is keyed by occupation code only, not (code, title).
    k = pd.read_csv(DATA / "knowledge.csv")
    k = k[(k["Scale ID"] == "IM") & (k["Recommend Suppress"] != "Y")].copy()
    k["Data Value"] = pd.to_numeric(k["Data Value"], errors="coerce")
    k = k.dropna(subset=["Data Value"])
    knowledge_values = k.groupby("O*NET-SOC Code").apply(
        lambda g: dict(zip(g["Element Name"], g["Data Value"])), include_groups=False
    ).to_dict()

    edu = pd.read_csv(DATA / "education.csv")
    edu = edu[(edu["Element ID"] == "2.D.1") & (edu["Scale ID"] == "RL")].copy()
    edu["Category"] = pd.to_numeric(edu["Category"], errors="coerce")
    edu["Data Value"] = pd.to_numeric(edu["Data Value"], errors="coerce")
    cats = pd.read_csv(DATA / "education_categories.csv")
    cats["Category"] = pd.to_numeric(cats["Category"], errors="coerce")
    edu = edu.merge(cats[["Category", "Category Description"]], on="Category", how="left")
    edu = edu.sort_values("Data Value", ascending=False).drop_duplicates("O*NET-SOC Code")
    edu_map = edu.set_index("O*NET-SOC Code")["Category Description"].to_dict()

    tasks = pd.read_csv(DATA / "emerging_tasks.csv")
    task_map = tasks.groupby("O*NET-SOC Code")["Task"].apply(
        lambda x: list(x.dropna().astype(str).head(3))
    ).to_dict()
    return profiles, knowledge_values, edu_map, task_map

def collect_trait_signals(subjects, hobbies, strengths, work_style):
    signals = {t: 0.0 for t in RIASEC}
    for hobby in hobbies:
        for t in HOBBY_TRAITS.get(hobby, []):
            signals[t] += 1.0
    for strength in strengths:
        for t in STRENGTH_TRAITS.get(strength, []):
            signals[t] += 1.2
    for t in WORK_TRAITS.get(work_style, []):
        signals[t] += 1.0
    # Subject preferences support interest ratings, but should not overwhelm them.
    subject_trait_hint = {
        "Mathematics": ["Investigative", "Conventional"],
        "Physics": ["Investigative", "Realistic"],
        "Chemistry": ["Investigative", "Realistic"],
        "Biology": ["Investigative", "Social"],
        "Computer Science / Informatics": ["Investigative", "Realistic", "Conventional"],
        "English / Languages": ["Artistic", "Social"],
        "Economics / Business": ["Enterprising", "Conventional"],
        "Art / Design": ["Artistic"],
        "Psychology": ["Investigative", "Social"],
        "History / Political Science": ["Investigative", "Social", "Enterprising"]
    }
    for subject in subjects:
        for t in subject_trait_hint.get(subject, []):
            signals[t] += 0.45
    return signals

def match_careers(profiles, knowledge_map, ratings, subjects, hobbies, strengths, work_style, salary_goal_lpa, salary_stage):
    student_interest = np.array([ratings[t] for t in RIASEC], dtype=float)
    signal_map = collect_trait_signals(subjects, hobbies, strengths, work_style)
    extra = np.array([signal_map[t] for t in RIASEC], dtype=float)
    combined = student_interest + extra

    # O*NET interest scores are on a different scale; map them approximately to 0–5.
    occupational = profiles[RIASEC].to_numpy(dtype=float)
    occupational = np.clip(occupational / 7.0 * 5.0, 0, 5)
    student = np.clip(combined, 0, 5)
    # Weighted similarity on the six dimensions; no single category can dominate.
    trait_weights = np.ones(6)
    trait_diff = np.abs(occupational - student)
    interest_score = 100 * (1 - np.average(trait_diff, axis=1, weights=trait_weights) / 5.0)
    interest_score = np.clip(interest_score, 0, 100)

    # Subject-to-occupation knowledge fit uses the actual knowledge table values.
    subject_areas = set()
    for s in subjects:
        subject_areas.update(SUBJECT_KNOWLEDGE.get(s, []))
    knowledge_score = np.zeros(len(profiles))
    knowledge_evidence = []
    for i, code in enumerate(profiles["O*NET-SOC Code"]):
        occ_knowledge = knowledge_map.get(code, {})
        values = [occ_knowledge.get(area, 0) for area in subject_areas]
        knowledge_score[i] = min(100, (np.mean(values) / 5.0 * 100)) if values else 50
        knowledge_evidence.append(
            sorted([(area, occ_knowledge.get(area, 0)) for area in subject_areas if area in occ_knowledge],
                   key=lambda x: x[1], reverse=True)
        )

    # Preference fit: overlap between the user's selected traits and occupation profile's stronger traits.
    selected_traits = {t for t, v in ratings.items() if v >= 3}
    selected_traits.update(t for t, v in signal_map.items() if v >= 1)
    pref_score = np.zeros(len(profiles))
    for i, row in enumerate(occupational):
        occ_top = set(np.argsort(row)[-2:].tolist())
        user_ids = {RIASEC.index(t) for t in selected_traits}
        if user_ids:
            pref_score[i] = 100 * len(occ_top & user_ids) / max(1, len(occ_top))
        else:
            pref_score[i] = 50

    # Weighted blend: interests lead, knowledge fit matters, preferences add context.
    # Marks are intentionally not used to suppress or boost occupation choices.
    final = 0.60 * interest_score + 0.28 * knowledge_score + 0.12 * pref_score
    result = profiles[["O*NET-SOC Code", "Title"]].copy()
    result["CareerGuide match index"] = final.round(1)
    result["Interest fit"] = interest_score.round(1)
    result["Subject knowledge fit"] = knowledge_score.round(1)
    result["Preference fit"] = pref_score.round(1)
    result["Matched knowledge areas"] = ["; ".join([x[0] for x in v[:4]]) for v in knowledge_evidence]
    salary_data = [salary_for_title(title) for title in result["Title"]]
    result["India entry-level estimate (LPA)"] = [
        f"₹{x[0]}–{x[1]} LPA" if x[0] is not None else "Not available / verify locally"
        for x in salary_data
    ]
    result["India mid-career estimate (LPA)"] = [
        f"₹{x[2]}–{x[3]} LPA" if x[2] is not None else "Not available / verify locally"
        for x in salary_data
    ]
    # Salary preference is a small optional influence (never overwhelms interest fit).
    if salary_goal_lpa != "No preference":
        targets = {"3–5 LPA": 4, "5–8 LPA": 6.5, "8–12 LPA": 10, "12–20 LPA": 16, "20+ LPA": 22}
        target = targets[salary_goal_lpa]
        ranges = [x[2:4] if salary_stage.startswith("Mid") else x[0:2] for x in salary_data]
        salary_fit = []
        for lo, hi in ranges:
            if lo is None:
                salary_fit.append(50.0) # unknown salary stays neutral; no invented penalty
            elif lo <= target <= hi:
                salary_fit.append(100.0)
            else:
                dist = min(abs(target-lo), abs(target-hi))
                salary_fit.append(max(0, 100 - dist*5))
        result["Salary preference fit"] = np.round(salary_fit,1)
        result["CareerGuide match index"] = (
            0.92*result["CareerGuide match index"] + 0.08*result["Salary preference fit"]
        ).round(1)
    else:
        result["Salary preference fit"] = "Not used"
    result = result.sort_values("CareerGuide match index", ascending=False).drop_duplicates("Title").head(15)
    return result

st.markdown("""
<div class="cg-topbar">
  <div class="cg-brand">🧭 CareerGuide <span>AI</span></div>
  <div class="cg-pill">PERSONALIZED CAREER EXPLORATION</div>
</div>
<div class="cg-hero">
  <div class="cg-eyebrow">Your future, explored with clarity</div>
  <h1>I build futures<br>that <em>feel right.</em></h1>
  <p>Explore career paths shaped by your interests, strengths and ambitions. Discover options that feel alive—and make your next step with more clarity.</p>
  <div class="cg-metrics">
    <div class="cg-metric">✦ Interest-led insights</div>
    <div class="cg-metric">◈ Strength + subject fit</div>
    <div class="cg-metric">₹ India salary outlook</div>
    <div class="cg-metric">↗ Your future, your choices</div>
  </div>
</div>
<div class="cg-section">
  <div class="cg-section-title">Build your student profile</div>
  <div class="cg-section-sub">There are no right or wrong answers. Your honest preferences help create more relevant suggestions.</div>
</div>
""", unsafe_allow_html=True)
st.caption("Career suggestions are exploratory—not an aptitude diagnosis or a guarantee of success. O*NET is primarily U.S. occupational data; salary figures are broad India estimates where a title match is available.")

with st.sidebar:
    st.header("Student profile")
    student_name = st.text_input("Name (optional)")
    current_class = st.selectbox("Current class / stage", ["Class 9", "Class 10", "Class 11", "Class 12", "After Class 12", "College / university", "Other"])
    marks10 = st.number_input("Class 10 marks (%) — optional", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    marks12 = st.number_input("Class 12 marks (%) — optional", min_value=0.0, max_value=100.0, value=0.0, step=1.0)
    st.caption("Marks are shown as academic context only. They do not exclude a student from any career.")
    salary_goal_lpa = st.selectbox(
        "Expected annual salary after gaining experience (₹ LPA)",
        ["No preference", "3–5 LPA", "5–8 LPA", "8–12 LPA", "12–20 LPA", "20+ LPA"],
        index=0
    )
    salary_stage = st.selectbox("Salary estimate to view", ["Entry-level (0–3 years)", "Mid-career (3–7 years)"])

st.markdown('<div class="cg-section"><div class="cg-section-title">01 &nbsp; Subjects you enjoy</div><div class="cg-section-sub">Choose the topics that make you curious or motivated.</div>', unsafe_allow_html=True)
subjects = st.multiselect("Which subjects do you enjoy or want to explore?", list(SUBJECT_KNOWLEDGE.keys()))
st.markdown("</div>", unsafe_allow_html=True)
st.markdown('<div class="cg-section"><div class="cg-section-title">02 &nbsp; Your strengths</div><div class="cg-section-sub">Select skills you feel comfortable using or want to develop.</div>', unsafe_allow_html=True)
strengths = st.multiselect("Which skills or activities feel like strengths?", list(STRENGTH_TRAITS.keys()))
st.markdown("</div>", unsafe_allow_html=True)
st.markdown('<div class="cg-section"><div class="cg-section-title">03 &nbsp; Hobbies and activities</div><div class="cg-section-sub">What do you naturally enjoy spending time on?</div>', unsafe_allow_html=True)
hobbies = st.multiselect("What do you enjoy doing outside class?", list(HOBBY_TRAITS.keys()))
st.markdown("</div>", unsafe_allow_html=True)
st.markdown('<div class="cg-section"><div class="cg-section-title">04 &nbsp; Your ideal work style</div><div class="cg-section-sub">Imagine the setting and rhythm of your future work.</div>', unsafe_allow_html=True)
work_style = st.selectbox("Which work style sounds most appealing?", list(WORK_TRAITS.keys()))
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="cg-section"><div class="cg-section-title">05 &nbsp; Interest profile</div><div class="cg-section-sub">Rate each area from 0 (not interested) to 5 (very interested).</div>', unsafe_allow_html=True)
st.write("Rate each interest from 0 (not interested) to 5 (very interested). Try to answer honestly rather than choosing what sounds prestigious.")
ratings = {}
cols = st.columns(3)
for i, trait in enumerate(RIASEC):
    with cols[i % 3]:
        ratings[trait] = st.slider(trait, 0, 5, 2, key="rating_" + trait)
        st.caption(RIASEC_DESC[trait])
st.markdown("</div>", unsafe_allow_html=True)

if st.button("✨ Analyse profile and recommend careers", type="primary", use_container_width=True):
    if not subjects and not hobbies and not strengths and all(v == 0 for v in ratings.values()):
        st.warning("Please complete at least some of the questionnaire first.")
    else:
        try:
            profiles, knowledge_map, edu_map, task_map = load_profiles()
            matches = match_careers(profiles, knowledge_map, ratings, subjects, hobbies, strengths, work_style, salary_goal_lpa, salary_stage)
            st.subheader("Career directions to explore")
            st.write("The list is ranked by a blended match index. Review the explanation columns; treat these as exploration ideas, not a final decision.")
            st.dataframe(matches[["Title", "CareerGuide match index", "Interest fit", "Subject knowledge fit", "Preference fit", "India entry-level estimate (LPA)", "India mid-career estimate (LPA)"]], use_container_width=True, hide_index=True)
            st.warning("Salary figures are broad India market estimates in lakh rupees per year (LPA), not guaranteed offers or exact occupation-wide averages. They vary by city, employer, college, skills, sector and year. Some O*NET titles do not map cleanly to Indian jobs; those are marked unavailable. Verify current salary data before relying on it.")
            for _, row in matches.head(8).iterrows():
                code = row["O*NET-SOC Code"]
                with st.expander(f'{row["Title"]} — match index {row["CareerGuide match index"]}/100'):
                    st.write("**Why it appeared:**")
                    st.write(f'- Interest profile fit: {row["Interest fit"]}/100')
                    st.write(f'- Subject knowledge fit: {row["Subject knowledge fit"]}/100')
                    st.write(f'- Preference fit: {row["Preference fit"]}/100')
                    st.write("**India salary estimate:**")
                    st.write(f'- Entry level (0–3 years): {row["India entry-level estimate (LPA)"]}')
                    st.write(f'- Mid-career (3–7 years): {row["India mid-career estimate (LPA)"]}')
                    if row["Matched knowledge areas"]:
                        st.write("**Relevant knowledge areas in O*NET:**", row["Matched knowledge areas"])
                    prof = profiles[profiles["O*NET-SOC Code"] == code].iloc[0]
                    st.bar_chart(pd.DataFrame({"O*NET profile": [prof[t] for t in RIASEC]}, index=RIASEC))
                    st.write("**Education category in O*NET:**", edu_map.get(code, "Not available in the uploaded table"))
                    if task_map.get(code):
                        st.write("**Examples of emerging tasks:**", "; ".join(task_map[code]))
                    st.info("Research the Indian course route, entrance tests, eligibility, cost and local job market before deciding.")
            st.download_button("Download recommendations CSV", matches.to_csv(index=False).encode("utf-8"), "careerguide_recommendations.csv", "text/csv")
            st.success("Analysis complete. Explore multiple options and discuss them with a teacher or career counsellor.")
        except Exception as e:
            st.error(f"Analysis failed: {e}")

st.divider()
st.caption("O*NET occupational reference tables supplied by the project owner. This version fixes occupation knowledge lookup and combines interest-profile fit, subject knowledge fit, and preferences. It still needs validation with students and localization for Indian courses and career routes. No student responses are stored by this prototype.")
