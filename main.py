# (1) Phân tích và thiết kế:
#
# Xác định rõ lúc nào cần truyền dữ liệu vào hàm qua Arguments, lúc nào hàm thao tác trực tiếp với Global Variables.
# Cần thao tác trực tiếp với biến global khi cần sửa đổi giá trị dùng chung cho cả chương trình theo từng chức năng của chương trình qua từ khóa global
# Cần truyền dữ liệu qua Arguments khi nhập một dữ liệu nào đó cần xử lý vào một hàm của 1 chức năng bất kỳ trong chương trình.

# (2) Triển khai code:
#
# Khai báo đầy đủ tối thiểu 5 hàm (Ví dụ: main, display_balances, deposit_money, check_withdrawal_rules, execute_withdrawal).
# Toàn bộ hàm phải có Docstring mô tả chuẩn mực tham số đầu vào và giá trị trả về.
# Đặt tên biến tiếng Anh, định dạng snake_case.
patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def display_patient(patients):
    """
    Function: Display all patients in the treatment list.

    Args:
        patients (list): List of patient records.

    Returns:
        None
    """
    print("--- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ ---")
    for i in range(len(patients)):
        print(f"{i + 1}. Mã: {patients[i][0]:<5} | Tên: {patients[i][1]:<20} | Giới tính: {patients[i][2]:<3} | Bệnh: {patients[i][3]:<20}")

def validate_gender(gender_input):
    """
    Function: Validate the patient's gender input.

    Args:
        gender_input (str): Gender text entered by the user.

    Returns:
        bool: True if gender is valid, otherwise False.
    """
    gender = gender_input.strip().lower()
    if(gender == "nam" or gender_input == "nu"):
        return True
    return False

def add_patient(patient_list):
    """
    Function: Add a new patient record to the patient list.

    Args:
        patient_list (list): List used to store patient records.

    Returns:
        None
    """
    while True:
        id = input("Nhập mã bệnh nhân: ")
        if(len(id.strip()) == 0):
            print("Mã bệnh nhân không được để trống!")
            continue

        is_duplicate = False
        for i in range(len(patients)):
            if(patients[i][0] == id):
                print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
                is_duplicate = True
                break

        if(is_duplicate):
            continue

        break

    while True:

        name = input("Nhập tên bệnh nhân: ")
        if(len(name.strip()) == 0):
            print("Tên bệnh nhân không được để trống!")
            continue
        break

    while True:

        gender_input = input("Nhập giới tính nam/nu: ")
        gender = validate_gender(gender_input)

        if gender == True:
            break
        else:
            continue

    diagnose = input("Nhập chẩn đoán bệnh: ")
    info_list = [id.strip().upper(), name.strip().title(), gender_input.strip().lower(), diagnose.strip().capitalize()]   
    print("Tiếp nhận bệnh nhân thành công!")
    patient_list.append(info_list)

def find_patient_index(patient_list, patient_id):
    """
    Function: Find a patient by patient ID.

    Args:
        patient_list (list): List of patient records.
        patient_id (str): Patient ID to search for.

    Returns:
        int: Patient index if found, otherwise -1.
    """
    for i in range(len(patient_list)):
        if(patient_list[i][0] == patient_id):
            return i
    return -1

def update_diagnosis(patient_list):
    """
    Function: Update the diagnosis of a patient by patient ID.

    Args:
        patient_list (list): List of patient records.

    Returns:
        None
    """
    while True:
        id = input("Nhập mã bệnh nhân cần cập nhật: ")
        if(len(id.strip()) == 0):
            print("Mã bệnh nhân không được để trống!")
            continue
        break


    index = find_patient_index(patient_list, id)

    if(index != -1):
        print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
        print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")
        while True:
            is_valid = False
            diagnosis = input("Nhập chẩn đoán mới: ")
            if(len(diagnosis.strip()) == 0):
                print("Chẩn đoán bệnh không được để trống !")
                is_valid = True
                continue
            if(not is_valid):
                patient_list[index][3] = diagnosis
            break
    else:
        print(f"Không tìm thấy hồ sơ mang mã {patient_list[index][0]}!")


def search_by_disease(patient_list):
    """
    Function: Search and count patients by disease keyword.

    Args:
        patient_list (list): List of patient records.

    Returns:
        None
    """
    key_word = input("Nhập từ khóa tên bệnh: ")
    count = 0
    print("Kết quả tìm kiếm:")
    for i in range(len(patient_list)):
        if(key_word.lower() in patient_list[i][3].lower()):   
            print(f"{count + 1}. Mã: {patient_list[i][0]:<5} | Tên: {patient_list[i][1]:<20} | Giới tính: {patient_list[i][2]:<3} | Bệnh: {patient_list[i][3]:<20}")
            count += 1

    if(count == 0):
        print("Không tìm thấy bệnh nhân nào phù hợp.")
    else:
        print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{key_word}'.")



def main():
    """
    Function: Run the main menu loop of the patient management system.

    Args:
        None

    Returns:
        None
    """
    while True:
        print('''
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
Hiển thị danh sách bệnh nhân
Tiếp nhận bệnh nhân mới
Cập nhật chẩn đoán bệnh theo mã BN
Tìm kiếm và thống kê theo tên bệnh
Thoát chương trình
===========================================
              ''')

        choice = input("Nhập lựa chọn của người dùng: ")

        match choice:
            case '1':
                display_patient(patients)
            case '2':
                add_patient(patients)
            case '3':
                update_diagnosis(patients)
            case '4':
                search_by_disease(patients)
            case '5':
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")


if __name__ == "__main__":
    main()
