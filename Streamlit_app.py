import streamlit as st
import snowflake.connector

st.set_page_config(page_title="GyanVah - सिद्धिर्भवति कर्मजा", page_icon="🎓", layout="wide")

@st.cache_resource
def get_connection():
    return snowflake.connector.connect(
        account=st.secrets["snowflake"]["account"],
        user=st.secrets["snowflake"]["user"],
        password=st.secrets["snowflake"]["password"],
        warehouse=st.secrets["snowflake"]["warehouse"],
        database=st.secrets["snowflake"]["database"],
        schema=st.secrets["snowflake"]["schema"],
    )

DB = "GYANVAH"
SCHEMA = "PUBLIC"

def query(table, order_by=None):
    conn = get_connection()
    q = f"SELECT * FROM {DB}.{SCHEMA}.{table}"
    if order_by:
        q += f" ORDER BY {order_by}"
    cur = conn.cursor(snowflake.connector.DictCursor)
    cur.execute(q)
    return cur.fetchall()

def run_sql(sql):
    conn = get_connection()
    cur = conn.cursor(snowflake.connector.DictCursor)
    cur.execute(sql)
    return cur.fetchall()

def insert_sql(sql):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql)
    conn.commit()

LOGO_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="100"><polygon points="100,10 118,46 82,46" fill="#FF6B35"/><polygon points="86,42 114,42 110,52 90,52" fill="#FFD700"/><rect x="76" y="56" width="48" height="7" rx="3.5" fill="#4169E1"/><rect x="82" y="67" width="36" height="5" rx="2.5" fill="#2E8B57"/><circle cx="100" cy="82" r="7" fill="#9B59B6"/><text x="100" y="115" text-anchor="middle" font-family="Arial Black,sans-serif" font-size="24" font-weight="900" fill="#4169E1" letter-spacing="3">GYANVAH</text><text x="100" y="138" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#9B59B6" font-weight="700">सिद्धिर्भवति कर्मजा</text><text x="100" y="155" text-anchor="middle" font-family="Arial,sans-serif" font-size="9" fill="#aaa">Success comes from action</text></svg>'''

LOGO_SIDEBAR = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 60" width="200"><polygon points="28,4 36,22 20,22" fill="#FF6B35"/><polygon points="22,20 34,20 32,25 24,25" fill="#FFD700"/><rect x="18" y="27" width="20" height="4" rx="2" fill="#4169E1"/><rect x="21" y="33" width="14" height="3" rx="1.5" fill="#2E8B57"/><circle cx="28" cy="42" r="4" fill="#9B59B6"/><text x="56" y="28" font-family="Arial Black,sans-serif" font-size="20" font-weight="900" fill="#4169E1" letter-spacing="2">GYANVAH</text><text x="56" y="44" font-family="Arial,sans-serif" font-size="9" fill="#9B59B6" font-weight="600">सिद्धिर्भवति कर्मजा</text></svg>'''

CSS = """
<style>
@keyframes fadeInUp {from {opacity:0;transform:translateY(30px)} to {opacity:1;transform:translateY(0)}}
@keyframes fadeIn {from {opacity:0} to {opacity:1}}
@keyframes slideInLeft {from {opacity:0;transform:translateX(-30px)} to {opacity:1;transform:translateX(0)}}
@keyframes gradientShift {0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
@keyframes float {0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}

.gv-hero {
    background: linear-gradient(135deg, #0f0c29, #1a1a2e, #302b63, #24243e);
    background-size: 300% 300%;
    animation: gradientShift 8s ease infinite;
    padding: 3rem 2rem;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.gv-hero::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(65,105,225,0.1) 0%, transparent 70%);
    animation: float 6s ease-in-out infinite;
}
.gv-hero h1 {color: #fff; font-size: 2.4rem; margin: 0.5rem 0; animation: fadeInUp 0.8s ease; position: relative;}
.gv-hero .gv-tagline {color: #9B59B6; font-size: 1.1rem; font-weight: 600; animation: fadeInUp 1s ease; position: relative;}
.gv-hero .gv-desc {color: rgba(255,255,255,0.8); font-size: 1rem; animation: fadeInUp 1.2s ease; position: relative; max-width: 700px; margin: 0.5rem auto;}

.gv-card {
    background: linear-gradient(145deg, #1e1e3a, #252547);
    border: 1px solid rgba(65,105,225,0.2);
    border-radius: 16px;
    padding: 1.3rem;
    margin-bottom: 1rem;
    transition: all 0.3s cubic-bezier(0.25,0.8,0.25,1);
    animation: fadeIn 0.6s ease;
    position: relative;
    overflow: hidden;
}
.gv-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #4169E1, #9B59B6, #FF6B35);
    opacity: 0;
    transition: opacity 0.3s;
}
.gv-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 40px rgba(65,105,225,0.2);
    border-color: rgba(65,105,225,0.5);
}
.gv-card:hover::before {opacity:1}
.gv-card h4 {color: #fff; margin: 0 0 0.4rem 0; font-size: 1.05rem;}
.gv-card p {color: rgba(255,255,255,0.7); font-size: 0.88rem; margin: 0.2rem 0; line-height: 1.5;}
.gv-card a {
    display: inline-block;
    margin-top: 0.6rem;
    padding: 6px 18px;
    background: linear-gradient(135deg, #4169E1, #9B59B6);
    color: #fff;
    border-radius: 20px;
    text-decoration: none;
    font-size: 0.82rem;
    font-weight: 600;
    transition: all 0.3s;
}
.gv-card a:hover {transform: scale(1.05); box-shadow: 0 4px 15px rgba(65,105,225,0.4);}

.gv-badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 10px;
    font-size: 0.72rem;
    font-weight: 700;
    margin-bottom: 0.4rem;
}
.gv-badge-free {background: rgba(46,139,87,0.2); color: #2E8B57; border: 1px solid rgba(46,139,87,0.3);}
.gv-badge-paid {background: rgba(255,215,0,0.15); color: #FFD700; border: 1px solid rgba(255,215,0,0.3);}
.gv-badge-cat {background: rgba(65,105,225,0.15); color: #4169E1; border: 1px solid rgba(65,105,225,0.3);}
.gv-badge-beginner {background: rgba(46,139,87,0.2); color: #2E8B57; border: 1px solid rgba(46,139,87,0.3);}
.gv-badge-intermediate {background: rgba(255,215,0,0.15); color: #FFD700; border: 1px solid rgba(255,215,0,0.3);}
.gv-badge-advanced {background: rgba(255,107,53,0.2); color: #FF6B35; border: 1px solid rgba(255,107,53,0.3);}

.gv-stat {
    background: linear-gradient(135deg, #1e1e3a, #302b63);
    border: 1px solid rgba(65,105,225,0.3);
    border-radius: 16px;
    padding: 1.2rem;
    text-align: center;
    transition: all 0.3s;
    animation: fadeInUp 0.6s ease;
}
.gv-stat:hover {transform: translateY(-3px); box-shadow: 0 8px 25px rgba(65,105,225,0.2);}
.gv-stat h2 {color: #FFD700; font-size: 2rem; margin: 0; font-weight: 800;}
.gv-stat p {color: rgba(255,255,255,0.8); margin: 0.2rem 0 0 0; font-size: 0.85rem;}

.gv-offer {
    background: linear-gradient(145deg, #1e1e3a, #252547);
    border: 1px solid rgba(155,89,182,0.2);
    border-radius: 16px;
    padding: 1.5rem 1rem;
    text-align: center;
    transition: all 0.3s;
    animation: fadeInUp 0.8s ease;
    min-height: 160px;
}
.gv-offer:hover {transform: translateY(-5px); border-color: rgba(155,89,182,0.5); box-shadow: 0 10px 30px rgba(155,89,182,0.15);}
.gv-offer .gv-icon {font-size: 2.2rem; animation: float 3s ease-in-out infinite;}
.gv-offer h4 {color: #FFD700; margin: 0.5rem 0 0.3rem; font-size: 0.95rem;}
.gv-offer p {color: rgba(255,255,255,0.7); font-size: 0.82rem; line-height: 1.4;}

.gv-section {
    color: #fff;
    font-size: 1.4rem;
    font-weight: 700;
    margin: 1.8rem 0 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 3px solid;
    border-image: linear-gradient(90deg, #4169E1, #9B59B6, #FF6B35) 1;
    animation: slideInLeft 0.6s ease;
}

.gv-quote {
    background: linear-gradient(135deg, rgba(155,89,182,0.1), rgba(65,105,225,0.1));
    border-left: 4px solid #9B59B6;
    padding: 1.2rem 1.5rem;
    border-radius: 0 12px 12px 0;
    margin: 1.5rem 0;
    color: rgba(255,255,255,0.9);
    font-style: italic;
    font-size: 1rem;
    animation: fadeIn 1s ease;
}

.gv-ep {
    background: linear-gradient(145deg, #1e1e3a, #252547);
    border: 1px solid rgba(65,105,225,0.2);
    border-radius: 16px;
    padding: 1.2rem;
    margin-bottom: 0.8rem;
    display: flex;
    align-items: flex-start;
    gap: 1rem;
    transition: all 0.3s;
    animation: fadeIn 0.5s ease;
}
.gv-ep:hover {border-color: rgba(65,105,225,0.5); transform: translateX(5px);}
.gv-ep-num {
    background: linear-gradient(135deg, #4169E1, #9B59B6);
    color: #fff;
    border-radius: 50%;
    min-width: 44px; height: 44px;
    display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 1.1rem; flex-shrink: 0;
}
.gv-ep h4 {color: #fff; margin: 0 0 0.3rem; font-size: 1rem;}
.gv-ep p {color: rgba(255,255,255,0.6); font-size: 0.85rem; margin: 0 0 0.5rem;}
.gv-ep a {color: #4169E1; text-decoration: none; font-size: 0.85rem; font-weight: 600; margin-right: 1rem; transition: color 0.2s;}
.gv-ep a:hover {color: #9B59B6;}

.gv-footer {
    background: linear-gradient(135deg, #0f0c29, #1a1a2e);
    border: 1px solid rgba(65,105,225,0.15);
    border-radius: 16px;
    padding: 2rem;
    margin-top: 2.5rem;
    text-align: center;
    animation: fadeIn 0.8s ease;
}
.gv-footer p {color: rgba(255,255,255,0.6); font-size: 0.85rem; margin: 0.3rem 0;}
.gv-footer .gv-social {margin: 1rem 0; display: flex; justify-content: center; gap: 1.5rem; flex-wrap: wrap;}
.gv-footer .gv-social a {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 8px 16px;
    background: rgba(65,105,225,0.1);
    border: 1px solid rgba(65,105,225,0.3);
    border-radius: 25px;
    color: #4169E1;
    text-decoration: none;
    font-size: 0.82rem; font-weight: 600;
    transition: all 0.3s;
}
.gv-footer .gv-social a:hover {
    background: linear-gradient(135deg, #4169E1, #9B59B6);
    color: #fff; border-color: transparent;
    transform: translateY(-2px);
}
.gv-footer .gv-copy {color: rgba(255,255,255,0.4); font-size: 0.78rem; margin-top: 0.8rem;}

.gv-mission {
    background: linear-gradient(145deg, #1e1e3a, #252547);
    border: 1px solid rgba(65,105,225,0.2);
    border-radius: 16px;
    padding: 1.5rem;
    transition: all 0.3s;
    animation: fadeInUp 0.8s ease;
}
.gv-mission:hover {border-color: rgba(65,105,225,0.4); transform: translateY(-3px);}
.gv-mission h3 {color: #FFD700; margin: 0 0 0.6rem; font-size: 1.1rem;}
.gv-mission p {color: rgba(255,255,255,0.75); font-size: 0.9rem; line-height: 1.6;}

[data-testid="stAppViewContainer"] {background-color: #12101e;}
[data-testid="stSidebar"] {background: linear-gradient(180deg, #0f0c29, #1a1a2e) !important;}
[data-testid="stSidebar"] [data-testid="stMarkdown"] {color: #fff;}
[data-testid="stHeader"] {background-color: #12101e !important;}
.stSelectbox label, .stTextInput label, .stTextArea label, .stRadio label {color: rgba(255,255,255,0.8) !important;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Home"
if "selected_path_id" not in st.session_state:
    st.session_state.selected_path_id = None

PAGES = ["Home", "Courses", "Books", "Learning Paths", "Projects", "Notes", "Cheatsheets", "Videos", "Python Course", "Contact", "About"]

with st.sidebar:
    st.markdown(f'<div style="text-align:center;padding:0.5rem 0;">{LOGO_SIDEBAR}</div>', unsafe_allow_html=True)
    st.divider()
    for p in PAGES:
        if st.button(p, key=f"nav_{p}", use_container_width=True):
            st.session_state.page = p
            st.session_state.selected_path_id = None

page = st.session_state.page


def badge_class(text):
    t = text.lower()
    if t in ("free",): return "gv-badge-free"
    if t in ("paid",): return "gv-badge-paid"
    if t in ("beginner",): return "gv-badge-beginner"
    if t in ("intermediate",): return "gv-badge-intermediate"
    if t in ("advanced",): return "gv-badge-advanced"
    return "gv-badge-cat"


def render_card(title, desc="", badge="", link="", link_label="View"):
    bc = badge_class(badge) if badge else ""
    badge_h = f'<span class="gv-badge {bc}">{badge}</span>' if badge else ""
    link_h = f'<a href="{link}" target="_blank">{link_label}</a>' if link else ""
    d = desc[:180] + ("..." if len(desc) > 180 else "") if desc else ""
    st.markdown(f'''<div class="gv-card">{badge_h}<h4>{title}</h4><p>{d}</p>{link_h}</div>''', unsafe_allow_html=True)


def render_footer():
    st.markdown(f'''
    <div class="gv-footer">
        {LOGO_SVG}
        <p>Empowering students and fresh graduates with real-world internships, mentorship, and resources.</p>
        <div class="gv-social">
            <a href="https://www.youtube.com/@GyanVah-yt" target="_blank">▶ YouTube</a>
            <a href="https://www.linkedin.com/company/gyanvah/" target="_blank">💼 LinkedIn</a>
            <a href="https://www.instagram.com/gyan_vah/" target="_blank">📷 Instagram</a>
            <a href="https://github.com/GyanVah" target="_blank">🐙 GitHub</a>
            <a href="mailto:gyanvah@gmail.com">✉ gyanvah@gmail.com</a>
        </div>
        <p class="gv-copy">© 2026 Gyanvah. All Rights Reserved. | Created by Vishal Tondale</p>
    </div>
    ''', unsafe_allow_html=True)


if page == "Home":
    st.markdown(f'''
    <div class="gv-hero">
        {LOGO_SVG}
        <h1>Welcome to GyanVah</h1>
        <p class="gv-tagline">सिद्धिर्भवति कर्मजा — Success comes from action</p>
        <p class="gv-desc">Empowering students and fresh graduates with real-world internships, mentorship, and resources to build successful careers.</p>
    </div>
    ''', unsafe_allow_html=True)

    courses = query("COURSES")
    books = query("BOOKS")
    projects = query("PROJECTS")
    notes = query("NOTES")
    videos = query("VIDEOS")
    cheatsheets = query("CHEATSHEETS")

    cols = st.columns(6)
    stats = [("Courses", len(courses)), ("Books", len(books)), ("Projects", len(projects)), ("Notes", len(notes)), ("Videos", len(videos)), ("Cheatsheets", len(cheatsheets))]
    for col, (label, count) in zip(cols, stats):
        with col:
            st.markdown(f'<div class="gv-stat"><h2>{count}</h2><p>{label}</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="gv-section">What We Offer</div>', unsafe_allow_html=True)
    offers = [("🚀","Real Project Internships","Hands-on experience with real-world projects."),("💼","Freelancing Experts","Hire top freelancers for real-world projects."),("🎓","Learning Courses","Curated courses for development, data science & more."),("📝","Notes & Cheatsheets","High-quality handwritten & digital notes for quick learning."),("🔧","Projects & Practice","Build your portfolio with guided projects.")]
    cols = st.columns(5)
    for col, (icon, title, desc) in zip(cols, offers):
        with col:
            st.markdown(f'<div class="gv-offer"><div class="gv-icon">{icon}</div><h4>{title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="gv-section">Featured Courses</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    for i, c in enumerate(courses[:4]):
        with cols[i % 4]:
            render_card(c["TITLE"], c.get("DESCRIPTION",""), c.get("CATEGORY",""), c.get("COURSE_LINK",""), "Go to Course")

    st.markdown('<div class="gv-section">Popular Books</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    for i, b in enumerate(books[:4]):
        with cols[i % 4]:
            badge = "Free" if b.get("IS_PAID",0)==0 else "Paid"
            render_card(b["TITLE"], b.get("DESCRIPTION",""), badge, b.get("PDF_LINK",""), "Read Book")

    st.markdown('<div class="gv-section">Latest Projects</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, p in enumerate(projects[:3]):
        with cols[i % 3]:
            render_card(p["TITLE"], p.get("DESCRIPTION",""), p.get("DIFFICULTY",""), p.get("GITHUB_LINK",""), "View on GitHub")

    render_footer()


elif page == "Courses":
    st.markdown('<div class="gv-section">🎓 All Courses</div>', unsafe_allow_html=True)
    courses = query("COURSES")
    categories = sorted(set(c.get("CATEGORY","General") for c in courses))
    sel = st.selectbox("Filter by Category", ["All"] + categories)
    if sel != "All":
        courses = [c for c in courses if c.get("CATEGORY") == sel]
    st.caption(f"Showing {len(courses)} courses")
    cols = st.columns(3)
    for i, c in enumerate(courses):
        with cols[i % 3]:
            render_card(c["TITLE"], c.get("DESCRIPTION",""), c.get("CATEGORY",""), c.get("COURSE_LINK",""), "Go to Course")
    render_footer()


elif page == "Books":
    st.markdown('<div class="gv-section">📚 All Books</div>', unsafe_allow_html=True)
    books = query("BOOKS")
    f = st.radio("Filter", ["All","Free","Paid"], horizontal=True)
    if f == "Free": books = [b for b in books if b.get("IS_PAID",0)==0]
    elif f == "Paid": books = [b for b in books if b.get("IS_PAID",0)==1]
    search = st.text_input("Search books", key="bk_s")
    if search:
        books = [b for b in books if search.lower() in b.get("TITLE","").lower() or search.lower() in b.get("DESCRIPTION","").lower()]
    st.caption(f"Showing {len(books)} books")
    cols = st.columns(4)
    for i, b in enumerate(books):
        with cols[i % 4]:
            badge = "Free" if b.get("IS_PAID",0)==0 else "Paid"
            render_card(b["TITLE"], b.get("DESCRIPTION",""), badge, b.get("PDF_LINK",""), "Read / Download")
    render_footer()


elif page == "Learning Paths":
    if st.session_state.selected_path_id:
        pid = st.session_state.selected_path_id
        paths = query("LEARNING_PATHS")
        path = next((p for p in paths if p["PATH_ID"]==pid), None)
        if path:
            if st.button("← Back to All Paths"):
                st.session_state.selected_path_id = None
                st.rerun()
            st.markdown(f'<div class="gv-section">🛣️ {path["TITLE"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<p style="color:rgba(255,255,255,0.75)">{path.get("DESCRIPTION","")}</p>', unsafe_allow_html=True)
            pcs = run_sql(f"SELECT c.* FROM {DB}.{SCHEMA}.COURSES c JOIN {DB}.{SCHEMA}.PATH_COURSES pc ON c.COURSE_ID=pc.COURSE_ID WHERE pc.PATH_ID={pid}")
            st.caption(f"{len(pcs)} courses in this path")
            for i, c in enumerate(pcs):
                render_card(f"{i+1}. {c['TITLE']}", c.get("DESCRIPTION",""), c.get("CATEGORY",""), c.get("COURSE_LINK",""), "Start Course")
    else:
        st.markdown('<div class="gv-section">🛣️ Learning Paths</div>', unsafe_allow_html=True)
        paths = query("LEARNING_PATHS")
        st.caption(f"{len(paths)} structured paths to guide your learning")
        cols = st.columns(2)
        for i, p in enumerate(paths):
            with cols[i % 2]:
                cnt_rows = run_sql(f"SELECT COUNT(*) AS CNT FROM {DB}.{SCHEMA}.PATH_COURSES WHERE PATH_ID={p['PATH_ID']}")
                cnt = cnt_rows[0]["CNT"] if cnt_rows else 0
                st.markdown(f'''<div class="gv-card"><h4>{p["TITLE"]}</h4><p>{p.get("DESCRIPTION","")}</p><span class="gv-badge gv-badge-cat">{cnt} courses</span></div>''', unsafe_allow_html=True)
                if st.button("Explore Path →", key=f"path_{p['PATH_ID']}"):
                    st.session_state.selected_path_id = p["PATH_ID"]
                    st.rerun()
    render_footer()


elif page == "Projects":
    st.markdown('<div class="gv-section">🚀 All Projects</div>', unsafe_allow_html=True)
    projects = query("PROJECTS")
    df = st.selectbox("Filter by Difficulty", ["All","Beginner","Intermediate","Advanced"])
    if df != "All": projects = [p for p in projects if p.get("DIFFICULTY")==df]
    st.caption(f"Showing {len(projects)} projects")
    cols = st.columns(3)
    for i, p in enumerate(projects):
        with cols[i % 3]:
            render_card(p["TITLE"], p.get("DESCRIPTION",""), p.get("DIFFICULTY",""), p.get("GITHUB_LINK",""), "View on GitHub")
    render_footer()


elif page == "Notes":
    st.markdown('<div class="gv-section">📝 Study Notes</div>', unsafe_allow_html=True)
    notes = query("NOTES")
    subjects = sorted(set(n.get("SUBJECT","General") for n in notes))
    sel = st.selectbox("Filter by Subject", ["All"] + subjects)
    if sel != "All": notes = [n for n in notes if n.get("SUBJECT")==sel]
    search = st.text_input("Search notes", key="nt_s")
    if search:
        notes = [n for n in notes if search.lower() in n.get("TITLE","").lower() or search.lower() in n.get("DESCRIPTION","").lower()]
    st.caption(f"Showing {len(notes)} notes")
    cols = st.columns(3)
    for i, n in enumerate(notes):
        with cols[i % 3]:
            render_card(n["TITLE"], n.get("DESCRIPTION",""), n.get("SUBJECT",""), n.get("PDF_LINK",""), "View Notes")
    render_footer()


elif page == "Cheatsheets":
    st.markdown('<div class="gv-section">📋 Cheatsheets</div>', unsafe_allow_html=True)
    cs_list = query("CHEATSHEETS")
    st.caption(f"{len(cs_list)} cheatsheets available")
    cols = st.columns(3)
    for i, cs in enumerate(cs_list):
        with cols[i % 3]:
            render_card(cs["TITLE"], cs.get("DESCRIPTION",""), "", cs.get("PDF_LINK",""), "Download PDF")
    render_footer()


elif page == "Videos":
    st.markdown('<div class="gv-section">🎥 Video Tutorials</div>', unsafe_allow_html=True)
    videos = query("VIDEOS")
    cats = sorted(set(v.get("CATEGORY","General") for v in videos))
    sel = st.selectbox("Filter by Category", ["All"] + cats, key="vid_cat")
    if sel != "All": videos = [v for v in videos if v.get("CATEGORY")==sel]
    st.caption(f"Showing {len(videos)} videos")
    cols = st.columns(3)
    for i, v in enumerate(videos):
        with cols[i % 3]:
            render_card(v["TITLE"], v.get("DESCRIPTION",""), v.get("CATEGORY",""), v.get("VIDEO_LINK",""), "Watch Video")
    render_footer()


elif page == "Python Course":
    st.markdown('<div class="gv-section">🐍 Python Course</div>', unsafe_allow_html=True)
    episodes = query("PYTHON_COURSE_VIDEOS", "EPISODE_NUMBER")
    published = [e for e in episodes if e.get("IS_PUBLISHED", True)]
    st.caption(f"{len(published)} episodes")
    for ep in published:
        yt = f'<a href="{ep["YOUTUBE_URL"]}" target="_blank">▶ Watch</a>' if ep.get("YOUTUBE_URL") else ""
        nt = f'<a href="{ep["NOTES_URL"]}" target="_blank">📄 Notes</a>' if ep.get("NOTES_URL") else ""
        st.markdown(f'''
        <div class="gv-ep">
            <div class="gv-ep-num">{ep["EPISODE_NUMBER"]}</div>
            <div>
                <h4>{ep["TITLE"]}</h4>
                <p>{ep.get("DESCRIPTION","")}</p>
                {yt} {nt}
            </div>
        </div>
        ''', unsafe_allow_html=True)
    render_footer()


elif page == "Contact":
    st.markdown('<div class="gv-section">📞 Contact Us</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:rgba(255,255,255,0.7)">Have a question or suggestion? We\'d love to hear from you!</p>', unsafe_allow_html=True)
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        subject = st.text_input("Subject")
        message = st.text_area("Message", height=150)
        submitted = st.form_submit_button("Send Message", use_container_width=True)
        if submitted:
            if name and email and subject and message:
                insert_sql(f"""INSERT INTO {DB}.{SCHEMA}.CONTACTS (NAME, EMAIL, SUBJECT, MESSAGE) VALUES ('{name.replace("'","''")}','{email.replace("'","''")}','{subject.replace("'","''")}','{message.replace("'","''")}')""")
                st.success("Message sent successfully! We'll get back to you soon.")
            else:
                st.error("Please fill in all fields.")
    render_footer()


elif page == "About":
    st.markdown(f'''
    <div class="gv-hero">
        {LOGO_SVG}
        <h1>About GyanVah</h1>
        <p class="gv-tagline">Empowering minds, building futures</p>
    </div>
    ''', unsafe_allow_html=True)

    st.markdown('<p style="color:rgba(255,255,255,0.8);font-size:1rem;line-height:1.7">Gyanvah empowers students and fresh graduates by providing real-world internship experience and mentorship in various domains. We believe in success through action and learning.</p>', unsafe_allow_html=True)
    st.markdown('<p style="color:rgba(255,255,255,0.7);font-size:0.95rem;line-height:1.7">Founded by a passionate educator and entrepreneur, Gyanvah bridges the gap between academic learning and practical industry skills. Our founder\'s journey is a testament to perseverance, innovation, and a commitment to empowering youth.</p>', unsafe_allow_html=True)
    st.markdown('''<div class="gv-quote">"Every young mind deserves guidance and opportunities to realize their full potential. At Gyanvah, mentorship and real experiences go hand in hand."</div>''', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('''<div class="gv-mission"><h3>🎯 Our Mission</h3><p>To make learning accessible, practical, and affordable, helping learners upskill and apply knowledge in the real world.</p></div>''', unsafe_allow_html=True)
    with c2:
        st.markdown('''<div class="gv-mission"><h3>🔭 Our Vision</h3><p>To build a global community of skilled learners and professionals who grow through knowledge, projects, and collaboration.</p></div>''', unsafe_allow_html=True)

    st.markdown('<div class="gv-section">What We Offer</div>', unsafe_allow_html=True)
    offers = [("🚀","Real Project Internships","Hands-on experience with real-world projects."),("💼","Freelancing Experts","Hire top freelancers for real-world projects."),("🎓","Learning Courses","Curated courses for development, data science & more."),("📝","Handwritten & Digital Notes","High-quality notes for quick learning."),("🔧","Projects & Practice","Build your portfolio with guided projects.")]
    cols = st.columns(5)
    for col, (icon, title, desc) in zip(cols, offers):
        with col:
            st.markdown(f'<div class="gv-offer"><div class="gv-icon">{icon}</div><h4>{title}</h4><p>{desc}</p></div>', unsafe_allow_html=True)

    render_footer()
