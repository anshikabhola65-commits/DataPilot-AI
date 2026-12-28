
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.analysis import analyse_dataset


# ==========================================
# 1. PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="DataPilot AI",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# 2. THEME SELECTOR
# ==========================================

theme_name = st.sidebar.selectbox(
    "🎨 Choose Theme",
    ["Dark Orange", "Soft Sage Green"],
    key="app_theme"
)


# ==========================================
# 3. COLOURS
# ==========================================

if theme_name == "Dark Orange":

    BG = "#111318"
    SIDEBAR = "#211C1A"
    CARD = "#1B1E27"
    CARD2 = "#252321"

    TEXT = "#F4F4F5"
    MUTED = "#A1A1AA"
    BORDER = "#39332F"
    GRID = "#303444"

    ORANGE = "#C66A32"
    PEACH = "#E8A477"
    BLUE = "#60A5FA"
    MINT = "#5EEAD4"
    PINK = "#F9A8D4"
    PURPLE = "#A78BFA"

    CHART_SCALE = [
        "#493023",
        "#A95327",
        "#D97736",
        "#E8A477"
    ]

    PALETTE = [
        ORANGE, PEACH, PURPLE, BLUE,
        MINT, PINK, "#E9B872", "#A65D3B"
    ]

    PLOT_TEMPLATE = "plotly_dark"

    HOVER = "#A95327"


else:

    BG = "#F3F7F1"
    SIDEBAR = "#E5EEE2"
    CARD = "#FFFFFF"
    CARD2 = "#EDF3E9"

    TEXT = "#26352A"
    MUTED = "#647568"
    BORDER = "#D5E2D2"
    GRID = "#E1EAE0"

    ORANGE = "#719875"
    PEACH = "#B5CDAF"
    BLUE = "#7BA7B8"
    MINT = "#91B9A0"
    PINK = "#D99BA5"
    PURPLE = "#A99BC9"

    CHART_SCALE = [
        "#E5EEE2",
        "#B5CDAF",
        "#719875",
        "#426B4A"
    ]

    PALETTE = [
        ORANGE, PEACH, PURPLE, BLUE,
        MINT, PINK, "#D8B77B", "#A4BCA0"
    ]

    PLOT_TEMPLATE = "plotly_white"

    HOVER = "#587D5D"


#
# ==========================================
# 4. CUSTOM DESIGN
# ==========================================

css = """
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* MAIN BACKGROUND */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: __BG__ !important;
    color: __TEXT__ !important;
}

[data-testid="stHeader"] {
    background-color: __BG__ !important;
}

/* MAIN CONTENT */

.block-container {
    background-color: __BG__ !important;
    padding-top: 2rem;
    max-width: 1550px;
}

/* SIDEBAR */

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div,
[data-testid="stSidebarContent"] {
    background-color: __SIDEBAR__ !important;
    border-right: 1px solid __BORDER__;
}

[data-testid="stSidebar"] * {
    color: __TEXT__;
}

/* HEADINGS AND TEXT */

h1, h2, h3, h4, h5 {
    color: __TEXT__ !important;
}

p, label, span {
    color: inherit;
}

/* BRAND */

.brand {
    font-size: 25px;
    font-weight: 800;
    color: __TEXT__;
}

.brand span {
    color: __ACCENT__;
}

.subtitle {
    color: __MUTED__;
    font-size: 14px;
    margin-bottom: 25px;
}

/* METRIC CARDS */

.metric-card {
    background: __CARD__ !important;
    border: 1px solid __BORDER__;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    font-size: 12px;
    color: __MUTED__ !important;
}

.metric-value {
    font-size: 29px;
    font-weight: 800;
    margin-top: 12px;
    color: __ACCENT__ !important;
}

.metric-note {
    font-size: 11px;
    color: __MUTED__ !important;
    margin-top: 5px;
}

/* INSIGHT CARDS */

.insight-card {
    background: __CARD2__ !important;
    border: 1px solid __BORDER__;
    border-left: 4px solid __ACCENT__;
    border-radius: 10px;
    padding: 16px;
    margin-bottom: 12px;
}

.insight-title {
    color: __TEXT__ !important;
    font-weight: 700;
    font-size: 14px;
}

.insight-text {
    color: __MUTED__ !important;
    font-size: 12px;
    margin-top: 5px;
}

/* BUTTONS */

.stButton button {
    background: __ACCENT__ !important;
    color: white !important;
    border: none;
    border-radius: 9px;
}

.stButton button:hover {
    background: __HOVER__ !important;
}

/* INPUT FIELDS */

.stSelectbox div[data-baseweb="select"] > div,
.stMultiSelect div[data-baseweb="select"] > div,
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: __CARD__ !important;
    color: __TEXT__ !important;
    border-color: __BORDER__ !important;
}

/* EXPANDER */

[data-testid="stExpander"] {
    background: __CARD__ !important;
    border: 1px solid __BORDER__ !important;
    border-radius: 12px;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: __CARD__ !important;
    border: 1px dashed __ACCENT__ !important;
    border-radius: 12px;
    padding: 12px;
}

/* DATA TABLE */

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    background: __CARD__ !important;
    border: 1px solid __BORDER__;
    border-radius: 10px;
}

/* DOWNLOAD BUTTON */

.stDownloadButton button {
    background: __CARD2__ !important;
    color: __TEXT__ !important;
    border: 1px solid __BORDER__ !important;
    border-radius: 9px;
}

/* DIVIDERS */

hr {
    border-color: __BORDER__ !important;
}

/* FOOTER */

.footer {
    color: __MUTED__;
    text-align: center;
    font-size: 11px;
    padding: 20px;
}

</style>
"""

replacements = {
    "__BG__": BG,
    "__SIDEBAR__": SIDEBAR,
    "__CARD__": CARD,
    "__CARD2__": CARD2,
    "__TEXT__": TEXT,
    "__MUTED__": MUTED,
    "__BORDER__": BORDER,
    "__ACCENT__": ORANGE,
    "__HOVER__": HOVER
}

for old, new in replacements.items():
    css = css.replace(old, new)

st.markdown(css, unsafe_allow_html=True)


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">DataPilot <span>AI</span></div>',
        unsafe_allow_html=True
    )

    st.caption("INTELLIGENT ANALYTICS WORKSPACE")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "📊 Dashboard",
            "📁 Data Sources",
            "📈 Analytics",
            "✨ AI Insights",
            "📄 Reports",
            "⚙️ Settings"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("WORKSPACE STATUS")
    st.success("● Ready")

    st.caption("DataPilot AI · Version 3.0")


# ==========================================
# 6. HEADER
# ==========================================

st.markdown(
    f'<div style="color:{ORANGE};font-size:11px;'
    'letter-spacing:2px;font-weight:700;">'
    'DATA INTELLIGENCE PLATFORM</div>',
    unsafe_allow_html=True
)

st.title("DataPilot AI")

st.markdown(
    '<div class="subtitle">'
    'Explore your data through intelligent visual analytics.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 7. DATA UPLOAD
# ==========================================

with st.expander("＋ Upload your dataset"):

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel",
        type=["csv", "xlsx"]
    )


# ==========================================
# 8. DATA PROCESSING
# ==========================================

df = None
results = None

if uploaded_file:

    try:

        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        results = analyse_dataset(df)

        st.success(
            f"Connected: {uploaded_file.name}"
        )

    except Exception as e:

        st.error(f"Error reading dataset: {e}")


# ==========================================
# 9. CHART STYLING
# ==========================================

def style_chart(fig, height=350):

    fig.update_layout(
        template=PLOT_TEMPLATE,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            color=TEXT,
            family="DM Sans"
        ),
        margin=dict(l=25, r=25, t=35, b=25),
        height=height,
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor=GRID,
        zerolinecolor=GRID
    )

    fig.update_yaxes(
        gridcolor=GRID,
        zerolinecolor=GRID
    )

    return fig


# ==========================================
# 10. DASHBOARD
# ==========================================

if page == "📊 Dashboard":

    st.markdown("## Dashboard Overview")

    if df is None:

        st.info(
            "Upload a dataset to generate your analytics dashboard."
        )

        st.markdown(
            """
            <div class="insight-card">
                <div class="insight-title">
                    Welcome to your analytics workspace
                </div>
                <div class="insight-text">
                    Upload your data to explore metrics, trends,
                    distributions and category comparisons.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        numeric = results["numeric_columns"]
        categorical = results["categorical_columns"]

        # KPI CARDS

        st.markdown("### Key Metrics")

        cols = st.columns(4)

        metrics = [
            ("Total Records", f"{len(df):,}", ORANGE),
            ("Total Columns", f"{len(df.columns):,}", BLUE),
            ("Missing Values", f"{df.isnull().sum().sum():,}", PINK),
            ("Duplicate Rows", f"{df.duplicated().sum():,}", MINT)
        ]

        for col, (label, value, colour) in zip(cols, metrics):

            col.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{label}</div>
                    <div class="metric-value"
                    style="color:{colour};">{value}</div>
                    <div class="metric-note">Dataset metric</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.write("")

        # CHARTS

        st.markdown("### Visual Analytics")

        left, right = st.columns(2)

        with left:

            st.markdown("#### Bar Chart")

            if categorical and numeric:

                cat = st.selectbox(
                    "Category column",
                    categorical,
                    key="bar_cat"
                )

                val = st.selectbox(
                    "Numerical column",
                    numeric,
                    key="bar_num"
                )

                limit = st.slider(
                    "Number of categories",
                    3, 20, 10,
                    key="bar_limit"
                )

                grouped = (
                    df.groupby(cat, dropna=False)[val]
                    .mean()
                    .reset_index()
                    .sort_values(val, ascending=False)
                    .head(limit)
                )

                grouped[cat] = grouped[cat].fillna("Missing").astype(str)

                fig = px.bar(
                    grouped,
                    x=cat,
                    y=val,
                    color=val,
                    color_continuous_scale=CHART_SCALE
                )

                style_chart(fig)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.info(
                    "A categorical and a numerical column "
                    "are required for this chart."
                )

        with right:

            st.markdown("#### Donut Chart")

            if categorical:

                cat2 = st.selectbox(
                    "Select category",
                    categorical,
                    key="donut_cat"
                )

                counts = (
                    df[cat2]
                    .fillna("Missing")
                    .astype(str)
                    .value_counts()
                    .head(8)
                    .reset_index()
                )

                counts.columns = ["Category", "Count"]

                fig = px.pie(
                    counts,
                    names="Category",
                    values="Count",
                    hole=0.62,
                    color_discrete_sequence=PALETTE
                )

                style_chart(fig)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.info("No categorical columns found.")

        # LINE AND HISTOGRAM

        left2, right2 = st.columns(2)

        with left2:

            st.markdown("#### Line Graph")

            if numeric:

                line_col = st.selectbox(
                    "Select metric",
                    numeric,
                    key="line_col"
                )

                line_data = df[line_col].dropna().reset_index(drop=True)

                fig = px.line(
                    x=range(len(line_data)),
                    y=line_data,
                    labels={
                        "x": "Record",
                        "y": line_col
                    }
                )

                fig.update_traces(
                    line=dict(
                        color=ORANGE,
                        width=3
                    )
                )

                style_chart(fig)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.info("No numerical columns found.")

        with right2:

            st.markdown("#### Data Distribution")

            if numeric:

                hist_col = st.selectbox(
                    "Select column",
                    numeric,
                    key="hist_col"
                )

                fig = px.histogram(
                    df,
                    x=hist_col,
                    nbins=25,
                    color_discrete_sequence=[PEACH]
                )

                style_chart(fig)

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.info("No numerical columns found.")

        # DATA TABLE

        st.divider()

        st.markdown("### Dataset Preview")

        st.dataframe(
            df.head(15),
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 11. DATA SOURCES
# ==========================================

elif page == "📁 Data Sources":

    st.header("Data Sources")

    if df is None:

        st.info("Upload a dataset first.")

    else:

        st.write("Dataset information")

        info = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values,
            "Non-Null": df.notnull().sum().values,
            "Missing": df.isnull().sum().values
        })

        st.dataframe(
            info,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Full Dataset")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# 12. ADVANCED ANALYTICS
# ==========================================

elif page == "📈 Analytics":

    st.header("Advanced Analytics")

    if df is None:

        st.info("Upload a dataset first.")

    else:

        numeric = results["numeric_columns"]
        categorical = results["categorical_columns"]

        if len(numeric) >= 2:

            st.markdown("### Correlation Heatmap")

            correlation = df[numeric].corr()

            fig = px.imshow(
                correlation,
                text_auto=".2f",
                color_continuous_scale=CHART_SCALE,
                aspect="auto",
                zmin=-1,
                zmax=1
            )

            style_chart(fig, 450)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if categorical and numeric:

            st.markdown("### Category Comparison")

            selected_cat = st.selectbox(
                "Category",
                categorical,
                key="advanced_cat"
            )

            selected_num = st.selectbox(
                "Metric",
                numeric,
                key="advanced_num"
            )

            grouped = (
                df.groupby(selected_cat, dropna=False)[selected_num]
                .mean()
                .reset_index()
                .sort_values(selected_num, ascending=False)
                .head(15)
            )

            grouped[selected_cat] = (
                grouped[selected_cat]
                .fillna("Missing")
                .astype(str)
            )

            fig = px.bar(
                grouped,
                x=selected_num,
                y=selected_cat,
                orientation="h",
                color=selected_num,
                color_continuous_scale=CHART_SCALE
            )

            fig.update_layout(
                yaxis=dict(autorange="reversed")
            )

            style_chart(fig, 450)

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if numeric:

            st.markdown("### Statistical Distribution")

            selected = st.selectbox(
                "Numerical column",
                numeric,
                key="distribution"
            )

            fig = px.box(
                df,
                y=selected,
                color_discrete_sequence=[ORANGE]
            )

            style_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# ==========================================
# 13. AI INSIGHTS
# ==========================================

elif page == "✨ AI Insights":

    st.header("AI Insights")

    if df is None:

        st.info("Upload a dataset to explore insights.")

    else:

        missing = int(df.isnull().sum().sum())
        duplicates = int(df.duplicated().sum())

        if missing == 0:

            st.success("No missing values detected.")

        else:

            st.warning(
                f"{missing:,} missing values found."
            )

        if duplicates == 0:

            st.success("No duplicate rows detected.")

        else:

            st.warning(
                f"{duplicates:,} duplicate rows found."
            )

        st.markdown("### Numerical Summary")

        if results["statistics"] is not None:

            st.dataframe(
                results["statistics"],
                use_container_width=True
            )

        st.caption(
            "These are statistical findings. "
            "A connected AI model can be added for conversational "
            "analysis and generated recommendations."
        )


# ==========================================
# 14. REPORTS
# ==========================================

elif page == "📄 Reports":

    st.header("Reports & Downloads")

    if df is None:

        st.info("Upload a dataset first.")

    else:

        st.markdown("### Statistical Report")

        if not results["statistics"].empty:

            st.dataframe(
                results["statistics"],
                use_container_width=True
            )

            st.download_button(
                "Download Statistical Report",
                results["statistics"].to_csv().encode("utf-8"),
                "DataPilot_Statistical_Report.csv",
                "text/csv"
            )

        st.markdown("### Export Dataset")

        st.download_button(
            "Download Dataset",
            df.to_csv(index=False).encode("utf-8"),
            "DataPilot_Dataset.csv",
            "text/csv"
        )


# ==========================================
# 15. SETTINGS
# ==========================================

elif page == "⚙️ Settings":

    st.header("Settings")

    st.markdown("### About DataPilot AI")

    st.write("Intelligent Data Analytics Platform")

    st.markdown("### Technology Stack")

    st.write("""
    - Python
    - Pandas
    - NumPy
    - Plotly
    - Streamlit
    """)

    st.info("DataPilot AI · Version 3.0")


# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div class="footer">
        DataPilot AI | Intelligent Data Analytics Platform
        <br><br>
        Built with Python · Pandas · NumPy · Plotly · Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
