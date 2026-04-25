import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Expense Intelligence Dashboard",
    page_icon="💎",
    layout="wide"
)

# ===================== CSS =====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(124,58,237,0.35), transparent 28%),
        radial-gradient(circle at bottom right, rgba(6,182,212,0.25), transparent 30%),
        linear-gradient(135deg, #050014 0%, #0d0221 50%, #020008 100%);
    color: white;
}

.block-container {
    padding-top: 2rem;
    padding-left: 2.3rem;
    padding-right: 2.3rem;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background:
        radial-gradient(circle at top, rgba(124,58,237,0.45), transparent 35%),
        linear-gradient(180deg, #170033 0%, #080015 65%, #030008 100%);
    border-right: 1px solid rgba(255,255,255,0.12);
    box-shadow: 12px 0 35px rgba(0,0,0,0.55);
}

section[data-testid="stSidebar"] > div {
    padding: 24px 18px;
}

.sidebar-title {
    font-size: 25px;
    font-weight: 900;
    color: #ffffff;
    margin-bottom: 22px;
    text-shadow: 0 0 22px rgba(168,85,247,0.9);
}

.profile-card {
    text-align: center;
    padding: 22px 16px;
    border-radius: 30px;
    background: linear-gradient(145deg, rgba(255,255,255,0.13), rgba(255,255,255,0.04));
    border: 1px solid rgba(255,255,255,0.14);
    box-shadow: 0 18px 42px rgba(0,0,0,0.45);
    margin-bottom: 25px;
}

.profile-circle {
    width: 78px;
    height: 78px;
    border-radius: 50%;
    background: linear-gradient(135deg, #8b5cf6, #06b6d4, #22c55e);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: auto;
    font-size: 34px;
    box-shadow: 0 0 32px rgba(124,58,237,0.8);
}

.sidebar-section {
    color: #c4b5fd;
    font-size: 13px;
    font-weight: 800;
    margin-top: 16px;
    margin-bottom: 8px;
    text-transform: uppercase;
    letter-spacing: 0.7px;
}

div[role="radiogroup"] label {
    background: rgba(255,255,255,0.06);
    border-radius: 16px;
    padding: 10px 12px;
    margin-bottom: 9px;
    border: 1px solid rgba(255,255,255,0.08);
    transition: all 0.25s ease;
}

div[role="radiogroup"] label:hover {
    background: rgba(124,58,237,0.35);
    border: 1px solid rgba(168,85,247,0.7);
    transform: translateX(6px);
}

div[data-baseweb="select"] {
    background: rgba(255,255,255,0.06) !important;
    border-radius: 18px !important;
    border: 1px solid rgba(255,255,255,0.13) !important;
}

span[data-baseweb="tag"] {
    background: linear-gradient(135deg, #7c3aed, #ec4899) !important;
    color: white !important;
    border-radius: 13px !important;
    font-weight: 800 !important;
}

/* CARDS */
.kpi-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.13), rgba(255,255,255,0.04));
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.14);
    border-radius: 28px;
    padding: 26px;
    box-shadow: 0 20px 45px rgba(0,0,0,0.42);
    transition: all 0.25s ease;
}

.kpi-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 28px 65px rgba(124,58,237,0.40);
}

.kpi-label {
    font-size: 14px;
    color: #c4b5fd;
    font-weight: 800;
}

.kpi-value {
    font-size: 32px;
    font-weight: 900;
    margin-top: 8px;
    color: white;
}

.kpi-note {
    font-size: 13px;
    margin-top: 5px;
    color: #93c5fd;
}

.card {
    background: linear-gradient(145deg, rgba(255,255,255,0.09), rgba(255,255,255,0.025));
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 30px;
    padding: 24px;
    margin-bottom: 24px;
    box-shadow: 0 20px 55px rgba(0,0,0,0.38);
}

.section-title {
    font-size: 24px;
    font-weight: 900;
    color: white;
    margin-bottom: 14px;
    text-shadow: 0 0 18px rgba(124,58,237,0.7);
}

/* TRANSACTION CARD */
.transaction-card {
    background: linear-gradient(135deg, rgba(124,58,237,0.22), rgba(6,182,212,0.10));
    border-radius: 22px;
    padding: 18px 20px;
    margin-bottom: 14px;
    border: 1px solid rgba(255,255,255,0.12);
    display: flex;
    justify-content: space-between;
    align-items: center;
    transition: all 0.30s ease;
    box-shadow: 0 12px 32px rgba(0,0,0,0.28);
}

.transaction-card:hover {
    transform: translateY(-5px) scale(1.01);
    box-shadow: 0 22px 55px rgba(124,58,237,0.45);
    border: 1px solid rgba(168,85,247,0.75);
}

.transaction-left {
    display: flex;
    align-items: center;
    gap: 15px;
}

.transaction-icon {
    width: 52px;
    height: 52px;
    border-radius: 17px;
    background: linear-gradient(135deg, #7c3aed, #06b6d4);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    box-shadow: 0 0 22px rgba(124,58,237,0.7);
}

.transaction-title {
    font-size: 18px;
    font-weight: 900;
}

.transaction-subtitle {
    font-size: 12px;
    color: #c4b5fd;
    margin-top: 3px;
}

.amount-red {
    font-size: 20px;
    font-weight: 900;
    color: #fca5a5;
    text-align: right;
}

.method-text {
    font-size: 12px;
    color: #93c5fd;
    text-align: right;
}

/* INSIGHTS */
.insight-good {
    background: linear-gradient(135deg, rgba(34,197,94,0.20), rgba(20,184,166,0.10));
    border: 1px solid rgba(34,197,94,0.42);
    padding: 17px;
    border-radius: 18px;
    margin-bottom: 13px;
    color: #bbf7d0;
    font-weight: 700;
}

.insight-bad {
    background: linear-gradient(135deg, rgba(244,63,94,0.22), rgba(168,85,247,0.10));
    border: 1px solid rgba(244,63,94,0.45);
    padding: 17px;
    border-radius: 18px;
    margin-bottom: 13px;
    color: #fecdd3;
    font-weight: 700;
}

[data-testid="stDataFrame"] {
    border-radius: 22px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.12);
}

h1, h2, h3, p, label {
    color: white !important;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ===================== DATA =====================
df = pd.read_csv("data/cleaned_expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])

expense_df = df[df["Type"] == "Expense"].copy()
income_df = df[df["Type"] == "Income"].copy()

# ===================== SIDEBAR =====================
st.sidebar.markdown('<div class="sidebar-title">💎 Finance Control</div>', unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="profile-card">
    <div class="profile-circle">👩‍💻</div>
    <h4>Sayli</h4>
    <p style="color:#c4b5fd;">Expense Analyst</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown('<div class="sidebar-section">Navigation</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "",
    ["📊 Dashboard", "💳 Transactions", "🧾 Categories", "📈 Balance", "💡 Insights"]
)

st.sidebar.divider()

st.sidebar.markdown('<div class="sidebar-section">Filters</div>', unsafe_allow_html=True)

categories = st.sidebar.multiselect(
    "Filter Categories",
    options=sorted(expense_df["Category"].unique()),
    default=sorted(expense_df["Category"].unique())
)

payment_methods = st.sidebar.multiselect(
    "Payment Methods",
    options=sorted(expense_df["Payment_Method"].unique()),
    default=sorted(expense_df["Payment_Method"].unique())
)

filtered_df = expense_df[
    (expense_df["Category"].isin(categories)) &
    (expense_df["Payment_Method"].isin(payment_methods))
].copy()

# ===================== METRICS =====================
total_income = income_df["Amount"].sum()
total_expense = filtered_df["Amount"].sum()
balance = total_income - total_expense
expense_ratio = (total_expense / total_income * 100) if total_income else 0

category_summary = filtered_df.groupby("Category", as_index=False)["Amount"].sum().sort_values("Amount", ascending=False)
monthly_summary = filtered_df.groupby("Month_Number", as_index=False)["Amount"].sum()
payment_summary = filtered_df.groupby("Payment_Method", as_index=False)["Amount"].sum().sort_values("Amount", ascending=True)

# ===================== CHART STYLE =====================
def style_fig(fig, height=380):
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#ffffff", size=13),
        margin=dict(l=20, r=20, t=35, b=20),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#ffffff")
        ),
        hoverlabel=dict(
            bgcolor="#170033",
            font_size=13,
            font_color="white"
        )
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.08)", zeroline=False)
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.08)", zeroline=False)
    return fig

# ===================== DASHBOARD =====================
if page == "📊 Dashboard":
    st.title("💰 Expense Intelligence Dashboard")
    st.caption("Premium fintech-style expense analytics dashboard built using Python, Pandas, Plotly, and Streamlit.")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Total Income</div>
            <div class="kpi-value">₹{total_income:,.0f}</div>
            <div class="kpi-note">Salary inflow</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Total Expense</div>
            <div class="kpi-value">₹{total_expense:,.0f}</div>
            <div class="kpi-note">{expense_ratio:.1f}% of income</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Balance</div>
            <div class="kpi-value">₹{balance:,.0f}</div>
            <div class="kpi-note">Income - Expense</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        top_category = category_summary.iloc[0]["Category"] if not category_summary.empty else "N/A"
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Top Category</div>
            <div class="kpi-value">{top_category}</div>
            <div class="kpi-note">Highest spending area</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    left, right = st.columns([1.25, 1])

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📊 Category Spending</div>', unsafe_allow_html=True)

        fig = px.bar(
            category_summary,
            x="Category",
            y="Amount",
            color="Amount",
            text_auto=True,
            color_continuous_scale=["#7c3aed", "#06b6d4", "#22c55e"]
        )
        fig.update_traces(marker_line_width=0, opacity=0.95)
        st.plotly_chart(style_fig(fig, 430), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🥧 Expense Distribution</div>', unsafe_allow_html=True)

        fig = px.pie(
            category_summary,
            names="Category",
            values="Amount",
            hole=0.62,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            marker=dict(line=dict(color="rgba(255,255,255,0.25)", width=1.2))
        )
        st.plotly_chart(style_fig(fig, 430), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns([1.25, 1])

    with col_a:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">📈 Monthly Spending Trend</div>', unsafe_allow_html=True)

        fig = px.area(
            monthly_summary,
            x="Month_Number",
            y="Amount",
            markers=True,
            color_discrete_sequence=["#38bdf8"]
        )
        fig.update_traces(line=dict(width=4), fill="tozeroy")
        st.plotly_chart(style_fig(fig, 390), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">💳 Payment Mode Split</div>', unsafe_allow_html=True)

        fig = px.bar(
            payment_summary,
            x="Amount",
            y="Payment_Method",
            orientation="h",
            color="Amount",
            text_auto=True,
            color_continuous_scale=["#ec4899", "#8b5cf6", "#06b6d4"]
        )
        st.plotly_chart(style_fig(fig, 390), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ===================== TRANSACTIONS =====================
elif page == "💳 Transactions":
    st.title("💳 Transactions")
    st.caption("Recent spending activity shown as premium transaction cards.")

    table_df = filtered_df.sort_values("Date", ascending=False).reset_index(drop=True)
    table_df["Date_Text"] = table_df["Date"].dt.strftime("%d %b %Y")

    icon_map = {
        "Food": "🍕",
        "Travel": "🚌",
        "Rent": "🏠",
        "Shopping": "🛍️",
        "Bills": "💡",
        "Entertainment": "🎬",
        "Health": "🏥",
        "Education": "📚"
    }

    for _, row in table_df.head(15).iterrows():
        icon = icon_map.get(row["Category"], "💳")

        st.markdown(f"""
        <div class="transaction-card">
            <div class="transaction-left">
                <div class="transaction-icon">{icon}</div>
                <div>
                    <div class="transaction-title">{row["Description"]}</div>
                    <div class="transaction-subtitle">{row["Category"]} • {row["Date_Text"]} • {row["Weekday"]}</div>
                </div>
            </div>
            <div>
                <div class="amount-red">- ₹{row["Amount"]:,.0f}</div>
                <div class="method-text">{row["Payment_Method"]}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ===================== CATEGORIES =====================
elif page == "🧾 Categories":
    st.title("🧾 Category Analysis")

    col1, col2 = st.columns([1.15, 1])

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Category Leaderboard</div>', unsafe_allow_html=True)

        fig = px.bar(
            category_summary,
            x="Category",
            y="Amount",
            color="Amount",
            text_auto=True,
            color_continuous_scale=["#7c3aed", "#06b6d4", "#22c55e"]
        )
        st.plotly_chart(style_fig(fig, 500), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Category Share</div>', unsafe_allow_html=True)

        fig = px.pie(
            category_summary,
            names="Category",
            values="Amount",
            hole=0.58,
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_traces(marker=dict(line=dict(color="rgba(255,255,255,0.22)", width=1.2)))
        st.plotly_chart(style_fig(fig, 500), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ===================== BALANCE =====================
elif page == "📈 Balance":
    st.title("📈 Balance & Monthly Trend")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Monthly Expense Movement</div>', unsafe_allow_html=True)

    fig = px.area(
        monthly_summary,
        x="Month_Number",
        y="Amount",
        markers=True,
        color_discrete_sequence=["#38bdf8"]
    )
    fig.update_traces(line=dict(width=4))
    st.plotly_chart(style_fig(fig, 520), use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Income</div>
            <div class="kpi-value">₹{total_income:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Expense</div>
            <div class="kpi-value">₹{total_expense:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Balance</div>
            <div class="kpi-value">₹{balance:,.0f}</div>
        </div>
        """, unsafe_allow_html=True)

# ===================== INSIGHTS =====================
elif page == "💡 Insights":
    st.title("💡 Smart Financial Insights")

    if not category_summary.empty:
        highest = category_summary.iloc[0]

        st.markdown(f"""
        <div class="insight-bad">
            Highest spending category is <b>{highest["Category"]}</b> with ₹{highest["Amount"]:,.0f}.
        </div>
        """, unsafe_allow_html=True)

    if balance >= 0:
        st.markdown(f"""
        <div class="insight-good">
            You are saving ₹{balance:,.0f}. Your financial position is positive.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="insight-bad">
            Expenses are higher than income by ₹{abs(balance):,.0f}. Budget control is needed.
        </div>
        """, unsafe_allow_html=True)

    if expense_ratio > 80:
        st.markdown("""
        <div class="insight-bad">
            Expense ratio is above 80%. Reduce non-essential spending.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="insight-good">
            Expense ratio is under control.
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📌 Recommendations</div>', unsafe_allow_html=True)
    st.markdown("""
    - Track rent and fixed expenses separately.  
    - Reduce shopping and entertainment if savings are negative.  
    - Set a monthly budget for each category.  
    - Monitor payment methods to avoid unnecessary credit usage.  
    - Review monthly trend before planning next month’s budget.  
    """)
    st.markdown('</div>', unsafe_allow_html=True)