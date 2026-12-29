import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Concrete Strength Predictor")

@st.cache_resource
def load_artifacts():
    model = joblib.load("concrete_model.pkl")
    cols = joblib.load("feature_columns.pkl")
    return model, cols

model, cols = load_artifacts()

st.title("Concrete Compressive Strength Predictor")
st.write("Enter a concrete mix design to predict its compressive strength "
         "using a tuned Gradient Boosting model.")

col1, col2 = st.columns(2)
with col1:
    cement = st.number_input("Cement (kg/m³)", 100.0, 540.0, 280.0, step=5.0)
    slag = st.number_input("Blast furnace slag (kg/m³)", 0.0, 360.0, 0.0, step=5.0)
    fly_ash = st.number_input("Fly ash (kg/m³)", 0.0, 200.0, 0.0, step=5.0)
    water = st.number_input("Water (kg/m³)", 120.0, 250.0, 180.0, step=1.0)
with col2:
    sp = st.number_input("Superplasticizer (kg/m³)", 0.0, 32.0, 6.0, step=0.5)
    coarse = st.number_input("Coarse aggregate (kg/m³)", 800.0, 1150.0, 970.0, step=5.0)
    fine = st.number_input("Fine aggregate (kg/m³)", 590.0, 1000.0, 770.0, step=5.0)
    age = st.number_input("Curing age (days)", 1, 365, 28, step=1)

if st.button("Predict strength"):
    binder = cement + slag + fly_ash
    row = {
        "cement": cement, "slag": slag, "fly_ash": fly_ash, "water": water,
        "superplasticizer": sp, "coarse_agg": coarse, "fine_agg": fine,
        "age": age,
        "w_c_ratio": water / cement,
        "binder": binder,
        "w_b_ratio": water / binder,
        "log_age": np.log1p(age),
    }
    X_new = pd.DataFrame([row])[cols]
    pred = model.predict(X_new)[0]

    st.success(f"Predicted compressive strength: **{pred:.1f} MPa**")
    m1, m2 = st.columns(2)
    m1.metric("Water/Cement ratio", f"{water / cement:.2f}")
    m2.metric("Water/Binder ratio", f"{water / binder:.2f}")
    st.caption("Typical error of the model is about ±3 MPa. Inputs outside the "
               "training data ranges may give unreliable predictions.")