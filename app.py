
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import textwrap
import html

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="CampaignGuard | Playwell",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. THEME
# =========================================================

BG = "#EEF4F8"
PANEL = "#FFFFFF"
SIDEBAR = "#102C43"
NAVY = "#173B59"
BLUE = "#397CA8"
TEAL = "#4F8F91"
GOLD = "#C29A54"
CORAL = "#C9786D"
GREEN = "#5C8D72"
BORDER = "#D5E2EB"
TEXT = "#172B3A"
MUTED = "#607586"

CHART_COLORS = [
    BLUE, TEAL, GOLD, CORAL, GREEN,
    "#8296B0", "#B18B9C"
]

# =========================================================
# 3. CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #EEF4F8;
    color: #172B3A;
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: #EEF4F8;
}

.block-container {
    max-width: 1650px;
    padding-top: 1.4rem;
    padding-bottom: 2.5rem;
}

h1, h2, h3, h4 {
    color: #173B59 !important;
    font-weight: 800 !important;
}

p, label {
    color: #40596B;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #102C43 !important;
    min-width: 250px;
}

[data-testid="stSidebar"] > div {
    background: #102C43 !important;
}

[data-testid="stSidebar"] * {
    color: #F4F8FB;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: white !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #172B3A !important;
}

/* RESET BUTTON */

[data-testid="stSidebar"] .stButton button {
    background: linear-gradient(135deg, #2586C7, #17649A) !important;
    color: white !important;
    border: 2px solid #62B5E8 !important;
    border-radius: 11px !important;
    min-height: 48px;
    font-weight: 800 !important;
    width: 100%;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #45A1D6 !important;
    transform: translateY(-2px);
}

/* HERO */

.hero {
    background: linear-gradient(115deg, #102C43, #1D5275);
    border-radius: 17px;
    padding: 32px 36px;
    margin-bottom: 20px;
    box-shadow: 0 10px 28px rgba(24,58,82,.14);
    animation: riseIn .7s ease both;
}

.hero-kicker {
    color: #B8D9EC;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-title {
    color: white !important;
    font-size: 36px;
    font-weight: 800;
    margin: 10px 0;
}

.hero-subtitle {
    color: #E4F0F7 !important;
    font-size: 16px;
}

.hero-tags {
    color: #D1E5F0;
    font-size: 11px;
    font-weight: 600;
    margin-top: 18px;
    letter-spacing: .7px;
    line-height: 2;
}

/* NAVIGATION CARDS */

.st-key-navigation_cards [data-testid="stButton"] button {
    background: linear-gradient(145deg, #FFFFFF, #EAF3F9) !important;
    color: #173B59 !important;
    border: 1.5px solid #B9D2E2 !important;
    border-radius: 15px !important;
    min-height: 125px !important;
    padding: 18px 12px !important;
    width: 100%;
    font-size: 14px !important;
    font-weight: 800 !important;
    white-space: pre-wrap !important;
    box-shadow: 0 5px 15px rgba(23,59,89,.09);
    transition: all .3s ease !important;
}

.st-key-navigation_cards [data-testid="stButton"] button p {
    color: #173B59 !important;
    font-weight: 800 !important;
}

.st-key-navigation_cards [data-testid="stButton"] button:hover {
    background: linear-gradient(135deg, #DCEFFA, #FFFFFF) !important;
    border: 2px solid #2586C7 !important;
    transform: translateY(-5px);
}

/* METRICS */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #D5E2EB;
    border-radius: 13px;
    padding: 17px;
    box-shadow: 0 3px 12px rgba(35,72,98,.05);
    transition: .25s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #173B59 !important;
}

/* CHARTS */

[data-testid="stPlotlyChart"] {
    background: white;
    border: 1px solid #D5E2EB;
    border-radius: 13px;
    padding: 8px;
    box-shadow: 0 3px 12px rgba(35,72,98,.05);
}

/* TABLES */

[data-testid="stDataFrame"] {
    background: white;
    border: 1px solid #D5E2EB;
    border-radius: 12px;
    overflow: hidden;
}

/* DOWNLOAD */

.stDownloadButton button {
    background: #397CA8 !important;
    color: white !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    padding: 11px 19px;
}

.stDownloadButton button:hover {
    background: #245F88 !important;
}

/* INSIGHT CARDS */

.insight-card {
    background: white;
    border: 1px solid #D5E2EB;
    border-radius: 13px;
    padding: 21px;
    min-height: 145px;
    box-shadow: 0 3px 12px rgba(35,72,98,.05);
    transition: .25s ease;
    overflow-wrap: anywhere;
}

.insight-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 9px 22px rgba(35,72,98,.12);
}

.insight-label {
    color: #607586;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.insight-value {
    color: #173B59;
    font-size: 21px;
    font-weight: 800;
    margin-top: 12px;
}

.insight-description {
    color: #607586;
    font-size: 12px;
    margin-top: 7px;
}

/* SECTION INTRO */

.section-intro {
    background: #E2EFF7;
    border-left: 4px solid #397CA8;
    border-radius: 8px;
    padding: 14px 17px;
    color: #40596B;
    margin: 7px 0 20px 0;
}

.section-kicker {
    color: #397CA8;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.caption-text {
    color: #607586;
    font-size: 12px;
}

hr {
    border-color: #D5E2EB;
}

@keyframes riseIn {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 900px) {
    .hero {
        padding: 24px 20px;
    }

    .hero-title {
        font-size: 28px;
    }
}

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation: none !important;
        transition: none !important;
    }
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def render_html(content):
    content = textwrap.dedent(content).strip()

    if hasattr(st, "html"):
        st.html(content)
    else:
        st.markdown(content, unsafe_allow_html=True)


def safe_text(value):
    return html.escape(str(value))


def section_heading(kicker, title, description):

    render_html(
        f'<div class="section-kicker">{safe_text(kicker)}</div>'
    )

    st.header(title)

    render_html(f"""
    <div class="section-intro">
        {safe_text(description)}
    </div>
    """)


def add_insight_card(column, label, value, description):

    with column:
        render_html(f"""
        <div class="insight-card">
            <div class="insight-label">
                {safe_text(label)}
            </div>
            <div class="insight-value">
                {safe_text(value)}
            </div>
            <div class="insight-description">
                {safe_text(description)}
            </div>
        </div>
        """)


def late_rate(series):

    if len(series) == 0:
        return 0.0

    return series.eq("Late delivery").mean() * 100


def style_chart(fig, height=350):

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Inter, Arial, sans-serif",
            color="#172B3A",
            size=13
        ),
        title_font=dict(
            color="#173B59",
            size=17
        ),
        height=height,
        margin=dict(l=55, r=30, t=65, b=55),
        coloraxis_showscale=False,
        legend_title_text="",
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#C9DCE9",
            font=dict(color="#172B3A", size=12)
        )
    )

    fig.update_xaxes(
        color="#172B3A",
        tickfont=dict(color="#172B3A"),
        gridcolor="#E5EDF3",
        automargin=True
    )

    fig.update_yaxes(
        color="#172B3A",
        tickfont=dict(color="#172B3A"),
        gridcolor="#E5EDF3",
        automargin=True
    )

    fig.update_traces(
        selector=dict(type="bar"),
        textfont=dict(color="#172B3A")
    )

    return fig



def make_map(data, height=430):

    map_data = data.copy()

    map_data["Latitude"] = pd.to_numeric(
        map_data["Latitude"], errors="coerce"
    )

    map_data["Longitude"] = pd.to_numeric(
        map_data["Longitude"], errors="coerce"
    )

    map_data = map_data.dropna(
        subset=["Latitude", "Longitude"]
    )

    map_data = map_data[
        map_data["Latitude"].between(-90, 90)
        & map_data["Longitude"].between(-180, 180)
    ]

    if len(map_data) > 5000:
        map_data = map_data.sample(
            n=5000,
            random_state=42
        )

    if map_data.empty:
        return None, 0

    fig = px.scatter_geo(
        map_data,
        lat="Latitude",
        lon="Longitude",
        color="Delivery Status",
        hover_name="Customer City",

        hover_data={
            "Customer Country": True,
            "Delivery Status": True,
            "Latitude": False,
            "Longitude": False
        },

        color_discrete_sequence=CHART_COLORS,
        projection="natural earth",
        title="Customer Locations by Delivery Status"
    )

    # MAP COLORS
    fig.update_geos(
        showland=True,
        landcolor="#E7EEF2",
        showocean=True,
        oceancolor="#F5FAFD",
        showcountries=True,
        countrycolor="#AABBC7",
        showcoastlines=True,
        coastlinecolor="#A9BBC7",
        bgcolor="#FFFFFF"
    )

    # MAP MARKERS
    fig.update_traces(
        marker=dict(
            size=6,
            opacity=0.85,
            line=dict(
                width=0.5,
                color="#FFFFFF"
            )
        )
    )

    # COMPLETE LEGEND AND CHART STYLING
    fig.update_layout(

        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Inter, Arial, sans-serif",
            color="#172B3A",
            size=13
        ),

        title=dict(
            font=dict(
                family="Inter, Arial, sans-serif",
                color="#173B59",
                size=18
            )
        ),

        height=height,

        margin=dict(
            l=15,
            r=25,
            t=65,
            b=15
        ),

        # LEGEND VISIBILITY FIX
        legend=dict(
            title=dict(
                text="DELIVERY STATUS",
                font=dict(
                    color="#173B59",
                    size=13,
                    family="Inter"
                )
            ),

            font=dict(
                color="#172B3A",
                size=12,
                family="Inter"
            ),

            bgcolor="#FFFFFF",

            bordercolor="#D5E2EB",
            borderwidth=1,

            orientation="v",
            x=0.99,
            xanchor="right",
            y=0.98,
            yanchor="top"
        ),

        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#397CA8",
            font=dict(
                color="#172B3A",
                family="Inter",
                size=12
            )
        )
    )

    return fig, len(map_data)


# =========================================================
# 5. LOAD DATA
# =========================================================

@st.cache_data
def load_data():

    data = pd.read_csv("cleaned_supply_chain.csv")

    numeric_columns = [
        "Sales",
        "Order Profit Per Order",
        "Order Item Quantity",
        "Days for shipping (real)",
        "Days for shipment (scheduled)",
        "Latitude",
        "Longitude",
        "Product Price"
    ]

    for col in numeric_columns:

        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col],
                errors="coerce"
            )

    data["Shipping Mode"] = (
        data["Shipping Mode"]
        .astype("string")
        .str.strip()
        .str.lower()
        .str.replace(r"[\s-]+", " ", regex=True)
        .str.title()
    )

    data["Delivery Status"] = (
        data["Delivery Status"]
        .astype("string")
        .str.strip()
    )

    if "order date (DateOrders)" in data.columns:

        data["order date (DateOrders)"] = pd.to_datetime(
            data["order date (DateOrders)"],
            errors="coerce"
        )

    return data


try:

    df = load_data()

except Exception as exc:

    st.error(f"Dataset loading error: {exc}")

    st.info(
        "Keep cleaned_supply_chain.csv in the same folder as app.py."
    )

    st.stop()


required_columns = [
    "Department Name",
    "Market",
    "Shipping Mode",
    "Delivery Status",
    "Order Id",
    "Sales",
    "Order Profit Per Order",
    "Order Item Quantity",
    "Category Name",
    "Customer Country",
    "Customer City",
    "Latitude",
    "Longitude"
]

missing = [
    col for col in required_columns
    if col not in df.columns
]

if missing:

    st.error(
        "Missing dataset columns: " + ", ".join(missing)
    )

    st.stop()


if df.empty:
    st.error("The dataset contains no records.")
    st.stop()


# =========================================================
# 6. SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("# 🛡️ CampaignGuard")
st.sidebar.caption("PLAYWELL TECHNOLOGY | CASEQUEST")
st.sidebar.divider()

st.sidebar.markdown("### ⚙️ DATA FILTERS")


departments = ["All"] + sorted(
    df["Department Name"].dropna().astype(str).unique().tolist()
)

markets = ["All"] + sorted(
    df["Market"].dropna().astype(str).unique().tolist()
)

shipping_modes = ["All"] + sorted(
    df["Shipping Mode"].dropna().astype(str).unique().tolist()
)


def reset_filters():

    st.session_state.department_filter = "All"
    st.session_state.market_filter = "All"
    st.session_state.shipping_filter = "All"


if "department_filter" not in st.session_state:
    st.session_state.department_filter = "All"

if "market_filter" not in st.session_state:
    st.session_state.market_filter = "All"

if "shipping_filter" not in st.session_state:
    st.session_state.shipping_filter = "All"

department = st.sidebar.selectbox(
    "Department",
    departments,
    key="department_filter"
)

market = st.sidebar.selectbox(
    "Market",
    markets,
    key="market_filter"
)

shipping = st.sidebar.selectbox(
    "Shipping Mode",
    shipping_modes,
    key="shipping_filter"
)

st.sidebar.button(
    "↻ RESET ALL FILTERS",
    key="reset_all_filters",
    use_container_width=True,
    on_click=reset_filters
)

st.sidebar.divider()

st.sidebar.markdown("### 🌐 PLATFORM")

st.sidebar.caption("📊 Supply Chain Intelligence")
st.sidebar.caption("🌍 Geographic Analytics")
st.sidebar.caption("🚚 Delivery Risk Monitoring")
st.sidebar.caption("💡 Business Decision Support")

st.sidebar.divider()

st.sidebar.markdown("### 📁 PROJECT")
st.sidebar.caption("Playwell Technology")
st.sidebar.caption("CaseQuest Project")

st.sidebar.divider()

render_html("""
<div style="text-align:center; color:#B8D0E0; font-size:11px; padding:10px 0;">
    🛡️ CampaignGuard<br>
    Executive Intelligence Suite
</div>
""")


# =========================================================
# 7. FILTER DATA
# =========================================================

filtered = df.copy()

if department != "All":
    filtered = filtered[
        filtered["Department Name"].astype(str) == department
    ]

if market != "All":
    filtered = filtered[
        filtered["Market"].astype(str) == market
    ]

if shipping != "All":
    filtered = filtered[
        filtered["Shipping Mode"].astype(str) == shipping
    ]

if filtered.empty:

    st.warning(
        "No records available for these filters. Please reset or change your filters."
    )

    st.stop()


# =========================================================
# 8. PREPARE SHARED DATA
# =========================================================

category_data = filtered.groupby(
    "Category Name",
    dropna=False
).agg(
    Sales=("Sales", "sum"),
    Profit=("Order Profit Per Order", "sum"),
    Quantity=("Order Item Quantity", "sum")
).reset_index()

category_data["Profit Margin"] = np.where(
    category_data["Sales"] != 0,
    category_data["Profit"] / category_data["Sales"] * 100,
    0
)

shipping_data = filtered.groupby(
    "Shipping Mode",
    dropna=False
).agg(
    Total_Records=("Order Id", "size"),
    Late_Records=(
        "Delivery Status",
        lambda x: x.eq("Late delivery").sum()
    )
).reset_index()

shipping_data["Late Rate"] = np.where(
    shipping_data["Total_Records"] > 0,
    shipping_data["Late_Records"] /
    shipping_data["Total_Records"] * 100,
    0
)

department_data = filtered.groupby(
    "Department Name",
    dropna=False
).agg(
    Total_Records=("Order Id", "size"),
    Late_Records=(
        "Delivery Status",
        lambda x: x.eq("Late delivery").sum()
    ),
    Sales=("Sales", "sum")
).reset_index()

department_data["Late Rate"] = np.where(
    department_data["Total_Records"] > 0,
    department_data["Late_Records"] /
    department_data["Total_Records"] * 100,
    0
)

risk_data = filtered.groupby(
    "Category Name",
    dropna=False
).agg(
    Total_Records=("Order Id", "size"),
    Late_Records=(
        "Delivery Status",
        lambda x: x.eq("Late delivery").sum()
    ),
    Sales=("Sales", "sum")
).reset_index()

risk_data["Late Rate"] = np.where(
    risk_data["Total_Records"] > 0,
    risk_data["Late_Records"] /
    risk_data["Total_Records"] * 100,
    0
)

risk_data["Risk Level"] = risk_data["Late Rate"].apply(
    lambda x:
        "HIGH" if x >= 55
        else "MEDIUM" if x >= 40
        else "LOW"
)

risk_data = risk_data.sort_values(
    "Late Rate",
    ascending=False
)


# =========================================================
# 9. HERO HEADER
# =========================================================

render_html("""
<div class="hero">

    <div class="hero-kicker">
        PLAYWELL TECHNOLOGY | CASEQUEST
    </div>

    <div class="hero-title">
        🛡️ CampaignGuard
    </div>

    <div class="hero-subtitle">
        Executive Supply Chain Intelligence Dashboard
    </div>

    <div class="hero-tags">
        BUSINESS PERFORMANCE &nbsp; | &nbsp;
        GEOGRAPHIC INTELLIGENCE &nbsp; | &nbsp;
        DELIVERY ANALYTICS &nbsp; | &nbsp;
        DECISION SUPPORT
    </div>

</div>
""")

render_html(f"""
<p class="caption-text">
    Analysing <b>{len(filtered):,}</b> records across
    <b>{filtered['Customer Country'].nunique():,}</b> countries.
</p>
""")


# =========================================================
# 10. NAVIGATION CARDS
# =========================================================

SECTIONS = {
    "overview": (
        "📊 EXECUTIVE OVERVIEW\n\n● EXPLORE",
        "Key business KPIs and performance"
    ),
    "geography": (
        "🌍 GEOGRAPHIC INTELLIGENCE\n\n● EXPLORE",
        "Explore customer locations and countries"
    ),
    "delivery": (
        "🚚 DELIVERY & RISK\n\n● EXPLORE",
        "Explore delivery performance and risks"
    ),
    "decisions": (
        "💡 DECISION INTELLIGENCE\n\n● EXPLORE",
        "Explore profitability and recommendations"
    )
}

if "active_section" not in st.session_state:
    st.session_state.active_section = "overview"

with st.container(key="navigation_cards"):

    nav_columns = st.columns(4, gap="medium")

    for column, (key, (title, subtitle)) in zip(
        nav_columns,
        SECTIONS.items()
    ):

        with column:

            st.caption(subtitle)

            if st.session_state.active_section == key:
                button_text = "✓ " + title
            else:
                button_text = title

            if st.button(
                button_text,
                key=f"nav_{key}",
                use_container_width=True
            ):

                st.session_state.active_section = key
                st.rerun()

st.divider()


# =========================================================
# 11. EXECUTIVE OVERVIEW
# =========================================================

if st.session_state.active_section == "overview":

    section_heading(
        "01 / EXECUTIVE OVERVIEW",
        "Executive Command Centre",
        "A consolidated snapshot of business performance, customer geography and delivery health."
    )

    total_records = len(filtered)
    unique_orders = filtered["Order Id"].nunique()
    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Order Profit Per Order"].sum()

    delivery_late_rate = late_rate(
        filtered["Delivery Status"]
    )

    k1, k2, k3, k4, k5 = st.columns(5)

    k1.metric("Total Records", f"{total_records:,}")
    k2.metric("Unique Orders", f"{unique_orders:,}")
    k3.metric("Total Sales", f"${total_sales:,.0f}")
    k4.metric("Recorded Profit", f"${total_profit:,.0f}")
    k5.metric("Late Delivery", f"{delivery_late_rate:.1f}%")

    st.caption(
        "Recorded profit is the sum of item-row profit values "
        "and is not deduplicated by order."
    )

    st.divider()

    st.subheader("Business Performance")

    left, right = st.columns(2)

    with left:

        top_sales = category_data.nlargest(
            8, "Sales"
        ).sort_values("Sales")

        fig = px.bar(
            top_sales,
            x="Sales",
            y="Category Name",
            orientation="h",
            text_auto=".2s",
            title="Top Categories by Sales",
            color_discrete_sequence=[BLUE]
        )

        fig.update_layout(
            xaxis_title="Sales ($)",
            yaxis_title=""
        )

        st.plotly_chart(
            style_chart(fig, 350),
            use_container_width=True
        )

    with right:

        top_profit = category_data.nlargest(
            8, "Profit"
        ).sort_values("Profit")

        fig = px.bar(
            top_profit,
            x="Profit",
            y="Category Name",
            orientation="h",
            text_auto=".2s",
            title="Top Categories by Recorded Profit",
            color_discrete_sequence=[TEAL]
        )

        fig.update_layout(
            xaxis_title="Recorded Profit ($)",
            yaxis_title=""
        )

        st.plotly_chart(
            style_chart(fig, 350),
            use_container_width=True
        )

    st.divider()

    st.subheader("Business Highlights")

    if not category_data.empty and not department_data.empty:

        best_sales = category_data.loc[
            category_data["Sales"].idxmax()
        ]

        best_profit = category_data.loc[
            category_data["Profit"].idxmax()
        ]

        highest_department_risk = department_data.loc[
            department_data["Late Rate"].idxmax()
        ]

        a, b, c = st.columns(3)

        add_insight_card(
            a,
            "SALES LEADER",
            best_sales["Category Name"],
            f"${best_sales['Sales']:,.0f} in sales"
        )

        add_insight_card(
            b,
            "PROFIT LEADER",
            best_profit["Category Name"],
            f"${best_profit['Profit']:,.0f} recorded profit"
        )

        add_insight_card(
            c,
            "HIGHEST DEPARTMENT RISK",
            highest_department_risk["Department Name"],
            f"{highest_department_risk['Late Rate']:.2f}% late delivery"
        )

    st.divider()

    st.subheader("Geographic Snapshot")

    map_fig, mapped_count = make_map(filtered, 430)

    if map_fig is not None:

        st.plotly_chart(
            map_fig,
            use_container_width=True
        )

        st.caption(
            f"Showing {mapped_count:,} valid coordinate records. "
            "These are customer dataset locations, not actual shipment routes."
        )

    else:
        st.info("No valid customer coordinates are available.")


# =========================================================
# 12. GEOGRAPHIC INTELLIGENCE
# =========================================================

elif st.session_state.active_section == "geography":

    section_heading(
        "02 / GEOGRAPHIC INTELLIGENCE",
        "Global Supply Chain Map",
        "Explore customer locations and compare country-level business performance."
    )

    map_fig, mapped_count = make_map(filtered, 550)

    if map_fig is not None:

        st.plotly_chart(
            map_fig,
            use_container_width=True
        )

        st.caption(
            f"Displaying {mapped_count:,} valid coordinate records."
        )

    else:
        st.warning(
            "No valid latitude and longitude records are available."
        )

    st.divider()

    st.subheader("Geographic Performance")

    country_data = filtered.groupby(
        "Customer Country",
        dropna=False
    ).agg(
        Records=("Order Id", "size"),
        Sales=("Sales", "sum"),
        Late_Records=(
            "Delivery Status",
            lambda x: x.eq("Late delivery").sum()
        )
    ).reset_index()

    country_data["Late Rate"] = np.where(
        country_data["Records"] > 0,
        country_data["Late_Records"] /
        country_data["Records"] * 100,
        0
    )

    country_data = country_data.sort_values(
        "Records",
        ascending=False
    )

    left, right = st.columns([1.1, 1])

    with left:

        fig = px.bar(
            country_data.head(12).sort_values("Records"),
            x="Records",
            y="Customer Country",
            orientation="h",
            title="Top Countries by Number of Records",
            text_auto=True,
            color_discrete_sequence=[BLUE]
        )

        st.plotly_chart(
            style_chart(fig, 440),
            use_container_width=True
        )

    with right:

        st.markdown("#### Country Summary")

        st.dataframe(
            country_data.head(15).style.format({
                "Sales": "${:,.0f}",
                "Late Rate": "{:.1f}%"
            }),
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# 13. DELIVERY AND RISK
# =========================================================

elif st.session_state.active_section == "delivery":

    section_heading(
        "03 / DELIVERY & RISK",
        "Delivery Performance Centre",
        "Monitor delivery status, shipping-mode performance and department-level exposure."
    )

    delivery_late_rate = late_rate(
        filtered["Delivery Status"]
    )

    delivery_health = max(
        0,
        100 - delivery_late_rate
    )

    d1, d2, d3 = st.columns(3)

    d1.metric(
        "Late Delivery Rate",
        f"{delivery_late_rate:.2f}%"
    )

    d2.metric(
        "Delivery Health Indicator",
        f"{delivery_health:.1f}/100"
    )

    d3.metric(
        "Shipping Modes",
        f"{filtered['Shipping Mode'].nunique()}"
    )

    st.caption(
        "Delivery Health Indicator = 100 minus observed late-delivery rate. "
        "It is not a validated prediction."
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        status_data = (
            filtered["Delivery Status"]
            .value_counts()
            .reset_index()
        )

        status_data.columns = [
            "Delivery Status",
            "Records"
        ]

        fig = px.pie(
            status_data,
            names="Delivery Status",
            values="Records",
            hole=.58,
            title="Delivery Status Distribution",
            color_discrete_sequence=CHART_COLORS
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            insidetextfont=dict(color="#172B3A")
        )

        st.plotly_chart(
            style_chart(fig, 370),
            use_container_width=True
        )

    with right:

        fig = px.bar(
            shipping_data.sort_values("Late Rate"),
            x="Shipping Mode",
            y="Late Rate",
            title="Late Delivery by Shipping Mode",
            text_auto=".1f",
            color_discrete_sequence=[CORAL]
        )

        fig.update_layout(
            yaxis_title="Late Delivery (%)",
            xaxis_title=""
        )

        st.plotly_chart(
            style_chart(fig, 370),
            use_container_width=True
        )

    st.divider()

    st.subheader("Department Risk Analysis")

    fig = px.bar(
        department_data.sort_values("Late Rate"),
        x="Late Rate",
        y="Department Name",
        orientation="h",
        text_auto=".1f",
        title="Department-wise Late Delivery Rate",
        color_discrete_sequence=[GOLD]
    )

    fig.update_layout(
        xaxis_title="Late Delivery (%)",
        yaxis_title=""
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True
    )

    st.subheader("Department Performance")

    st.dataframe(
        department_data.sort_values(
            "Late Rate",
            ascending=False
        ).style.format({
            "Sales": "${:,.0f}",
            "Late Rate": "{:.2f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Delivery Risk Watchlist")

    st.dataframe(
        risk_data.style.format({
            "Sales": "${:,.0f}",
            "Late Rate": "{:.2f}%"
        }).background_gradient(
            subset=["Late Rate"],
            cmap="YlOrRd"
        ),
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 14. DECISION INTELLIGENCE
# =========================================================

elif st.session_state.active_section == "decisions":

    section_heading(
        "04 / DECISION INTELLIGENCE",
        "Campaign Decision Intelligence",
        "Translate observed business performance into clear, explainable business recommendations."
    )

    st.subheader("Product Profitability Matrix")

    fig = px.scatter(
        category_data,
        x="Sales",
        y="Profit",
        size="Quantity",
        color="Profit Margin",
        hover_name="Category Name",
        color_continuous_scale=[
            "#D58A7D",
            "#D5B46C",
            "#6F9D83"
        ],
        title="Sales vs Recorded Profitability",
        size_max=42
    )

    fig.update_layout(
        xaxis_title="Sales ($)",
        yaxis_title="Recorded Profit ($)",
        coloraxis_colorbar=dict(
            title="Profit Margin (%)"
        )
    )

    fig.update_traces(
        marker=dict(
            line=dict(color="#FFFFFF", width=1),
            opacity=.85
        )
    )

    st.plotly_chart(
        style_chart(fig, 470),
        use_container_width=True
    )

    st.caption(
        "Bubble size represents item quantity. Profit margin uses "
        "the row-summed recorded profit measure."
    )

    st.divider()

    st.subheader("Intelligent Campaign Recommendations")

    recommendation = category_data.merge(
        risk_data[["Category Name", "Late Rate"]],
        on="Category Name",
        how="left"
    )

    recommendation["Late Rate"] = (
        recommendation["Late Rate"].fillna(0)
    )

    def decision_engine(row):

        margin = row["Profit Margin"]
        late = row["Late Rate"]

        if late >= 55 and margin >= 10:

            return pd.Series([
                "PROMOTE WITH CAUTION",
                "Strong margin, but observed delivery risk is high."
            ])

        if late >= 55:

            return pd.Series([
                "REVIEW OPERATIONS",
                "High observed delivery risk needs attention."
            ])

        if late < 40 and margin >= 15:

            return pd.Series([
                "PROMOTION CANDIDATE",
                "Good margin and lower observed delivery risk."
            ])

        return pd.Series([
            "MONITOR",
            "Continue monitoring category performance."
        ])

    recommendation[
        ["Decision", "Explanation"]
    ] = recommendation.apply(
        decision_engine,
        axis=1
    )

    st.dataframe(
        recommendation[
            [
                "Category Name",
                "Sales",
                "Profit",
                "Profit Margin",
                "Late Rate",
                "Decision",
                "Explanation"
            ]
        ].sort_values(
            "Late Rate",
            ascending=False
        ).style.format({
            "Sales": "${:,.0f}",
            "Profit": "${:,.0f}",
            "Profit Margin": "{:.2f}%",
            "Late Rate": "{:.2f}%"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Recommendations are rule-based decision-support suggestions "
        "using observed dataset values; they are not ML predictions."
    )

    st.divider()

    st.subheader("Automated Business Insights")

    if not category_data.empty and not risk_data.empty:

        best_sales = category_data.loc[
            category_data["Sales"].idxmax()
        ]

        best_profit = category_data.loc[
            category_data["Profit"].idxmax()
        ]

        highest_category_risk = risk_data.iloc[0]

        a, b, c = st.columns(3)

        add_insight_card(
            a,
            "SALES LEADER",
            best_sales["Category Name"],
            f"${best_sales['Sales']:,.0f} in sales"
        )

        add_insight_card(
            b,
            "PROFIT LEADER",
            best_profit["Category Name"],
            f"${best_profit['Profit']:,.0f} recorded profit"
        )

        add_insight_card(
            c,
            "HIGHEST CATEGORY RISK",
            highest_category_risk["Category Name"],
            f"{highest_category_risk['Late Rate']:.2f}% late delivery"
        )

    st.divider()

    st.subheader("Export Intelligence Report")

    report = recommendation.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="⬇ Download CampaignGuard Report",
        data=report,
        file_name="CampaignGuard_Report.csv",
        mime="text/csv"
    )


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

render_html("""
<div style="text-align:center; padding:20px 8px 8px 8px;">

    <div style="
        font-size:23px;
        font-weight:800;
        color:#173B59;
    ">
        🛡️ CampaignGuard
    </div>

    <div style="
        font-size:11px;
        font-weight:700;
        letter-spacing:1px;
        color:#607586;
        margin-top:6px;
    ">
        PLAYWELL TECHNOLOGY | CASEQUEST
    </div>

    <div style="
        font-size:12px;
        color:#718595;
        margin-top:9px;
    ">
        Turning Supply Chain Data into Actionable Intelligence.
    </div>

</div>
""")
