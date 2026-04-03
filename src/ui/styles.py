"""MedTune CSS styles — teal medical theme."""

CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Reset */
    .stApp {
        font-family: 'Inter', -apple-system, sans-serif;
        background: #f9fafb;
        color: #0f172a;
    }
    .stApp p, .stApp span, .stApp label, .stApp div, .stApp li, .stApp td, .stApp th { color: inherit; }
    .stMarkdown, .stMarkdown p { color: #0f172a !important; }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 0rem; max-width: 1000px; }
    .stDeployButton { display: none; }

    /* Force dark text on all inputs */
    .stApp input,
    .stApp input[type="text"],
    .stApp textarea,
    .stApp select,
    .stTextInput input,
    [data-testid="stTextInput"] input,
    [data-baseweb="input"] input,
    [data-baseweb="base-input"] input,
    [data-baseweb="select"] div {
        color: #0f172a !important;
        -webkit-text-fill-color: #0f172a !important;
        caret-color: #0f172a !important;
    }
    .stApp input::placeholder {
        color: #94a3b8 !important;
        -webkit-text-fill-color: #94a3b8 !important;
    }

    /* Animations */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    @keyframes slideInLeft {
        from { opacity: 0; transform: translateX(-12px); }
        to { opacity: 1; transform: translateX(0); }
    }

    /* Gradient banner */
    .gradient-banner {
        background: linear-gradient(135deg, #0f172a 0%, #0891b2 50%, #06b6d4 100%);
        background-size: 200% 200%;
        animation: gradientShift 8s ease infinite;
        padding: 14px 24px;
        border-radius: 0 0 16px 16px;
        margin: -1rem -1rem 20px -1rem;
        display: flex;
        align-items: center;
        gap: 14px;
    }
    .gradient-banner a {
        text-decoration: none;
        color: white;
        font-size: 1.25rem;
        font-weight: 800;
        letter-spacing: -0.04em;
    }
    .gradient-banner a:hover { opacity: 0.85; }
    .gradient-banner-tag {
        font-size: 0.78rem;
        color: rgba(255,255,255,0.7);
        font-weight: 400;
    }

    /* Landing */
    .landing {
        text-align: center;
        padding: 50px 0 10px 0;
        animation: fadeInUp 0.6s ease-out;
    }
    .landing-logo {
        font-size: 3.2rem;
        font-weight: 800;
        letter-spacing: -0.05em;
        color: #0f172a;
        margin-bottom: 8px;
    }
    .landing-logo .med { color: #0891b2; }
    .landing-logo .tune { color: #0f172a; }
    .landing-tagline {
        font-size: 1.15rem;
        color: #64748b;
        font-weight: 400;
        margin-bottom: 8px;
    }
    .landing-sub {
        font-size: 0.85rem;
        color: #94a3b8;
        margin-bottom: 32px;
    }

    /* Feature cards */
    .feature-row {
        display: flex;
        gap: 16px;
        justify-content: center;
        flex-wrap: wrap;
        margin-bottom: 32px;
    }
    .feature-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 24px 20px;
        flex: 1;
        min-width: 200px;
        max-width: 280px;
        text-align: center;
        transition: all 0.2s;
        animation: fadeInUp 0.5s ease-out;
    }
    .feature-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
    }
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 12px;
    }
    .feature-title {
        font-weight: 600;
        font-size: 0.95rem;
        color: #0f172a;
        margin-bottom: 6px;
    }
    .feature-desc {
        font-size: 0.8rem;
        color: #64748b;
        line-height: 1.5;
    }

    /* Metric card */
    .metric-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 24px 16px;
        text-align: center;
        transition: all 0.2s;
        animation: fadeInUp 0.4s ease-out;
    }
    .metric-card:hover { box-shadow: 0 4px 16px rgba(0,0,0,0.06); }
    .metric-val {
        font-size: 2rem;
        font-weight: 800;
        color: #0891b2;
    }
    .metric-label {
        font-size: 0.75rem;
        color: #64748b;
        margin-top: 4px;
        font-weight: 500;
    }
    .metric-delta {
        font-size: 0.72rem;
        font-weight: 600;
        margin-top: 4px;
    }
    .metric-delta.positive { color: #059669; }
    .metric-delta.negative { color: #dc2626; }

    /* Tech chips */
    .tech-chips {
        text-align: center;
        margin: 20px 0;
        animation: fadeIn 0.6s ease-out;
    }
    .tech-chip {
        background: #f0fdfa;
        border: 1px solid #99f6e4;
        border-radius: 6px;
        padding: 4px 12px;
        margin: 0 3px 6px 3px;
        font-weight: 500;
        color: #0891b2;
        font-size: 0.75rem;
        display: inline-block;
    }

    /* Section title */
    .section-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #0f172a;
        margin: 24px 0 16px 0;
        letter-spacing: -0.02em;
    }

    /* Comparison cards */
    .comparison-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 12px;
        animation: fadeInUp 0.4s ease-out;
    }
    .comparison-card.base {
        border-left: 4px solid #94a3b8;
    }
    .comparison-card.tuned {
        border-left: 4px solid #0891b2;
    }
    .comparison-card.reference {
        border-left: 4px solid #f59e0b;
        background: #fffbeb;
    }
    .comparison-label {
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 8px;
    }
    .comparison-label.base { color: #64748b; }
    .comparison-label.tuned { color: #0891b2; }
    .comparison-label.reference { color: #d97706; }
    .comparison-text {
        font-size: 0.88rem;
        color: #334155;
        line-height: 1.7;
    }

    /* Score badge */
    .score-badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 6px;
        font-size: 0.7rem;
        font-weight: 600;
        margin-right: 6px;
    }
    .score-badge.base {
        background: #f1f5f9;
        color: #64748b;
    }
    .score-badge.tuned {
        background: #f0fdfa;
        color: #0891b2;
    }

    /* Question card */
    .question-card {
        background: #f0fdfa;
        border: 1px solid #99f6e4;
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 16px;
        animation: fadeInUp 0.3s ease-out;
    }
    .question-text {
        font-size: 1rem;
        font-weight: 600;
        color: #0f172a;
    }
    .question-category {
        font-size: 0.72rem;
        font-weight: 600;
        color: #0891b2;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 6px;
    }

    /* Step cards (architecture) */
    .step-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 28px 16px;
        text-align: center;
        height: 100%;
        transition: all 0.2s;
    }
    .step-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
    }
    .step-num {
        background: linear-gradient(135deg, #0891b2, #06b6d4);
        color: white;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        margin-bottom: 14px;
        font-size: 1rem;
    }
    .step-title {
        font-weight: 600;
        font-size: 0.95rem;
        color: #0f172a;
        margin-bottom: 8px;
    }
    .step-desc {
        font-size: 0.82rem;
        color: #64748b;
        line-height: 1.5;
    }

    /* Param table */
    .param-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 0.85rem;
        margin: 12px 0;
    }
    .param-table th {
        text-align: left;
        padding: 10px 14px;
        background: #f0fdfa;
        color: #0891b2;
        font-weight: 600;
        border-bottom: 2px solid #99f6e4;
    }
    .param-table td {
        padding: 10px 14px;
        border-bottom: 1px solid #f1f5f9;
        color: #334155;
    }
    .param-table tr:hover { background: #f8fafc; }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] { gap: 4px; border-bottom: 2px solid #f1f5f9; }
    .stTabs [data-baseweb="tab"] { padding: 10px 20px; font-weight: 500; color: #64748b; }
    .stTabs [aria-selected="true"] { color: #0891b2 !important; }

    /* Powered by */
    .powered-by {
        text-align: center;
        margin: 28px 0;
        font-size: 0.78rem;
        color: #94a3b8;
        animation: fadeIn 1s ease-out 0.4s both;
    }

    /* Answer card for Try It tab */
    .answer-card {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 24px;
        margin: 16px 0;
        animation: fadeInUp 0.5s ease-out;
        box-shadow: 0 1px 4px rgba(0,0,0,0.03);
        line-height: 1.7;
        font-size: 0.9rem;
        color: #334155;
    }
</style>
"""
