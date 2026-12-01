"""
Retail Customer Behavior & Shopping Trends — Interactive Streamlit Dashboard
Mirrors the Power BI dashboard KPIs, slicers, and visuals, plus customer deep-dive analytics.
Run locally: streamlit run app.py
"""

from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Retail Customer Behavior & Shopping Trends",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom Styling (aligned with Power BI theme) ───────────────────────────────
st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
    }
    .hero-banner {
        background: linear-gradient(90deg, #0d2235 0%, #15314b 100%);
        color: #ffffff;
        padding: 20px 28px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(13, 34, 53, 0.18);
    }
    .hero-banner h1 {
        margin: 0;
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: 0.6px;
        color: #ffffff;
    }
    .hero-banner p {
        margin: 6px 0 0 0;
        font-size: 0.92rem;
        color: #cbd5e1;
        letter-spacing: 1px;
    }
    .kpi-card {
        background: #ffffff;
        border-radius: 12px;
        padding: 20px 22px;
        border-left: 5px solid #00b494;
        box-shadow: 0 2px 10px rgba(15, 37, 55, 0.08);
        text-align: center;
        margin-bottom: 10px;
    }
    .kpi-card.blue { border-left-color: #2563eb; }
    .kpi-card.purple { border-left-color: #7c3aed; }
    .kpi-value {
        font-size: 2.15rem;
        font-weight: 800;
        color: #0f2537;
        line-height: 1.15;
    }
    .kpi-label {
        font-size: 0.92rem;
        font-weight: 600;
        color: #475569;
        margin-top: 6px;
    }
    .chart-card {
        background: #ffffff;
        border-radius: 12px;
        padding: 14px 16px 6px 16px;
        box-shadow: 0 2px 10px rgba(15, 37, 55, 0.07);
        border: 1px solid #e2e8f0;
        margin-bottom: 14px;
    }
    .insight-strip {
        background: #eef6ff;
        border-left: 4px solid #2563eb;
        padding: 12px 16px;
        border-radius: 8px;
        color: #1e293b;
        font-size: 0.92rem;
        margin-top: 6px;
    }
    .footer-bar {
        text-align: center;
        color: #475569;
        font-size: 0.9rem;
        padding: 14px 0 4px 0;
        border-top: 1px solid #e2e8f0;
        margin-top: 24px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Data Loading ───────────────────────────────────────────────────────────────
DATA_PATH = Path(__file__).parent / "01_Dataset" / "customer_shopping_behavior_cleaned.csv"

TEAL = "#00b494"
BLUE = "#2563eb"
PURPLE = "#7c3aed"
NAVY = "#0f2537"


@st.cache_data(show_spinner="Loading retail customer dataset...")
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    return df


def format_compact(n: float, prefix: str = "") -> str:
    if n >= 1_000_000:
        return f"{prefix}{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{prefix}{n / 1_000:.1f}K"
    return f"{prefix}{n:,.0f}"


def style_fig(fig: go.Figure, height: int = 330) -> go.Figure:
    fig.update_layout(
        height=height,
        margin=dict(l=14, r=14, t=42, b=16),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=NAVY, size=12),
        title_font=dict(size=15, color=NAVY),
        xaxis=dict(showgrid=False, zeroline=False),
        yaxis=dict(gridcolor="#e2e8f0", zeroline=False),
    )
    return fig


df = load_data()

# ── Hero Header ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="hero-banner">
        <h1>RETAIL CUSTOMER BEHAVIOR &amp; SHOPPING TRENDS</h1>
        <p>SHOPPING TRENDS &amp; ANALYTICS &nbsp;|&nbsp; CUSTOMER PURCHASE BEHAVIOR</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar Slicers (matching Power BI slicers) ────────────────────────────────
st.sidebar.header("🎛️ Dashboard Filters")

sub_options = sorted(df["subscription_status"].unique())
selected_sub = st.sidebar.multiselect(
    "Subscription Status",
    options=sub_options,
    default=sub_options,
)

gender_options = sorted(df["gender"].unique())
selected_gender = st.sidebar.multiselect(
    "Gender",
    options=gender_options,
    default=gender_options,
)

cat_options = sorted(df["category"].unique())
selected_cat = st.sidebar.multiselect(
    "Product Category",
    options=cat_options,
    default=cat_options,
)

ship_options = sorted(df["shipping_type"].unique())
selected_ship = st.sidebar.multiselect(
    "Shipping Type",
    options=ship_options,
    default=ship_options,
)

with st.sidebar.expander("Additional Filters", expanded=False):
    season_options = sorted(df["season"].unique())
    selected_season = st.multiselect(
        "Season",
        options=season_options,
        default=season_options,
    )
    age_options = sorted(df["age_group"].unique())
    selected_age = st.multiselect(
        "Age Group",
        options=age_options,
        default=age_options,
    )

filtered = df[
    df["subscription_status"].isin(selected_sub)
    & df["gender"].isin(selected_gender)
    & df["category"].isin(selected_cat)
    & df["shipping_type"].isin(selected_ship)
    & df["season"].isin(selected_season)
    & df["age_group"].isin(selected_age)
]

st.sidebar.markdown("---")
st.sidebar.caption(
    f"Showing **{len(filtered):,}** of **{len(df):,}** customer records."
)

if filtered.empty:
    st.warning("No records match the current filter selection. Please adjust the sidebar filters.")
    st.stop()

# ── KPI Row ────────────────────────────────────────────────────────────────────
total_customers = int(filtered["customer_id"].nunique())
total_revenue = float(filtered["purchase_amount"].sum())
avg_purchase = float(filtered["purchase_amount"].mean())
avg_rating = float(filtered["review_rating"].mean())

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-value">{total_customers:,}</div>
            <div class="kpi-label">Total Customers</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f"""
        <div class="kpi-card blue">
            <div class="kpi-value">${avg_purchase:,.2f}</div>
            <div class="kpi-label">Average Purchase Value</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f"""
        <div class="kpi-card purple">
            <div class="kpi-value">{avg_rating:.2f}</div>
            <div class="kpi-label">Average Review Rating</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-value">${total_revenue:,.0f}</div>
            <div class="kpi-label">Total Revenue</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ── Tabs ───────────────────────────────────────────────────────────────────────
tab_overview, tab_deep, tab_data = st.tabs(
    ["📊 Executive Dashboard", "🔍 Customer & Product Analysis", "📋 Data Explorer"]
)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1: EXECUTIVE DASHBOARD (Power BI Parity)
# ══════════════════════════════════════════════════════════════════════════════
with tab_overview:
    col1, col2, col3 = st.columns([1.0, 1.15, 1.15])

    # 1. Subscription Status Distribution (Donut)
    with col1:
        sub_df = (
            filtered.groupby("subscription_status", as_index=False)["customer_id"]
            .count()
            .rename(columns={"customer_id": "Customers"})
        )
        fig_sub = px.pie(
            sub_df,
            names="subscription_status",
            values="Customers",
            hole=0.62,
            title="Subscription Status Distribution",
            color="subscription_status",
            color_discrete_map={"Yes": TEAL, "No": PURPLE},
        )
        fig_sub.update_traces(
            textinfo="label+percent",
            textposition="outside",
            hovertemplate="%{label}: %{value:,} (%{percent})<extra></extra>",
        )
        fig_sub.add_annotation(
            text=f"<b>{format_compact(total_customers)}</b>",
            x=0.5,
            y=0.5,
            font_size=20,
            font_color=NAVY,
            showarrow=False,
        )
        fig_sub.update_layout(showlegend=False)
        st.plotly_chart(style_fig(fig_sub, height=340), width="stretch")

    # 2. Revenue by Product Category
    with col2:
        cat_rev = (
            filtered.groupby("category", as_index=False)["purchase_amount"]
            .sum()
            .sort_values("purchase_amount", ascending=False)
        )
        fig_rev_cat = px.bar(
            cat_rev,
            x="category",
            y="purchase_amount",
            title="Revenue by Product Category",
            text="purchase_amount",
            color_discrete_sequence=[TEAL],
        )
        fig_rev_cat.update_traces(
            texttemplate="$%{text:,.0f}",
            textposition="outside",
            hovertemplate="%{x}<br>Revenue: $%{y:,.0f}<extra></extra>",
        )
        fig_rev_cat.update_layout(xaxis_title="", yaxis_title="Revenue ($)")
        st.plotly_chart(style_fig(fig_rev_cat, height=340), width="stretch")

    # 3. Sales by Product Category
    with col3:
        cat_sales = (
            filtered.groupby("category", as_index=False)["customer_id"]
            .count()
            .rename(columns={"customer_id": "Sales"})
            .sort_values("Sales", ascending=False)
        )
        fig_sales_cat = px.bar(
            cat_sales,
            x="category",
            y="Sales",
            title="Sales by Product Category",
            text="Sales",
            color_discrete_sequence=[BLUE],
        )
        fig_sales_cat.update_traces(
            texttemplate="%{text:,}",
            textposition="outside",
            hovertemplate="%{x}<br>Orders: %{y:,}<extra></extra>",
        )
        fig_sales_cat.update_layout(xaxis_title="", yaxis_title="Number of Sales")
        st.plotly_chart(style_fig(fig_sales_cat, height=340), width="stretch")

    # Bottom Row: Age Group Analysis
    b1, b2 = st.columns(2)

    with b1:
        age_sales = (
            filtered.groupby("age_group", as_index=False)["customer_id"]
            .count()
            .rename(columns={"customer_id": "Sales"})
            .sort_values("Sales", ascending=True)
        )
        fig_age_sales = px.bar(
            age_sales,
            x="Sales",
            y="age_group",
            orientation="h",
            title="Customer Sales by Age Group",
            text="Sales",
            color_discrete_sequence=[BLUE],
        )
        fig_age_sales.update_traces(
            texttemplate="%{text:,}",
            textposition="outside",
            hovertemplate="%{y}: %{x:,} customers<extra></extra>",
        )
        fig_age_sales.update_layout(
            xaxis_title="Customers",
            yaxis_title="",
            xaxis=dict(showgrid=True, gridcolor="#e2e8f0"),
            yaxis=dict(showgrid=False),
        )
        st.plotly_chart(style_fig(fig_age_sales, height=300), width="stretch")

    with b2:
        age_rev = (
            filtered.groupby("age_group", as_index=False)["purchase_amount"]
            .sum()
            .sort_values("purchase_amount", ascending=True)
        )
        fig_age_rev = px.bar(
            age_rev,
            x="purchase_amount",
            y="age_group",
            orientation="h",
            title="Revenue by Age Group",
            text="purchase_amount",
            color_discrete_sequence=[TEAL],
        )
        fig_age_rev.update_traces(
            texttemplate="$%{text:,.0f}",
            textposition="outside",
            hovertemplate="%{y}: $%{x:,.0f}<extra></extra>",
        )
        fig_age_rev.update_layout(
            xaxis_title="Revenue ($)",
            yaxis_title="",
            xaxis=dict(showgrid=True, gridcolor="#e2e8f0"),
            yaxis=dict(showgrid=False),
        )
        st.plotly_chart(style_fig(fig_age_rev, height=300), width="stretch")

    # Dynamic Key Insight Strip
    top_cat = cat_rev.iloc[0]["category"]
    top_cat_rev = cat_rev.iloc[0]["purchase_amount"]
    top_age = age_rev.iloc[-1]["age_group"]
    sub_yes_pct = (filtered["subscription_status"] == "Yes").mean() * 100
    st.markdown(
        f"""
        <div class="insight-strip">
            <strong>Key Insights (Current View):</strong>
            <strong>{top_cat}</strong> leads revenue at <strong>${top_cat_rev:,.0f}</strong>,
            <strong>{top_age}</strong> is the highest-spending age group, and
            <strong>{sub_yes_pct:.1f}%</strong> of selected customers hold an active subscription.
        </div>
        """,
        unsafe_allow_html=True,
    )

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2: CUSTOMER & PRODUCT DEEP DIVE
# ══════════════════════════════════════════════════════════════════════════════
with tab_deep:
    d1, d2 = st.columns(2)

    with d1:
        season_df = (
            filtered.groupby("season", as_index=False)
            .agg(Revenue=("purchase_amount", "sum"), Orders=("customer_id", "count"))
            .sort_values("Revenue", ascending=False)
        )
        fig_season = px.bar(
            season_df,
            x="season",
            y="Revenue",
            color="season",
            title="Revenue by Season",
            text="Revenue",
            color_discrete_sequence=[TEAL, BLUE, PURPLE, "#f59e0b"],
        )
        fig_season.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig_season.update_layout(showlegend=False, xaxis_title="", yaxis_title="Revenue ($)")
        st.plotly_chart(style_fig(fig_season, height=330), width="stretch")

    with d2:
        pay_df = (
            filtered.groupby("payment_method", as_index=False)
            .agg(
                Revenue=("purchase_amount", "sum"),
                Avg_Spend=("purchase_amount", "mean"),
                Orders=("customer_id", "count"),
            )
            .sort_values("Revenue", ascending=True)
        )
        fig_pay = px.bar(
            pay_df,
            x="Revenue",
            y="payment_method",
            orientation="h",
            title="Revenue by Payment Method",
            text="Revenue",
            color_discrete_sequence=[BLUE],
        )
        fig_pay.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig_pay.update_layout(
            xaxis_title="Revenue ($)",
            yaxis_title="",
            xaxis=dict(showgrid=True, gridcolor="#e2e8f0"),
            yaxis=dict(showgrid=False),
        )
        st.plotly_chart(style_fig(fig_pay, height=330), width="stretch")

    d3, d4 = st.columns(2)

    with d3:
        top_items = (
            filtered.groupby("item_purchased", as_index=False)
            .agg(
                Revenue=("purchase_amount", "sum"),
                Avg_Rating=("review_rating", "mean"),
                Orders=("customer_id", "count"),
            )
            .sort_values("Revenue", ascending=False)
            .head(10)
            .sort_values("Revenue", ascending=True)
        )
        fig_items = px.bar(
            top_items,
            x="Revenue",
            y="item_purchased",
            orientation="h",
            title="Top 10 Products by Revenue",
            text="Revenue",
            color="Avg_Rating",
            color_continuous_scale="Teal",
        )
        fig_items.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig_items.update_layout(
            xaxis_title="Revenue ($)",
            yaxis_title="",
            xaxis=dict(showgrid=True, gridcolor="#e2e8f0"),
            yaxis=dict(showgrid=False),
        )
        st.plotly_chart(style_fig(fig_items, height=370), width="stretch")

    with d4:
        freq_df = (
            filtered.groupby(["frequency_of_purchases", "subscription_status"], as_index=False)[
                "customer_id"
            ]
            .count()
            .rename(columns={"customer_id": "Customers"})
        )
        fig_freq = px.bar(
            freq_df,
            x="frequency_of_purchases",
            y="Customers",
            color="subscription_status",
            barmode="group",
            title="Purchase Frequency vs. Subscription Status",
            color_discrete_map={"Yes": TEAL, "No": PURPLE},
        )
        fig_freq.update_layout(
            xaxis_title="",
            yaxis_title="Customers",
            legend_title="Subscribed",
        )
        st.plotly_chart(style_fig(fig_freq, height=370), width="stretch")

    # Discount & Shipping Summary Table
    st.subheader("Discount Impact & Shipping Breakdown")
    disc_col, ship_col = st.columns(2)
    with disc_col:
        disc_summary = (
            filtered.groupby("discount_applied", as_index=False)
            .agg(
                Customers=("customer_id", "count"),
                Total_Revenue=("purchase_amount", "sum"),
                Avg_Purchase=("purchase_amount", "mean"),
                Avg_Rating=("review_rating", "mean"),
            )
            .rename(columns={"discount_applied": "Discount Applied"})
        )
        disc_summary["Total_Revenue"] = disc_summary["Total_Revenue"].map("${:,.0f}".format)
        disc_summary["Avg_Purchase"] = disc_summary["Avg_Purchase"].map("${:,.2f}".format)
        disc_summary["Avg_Rating"] = disc_summary["Avg_Rating"].map("{:.2f}".format)
        st.dataframe(disc_summary, width="stretch", hide_index=True)

    with ship_col:
        ship_summary = (
            filtered.groupby("shipping_type", as_index=False)
            .agg(
                Customers=("customer_id", "count"),
                Total_Revenue=("purchase_amount", "sum"),
                Avg_Purchase=("purchase_amount", "mean"),
            )
            .sort_values("Customers", ascending=False)
            .rename(columns={"shipping_type": "Shipping Type"})
        )
        ship_summary["Total_Revenue"] = ship_summary["Total_Revenue"].map("${:,.0f}".format)
        ship_summary["Avg_Purchase"] = ship_summary["Avg_Purchase"].map("${:,.2f}".format)
        st.dataframe(ship_summary, width="stretch", hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3: DATA EXPLORER
# ══════════════════════════════════════════════════════════════════════════════
with tab_data:
    st.subheader("Filtered Customer Transaction Records")
    search_item = st.text_input("Search by Item Purchased or Location", "")
    view_df = filtered.copy()
    if search_item.strip():
        q = search_item.strip().lower()
        view_df = view_df[
            view_df["item_purchased"].str.lower().str.contains(q, na=False)
            | view_df["location"].str.lower().str.contains(q, na=False)
        ]

    st.dataframe(view_df, width="stretch", hide_index=True, height=420)
    csv_bytes = view_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Filtered Data as CSV",
        data=csv_bytes,
        file_name="filtered_customer_shopping_behavior.csv",
        mime="text/csv",
    )

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="footer-bar">
        <strong>Developed using Python | SQL | Power BI | Streamlit</strong><br>
        Retail Customer Behavior &amp; Shopping Trends Analysis
    </div>
    """,
    unsafe_allow_html=True,
)
