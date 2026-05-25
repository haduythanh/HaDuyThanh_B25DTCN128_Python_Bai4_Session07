data = "  nguyEN vAn a | python basic | rk-001 | student01@GMAIL.COM  "

data = data.split(" | ")

full_name = data[0].strip().title()
course = data[1].strip().title()
id_code = data[2].upper()
email = data[3].lower()

print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
print("Học viên: ", full_name)
print("Khóa học: ", course)
print("Mã học viên: ", id_code)
print("Email: ", email)
course = data[1].strip().upper().replace(" ", "-")
print(f"Mã xác nhận: {id_code}_{course}")