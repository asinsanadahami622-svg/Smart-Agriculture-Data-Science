
flowchart TD
    subgraph DATA["1. DATA GENERATION & MODEL TRAINING"]
        A["Simulated Sensor Dataset<br/>500 Records"]
        B["Data Quality Checks"]
        C["Data Preparation & EDA"]
        D["Random Forest Classifier"]
        E[("Trained ML Model<br/>irrigation_model.pkl")]

        A --> B --> C --> D --> E
    end

    subgraph IOT["2. LIVE IoT SENSOR SYSTEM"]
        F["Wokwi Simulator"]
        G["Arduino Uno"]
        H["DHT22 Sensor<br/>Temperature & Humidity"]
        I["Potentiometer<br/>Soil Moisture"]
        J["Serial Communication<br/>RFC2217 : 4000"]
        K["Python Sensor Reader<br/>PySerial"]

        F --> G
        G --> H
        G --> I
        H --> J
        I --> J
        J --> K
    end

    subgraph PREDICTION["3. PREDICTION & VISUALIZATION"]
        L["Live Sensor Values"]
        M["Random Forest Prediction"]
        N["Irrigation Status"]
        O["Streamlit Dashboard"]
        P["Live Charts & KPI Cards"]
        Q["CSV Export"]

        L --> M --> N --> O
        O --> P
        O --> Q
    end

    E --> M
    K --> L

    style E fill:#d1fae5,stroke:#059669,color:#065f46
    style O fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    style N fill:#fef3c7,stroke:#d97706,color:#78350f
