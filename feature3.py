patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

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

update_diagnosis(patients)
