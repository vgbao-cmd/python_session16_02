'''Dùng copy()
new_prescription = old_prescription.copy()
Dùng slicing
new_prescription = old_prescription[:]
Dùng hàm list()
new_prescription = list(old_prescription)'''
'''Vì String trong Python là Immutable (bất biến)
Phương thức replace() không sửa chuỗi cũ mà tạo ra một chuỗi mới'''

yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
def update_prescription(old_prescription):
    new_prescription = old_prescription.copy()
    new_prescription[0] = new_prescription[0].replace(
        "Panadol",
        "Paracetamol"
    )
    new_prescription.append("Oresol")
    return new_prescription
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)