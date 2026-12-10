
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import base64

from pathlib import Path


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Smart Agriculture AI Dashboard",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "sensor_data.csv"
MODEL_PATH = BASE_DIR / "models" / "irrigation_model.pkl"

BANNER_PATH = Path(__file__).resolve().parent / "agriculture_banner.png"


# =====================================================
# LOAD DATA AND MODEL
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    df = load_data()
    model = load_model()

except FileNotFoundError as e:
    st.error(f"Required project file not found: {e}")
    st.stop()

except Exception as e:
    st.error(f"Error loading project: {e}")
    st.stop()


# =====================================================
# BACKGROUND IMAGE WITH GRADIENT FADE
# =====================================================

def set_background():

    if BANNER_PATH.exists():

        with open(BANNER_PATH, "rb") as image_file:
            image_base64 = base64.b64encode(
                image_file.read()
            ).decode()

        st.markdown(
            f"""
            <style>

            .stApp {{

                background-color: #f3f8f1;

                background-image:

                    linear-gradient(
                        to bottom,

                        rgba(243, 248, 241, 0.20) 0%,
                        rgba(243, 248, 241, 0.45) 30%,
                        rgba(243, 248, 241, 0.75) 55%,
                        rgba(243, 248, 241, 0.94) 80%,
                        #f3f8f1 100%

                    ),

                    url("data:image/png;base64,{image_base64}");

                background-repeat: no-repeat;

                background-position: top center;

                background-size: 100% 600px, 100% 600px;

            }}

            </style>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            """
            <style>
            .stApp {
                background-color: #f3f8f1;
            }
            </style>
            """,
            unsafe_allow_html=True
        )


set_background()


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(
    """
    <style>

    /* Main application */

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Sidebar */

    [data-testid="stSidebar"] {
        background-color: #173f2a;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    /* Headings */

    h1, h2, h3 {
        color: #174d2b;
        font-weight: 700;
    }

    /* Paragraphs */

    p {
        color: #334b38;
    }

    /* Metric cards */

    [data-testid="stMetric"] {

        background-color: rgba(255,255,255,0.90);

        border: 1px solid #dcebdc;

        padding: 18px;

        border-radius: 15px;

        box-shadow: 0 4px 12px rgba(30,70,35,0.07);

    }

    /* Cards */

    .agri-card {

        background: rgba(255,255,255,0.92);

        padding: 22px;

        border-radius: 18px;

        border: 1px solid #dcebdc;

        box-shadow: 0 5px 15px rgba(30,70,35,0.07);

        margin-bottom: 15px;

    }

    .agri-card h3 {
        color: #1b6033;
    }

    /* Prediction box */

    .prediction-box {

        padding: 25px;

        border-radius: 18px;

        text-align: center;

        font-size: 22px;

        font-weight: bold;

        margin-top: 15px;

    }

    .needed {
        background-color: #ffe5df;
        color: #b83220;
        border: 2px solid #f3b5a9;
    }

    .not-needed {
        background-color: #dff4e3;
        color: #176b32;
        border: 2px solid #a5d9ad;
    }

    /* Section labels */

    .section-label {

        color: #24643a;

        font-size: 14px;

        font-weight: 700;

        letter-spacing: 1px;

        text-transform: uppercase;

    }

    /* Hide Streamlit footer */

    footer {
        visibility: hidden;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.title("🌱 Smart Agriculture")

st.sidebar.markdown(
    """
    ### AI Powered Farming

    Smart monitoring and intelligent irrigation prediction.
    """
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analytics",
        "Dataset",
        "About Project"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    **Project Technologies**

    - Python
    - Machine Learning
    - Random Forest
    - Streamlit
    - Plotly
    - IoT Simulation
    """
)

st.sidebar.markdown("---")

st.sidebar.caption("Smart Agriculture Project | 2026")


# =====================================================
# COMMON DATA
# =====================================================

total_records = len(df)

average_temperature = df["temperature"].mean()

average_humidity = df["humidity"].mean()

average_soil = df["soil_moisture"].mean()

irrigation_count = int(
    (df["irrigation_needed"] == 1).sum()
)

normal_count = int(
    (df["irrigation_needed"] == 0).sum()
)

irrigation_percentage = (
    irrigation_count / total_records * 100
    if total_records > 0 else 0
)


# =====================================================
# DASHBOARD PAGE
# =====================================================

if page == "Dashboard":

    st.title("🌿 Smart Agriculture Dashboard")

    st.markdown(
        "### Intelligent Irrigation Monitoring & Prediction System"
    )

    st.write(
        "Monitor environmental conditions and predict "
        "whether crops require irrigation."
    )

    st.write("")

    # -------------------------------------------------
    # SENSOR INPUTS
    # -------------------------------------------------

    st.markdown("## 🌡️ Live Sensor Simulation")

    st.caption(
        "Adjust the values below to simulate sensor readings."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        temperature = st.slider(
            "🌡️ Temperature (°C)",
            min_value=10,
            max_value=45,
            value=32
        )

    with col2:

        humidity = st.slider(
            "💧 Humidity (%)",
            min_value=10,
            max_value=100,
            value=45
        )

    with col3:

        soil_moisture = st.slider(
            "🌱 Soil Moisture (%)",
            min_value=0,
            max_value=100,
            value=20
        )

    # -------------------------------------------------
    # MODEL PREDICTION
    # -------------------------------------------------

    input_data = pd.DataFrame(
        {
            "temperature": [temperature],
            "humidity": [humidity],
            "soil_moisture": [soil_moisture]
        }
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    irrigation_probability = probabilities[1] * 100

    normal_probability = probabilities[0] * 100

    st.markdown("---")

    st.markdown("## 🤖 AI Irrigation Prediction")

    if prediction == 1:

        st.markdown(
            """
            <div class="prediction-box needed">
                ⚠️ IRRIGATION NEEDED
                <br>
                <span style="font-size:15px;">
                The model predicts that irrigation is required.
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            """
            <div class="prediction-box not-needed">
                ✅ IRRIGATION NOT NEEDED
                <br>
                <span style="font-size:15px;">
                The model predicts that irrigation is not required.
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    prob_col1, prob_col2 = st.columns(2)

    with prob_col1:

        st.metric(
            "Irrigation Probability",
            f"{irrigation_probability:.2f}%"
        )

        st.progress(
            int(round(irrigation_probability))
        )

    with prob_col2:

        st.metric(
            "No Irrigation Probability",
            f"{normal_probability:.2f}%"
        )

        st.progress(
            int(round(normal_probability))
        )

    # -------------------------------------------------
    # SENSOR METRICS
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 📊 Farm Environmental Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "🌡️ Temperature",
        f"{average_temperature:.1f} °C"
    )

    c2.metric(
        "💧 Humidity",
        f"{average_humidity:.1f}%"
    )

    c3.metric(
        "🌱 Soil Moisture",
        f"{average_soil:.1f}%"
    )

    c4.metric(
        "📡 Total Records",
        f"{total_records:,}"
    )

    # -------------------------------------------------
    # SYSTEM PROCESS
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## ⚙️ How the System Works")

    process1, process2, process3, process4 = st.columns(4)

    with process1:

        st.markdown(
            """
            <div class="agri-card">
                <h3>📡 01</h3>
                <h4>IoT Sensors</h4>
                <p>Collect environmental readings.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with process2:

        st.markdown(
            """
            <div class="agri-card">
                <h3>📁 02</h3>
                <h4>Data Processing</h4>
                <p>Prepare and process sensor data.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with process3:

        st.markdown(
            """
            <div class="agri-card">
                <h3>🤖 03</h3>
                <h4>Machine Learning</h4>
                <p>Predict irrigation requirements.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with process4:

        st.markdown(
            """
            <div class="agri-card">
                <h3>💧 04</h3>
                <h4>Smart Irrigation</h4>
                <p>Support intelligent watering decisions.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # -------------------------------------------------
    # GRAPHS
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 📈 Environmental Sensor Trends")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:

        fig_temp = px.line(
            df,
            y="temperature",
            title="🌡️ Temperature Monitoring",
            labels={
                "temperature": "Temperature (°C)",
                "index": "Record"
            }
        )

        fig_temp.update_traces(
            line=dict(width=2)
        )

        fig_temp.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig_temp,
            use_container_width=True
        )

    with chart_col2:

        fig_soil = px.line(
            df,
            y="soil_moisture",
            title="🌱 Soil Moisture Monitoring",
            labels={
                "soil_moisture": "Soil Moisture (%)",
                "index": "Record"
            }
        )

        fig_soil.update_traces(
            line=dict(width=2)
        )

        fig_soil.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig_soil,
            use_container_width=True
        )

    # -------------------------------------------------
    # PIE CHART
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 💧 Irrigation Distribution")

    pie_data = pd.DataFrame(
        {
            "Status": [
                "Irrigation Needed",
                "No Irrigation Needed"
            ],
            "Records": [
                irrigation_count,
                normal_count
            ]
        }
    )

    fig_pie = px.pie(
        pie_data,
        names="Status",
        values="Records",
        hole=0.55,
        title="Irrigation Requirement Distribution"
    )

    fig_pie.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True
    )

    st.metric(
        "Records Requiring Irrigation",
        f"{irrigation_percentage:.1f}%"
    )


# =====================================================
# ANALYTICS PAGE
# =====================================================

elif page == "Analytics":

    st.title("📊 Agriculture Data Analytics")

    st.write(
        "Explore sensor data patterns and relationships."
    )

    st.markdown("---")

    # -------------------------------------------------
    # STATISTICS
    # -------------------------------------------------

    st.markdown("## 📈 Statistical Summary")

    st.dataframe(
        df[
            [
                "temperature",
                "humidity",
                "soil_moisture"
            ]
        ].describe().round(2),
        use_container_width=True
    )

    # -------------------------------------------------
    # CORRELATION HEATMAP
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 🔥 Correlation Heatmap")

    numeric_df = df.select_dtypes(include=np.number)

    correlation = numeric_df.corr()

    fig_heatmap = px.imshow(
        correlation,
        text_auto=".2f",
        aspect="auto",
        title="Sensor Data Correlation",
        color_continuous_scale="Greens"
    )

    fig_heatmap.update_layout(
        height=500
    )

    st.plotly_chart(
        fig_heatmap,
        use_container_width=True
    )

    # -------------------------------------------------
    # HISTOGRAMS
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 📉 Sensor Data Distributions")

    hist1, hist2 = st.columns(2)

    with hist1:

        fig_humidity = px.histogram(
            df,
            x="humidity",
            nbins=25,
            title="Humidity Distribution",
            labels={
                "humidity": "Humidity (%)"
            }
        )

        fig_humidity.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig_humidity,
            use_container_width=True
        )

    with hist2:

        fig_soil_hist = px.histogram(
            df,
            x="soil_moisture",
            nbins=25,
            title="Soil Moisture Distribution",
            labels={
                "soil_moisture": "Soil Moisture (%)"
            }
        )

        fig_soil_hist.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            fig_soil_hist,
            use_container_width=True
        )

    # -------------------------------------------------
    # SCATTER PLOT
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 🌡️ Temperature vs Soil Moisture")

    fig_scatter = px.scatter(
        df,
        x="temperature",
        y="soil_moisture",
        color="irrigation_needed",
        color_continuous_scale="Greens",
        title="Relationship Between Temperature and Soil Moisture",
        labels={
            "temperature": "Temperature (°C)",
            "soil_moisture": "Soil Moisture (%)",
            "irrigation_needed": "Irrigation Needed"
        }
    )

    fig_scatter.update_layout(
        template="plotly_white",
        height=450
    )

    st.plotly_chart(
        fig_scatter,
        use_container_width=True
    )


# =====================================================
# DATASET PAGE
# =====================================================

elif page == "Dataset":

    st.title("📁 Agriculture Sensor Dataset")

    st.write(
        "Explore the simulated sensor dataset used in this project."
    )

    st.markdown("---")

    # -------------------------------------------------
    # DATASET METRICS
    # -------------------------------------------------

    d1, d2, d3 = st.columns(3)

    d1.metric(
        "Total Records",
        f"{len(df):,}"
    )

    d2.metric(
        "Total Features",
        len(df.columns)
    )

    d3.metric(
        "Missing Values",
        int(df.isnull().sum().sum())
    )

    # -------------------------------------------------
    # DATA TABLE
    # -------------------------------------------------

    st.markdown("## 📋 Sensor Data Records")

    st.dataframe(
        df,
        use_container_width=True,
        height=450
    )

    # -------------------------------------------------
    # DOWNLOAD DATA
    # -------------------------------------------------

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Dataset CSV",
        data=csv_data,
        file_name="smart_agriculture_sensor_data.csv",
        mime="text/csv"
    )

    # -------------------------------------------------
    # IRRIGATION COUNTS
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 💧 Irrigation Class Distribution")

    st.write(
        df["irrigation_needed"].value_counts()
    )


# =====================================================
# ABOUT PROJECT PAGE
# =====================================================

elif page == "About Project":

    st.title("🌱 About Smart Agriculture")

    st.markdown(
        """
        ### AI-Based Smart Irrigation Prediction System

        This project combines IoT concepts, data science,
        and machine learning to support smarter agricultural
        irrigation decisions.

        The system uses environmental sensor readings to
        predict whether irrigation is needed.
        """
    )

    st.markdown("---")

    # -------------------------------------------------
    # PROJECT OBJECTIVES
    # -------------------------------------------------

    st.markdown("## 🎯 Project Objectives")

    st.markdown(
        """
        - Monitor temperature and humidity.
        - Monitor soil moisture.
        - Analyze agricultural sensor data.
        - Predict irrigation requirements.
        - Support efficient water management.
        """
    )

    # -------------------------------------------------
    # TECHNOLOGIES
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 🛠️ Technologies Used")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:

        st.markdown(
            """
            <div class="agri-card">
                <h3>🐍 Python</h3>
                <p>Data processing and machine learning.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tech2:

        st.markdown(
            """
            <div class="agri-card">
                <h3>🤖 Scikit-learn</h3>
                <p>Random Forest prediction model.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tech3:

        st.markdown(
            """
            <div class="agri-card">
                <h3>📊 Streamlit</h3>
                <p>Interactive dashboard development.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    # -------------------------------------------------
    # ARCHITECTURE
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 🏗️ System Architecture")

    st.markdown(
        """
        <div class="agri-card" style="text-align:center;">

            <h3>📡 IoT Sensor Simulation</h3>

            <p>Temperature | Humidity | Soil Moisture</p>

            <h2>⬇️</h2>

            <h3>📁 Data Collection</h3>

            <p>500 Simulated Sensor Records</p>

            <h2>⬇️</h2>

            <h3>⚙️ Data Processing</h3>

            <p>Cleaning | Preparation | Feature Selection</p>

            <h2>⬇️</h2>

            <h3>🤖 Random Forest Model</h3>

            <p>Machine Learning Prediction</p>

            <h2>⬇️</h2>

            <h3>💧 Irrigation Decision</h3>

            <p>Irrigation Needed / Not Needed</p>

            <h2>⬇️</h2>

            <h3>📊 Streamlit Dashboard</h3>

            <p>Monitoring | Analytics | Visualization</p>

        </div>
        """,
        unsafe_allow_html=True
    )

    # -------------------------------------------------
    # IMPORTANT NOTE
    # -------------------------------------------------

    st.markdown("---")

    st.markdown("## 📝 Project Data Note")

    st.info(
        """
        This project currently uses simulated sensor data.

        The irrigation target was generated using a soil
        moisture threshold. Therefore, the model's test
        accuracy should not be interpreted as proof of
        real-world agricultural performance.

        Actual farm sensor data and field testing are
        required for real-world validation.
        """
    )


