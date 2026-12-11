"""
Sandeep | AI Automation  —  Professional Streamlit Website
==========================================================
Run on your computer:
    pip install streamlit
    streamlit run sandeep_website.py
    -> opens at http://localhost:8501

Publish free online:
    1. Put this file (and a requirements.txt with the word: streamlit) in a GitHub repository
    2. Go to https://share.streamlit.io -> sign in with GitHub -> "Create app" -> pick this file

Edit the CONFIG section below to change any text.
"""

from urllib.parse import quote

import streamlit as st

# =====================================================================
# CONFIG — edit your details here
# =====================================================================
BRAND = {
    "name": "Sandeep",
    "role": "AI Automation Specialist",
    "company": "Pilupu AI Studios",
    "company_site": "https://pilupuaistudios.web.app",
    "tagline_te": "మీ బిజినెస్ కి AI పిలుపు",
    "whatsapp": "917013957790",
    "phone_display": "+91 70139 57790",
    "email": "pilupuai@gmail.com",
    "instagram": "pilupu_ai_studios",
    "city": "Hyderabad",
}

# ---- AI CHAT AGENT (n8n) ----
# After your n8n test run works: Publish the workflow, open the "When chat message received"
# node, copy its Chat URL (ends with /chat) and paste it between the quotes below.
# While this is empty, the chat section stays hidden.
CHAT_WEBHOOK_URL = "https://dsreddy.app.n8n.cloud/webhook/9b8d241e-da49-4f6d-aa9f-1e1396a20b17/chat"

STATS = [
    ("24/7", "Customer replies, even when you sleep"),
    ("< 5 sec", "Average response time on WhatsApp"),
    ("70%", "Fewer repetitive calls & messages"),
    ("7 days", "From idea to a live AI agent"),
]

SERVICES = [
    ("💬", "WhatsApp AI Agent",
     "Answers customer questions, shares prices & timings, and sends welcome and thank-you messages automatically."),
    ("📅", "Smart Booking System",
     "Customers book appointments on WhatsApp or your website. Instant confirmations and reminders — no missed slots."),
    ("🛒", "Automated Order Taking",
     "Take orders 24/7, confirm them instantly, and get every order neatly in Google Sheets."),
    ("🤖", "Website Chatbot",
     "A friendly AI assistant on your website that turns visitors into paying customers."),
    ("🔗", "Business Integrations",
     "Connect WhatsApp, Google Sheets, Gmail, forms and more with n8n — your tools finally talk to each other."),
    ("📣", "Follow-ups & Offers",
     "Automatic follow-ups, festival offers and review requests that bring customers back again."),
]

INDUSTRIES = [
    ("💈", "Salons & Parlours"), ("🍽️", "Restaurants"), ("🦷", "Dental Clinics"),
    ("🩺", "General Clinics"), ("💊", "Medical Shops"), ("🔧", "Hardware Shops"),
    ("🍔", "Food Courts"), ("🏪", "Retail Stores"),
]

PROCESS = [
    ("01", "Free Consultation", "We talk about your business and find the tasks eating your time."),
    ("02", "Custom Design", "I design an AI agent that fits exactly how your business works."),
    ("03", "Build & Test", "Your agent is built, tested with real scenarios and fine-tuned."),
    ("04", "Go Live & Support", "We launch, I train you, and I stay with you for support."),
]

FAQ = [
    ("Do I need any technical knowledge?",
     "No. I set up everything. You just use WhatsApp the way you already do."),
    ("Will it work on my existing WhatsApp number?",
     "Yes, we can use your WhatsApp Business number through the official WhatsApp Cloud API."),
    ("Can the agent reply in Telugu?",
     "Yes. Your AI agent can reply in Telugu, English or Hindi — whatever your customers prefer."),
    ("How long does it take to set up?",
     "Most agents go live within about a week, depending on what you need."),
    ("What if something stops working?",
     "I provide ongoing support. Just message me on WhatsApp and I will fix it."),
]
# =====================================================================

st.set_page_config(
    page_title=f"{BRAND['name']} | {BRAND['role']}",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

WA = f"https://wa.me/{BRAND['whatsapp']}"


def html(block: str) -> None:
    """Render HTML safely (strip indentation so Markdown never turns it into a code block)."""
    st.markdown("\n".join(line.strip() for line in block.splitlines() if line.strip()),
                unsafe_allow_html=True)


# =====================================================================
# STYLES
# =====================================================================
html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Noto+Sans+Telugu:wght@500;600&display=swap');
:root{--bg:#070b18;--panel:#0e1426;--line:rgba(255,255,255,.08);--text:#eef1fa;--muted:#9aa3bf;
--gold:#ffb320;--teal:#22d3c5;--violet:#7c5cff;}
.stApp{background:var(--bg);color:var(--text);font-family:'Plus Jakarta Sans',sans-serif;}
.stApp::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;
background:radial-gradient(600px 400px at 10% 0%,rgba(124,92,255,.18),transparent 60%),
radial-gradient(600px 400px at 90% 10%,rgba(34,211,197,.14),transparent 60%);}
#MainMenu,footer,header[data-testid="stHeader"]{display:none;}
.block-container{padding:0 1.5rem 2rem;max-width:1180px;position:relative;z-index:1;}
h1,h2,h3,p{font-family:'Plus Jakarta Sans',sans-serif!important;}
a{text-decoration:none!important;}
/* nav */
.nav{display:flex;justify-content:space-between;align-items:center;padding:22px 0;}
.logo{font-weight:800;font-size:1.35rem;color:var(--text);letter-spacing:-.5px;}
.logo b{background:linear-gradient(90deg,var(--gold),var(--teal));-webkit-background-clip:text;color:transparent;}
.navlinks a{color:var(--muted)!important;margin-left:26px;font-size:.92rem;font-weight:500;}
.navlinks a:hover{color:var(--gold)!important;}
.navlinks a.navcta,.navlinks a.navcta:hover{color:#1a1200!important;}
.navcta{background:var(--gold);color:#1a1200!important;padding:9px 18px;border-radius:999px;font-weight:700;}
/* hero */
.hero{text-align:center;padding:70px 10px 40px;}
.pill{display:inline-block;padding:7px 16px;border-radius:999px;border:1px solid rgba(34,211,197,.35);
background:rgba(34,211,197,.08);color:var(--teal);font-size:.85rem;font-weight:600;margin-bottom:22px;}
.hero h1{font-size:clamp(2.4rem,5.6vw,4.3rem);font-weight:800;line-height:1.08;letter-spacing:-1.5px;margin:0;color:var(--text);}
.grad{background:linear-gradient(90deg,var(--gold) 0%,#ff7a59 45%,var(--violet) 100%);-webkit-background-clip:text;color:transparent;}
.hero .sub{color:var(--muted);font-size:1.15rem;max-width:680px;margin:22px auto 8px;line-height:1.65;}
.te{font-family:'Noto Sans Telugu',sans-serif;color:var(--teal);font-size:1.35rem;font-weight:600;margin:10px 0 30px;}
.btn{display:inline-block;padding:14px 28px;border-radius:999px;font-weight:700;margin:6px;font-size:1rem;transition:.2s;}
.btn.primary{background:linear-gradient(90deg,var(--gold),#ff8a3d);color:#1a1200!important;box-shadow:0 10px 30px rgba(255,179,32,.25);}
.btn.primary:hover{transform:translateY(-2px);box-shadow:0 14px 36px rgba(255,179,32,.4);}
.btn.ghost{border:1.5px solid var(--line);color:var(--text)!important;background:rgba(255,255,255,.03);}
.btn.ghost:hover{border-color:var(--teal);color:var(--teal)!important;}
.trust{color:var(--muted);font-size:.85rem;margin-top:18px;}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:40px 0 10px;}
.stat{background:linear-gradient(180deg,rgba(255,255,255,.04),rgba(255,255,255,.01));border:1px solid var(--line);
border-radius:18px;padding:24px;text-align:center;}
.stat .n{font-size:2rem;font-weight:800;background:linear-gradient(90deg,var(--gold),var(--teal));-webkit-background-clip:text;color:transparent;}
.stat .l{color:var(--muted);font-size:.88rem;margin-top:4px;}
/* sections */
.sec{padding:80px 0 10px;}
.eyebrow{text-align:center;color:var(--gold);font-weight:700;font-size:.8rem;letter-spacing:2.5px;text-transform:uppercase;}
.title{text-align:center;font-size:clamp(1.8rem,3.6vw,2.6rem);font-weight:800;letter-spacing:-.8px;margin:10px 0;color:var(--text);}
.lead{width:100%;text-align:center;color:var(--muted);max-width:640px;margin:0 auto 40px;line-height:1.6;}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;}
.card{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:28px;transition:.25s;position:relative;overflow:hidden;}
.card:hover{transform:translateY(-6px);border-color:rgba(255,179,32,.5);box-shadow:0 20px 40px rgba(0,0,0,.35);}
.card .ic{width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.6rem;
background:linear-gradient(135deg,rgba(255,179,32,.18),rgba(124,92,255,.18));margin-bottom:16px;}
.card h3{font-size:1.15rem;font-weight:700;margin:0 0 8px;color:var(--text);}
.card p{color:var(--muted);font-size:.93rem;line-height:1.6;margin:0;}
/* industries */
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;}
.chip{background:var(--panel);border:1px solid var(--line);padding:12px 20px;border-radius:999px;font-weight:600;font-size:.95rem;color:var(--text);}
/* process */
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;}
.step{padding:26px;border-radius:20px;border:1px solid var(--line);background:rgba(255,255,255,.02);}
.step .num{font-size:2.2rem;font-weight:800;color:transparent;-webkit-text-stroke:1.5px var(--gold);}
.step h3{font-size:1.08rem;margin:8px 0 6px;color:var(--text);}
.step p{color:var(--muted);font-size:.9rem;line-height:1.55;margin:0;}
/* demo phone */
.phone{max-width:380px;margin:0 auto;border-radius:30px;border:8px solid #1b2238;background:#0b141a;overflow:hidden;
box-shadow:0 30px 70px rgba(0,0,0,.55);}
.phone .top{background:#1f2c33;padding:14px 16px;display:flex;align-items:center;gap:10px;}
.phone .av{width:36px;height:36px;border-radius:50%;background:linear-gradient(135deg,var(--gold),var(--violet));
display:flex;align-items:center;justify-content:center;font-weight:800;color:#111;}
.phone .nm{color:#e9edef;font-weight:700;font-size:.95rem;}
.phone .st{color:#25d366;font-size:.75rem;}
.phone .body{padding:16px 12px;min-height:300px;background:#0b141a;}
.msg{max-width:82%;padding:9px 12px;border-radius:10px;margin:6px 0;font-size:.88rem;line-height:1.45;color:#e9edef;}
.msg.in{background:#202c33;border-top-left-radius:2px;}
.msg.out{background:#005c4b;margin-left:auto;border-top-right-radius:2px;}
/* CTA */
.cta{margin-top:80px;padding:56px 30px;border-radius:28px;text-align:center;
background:linear-gradient(135deg,rgba(255,179,32,.16),rgba(124,92,255,.16));border:1px solid rgba(255,179,32,.25);}
.cta h2{font-size:clamp(1.7rem,3.4vw,2.4rem);font-weight:800;margin:0 0 10px;color:var(--text);}
.cta p{color:var(--muted);margin:0 0 24px;}
/* streamlit widgets */
div[data-testid="stForm"]{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:26px;}
.stTextInput input,.stTextArea textarea,div[data-baseweb="select"]>div{background:#0a1020!important;color:var(--text)!important;
border-radius:12px!important;border-color:var(--line)!important;}
label p{color:var(--muted)!important;font-weight:600!important;}
[data-baseweb="select"]>div,[data-baseweb="select"] input{background:#0a1020!important;color:var(--text)!important;}
[data-baseweb="select"] div{color:var(--text)!important;}
[data-baseweb="popover"] ul,[data-baseweb="popover"] li{background:#0e1426!important;color:var(--text)!important;}
.stRadio label p,.stRadio div{color:var(--text)!important;}
.stFormSubmitButton button,.stButton button,.stLinkButton a{background:linear-gradient(90deg,var(--gold),#ff8a3d)!important;
color:#1a1200!important;border:none!important;border-radius:999px!important;font-weight:700!important;padding:10px 24px!important;}
div[data-testid="stExpander"]{background:var(--panel);border:1px solid var(--line)!important;border-radius:14px;margin-bottom:10px;}
div[data-testid="stExpander"] summary p{color:var(--text)!important;font-weight:600!important;font-size:1rem!important;}
div[data-testid="stExpander"] div[data-testid="stMarkdownContainer"] p{color:var(--muted);}
/* footer */
.foot{margin-top:70px;padding:28px 0;border-top:1px solid var(--line);display:flex;justify-content:space-between;
flex-wrap:wrap;gap:12px;color:var(--muted);font-size:.88rem;}
.foot a{color:var(--muted)!important;margin-left:18px;}
.foot a:hover{color:var(--gold)!important;}
.wa{position:fixed;right:24px;bottom:24px;width:60px;height:60px;border-radius:50%;background:#25d366;z-index:9999;
display:flex;align-items:center;justify-content:center;box-shadow:0 10px 28px rgba(37,211,102,.45);animation:pulse 2.2s infinite;}
.wa svg{width:32px;height:32px;fill:#fff;}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(37,211,102,.55)}70%{box-shadow:0 0 0 18px rgba(37,211,102,0)}100%{box-shadow:0 0 0 0 rgba(37,211,102,0)}}
@media(max-width:900px){.grid3{grid-template-columns:1fr 1fr}.grid4,.stats{grid-template-columns:1fr 1fr}.navlinks a:not(.navcta){display:none}}
@media(max-width:600px){.grid3,.grid4{grid-template-columns:1fr}}
</style>
""")

# =====================================================================
# NAV + HERO
# =====================================================================
html(f"""
<div class="nav">
<div class="logo">{BRAND['name']}<b>.ai</b></div>
<div class="navlinks">
<a href="#services">Services</a><a href="#demo">Live Demo</a><a href="#process">Process</a><a href="#faq">FAQ</a>
<a class="navcta" href="{WA}" target="_blank">Let's Talk</a>
</div>
</div>
<div class="hero">
<div class="pill">⚡ {BRAND['role']} · {BRAND['city']}</div>
<h1>Let <span class="grad">AI Agents</span> run<br>your daily business work.</h1>
<p class="sub">I build AI agents that reply to customers, take bookings and orders on WhatsApp — automatically, 24/7 — so you can focus on growing your business.</p>
<div class="te">{BRAND['tagline_te']}</div>
<a class="btn primary" href="{WA}?text={quote('Hi Sandeep, I want a free AI automation consultation.')}" target="_blank">Get a Free Consultation →</a>
<a class="btn ghost" href="#demo">See Live Demo</a>
<div class="trust">Built with WhatsApp Cloud API · n8n · Google Sheets · AI</div>
</div>
<div class="stats">
{''.join(f'<div class="stat"><div class="n">{n}</div><div class="l">{l}</div></div>' for n, l in STATS)}
</div>
""")

# =====================================================================
# SERVICES
# =====================================================================
html(f"""
<div class="sec" id="services">
<div class="eyebrow">What I Build</div>
<div class="title">AI automations that save hours every day</div>
<div class="lead">Every solution is custom-built for your business — no complicated software, no extra staff.</div>
<div class="grid3">
{''.join(f'<div class="card"><div class="ic">{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in SERVICES)}
</div>
</div>
""")

# =====================================================================
# INDUSTRIES
# =====================================================================
html(f"""
<div class="sec">
<div class="eyebrow">Who It's For</div>
<div class="title">Made for local businesses</div>
<div class="lead">If your customers message or call you every day, an AI agent can help.</div>
<div class="chips">{''.join(f'<div class="chip">{i} {n}</div>' for i, n in INDUSTRIES)}</div>
</div>
""")

# =====================================================================
# LIVE DEMO — interactive WhatsApp booking bot (simulated)
# =====================================================================
html("""
<div class="sec" id="demo">
<div class="eyebrow">Live Demo</div>
<div class="title">Try a WhatsApp booking agent</div>
<div class="lead">This is how your customers will book with you. Pick options below and watch the AI agent reply instantly.</div>
</div>
""")

if "chat" not in st.session_state:
    st.session_state.chat = [("in", "Hello! 👋 Welcome to <b>Style Studio Salon</b>. I'm your AI assistant. Which service would you like?")]
    st.session_state.step = "service"
    st.session_state.booking = {}

c1, c2 = st.columns([1.1, 1], gap="large")
with c2:
    bubbles = "".join(f'<div class="msg {d}">{m}</div>' for d, m in st.session_state.chat)
    html(f"""
    <div class="phone">
    <div class="top"><div class="av">S</div><div><div class="nm">Style Studio Salon</div><div class="st">● AI agent online</div></div></div>
    <div class="body">{bubbles}</div>
    </div>
    """)

with c1:
    step = st.session_state.step
    st.write("")
    if step == "service":
        choice = st.radio("Choose a service", ["Haircut – ₹200", "Beard Trim – ₹100", "Hair Spa – ₹600", "Facial – ₹500"])
        if st.button("Send ➤", key="s1"):
            st.session_state.booking["service"] = choice
            st.session_state.chat += [("out", choice),
                                      ("in", f"Great choice! ✂️ <b>{choice.split(' –')[0]}</b>. Which day works for you?")]
            st.session_state.step = "day"
            st.rerun()
    elif step == "day":
        choice = st.radio("Choose a day", ["Today", "Tomorrow", "Day after tomorrow"])
        if st.button("Send ➤", key="s2"):
            st.session_state.booking["day"] = choice
            st.session_state.chat += [("out", choice), ("in", "Perfect. These slots are free — pick one 👇")]
            st.session_state.step = "time"
            st.rerun()
    elif step == "time":
        choice = st.radio("Choose a time", ["10:00 AM", "12:30 PM", "4:00 PM", "7:00 PM"])
        if st.button("Send ➤", key="s3"):
            b = st.session_state.booking
            b["time"] = choice
            st.session_state.chat += [
                ("out", choice),
                ("in", f"✅ <b>Booking confirmed!</b><br>{b['service']}<br>{b['day']} at {choice}<br><br>"
                       "I'll send you a reminder 1 hour before. See you soon! 🙏"),
            ]
            st.session_state.step = "done"
            st.rerun()
    else:
        st.success("That's it — booked in under 10 seconds, with no phone call and no staff needed.")
        if st.button("↻ Try again", key="reset"):
            for k in ("chat", "step", "booking"):
                st.session_state.pop(k, None)
            st.rerun()
    html("""
    <p style="color:var(--muted);font-size:.92rem;line-height:1.6;margin-top:18px;">
    Your real agent also saves every booking to Google Sheets, alerts you on WhatsApp, and sends automatic reminders and thank-you messages.
    </p>
    """)

# =====================================================================
# AI CHAT AGENT (n8n) — shows only when CHAT_WEBHOOK_URL is set
# =====================================================================
if CHAT_WEBHOOK_URL.strip():
    html("""
    <div class="sec" id="chat">
    <div class="eyebrow">Talk to my AI Agent</div>
    <div class="title">Ask anything — get an answer in seconds</div>
    <div class="lead">This is a real AI agent built by me. Tell it about your business and it will suggest the right automation for you.</div>
    </div>
    """)
    _, ccol, _ = st.columns([1, 2.2, 1])
    with ccol:
        st.iframe(f"""
<meta charset="utf-8">
<link href="https://cdn.jsdelivr.net/npm/@n8n/chat/dist/style.css" rel="stylesheet" />
<style>
:root {{
  --chat--font-family: 'Segoe UI', Roboto, Arial, sans-serif;
  --chat--color--primary: #ffb320;
  --chat--color--primary-shade-50: #ff9f1a;
  --chat--color--primary--shade-100: #ff8a3d;
  --chat--color--secondary: #22d3c5;
  --chat--color-secondary-shade-50: #1bbbae;
  --chat--color-white: #ffffff;
  --chat--color-light: #121a30;
  --chat--color-light-shade-50: #1a2340;
  --chat--color-light-shade-100: #2a3558;
  --chat--color-medium: #9aa3bf;
  --chat--color-dark: #f1f4fb;
  --chat--color-typing: #f1f4fb;
  --chat--border-radius: 16px;
  --chat--spacing: 14px;

  /* header: compact */
  --chat--header-height: auto;
  --chat--header--padding: 14px 18px;
  --chat--header--background: linear-gradient(90deg, #1d2547, #2a1f5c);
  --chat--header--color: #ffffff;
  --chat--header--border-bottom: 1px solid #2a3558;
  --chat--heading--font-size: 1.2rem;
  --chat--subtitle--font-size: 0.85rem;
  --chat--subtitle--line-height: 1.3;

  /* messages */
  --chat--body--background: #0f1629;
  --chat--message--font-size: 0.95rem;
  --chat--message--padding: 12px 16px;
  --chat--message--border-radius: 14px;
  --chat--message--bot--background: #1c2541;
  --chat--message--bot--color: #f1f4fb;
  --chat--message--bot--border: 1px solid #2a3558;
  --chat--message--user--background: #ffb320;
  --chat--message--user--color: #1a1200;
  --chat--message--user--border: none;

  /* typing box */
  --chat--footer--background: #141c33;
  --chat--footer--border-top: 1px solid #2a3558;
  --chat--footer--color: #f1f4fb;
  --chat--input--container--background: #141c33;
  --chat--input--container--border: none;
  --chat--input--background: #0b1122;
  --chat--input--text-color: #ffffff;
  --chat--input--border: 1px solid #2a3558;
  --chat--input--border-active: 1px solid #ffb320;
  --chat--input--border-radius: 12px;
  --chat--input--font-size: 0.95rem;
  --chat--input--send--button--background: transparent;
  --chat--input--send--button--color: #ffb320;
  --chat--input--send--button--background-hover: transparent;
  --chat--input--send--button--color-hover: #ffd27a;
  --chat--textarea--height: 50px;
}}
html, body {{ margin:0; background:transparent; }}
#n8n-chat {{ height:600px; border-radius:20px; overflow:hidden; border:1px solid #2a3558; box-shadow:0 20px 50px rgba(0,0,0,.45); }}
#n8n-chat textarea {{ color:#ffffff !important; caret-color:#ffb320; }}
.chat-header {{ display:flex; flex-direction:column; justify-content:center; gap:4px; }}
.chat-header h1 {{ margin:0 !important; }}
.chat-header p {{ margin:0 !important; color:#22d3c5 !important; }}
#n8n-chat textarea::placeholder {{ color:#8b94b3 !important; opacity:1; }}
/* dark scrollbar */
* {{ scrollbar-width:thin; scrollbar-color:#2a3558 transparent; }}
::-webkit-scrollbar {{ width:8px; }}
::-webkit-scrollbar-track {{ background:transparent; }}
::-webkit-scrollbar-thumb {{ background:#2a3558; border-radius:8px; }}
::-webkit-scrollbar-thumb:hover {{ background:#3a4775; }}
</style>
<div id="n8n-chat"></div>
<script type="module">
import {{ createChat }} from 'https://cdn.jsdelivr.net/npm/@n8n/chat/dist/chat.bundle.es.js';
createChat({{
  webhookUrl: '{CHAT_WEBHOOK_URL.strip()}',
  target: '#n8n-chat',
  mode: 'fullscreen',
  showWelcomeScreen: false,
  loadPreviousSession: true,
  initialMessages: [
    'Namaskaram! 🙏 I am Pilupu Assistant.',
    'I help businesses save time with AI agents. May I know your name?'
  ],
  i18n: {{ en: {{
    title: 'Pilupu AI Assistant 🤖',
    subtitle: 'Online now · replies in seconds',
    footer: '',
    getStarted: 'New Conversation',
    inputPlaceholder: 'Type your message...'
  }} }}
}});
</script>
""", height=620)

# =====================================================================
# PROCESS
# =====================================================================
html(f"""
<div class="sec" id="process">
<div class="eyebrow">How It Works</div>
<div class="title">From first call to live agent</div>
<div class="lead">A simple, transparent process — you always know what's happening.</div>
<div class="grid4">
{''.join(f'<div class="step"><div class="num">{n}</div><h3>{t}</h3><p>{d}</p></div>' for n, t, d in PROCESS)}
</div>
</div>
""")

# =====================================================================
# FAQ
# =====================================================================
html("""
<div class="sec" id="faq">
<div class="eyebrow">FAQ</div>
<div class="title">Questions business owners ask</div>
<div class="lead"></div>
</div>
""")
_, fcol, _ = st.columns([1, 3, 1])
with fcol:
    for q, a in FAQ:
        with st.expander(q):
            st.write(a)

# =====================================================================
# ENQUIRY FORM
# =====================================================================
html("""
<div class="sec" id="contact">
<div class="eyebrow">Get Started</div>
<div class="title">Tell me about your business</div>
<div class="lead">Fill this in and your message opens straight in WhatsApp. I usually reply within a few hours.</div>
</div>
""")
_, mid, _ = st.columns([1, 2, 1])
with mid:
    with st.form("enquiry", clear_on_submit=False):
        a, b = st.columns(2)
        name = a.text_input("Your name *")
        shop = b.text_input("Business name")
        btype = st.selectbox("Business type", [n for _, n in INDUSTRIES] + ["Other"])
        needs = st.multiselect("What do you want to automate?",
                               ["WhatsApp replies", "Bookings", "Orders", "Website chatbot",
                                "Follow-ups & offers", "Not sure yet"])
        note = st.text_area("Anything else?", height=90)
        sent = st.form_submit_button("Send on WhatsApp →", use_container_width=True)
    if sent:
        if not name.strip():
            st.warning("Please enter your name.")
        else:
            msg = (f"Hi Sandeep, I'm {name}" + (f" from {shop}" if shop.strip() else "") + f" ({btype}).\n"
                   f"I want to automate: {', '.join(needs) or 'not sure yet'}.\n{note}")
            st.success("Done! Tap the button below to send your message.")
            st.link_button("📱 Open WhatsApp", f"{WA}?text={quote(msg)}", use_container_width=True)

# =====================================================================
# CTA + FOOTER
# =====================================================================
html(f"""
<div class="cta">
<h2>Ready to put your business on autopilot?</h2>
<p>Book a free 15-minute consultation. No cost, no commitment.</p>
<a class="btn primary" href="{WA}" target="_blank">📱 WhatsApp {BRAND['phone_display']}</a>
<a class="btn ghost" href="mailto:{BRAND['email']}">✉ {BRAND['email']}</a>
</div>
<div class="foot">
<div>© 2026 {BRAND['name']} · {BRAND['company']}</div>
<div>
<a href="{BRAND['company_site']}" target="_blank">{BRAND['company']}</a>
<a href="https://instagram.com/{BRAND['instagram']}" target="_blank">Instagram</a>
<a href="mailto:{BRAND['email']}">Email</a>
</div>
</div>
<a class="wa" href="{WA}" target="_blank" title="Chat on WhatsApp">
<svg viewBox="0 0 32 32"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3 29l7.3-1.9c1.8 1 3.8 1.5 5.8 1.5 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.3 1.1 1.2-4.2-.3-.4c-1-1.6-1.5-3.5-1.5-5.4C5.4 9.8 10.1 5.2 16 5.2s10.6 4.6 10.6 10.4S21.9 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.5-1.6-.9-.8-1.6-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.6c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.8 5.1 2.8 1.1 3.4.9 4 .8.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.1-.3-.2-.6-.3z"/></svg>
</a>
""")
