print("Self-Service Trolley Kiosk System")

patient_name = input("Nhập họ và tên. (Ví dụ: Tran Quang Long)")
patient_age = int(input("Nhập tuổi của bạn. (Ví dụ: 19) "))
spo2_level = int(input("Nhập nồng độ oxi trong máu (%). (Ví dụ: 95) "))
heart_rate = int(input("Nhịp tim của bạn (Nhịp/phút). (Ví dụ: 100)"))
has_insurance = input("Bạn có bảo hiểm y tế không? (yes/no)")

if spo2_level < 90 or heart_rate > 120:
    triage = "RED (Cấp cứu)"
elif (spo2_level >= 90 and spo2_level <= 95) or (heart_rate >= 100 and heart_rate <= 120):
    triage = "YELLOW (Theo dõi)"
else:
    triage = "BLUE (Khám bình thường)"

if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance == "yes":
    fee = 250000
else:
    fee = 500000

print("--- PHIEU KHAM BENH DIEN TU ---")
print("Patient's name:", patient_name)
print("Age:", patient_age)
print("Threading:", triage)
print("Advance amount:", fee, "VND")

print("--- LOG HE THONG ---")
print("Bien name:", type(patient_name))
print("Bien age:", type(patient_age))
print("Bien spo2:", type(spo2_level))
print("Bien heart:", type(heart_rate))
print("Bien bhyt:", type(has_insurance))
