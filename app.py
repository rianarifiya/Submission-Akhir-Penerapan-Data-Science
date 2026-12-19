import json
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Prediksi Dropout — Jaya Jaya Institut", layout="wide")

@st.cache_resource
def load_artifacts():
    model = joblib.load("model/dropout_pipeline.joblib")
    with open("model/feature_defaults.json", "r") as f:
        meta = json.load(f)
    return model, meta["columns"], meta["defaults"]

model, feature_cols, defaults = load_artifacts()

st.title("🎓 Sistem Deteksi Dini Dropout Mahasiswa")
st.subheader("Jaya Jaya Institut")
st.write(
    "Masukkan informasi utama mahasiswa untuk memperkirakan probabilitas **dropout** "
    "sehingga tim akademik dapat memprioritaskan bimbingan khusus lebih dini."
)

col1, col2, col3 = st.columns(3)

with col1:
    tuition = st.selectbox("Biaya Kuliah Lancar?", [("Ya (Up to Date)", 1), ("Tidak (Menunggak)", 0)], format_func=lambda x: x[0])[1]
    debtor = st.selectbox("Status Debtor (Punya Tunggakan)?", [("Tidak", 0), ("Ya", 1)], format_func=lambda x: x[0])[1]
    scholarship = st.selectbox("Penerima Beasiswa?", [("Tidak", 0), ("Ya", 1)], format_func=lambda x: x[0])[1]
    gender = st.selectbox("Jenis Kelamin", [("Perempuan", 0), ("Laki-laki", 1)], format_func=lambda x: x[0])[1]
    attendance = st.selectbox("Waktu Kuliah", [("Pagi (Daytime)", 1), ("Malam (Evening)", 0)], format_func=lambda x: x[0])[1]

with col2:
    age = st.number_input("Usia saat Mendaftar", min_value=17, max_value=70, value=int(defaults["Age_at_enrollment"]))
    admission_grade = st.number_input("Nilai Masuk (Admission Grade)", min_value=0.0, max_value=200.0, value=float(defaults["Admission_grade"]))
    prev_grade = st.number_input("Nilai Pendidikan Sebelumnya", min_value=0.0, max_value=200.0, value=float(defaults["Previous_qualification_grade"]))
    displaced = st.selectbox("Mahasiswa Rantau (Displaced)?", [("Ya", 1), ("Tidak", 0)], format_func=lambda x: x[0])[1]

with col3:
    u1_enrolled = st.number_input("Unit Diambil (Sem 1)", min_value=0, max_value=30, value=int(defaults["Curricular_units_1st_sem_enrolled"]))
    u1_approved = st.number_input("Unit Lulus (Sem 1)", min_value=0, max_value=30, value=int(defaults["Curricular_units_1st_sem_approved"]))
    u1_grade = st.number_input("Rata-rata Nilai (Sem 1)", min_value=0.0, max_value=20.0, value=float(defaults["Curricular_units_1st_sem_grade"]))
    u2_enrolled = st.number_input("Unit Diambil (Sem 2)", min_value=0, max_value=30, value=int(defaults["Curricular_units_2nd_sem_enrolled"]))
    u2_approved = st.number_input("Unit Lulus (Sem 2)", min_value=0, max_value=30, value=int(defaults["Curricular_units_2nd_sem_approved"]))
    u2_grade = st.number_input("Rata-rata Nilai (Sem 2)", min_value=0.0, max_value=20.0, value=float(defaults["Curricular_units_2nd_sem_grade"]))

if st.button("Prediksi Risiko Dropout", type="primary"):
    row = defaults.copy()
    row.update({
        "Tuition_fees_up_to_date": tuition,
        "Debtor": debtor,
        "Scholarship_holder": scholarship,
        "Gender": gender,
        "Daytime_evening_attendance": attendance,
        "Age_at_enrollment": age,
        "Admission_grade": admission_grade,
        "Previous_qualification_grade": prev_grade,
        "Displaced": displaced,
        "Curricular_units_1st_sem_enrolled": u1_enrolled,
        "Curricular_units_1st_sem_approved": u1_approved,
        "Curricular_units_1st_sem_grade": u1_grade,
        "Curricular_units_2nd_sem_enrolled": u2_enrolled,
        "Curricular_units_2nd_sem_approved": u2_approved,
        "Curricular_units_2nd_sem_grade": u2_grade,
    })

    input_df = pd.DataFrame([row])[feature_cols]
    prob = float(model.predict_proba(input_df)[0, 1])

    st.divider()
    if prob >= 0.7:
        st.error(f"**Risiko Tinggi — Probabilitas Dropout: {prob*100:.2f}%**")
        st.write("Rekomendasi: Segera jadwalkan konseling akademik dan evaluasi kendala finansial.")
    elif prob >= 0.4:
        st.warning(f"**Risiko Sedang — Probabilitas Dropout: {prob*100:.2f}%**")
        st.write("Rekomendasi: Lakukan pemantauan berkala dan tawarkan bimbingan belajar.")
    else:
        st.success(f"**Risiko Rendah — Probabilitas Dropout: {prob*100:.2f}%**")
        st.write("Rekomendasi: Pertahankan dukungan akademik rutin.")
