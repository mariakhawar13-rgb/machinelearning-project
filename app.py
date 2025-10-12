import streamlit as st
import pickle
import os


st.title("ML-project with streamlit")

st.set_page_config(page_title="ML-project with streamlit", page_icon=":tada:", layout="wide")


#listing all our categorical columns
#categorical_col=['gender','pus_cell','pus_cell_clumps','bacteria','hypertension','diabetes_mellitus','coronary_artery_disease','appetite','anemia','pedal_edema']
#categorical_col
#from sklearn.preprocessing import StandardScaler
#scaler=StandardScaler()
#X_train=scaler.fit_transform(X_train)
#X_test=scaler.transform(X_test)
model_path='log_reg.pkl'

with open(model_path, 'rb') as file:
    model = pickle.load(file)

    st.write("Model Loaded Successfully")
    st.write(model)

    age = st.number_input("Age", min_value=0, max_value=120)
    blood_pressure = st.number_input("Blood Pressure", min_value=0, max_value=500, step=1)
    specific_gravity = st.selectbox("Specific Gravity", options=[1.005, 1.010, 1.015, 1.020, 1.025])
    albumin = st.selectbox("Albumin", options=[0, 1, 2, 3, 4, 5])
    sugar = st.selectbox("Sugar", options=[0, 1, 2, 3, 4, 5])
    pus_cell = st.selectbox("Pus Cell", options=["normal", "abnormal"])
    pus_cell_clumps = st.selectbox("Pus Cell Clumps", options=["present", "notpresent"])
    bacteria = st.selectbox("Bacteria", options=["present", "notpresent"])
    blood_glucose_random = st.number_input("Blood Glucose Random")
    blood_urea = st.number_input("Blood Urea")
    serum_creatinine = st.number_input("Serum Creatinine")
    sodium = st.number_input("Sodium")
    potassium = st.number_input("Potassium")
    hemoglobin = st.number_input("Hemoglobin")
    packed_cell_volume = st.number_input("Packed Cell Volume")
    white_blood_cell_count = st.number_input("White Blood Cell Count")
    red_blood_cell_count = st.number_input("Red Blood Cell Count")
    hypertension = st.selectbox("Hypertension", options=["yes", "no"])
    diabetes_mellitus = st.selectbox("Diabetes Mellitus", options=["yes", "no"])
    coronary_artery_disease = st.selectbox("Coronary Artery Disease", options=["yes", "no"])
    appetite = st.selectbox("Appetite", options=["good", "poor"])
    pedal_edema = st.selectbox("Pedal Edema", options=["yes", "no"])
    anemia = st.selectbox("Anemia", options=["yes", "no"])
    gender = st.selectbox("Gender", options=["male", "female"])
    
    # classification = st.selectbox("Classification", options=["ckd", "notckd"])
    # Prepare input for prediction
    if st.button("Predict"):
        # Encode categorical variables as needed (example: you may need to match your label encoding)
        pus_cell_val = 0 if pus_cell == "normal" else 1
        pus_cell_clumps_val = 1 if pus_cell_clumps == "present" else 0
        bacteria_val = 1 if bacteria == "present" else 0
        hypertension_val = 1 if hypertension == "yes" else 0
        diabetes_mellitus_val = 1 if diabetes_mellitus == "yes" else 0
        coronary_artery_disease_val = 1 if coronary_artery_disease == "yes" else 0
        appetite_val = 1 if appetite == "good" else 0
        pedal_edema_val = 1 if pedal_edema == "yes" else 0
        anemia_val = 1 if anemia == "yes" else 0
        gender_val = 1 if gender == "male" else 0

        df = [[age, blood_pressure, specific_gravity, albumin, sugar,
                       pus_cell_val, pus_cell_clumps_val, bacteria_val,
                       blood_glucose_random, blood_urea, serum_creatinine, sodium, potassium,
                       hemoglobin, packed_cell_volume, white_blood_cell_count, red_blood_cell_count,
                       hypertension_val, diabetes_mellitus_val, coronary_artery_disease_val,
                       appetite_val, pedal_edema_val, anemia_val, gender_val]]
        prediction = model.predict(df)
        if prediction[0] == 1:
            st.success("The person has Chronic Kidney Disease")
        else:
            st.success("The person does not have Chronic Kidney Disease")


