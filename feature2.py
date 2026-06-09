patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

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


add_patient(patients)
