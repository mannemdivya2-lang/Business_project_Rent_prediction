
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="German Housing Rent Predictor",
    page_icon="🏠",
    layout="centered"
)

# 2. Load trained model
@st.cache_resource
def load_model():
    return joblib.load("best_model.joblib")

model = load_model()

# 3. Application title

st.title("🏠 German Housing Rent Predictor")

st.write(
    "Estimate the monthly cold rent of an apartment "
    "in Germany using machine learning."
)

st.info(
    "Enter the apartment details below to estimate "
    "its monthly cold rent in euros."
)

# 4. User input form
with st.form("rent_prediction_form"):

    st.subheader("Property Details")

    col1, col2 = st.columns(2)

    with col1:
        livingSpace = st.number_input(
            "Living Space (m²)",
            min_value=10.0,
            max_value=300.0,
            value=75.0,
            step=1.0
        )

        noRooms = st.number_input(
            "Number of Rooms",
            min_value=1.0,
            max_value=10.0,
            value=3.0,
            step=0.5
        )

        yearConstructed = st.number_input(
            "Year Constructed",
            min_value=1800,
            max_value=2025,
            value=2000
        )

        floor = st.number_input(
            "Floor",
            min_value=-1,
            max_value=100,
            value=1
        )

        numberOfFloors = st.number_input(
            "Number of Floors in Building",
            min_value=1,
            max_value=100,
            value=3
        )

    with col2:
        regio1 = st.selectbox(
            "Federal State",
            [
                "Baden_Württemberg",
                "Bayern",
                "Berlin",
                "Brandenburg",
                "Bremen",
                "Hamburg",
                "Hessen",
                "Mecklenburg_Vorpommern",
                "Niedersachsen",
                "Nordrhein_Westfalen",
                "Rheinland_Pfalz",
                "Saarland",
                "Sachsen",
                "Sachsen_Anhalt",
                "Schleswig_Holstein",
                "Thüringen"
            ]
        )

        regio2 = st.text_input(
            "District / City",
            value="Berlin"
        )

        typeOfFlat = st.selectbox(
            "Type of Flat",
            [
                "apartment",
                "ground_floor",
                "roof_storey",
                "maisonette",
                "raised_ground_floor",
                "half_basement",
                "other"
            ]
        )

        heatingType = st.selectbox(
            "Heating Type",
            [
                "central_heating",
                "self_contained_central_heating",
                "floor_heating",
                "district_heating",
                "gas_heating",
                "oil_heating",
                "other"
            ]
        )

        condition = st.selectbox(
            "Property Condition",
            [
                "well_kept",
                "refurbished",
                "fully_renovated",
                "first_time_use",
                "first_time_use_after_refurbishment",
                "modernized",
                "needing_renovation",
                "negotiable",
                "other"
            ]
        )

        interiorQual = st.selectbox(
            "Interior Quality",
            [
                "normal",
                "sophisticated",
                "luxury",
                "simple"
            ]
        )

    st.subheader("Additional Features")

    col3, col4, col5 = st.columns(3)

    with col3:
        balcony = st.selectbox("Balcony", [False, True])

        hasKitchen = st.selectbox("Fitted Kitchen", [False, True])

    with col4:
        cellar = st.selectbox("Cellar", [False, True])

        lift = st.selectbox("Elevator", [False, True])

    with col5:
        garden = st.selectbox("Garden", [False, True])

        newlyConst = st.selectbox("New Construction", [False, True])

    submitted = st.form_submit_button(
        "Predict Monthly Rent",
        use_container_width=True
    )

# 5. Make prediction
if submitted:

    input_data = pd.DataFrame([{
        "livingSpace": livingSpace,
        "noRooms": noRooms,
        "yearConstructed": yearConstructed,
        "floor": floor,
        "numberOfFloors": numberOfFloors,
        "balcony": balcony,
        "hasKitchen": hasKitchen,
        "cellar": cellar,
        "lift": lift,
        "garden": garden,
        "newlyConst": newlyConst,
        "regio1": regio1,
        "regio2": regio2.strip(),
        "typeOfFlat": typeOfFlat,
        "heatingType": heatingType,
        "condition": condition,
        "interiorQual": interiorQual
    }])

    try:
        prediction = model.predict(input_data)[0]

        st.success("Prediction completed!")

        st.subheader("Estimated Monthly Cold Rent")

        st.metric(
            label="Predicted Rent",
            value=f"€{prediction:,.2f}"
        )

        st.caption(
            "This is an estimated asking rent based on "
            "historical German rental listings, not a "
            "guaranteed current market price."
        )

    except Exception as e:
        st.error(f"Prediction error: {e}")
