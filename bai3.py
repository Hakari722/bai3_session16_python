#Hàm validate_gender(gender_input)

# Input:

# gender_input (String)

# Output:

# True nếu là "nam" hoặc "nu"
# False nếu không hợp lệ

# Chức năng:

# Xóa khoảng trắng bằng .strip()
# Chuyển về chữ thường bằng .lower()
# Kiểm tra dữ liệu hợp lệ
# Hàm find_patient_index(patient_list, patient_id)

# Input:

# patient_list (List)
# patient_id (String)

# Output:

# Trả về vị trí (index) của bệnh nhân
# Trả về -1 nếu không tìm thấy

# Chức năng:

# Chuẩn hóa mã bệnh nhân bằng .strip().upper()
# Duyệt danh sách để tìm kiếm
# Hàm display_patients(patient_list)

# Input:

# patient_list (List)

# Output:

# Không trả về dữ liệu (None)
# Hiển thị danh sách bệnh nhân
# Hàm add_patient(patient_list)

# Input:

# patient_list (List)

# Output:

# Không trả về dữ liệu (None)
# Thêm bệnh nhân mới vào danh sách

# Xử lý chuỗi:

# Mã BN → .strip().upper()
# Tên → .strip().title()
# Chẩn đoán → .strip().capitalize()
# Hàm update_diagnosis(patient_list)

# Input:

# patient_list (List)

# Output:

# Không trả về dữ liệu (None)
# Cập nhật chẩn đoán bệnh
# Hàm search_by_disease(patient_list)

# Input:

# patient_list (List)

# Output:

# Không trả về dữ liệu (None)
# Hiển thị kết quả tìm kiếm và thống kê
# Giải thích String và List trong bài toán
# String

# String được dùng để lưu:

# Mã bệnh nhân
# Tên bệnh nhân
# Giới tính
# Chẩn đoán bệnh

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    return gender == "nam" or gender == "nu"


def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()

    for index in range(len(patient_list)):
        if patient_list[index][0] == patient_id:
            return index

    return -1


def display_patients(patient_list):
    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    for index in range(len(patient_list)):
        patient = patient_list[index]

        print(
            f"{index + 1}. Mã: {patient[0]} | "
            f"Tên: {patient[1]} | "
            f"Giới tính: {patient[2]} | "
            f"Bệnh: {patient[3]}"
        )


def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender = input("Nhập giới tính Nam/Nu: ")

        if validate_gender(gender):
            gender = gender.strip().capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    patient = [
        patient_id,
        name,
        gender,
        diagnosis
    ]

    patient_list.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    ).strip().upper()

    if len(patient_id) == 0:
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    ).strip().capitalize()

    if len(new_diagnosis) == 0:
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_diagnosis

    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input(
        "Nhập từ khóa tên bệnh: "
    ).strip()

    if len(keyword) == 0:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(
        f"\nCó tổng cộng {count} bệnh nhân mắc bệnh "
        f"liên quan đến '{keyword}'."
    )


while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
Nhập lựa chọn của bạn: """)

    match choice:
        case "1":
            display_patients(patients)

        case "2":
            add_patient(patients)

        case "3":
            update_diagnosis(patients)

        case "4":
            search_by_disease(patients)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1-5!"
            )