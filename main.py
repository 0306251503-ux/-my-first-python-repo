print("--- NHẬP LIỆU ĐÚNG ĐỊNH DẠNG ---")
email = ""
while "@" not in email or "." not in email:
    email = input("Vui lòng nhập địa chỉ email của bạn (phải chứa '@' và '.'): ")
if "@" not in email or "." not in email:
    print("Địa chỉ email không hợp lệ. Vui lòng thử lại.")
else:
    print(f"Địa chỉ email hợp lệ: {email}")
