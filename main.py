from datetime import datetime


patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def display_records(records):
    """
    Hiển thị danh sách hồ sơ bệnh án
    """

    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return


    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")


    for index, record in enumerate(records):

        data = record.split("-")

        print(
            f"{index + 1}. [{data[0]}] {data[1]:<20}"
            f"| Năm sinh: {data[2]}"
            f" | Chẩn đoán: {data[3]}"
        )


    print("--------------------------------------------------------------------------")



def find_patient_index(records, patient_id):
    """
    Tìm vị trí bệnh nhân theo mã
    """

    patient_id = patient_id.strip().upper()


    for index, record in enumerate(records):

        if record.startswith(patient_id):

            return index


    return -1




def add_patient(records):
    """
    Thêm hồ sơ bệnh nhân mới
    """

    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")


    patient_id = input("Nhập mã bệnh nhân: ")

    patient_id = patient_id.strip().upper()


    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return


    if find_patient_index(records, patient_id) != -1:

        print("Mã bệnh nhân đã tồn tại!")

        return



    name = input("Nhập tên bệnh nhân: ")

    name = name.strip().title()



    if name == "":

        print("Tên bệnh nhân không được để trống!")

        return



    while True:

        birth_year = input("Nhập năm sinh: ")

        if birth_year.isdigit():

            birth_year = int(birth_year)

            current_year = datetime.now().year


            if 1900 <= birth_year <= current_year:

                break


        print(
            "Năm sinh không hợp lệ, vui lòng nhập lại!"
        )



    diagnosis = input("Nhập chẩn đoán: ")


    diagnosis = diagnosis.replace("-", " ")

    diagnosis = diagnosis.strip().capitalize()



    new_record = (
        patient_id
        + "-"
        + name
        + "-"
        + str(birth_year)
        + "-"
        + diagnosis
    )


    records.append(new_record)


    print(
        "Thêm hồ sơ bệnh nhân thành công!"
    )

    print(
        "Dữ liệu được lưu:"
    )

    print(new_record)





def update_diagnosis(records):
    """
    Cập nhật chẩn đoán theo mã BN
    """

    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")


    patient_id = input(
        "Nhập mã bệnh nhân cần cập nhật: "
    )


    patient_id = patient_id.strip().upper()



    index = find_patient_index(
        records,
        patient_id
    )



    if index == -1:

        print(
            f"Không tìm thấy bệnh nhân mang mã {patient_id}!"
        )

        return



    old_record = records[index]


    data = old_record.split("-")


    print(
        "Tìm thấy bệnh nhân:",
        data[1]
    )


    print(
        "Chẩn đoán hiện tại:",
        data[3]
    )



    new_diagnosis = input(
        "Nhập chẩn đoán mới: "
    )


    new_diagnosis = new_diagnosis.replace("-", " ")

    new_diagnosis = new_diagnosis.strip().capitalize()



    data[3] = new_diagnosis



    new_record = "-".join(data)



    records[index] = new_record



    print(
        "Cập nhật chẩn đoán thành công!"
    )

    print(
        "Dữ liệu mới được lưu:"
    )

    print(new_record)





def generate_age_report(records):
    """
    Báo cáo phân loại bệnh nhân theo độ tuổi
    """


    print(
        "\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---"
    )


    children = 0

    adult = 0

    elderly = 0



    current_year = datetime.now().year



    for record in records:


        data = record.split("-")


        birth_year = int(data[2])


        age = current_year - birth_year



        if age < 16:

            children += 1


        elif age <= 60:

            adult += 1


        else:

            elderly += 1



    print(
        f"Trẻ em: {children} bệnh nhân"
    )

    print(
        f"Trưởng thành: {adult} bệnh nhân"
    )

    print(
        f"Người cao tuổi: {elderly} bệnh nhân"
    )


    print("--------------------------------------")





def show_menu():
    """
    Hiển thị menu
    """

    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====

1. Xem danh sách hồ sơ bệnh án
2. Thêm hồ sơ bệnh nhân mới
3. Cập nhật chẩn đoán theo Mã BN
4. Báo cáo phân loại theo độ tuổi
5. Thoát chương trình

==================================================
""")





def main():

    while True:


        show_menu()


        try:

            choice = int(
                input("Chọn chức năng (1-5): ")
            )


        except:

            print(
                "Lựa chọn không hợp lệ!"
            )

            continue



        if choice == 1:

            display_records(
                patient_records
            )


        elif choice == 2:

            add_patient(
                patient_records
            )


        elif choice == 3:

            update_diagnosis(
                patient_records
            )


        elif choice == 4:

            generate_age_report(
                patient_records
            )


        elif choice == 5:

            print(
                "Cảm ơn bác sĩ đã sử dụng hệ thống!"
            )

            break


        else:

            print(
                "Lựa chọn không hợp lệ!"
            )



main()