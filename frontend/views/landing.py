import streamlit as st


def html(content):
    st.html(content)


def render():

    # PROFESSIONAL LANDING PAGE CSS

    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* ---------- GLOBAL ---------- */

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif !important;
    }

    /* ---------- HERO ---------- */

    .hero {
        position: relative;
        overflow: hidden;
        padding: 55px 40px 45px;
        text-align: center;
        border-radius: 24px;
        color: white;
        background:
            radial-gradient(
                circle at 8% 20%,
                rgba(255,255,255,.16) 0 100px,
                transparent 101px
            ),
            radial-gradient(
                circle at 94% 85%,
                rgba(255,255,255,.12) 0 120px,
                transparent 121px
            ),
            linear-gradient(
                135deg,
                #4338CA 0%,
                #6366F1 50%,
                #7C3AED 100%
            );
        box-shadow: 0 20px 50px rgba(79,70,229,.25);
        margin-bottom: 25px;
    }

    .hero-badge {
        display: inline-block;
        padding: 8px 18px;
        border-radius: 30px;
        background: rgba(255,255,255,.14);
        border: 1px solid rgba(255,255,255,.25);
        font-size: 13px;
        font-weight: 600;
        letter-spacing: .5px;
        margin-bottom: 18px;
    }

    .hero h1 {
        font-size: 3.2rem;
        font-weight: 800;
        letter-spacing: -1.5px;
        margin: 0;
        color: white;
    }

    .hero h2 {
        font-size: 1.35rem;
        font-weight: 500;
        margin: 12px 0;
        color: rgba(255,255,255,.94);
    }

    .hero p {
        max-width: 700px;
        margin: 0 auto;
        color: rgba(255,255,255,.80);
        font-size: 1rem;
        line-height: 1.7;
    }

    .hero-tags {
        margin-top: 25px;
    }

    .hero-tag {
        display: inline-block;
        margin: 5px;
        padding: 8px 15px;
        border-radius: 20px;
        background: rgba(255,255,255,.13);
        border: 1px solid rgba(255,255,255,.12);
        font-size: 13px;
    }


    /* ---------- BUTTON ---------- */

    div.stButton > button {
        border-radius: 30px !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        padding: 12px 25px !important;
        transition: all .25s ease !important;
    }

    div.stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(79,70,229,.25);
    }


    /* ---------- SECTION HEADER ---------- */

    .section-header {
        text-align: center;
        margin: 55px 0 30px;
    }

    .section-badge {
        display: inline-block;
        padding: 7px 16px;
        border-radius: 20px;
        background: #EEF2FF;
        color: #4F46E5;
        font-size: 12px;
        font-weight: 700;
        margin-bottom: 10px;
    }

    .section-header h2 {
        font-size: 2.35rem;
        font-weight: 800;
        color: #172554;
        margin: 0;
        letter-spacing: -1px;
    }

    .gradient {
        background: linear-gradient(90deg, #4F46E5, #7C3AED);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .section-header p {
        color: #64748B;
        font-size: 15px;
        margin-top: 8px;
    }


    /* ---------- FEATURE CARDS ---------- */

    .feature-card {
        min-height: 450px;
        padding: 28px;
        border-radius: 22px;
        border: 1px solid #E2E8F0;
        background: white;
        box-shadow: 0 8px 25px rgba(15,23,42,.06);
        transition: all .25s ease;
        box-sizing: border-box;
    }

    .feature-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 18px 40px rgba(15,23,42,.12);
    }

    .scoring-card {
        background: linear-gradient(
            145deg,
            #FFFFFF 0%,
            #F5F3FF 100%
        );
    }

    .skill-card {
        background: linear-gradient(
            145deg,
            #FFFFFF 0%,
            #ECFEFF 100%
        );
    }

    .privacy-card {
        background: linear-gradient(
            145deg,
            #FFFFFF 0%,
            #FFF7ED 100%
        );
    }

    .card-number {
        display: inline-block;
        padding: 7px 12px;
        border-radius: 10px;
        background: #EDE9FE;
        color: #4F46E5;
        font-size: 13px;
        font-weight: 800;
    }

    .skill-card .card-number {
        background: #CCFBF1;
        color: #0F766E;
    }

    .privacy-card .card-number {
        background: #FFEDD5;
        color: #C2410C;
    }

    .feature-card h3 {
        color: #172554;
        font-size: 1.35rem;
        font-weight: 750;
        margin: 18px 0 10px;
    }

    .feature-card p {
        color: #475569;
        line-height: 1.65;
        font-size: 14px;
    }


    /* ---------- SCORE ---------- */

    .score-box {
        display: flex;
        justify-content: center;
        margin: 20px 0;
    }

    .score {
        width: 85px;
        height: 85px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        background:
            radial-gradient(circle, white 58%, transparent 59%),
            conic-gradient(
                #22C55E 85%,
                #E2E8F0 0
            );
        box-shadow: 0 6px 20px rgba(34,197,94,.18);
        font-size: 23px;
        font-weight: 800;
        color: #172554;
    }

    .score-row {
        margin-top: 13px;
    }

    .score-label {
        display: flex;
        justify-content: space-between;
        margin-bottom: 5px;
        color: #334155;
        font-size: 12px;
        font-weight: 600;
    }

    .bar {
        height: 6px;
        background: #E2E8F0;
        border-radius: 10px;
        overflow: hidden;
    }

    .fill {
        height: 100%;
        border-radius: 10px;
        background: linear-gradient(
            90deg,
            #6366F1,
            #8B5CF6
        );
    }


    /* ---------- SKILL TAGS ---------- */

    .skill-tags {
        margin: 20px 0;
    }

    .skill-tag {
        display: inline-block;
        padding: 7px 12px;
        margin: 4px 3px;
        border-radius: 20px;
        background: #E0F2FE;
        color: #0369A1;
        font-size: 11px;
        font-weight: 700;
    }

    .skill-tag.green {
        background: #DCFCE7;
        color: #15803D;
    }

    .skill-tag.purple {
        background: #EDE9FE;
        color: #6D28D9;
    }


    /* ---------- INFO POINTS ---------- */

    .info-point {
        padding: 13px;
        margin-top: 10px;
        border-radius: 12px;
        background: rgba(255,255,255,.72);
        border: 1px solid rgba(148,163,184,.10);
        color: #334155;
        font-size: 12px;
        line-height: 1.5;
    }

    .info-point strong {
        color: #172554;
    }


    /* ---------- HOW IT WORKS ---------- */

    .how-section {
        text-align: center;
        margin: 60px 0 25px;
        padding-top: 30px;
        border-top: 1px solid #E2E8F0;
    }

    .how-section h2 {
        font-size: 2rem;
        font-weight: 800;
        color: #172554;
        margin: 0;
    }

    .step-card {
        min-height: 130px;
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #E2E8F0;
        background: white;
        box-shadow: 0 7px 22px rgba(15,23,42,.05);
        transition: all .25s ease;
    }

    .step-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 14px 30px rgba(15,23,42,.09);
    }

    .step-number {
        width: 34px;
        height: 34px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        background: linear-gradient(
            135deg,
            #4F46E5,
            #7C3AED
        );
        color: white;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .step-card h4 {
        color: #172554;
        font-size: 15px;
        margin: 0 0 6px;
        font-weight: 700;
    }

    .step-card p {
        color: #64748B;
        font-size: 13px;
        margin: 0;
        line-height: 1.5;
    }

    </style>
    """, unsafe_allow_html=True)


    # HERO

    html("""
    <div class="hero">

        <div class="hero-badge">
            ✨ AI-POWERED • LOCAL • PRIVATE
        </div>

        <h1>🎯 ATS Resume Scorer</h1>

        <h2>
            Optimize Your Resume for Applicant Tracking Systems
        </h2>

        <p>
            Get instant feedback on your resume's ATS compatibility
            with AI-powered analysis and actionable recommendations.
        </p>

        <div class="hero-tags">
            <span class="hero-tag">⚡ Instant Feedback</span>
            <span class="hero-tag">🛡️ Privacy Focused</span>
            <span class="hero-tag">🤖 AI-Powered Analysis</span>
        </div>

    </div>
    """)


    # CTA

    _, col, _ = st.columns([1, 2, 1])

    with col:

        if st.button(
            "🚀 Start Analyzing Your Resume →",
            use_container_width=True,
            type="primary"
        ):
            st.session_state.current_view = "scorer"
            st.rerun()


    # KEY FEATURES

    html("""
    <div class="section-header">

        <div class="section-badge">
            ✨ WHY CHOOSE US
        </div>

        <h2>
            Key <span class="gradient">Features</span>
        </h2>

        <p>
            Everything you need to make your resume ATS-ready
        </p>

    </div>
    """)


    c1, c2, c3 = st.columns(3, gap="large")


    # CARD 1

    with c1:

        html("""
        <div class="feature-card scoring-card">

            <span class="card-number">01</span>

            <h3>📊 Comprehensive Scoring</h3>

            <p>
                Get detailed scores across five important dimensions
                to understand exactly where your resume stands.
            </p>

            <div class="score-box">
                <div class="score">85</div>
            </div>

            <div class="score-row">
                <div class="score-label">
                    <span>Formatting</span>
                    <span>20%</span>
                </div>
                <div class="bar">
                    <div class="fill" style="width:20%"></div>
                </div>
            </div>

            <div class="score-row">
                <div class="score-label">
                    <span>Keywords & Skills</span>
                    <span>25%</span>
                </div>
                <div class="bar">
                    <div class="fill" style="width:25%"></div>
                </div>
            </div>

            <div class="score-row">
                <div class="score-label">
                    <span>Content Quality</span>
                    <span>25%</span>
                </div>
                <div class="bar">
                    <div class="fill" style="width:25%"></div>
                </div>
            </div>

            <div class="score-row">
                <div class="score-label">
                    <span>Skill Validation</span>
                    <span>15%</span>
                </div>
                <div class="bar">
                    <div class="fill" style="width:15%"></div>
                </div>
            </div>

        </div>
        """)


    # CARD 2

    with c2:

        html("""
        <div class="feature-card skill-card">

            <span class="card-number">02</span>

            <h3>🔍 Skill Validation</h3>

            <p>
                Verify that the skills listed on your resume are
                actually demonstrated through your projects and
                experience.
            </p>

            <div class="skill-tags">

                <span class="skill-tag green">
                    Python
                </span>

                <span class="skill-tag">
                    Machine Learning
                </span>

                <span class="skill-tag purple">
                    Data Analysis
                </span>

            </div>

            <div class="info-point">
                ✅ <strong>Experience Verification</strong><br>
                Cross-check skills with actual projects and experience.
            </div>

            <div class="info-point">
                📊 <strong>Skill Gap Detection</strong><br>
                Identify missing or weak skills.
            </div>

            <div class="info-point">
                ⭐ <strong>No Empty Claims</strong><br>
                Prove what you know, not just what you list.
            </div>

        </div>
        """)


    # CARD 3

    with c3:

        html("""
        <div class="feature-card privacy-card">

            <span class="card-number">03</span>

            <h3>🔒 Privacy First</h3>

            <p>
                Your resume is handled securely while the system
                performs the analysis and generates useful feedback.
            </p>

            <div class="info-point">
                🔐 <strong>Secure Processing</strong><br>
                Your resume is processed securely.
            </div>

            <div class="info-point">
                🚫 <strong>No Unnecessary Storage</strong><br>
                Resume files are not retained unnecessarily.
            </div>

            <div class="info-point">
                🛡️ <strong>Privacy Focused</strong><br>
                Your resume data remains protected.
            </div>

        </div>
        """)


    # HOW IT WORKS

    html("""
    <div class="how-section">

        <h2>
            🚀 How <span class="gradient">It Works</span>
        </h2>

        <p style="color:#64748B;">
            Get your ATS analysis in three simple steps
        </p>

    </div>
    """)


    c1, c2, c3 = st.columns(3, gap="large")


    steps = [
        (
            "1",
            "📤 Upload Your Resume",
            "Upload your resume in PDF, DOC, or DOCX format."
        ),
        (
            "2",
            "🤖 AI Analysis",
            "AI models analyze your resume across multiple dimensions."
        ),
        (
            "3",
            "📈 Get Actionable Feedback",
            "Receive clear recommendations to improve your resume."
        )
    ]


    for col, (number, title, description) in zip(
        (c1, c2, c3),
        steps
    ):

        with col:

            html(f"""
            <div class="step-card">

                <div class="step-number">
                    {number}
                </div>

                <h4>
                    {title}
                </h4>

                <p>
                    {description}
                </p>

            </div>
            """)