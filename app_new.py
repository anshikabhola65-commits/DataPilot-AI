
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
# 2. COLOURS
# ==========================================

BG = "#111318"
CARD = "#1B1E27"
CARD2 = "#222631"
PURPLE = "#A78BFA"
BLUE = "#60A5FA"
MINT = "#5EEAD4"
PINK = "#F9A8D4"
CORAL = "#FB923C"

PALETTE = [
    PURPLE, BLUE, MINT, PINK, CORAL,
    "#FDE68A", "#818CF8", "#34D399"
]


# ==========================================
# 3. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #111318;
    color: #F4F4F5;
}

.block-container {
    padding-top: 2rem;
    max-width: 1550px;
}

[data-testid="stSidebar"] {
    background: #191C24;
    border-right: 1px solid #292D38;
}

[data-testid="stSidebar"] * {
    color: #E5E7EB;
}

h1, h2, h3, h4 {
    color: #F4F4F5 !important;
}

p, label {
    color: #A1A1AA;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #FFFFFF;
}

.brand span {
    color: #A78BFA;
}

.subtitle {
    color: #9297A5;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 19px;
    font-weight: 700;
    color: #F4F4F5;
    margin-bottom: 14px;
}

.metric-card {
    background: linear-gradient(135deg, #242735, #1B1E27);
    border: 1px solid #303444;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    font-size: 12px;
    color: #A1A1AA;
}

.metric-value {
    font-size: 29px;
    font-weight: 800;
    margin-top: 12px;
    color: #FFFFFF;
}

.metric-note {
    font-size: 11px;
    color: #858B9A;
    margin-top: 5px;
}

.panel {
    background: #1B1E27;
    border: 1px solid #303444;
    border-radius: 15px;
    padding: 18px;
}

.insight-card {
    background: #202431;
    border: 1px solid #34394A;
    border-left: 4px solid #A78BFA;
    border-radius: 10px;
    padding: 16px;
    margin-bottom: 12px;
}

.insight-title {
    color: #FFFFFF;
    font-weight: 700;
    font-size: 14px;
}

.insight-text {
    color: #A1A1AA;
    font-size: 12px;
    margin-top: 5px;
}

.stButton button {
    background: #8B5CF6;
    color: white;
    border: none;
    border-radius: 9px;
}

.stButton button:hover {
    background: #7C3AED;
    color: white;
}

.stDownloadButton button {
    background: #34394A;
    color: white;
    border: 1px solid #444B60;
    border-radius: 9px;
}

div[data-testid="stFileUploader"] {
    background: #1B1E27;
    border: 1px dashed #65558C;
    border-radius: 12px;
    padding: 12px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #303444;
    border-radius: 10px;
}

.stSelectbox label, .stMultiSelect label {
    color: #C4B5FD !important;
}

hr {
    border-color: #303444;
}

.footer {
    color: #777E8D;
    text-align: center;
    font-size: 11px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. SIDEBAR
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
# 5. HEADER
# ==========================================

st.markdown(
    '<div style="color:#A78BFA;font-size:11px;'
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
# 6. DATA UPLOAD
# ==========================================

with st.expander("＋ Upload your dataset"):

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel",
        type=["csv", "xlsx"]
    )


# ==========================================
# 7. DATA PROCESSING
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
# 8. PLOTLY DARK THEME
# ==========================================

def style_chart(fig, height=350):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            color="#D4D4D8",
            family="DM Sans"
        ),
        margin=dict(l=25, r=25, t=35, b=25),
        height=height,
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor="#303444",
        zerolinecolor="#303444"
    )

    fig.update_yaxes(
        gridcolor="#303444",
        zerolinecolor="#303444"
    )

    return fig


# ==========================================
# 9. DASHBOARD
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
            ("Total Records", f"{len(df):,}", PURPLE),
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
                    color_continuous_scale=[
                        "#312E81",
                        "#8B5CF6",
                        "#60A5FA",
                        "#5EEAD4"
                    ]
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
                        color=MINT,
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
                    color_discrete_sequence=[CORAL]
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
# 10. DATA SOURCES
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
# 11. ADVANCED ANALYTICS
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
                color_continuous_scale="Purples",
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
                color_continuous_scale="Teal"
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
                color_discrete_sequence=[PURPLE]
            )

            style_chart(fig)

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# ==========================================
# 12. AI INSIGHTS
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
# 13. REPORTS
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
# 14. SETTINGS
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
# 15. FOOTER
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
