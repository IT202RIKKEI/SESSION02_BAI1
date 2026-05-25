
heart_rate = int(input("nhập vào nhịp tim: "))

if heart_rate  > 120:
    print("đỏ")
elif heart_rate > 100:
    print("vàng")
elif heart_rate < 60:
    print("xanh dương")
else:
    print("xanh lá")


# đoạn code trong ảnh sai trường hợp là do để số quá chung chung lên đầu, phải để những con số cụ thể đứng trước
# ví dụ 120 và 100 muốn so sánh thì phải để số cao nhất lên đầu, vì nếu để số 100 lên nó sẽ vào trường hợp 100 mà bỏ qua trường hợp 120 ngay, vì câu lệnh điều kiện khi nó đúng trường hợp nào thì trường hợp ở dưới sẽ bị bỏ qua hết