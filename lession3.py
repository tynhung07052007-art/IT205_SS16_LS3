def main_menu():
    """Menu chính"""
    while True:
        print("\n================= HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =================")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("=======================================================================")

        choice = input("Nhập lựa chọn của bạn: ")
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
            continue
        choice = int(choice)
        if choice == 1:
            display_patients(patients)
        elif choice == 2:
            add_patient(patients)
        elif choice == 3:
            update_diagnosis(patients)
        elif choice == 4:
            search_by_disease(patients)
        elif choice == 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):
    """Hiển thị danh sách bệnh nhân"""
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for i, p in enumerate(patient_list, start=1):
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]:<15} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")

def validate_gender(gender_input):
    """Kiểm tra giới tính hợp lệ"""
    gender = gender_input.strip().lower()
    if gender == "nam":
        return "Nam"
    elif gender == "nu":
        return "Nu"
    else:
        return None

def find_patient_index(patient_list, patient_id):
    """Tìm index bệnh nhân theo mã BN"""
    pid = patient_id.strip().upper()
    for i, p in enumerate(patient_list):
        if p[0] == pid:
            return i
    return -1

def add_patient(patient_list):
    """Tiếp nhận bệnh nhân mới"""
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()
    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    gender_input = input("Nhập giới tính Nam/Nu: ")
    gender = validate_gender(gender_input)
    while gender is None:
        print("Giới tính không hợp lệ, vui lòng nhập lại!")
        gender_input = input("Nhập giới tính Nam/Nu: ")
        gender = validate_gender(gender_input)

    diagnosis = input("Nhập chẩn đoán bệnh: ").strip().capitalize()
    if diagnosis == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    new_patient = [patient_id, name, gender, diagnosis]
    patient_list.append(new_patient)
    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    """Cập nhật chẩn đoán bệnh theo mã BN"""
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().capitalize()
    if new_diagnosis == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_diagnosis
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    """Tìm kiếm bệnh nhân theo tên bệnh"""
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    results = []
    for p in patient_list:
        if keyword in p[3].lower():
            results.append(p)

    if len(results) == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print("Kết quả tìm kiếm:")
        for i, p in enumerate(results, start=1):
            print(f"{i}. Mã: {p[0]} | Tên: {p[1]:<15} | Giới tính: {p[2]:<3} | Bệnh: {p[3]}")

    print(f"\nCó tổng cộng {len(results)} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

# Chạy chương trình
if __name__ == "__main__":
    main_menu()
