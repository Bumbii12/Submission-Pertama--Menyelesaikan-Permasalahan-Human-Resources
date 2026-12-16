import joblib
import pandas as pd


def main():
    # 1. Muat pipeline model yang sudah dilatih
    model_path = "model/attrition_model.joblib"
    model = joblib.load(model_path)

    # 2. Baca data karyawan yang akan diprediksi (412 karyawan tanpa label)
    data_path = "employee_unlabeled.csv"
    df = pd.read_csv(data_path)

    # 3. Hapus kolom identitas, target kosong, dan kolom konstan (jika masih ada)
    cols_to_drop = ["EmployeeId", "Attrition", "EmployeeCount", "Over18", "StandardHours"]
    features = df.drop(columns=cols_to_drop, errors="ignore")

    # 4. Jalankan prediksi kelas dan probabilitas keluar
    predictions = model.predict(features)
    probabilities = model.predict_proba(features)[:, 1]

    # 5. Gabungkan hasil ke dalam tabel ringkas
    results = pd.DataFrame({
        "EmployeeId": df["EmployeeId"],
        "Department": df["Department"],
        "JobRole": df["JobRole"],
        "OverTime": df["OverTime"],
        "MonthlyIncome": df["MonthlyIncome"],
        "Prediksi_Attrition": ["Berisiko Keluar (1)" if p == 1 else "Bertahan (0)" for p in predictions],
        "Probabilitas_Keluar (%)": (probabilities * 100).round(2)
    })

    # Tampilkan ringkasan dan 10 karyawan dengan risiko keluar tertinggi
    total_risk = (predictions == 1).sum()
    print(f"Total karyawan dianalisis : {len(results)} orang")
    print(f"Terdeteksi berisiko keluar: {total_risk} orang ({total_risk / len(results) * 100:.2f}%)\n")
    print("=== 10 Karyawan dengan Probabilitas Keluar Tertinggi ===")
    top_risk = results.sort_values(by="Probabilitas_Keluar (%)", ascending=False).head(10)
    print(top_risk.to_string(index=False))

    # Simpan seluruh hasil prediksi ke CSV
    results.to_csv("hasil_prediksi_attrition.csv", index=False)
    print("\nSeluruh hasil prediksi disimpan ke: hasil_prediksi_attrition.csv")


if __name__ == "__main__":
    main()