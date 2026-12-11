import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
import plotly.graph_objects as go
import base64
import serial

from pathlib import Path
from datetime import datetime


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
# ARDUINO SERIAL CONNECTION
# =====================================================

@st.cache_resource
def get_serial_connection():
    return serial.serial_for_url(
        "rfc2217://localhost:4000",
        baudrate=9600,
        timeout=1
    )


def read_sensor_data():
    """Read one valid CSV sensor line from the Wokwi serial bridge."""
    ser = get_serial_connection()

    # Read a few lines to skip headers or incomplete lines.
    for _ in range(5):
        line = ser.readline().decode(
            "utf-8",
            errors="ignore"
        ).strip()

        if not line or line.lower().startswith("temperature"):
            continue

        values = line.split(",")

        if len(values) != 3:
            continue

        try:
            temperature, humidity, soil_moisture = map(float, values)

            if not (
                0 <= humidity <= 100
                and 0 <= soil_moisture <= 100
                and -20 <= temperature <= 80
            ):
                continue

            return {
                "temperature": temperature,
                "humidity": humidity,
                "soil_moisture": soil_moisture,
                "time": datetime.now().strftime("%H:%M:%S")
            }

        except ValueError:
            continue

    return None


# =====================================================
# PREDICTION FUNCTION
# =====================================================

def get_prediction_details(temperature, humidity, soil_moisture):
    input_data = pd.DataFrame({
        "temperature": [temperature],
        "humidity": [humidity],
        "soil_moisture": [soil_moisture]
    })

    prediction = int(model.predict(input_data)[0])
    probabilities = model.predict_proba(input_data)[0]

    irrigation_probability = float(probabilities[1] * 100)
    normal_probability = float(probabilities[0] * 100)

    return prediction, irrigation_probability, normal_probability


def show_prediction(temperature, humidity, soil_moisture):
    prediction, irrigation_probability, normal_probability = (
        get_prediction_details(
            temperature,
            humidity,
            soil_moisture
        )
    )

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

    prob_col1, prob_col2 = st.columns(2)

    with prob_col1:
        st.metric(
            "Irrigation Probability",
            f"{irrigation_probability:.2f}%"
        )
        st.progress(int(round(irrigation_probability)))

    with prob_col2:
        st.metric(
            "No Irrigation Probability",
            f"{normal_probability:.2f}%"
        )
        st.progress(int(round(normal_probability)))


# =====================================================
# LIVE SENSOR MONITORING + HISTORY
# =====================================================

@st.fragment(run_every="2s")
def live_sensor_monitor():
    st.markdown("## 📡 Live Arduino Sensor Monitoring")
    st.caption(
        "Real-time readings from the Wokwi Arduino simulator."
    )

    if "sensor_history" not in st.session_state:
        st.session_state.sensor_history = []

    try:
        new_reading = read_sensor_data()

        if new_reading is not None:
            prediction, irrigation_probability, normal_probability = (
                get_prediction_details(
                    new_reading["temperature"],
                    new_reading["humidity"],
                    new_reading["soil_moisture"]
                )
            )

            new_reading["irrigation_status"] = (
                "IRRIGATION NEEDED" if prediction == 1
                else "NOT NEEDED"
            )
            new_reading["irrigation_probability"] = irrigation_probability

            st.session_state.latest_sensor = new_reading
            st.session_state.sensor_history.append(new_reading)

            # Keep the latest 100 readings in this Streamlit session.
            st.session_state.sensor_history = (
                st.session_state.sensor_history[-100:]
            )

    except Exception as e:
        st.error(
            "Cannot connect to Arduino simulator. "
            "Please start the Wokwi simulator."
        )
        st.caption(f"Connection details: {e}")

    latest = st.session_state.get("latest_sensor")

    if latest is None:
        st.warning(
            "Waiting for sensor readings. "
            "Please start Wokwi and check the Serial Monitor."
        )
        return

    st.success(
        f"Sensor connection active | Last reading: {latest['time']}"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "🌡️ Temperature",
        f"{latest['temperature']:.1f} °C"
    )
    c2.metric(
        "💧 Humidity",
        f"{latest['humidity']:.1f}%"
    )
    c3.metric(
        "🌱 Soil Moisture",
        f"{latest['soil_moisture']:.1f}%"
    )

    st.markdown("---")
    st.markdown("### 🤖 Live AI Irrigation Prediction")

    show_prediction(
        latest["temperature"],
        latest["humidity"],
        latest["soil_moisture"]
    )

    # -------------------------------------------------
    # LIVE SENSOR HISTORY GRAPHS + CSV DOWNLOAD
    # -------------------------------------------------

    history_df = pd.DataFrame(st.session_state.sensor_history)

    if not history_df.empty:
        st.markdown("---")
        st.markdown("## 📈 Live Sensor History")

        # Download live sensor history as CSV
        csv_data = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Live Sensor History (CSV)",
            data=csv_data,
            file_name="live_sensor_history.csv",
            mime="text/csv",
            key="download_sensor_history"
        )

        st.caption(
            "These charts update as new readings arrive. "
            "The latest 100 readings are kept during this session."
        )

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:
            fig_live_temp = px.line(
                history_df,
                x="time",
                y="temperature",
                markers=True,
                title="🌡️ Live Temperature History",
                labels={
                    "time": "Reading Time",
                    "temperature": "Temperature (°C)"
                }
            )
            fig_live_temp.update_layout(
                template="plotly_white",
                height=350,
                xaxis_title="Time",
                yaxis_title="Temperature (°C)"
            )
            st.plotly_chart(
                fig_live_temp,
                use_container_width=True,
                key="live_temperature_chart"
            )

        with chart_col2:
            fig_live_humidity = px.line(
                history_df,
                x="time",
                y="humidity",
                markers=True,
                title="💧 Live Humidity History",
                labels={
                    "time": "Reading Time",
                    "humidity": "Humidity (%)"
                }
            )
            fig_live_humidity.update_layout(
                template="plotly_white",
                height=350,
                xaxis_title="Time",
                yaxis_title="Humidity (%)"
            )
            st.plotly_chart(
                fig_live_humidity,
                use_container_width=True,
                key="live_humidity_chart"
            )

        fig_live_soil = px.line(
            history_df,
            x="time",
            y="soil_moisture",
            markers=True,
            title="🌱 Live Soil Moisture History",
            labels={
                "time": "Reading Time",
                "soil_moisture": "Soil Moisture (%)"
            }
        )
        fig_live_soil.update_layout(
            template="plotly_white",
            height=350,
            xaxis_title="Time",
            yaxis_title="Soil Moisture (%)"
        )
        st.plotly_chart(
            fig_live_soil,
            use_container_width=True,
            key="live_soil_chart"
        )

        st.markdown("### 🚿 Irrigation Prediction History")
        prediction_history = history_df[
            [
                "time",
                "temperature",
                "humidity",
                "soil_moisture",
                "irrigation_status",
                "irrigation_probability"
            ]
        ].tail(10).iloc[::-1].copy()

        prediction_history = prediction_history.rename(
            columns={
                "time": "Time",
                "temperature": "Temperature (°C)",
                "humidity": "Humidity (%)",
                "soil_moisture": "Soil Moisture (%)",
                "irrigation_status": "Prediction",
                "irrigation_probability": "Irrigation Probability (%)"
            }
        )

        st.dataframe(
            prediction_history,
            use_container_width=True,
            hide_index=True
        )

        if st.button("Clear Live Sensor History", key="clear_sensor_history"):
            st.session_state.sensor_history = []
            st.session_state.pop("latest_sensor", None)
            st.rerun()


# =====================================================
# BACKGROUND IMAGE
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
                        rgba(243,248,241,0.20) 0%,
                        rgba(243,248,241,0.45) 30%,
                        rgba(243,248,241,0.75) 55%,
                        rgba(243,248,241,0.94) 80%,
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
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background-color: #173f2a;
    }

    [data-testid="stSidebar"] * {
        color: white !important;
    }

    h1, h2, h3 {
        color: #174d2b;
        font-weight: 700;
    }

    p {
        color: #334b38;
    }

    [data-testid="stMetric"] {
        background-color: rgba(255,255,255,0.90);
        border: 1px solid #dcebdc;
        padding: 18px;
        border-radius: 15px;
        box-shadow: 0 4px 12px rgba(30,70,35,0.07);
    }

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

    st.markdown("---")
    st.markdown("## 📡 Sensor Monitoring")

    sensor_mode = st.radio(
        "Select Sensor Mode",
        [
            "Wokwi Live Arduino",
            "Manual Simulation"
        ],
        horizontal=True
    )

    if sensor_mode == "Wokwi Live Arduino":
        live_sensor_monitor()

    else:
        st.markdown("### 🌡️ Manual Sensor Simulation")
        st.caption(
            "Adjust the values below to test the ML model."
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

        st.markdown("---")
        st.markdown("## 🤖 AI Irrigation Prediction")

        show_prediction(
            temperature,
            humidity,
            soil_moisture
        )

    # -------------------------------------------------
    # ENVIRONMENTAL OVERVIEW
    # -------------------------------------------------

    st.markdown("---")
    st.markdown("## 📊 Farm Environmental Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "🌡️ Average Temperature",
        f"{average_temperature:.1f} °C"
    )
    c2.metric(
        "💧 Average Humidity",
        f"{average_humidity:.1f}%"
    )
    c3.metric(
        "🌱 Average Soil Moisture",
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
    # HISTORICAL DATASET GRAPHS
    # -------------------------------------------------

    st.markdown("---")
    st.markdown("## 📈 Environmental Sensor Trends")
    st.caption("Charts below show the original prepared dataset.")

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
        fig_temp.update_traces(line=dict(width=2))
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
        fig_soil.update_traces(line=dict(width=2))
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
    fig_heatmap.update_layout(height=500)
    st.plotly_chart(
        fig_heatmap,
        use_container_width=True
    )

    st.markdown("---")
    st.markdown("## 📉 Sensor Data Distributions")

    hist1, hist2 = st.columns(2)

    with hist1:
        fig_humidity = px.histogram(
            df,
            x="humidity",
            nbins=25,
            title="Humidity Distribution",
            labels={"humidity": "Humidity (%)"}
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
            labels={"soil_moisture": "Soil Moisture (%)"}
        )
        fig_soil_hist.update_layout(
            template="plotly_white",
            height=350
        )
        st.plotly_chart(
            fig_soil_hist,
            use_container_width=True
        )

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

    d1, d2, d3 = st.columns(3)

    d1.metric("Total Records", f"{len(df):,}")
    d2.metric("Total Features", len(df.columns))
    d3.metric(
        "Missing Values",
        int(df.isnull().sum().sum())
    )

    st.markdown("## 📋 Sensor Data Records")

    st.dataframe(
        df,
        use_container_width=True,
        height=450
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Dataset CSV",
        data=csv_data,
        file_name="smart_agriculture_sensor_data.csv",
        mime="text/csv"
    )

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
