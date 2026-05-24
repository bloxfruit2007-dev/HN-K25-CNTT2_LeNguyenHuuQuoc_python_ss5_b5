while True:

    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Xem hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = int(input("Nhập lựa chọn: "))

    match choice:

        case 1:

            branch_quantity = int(
                input("Nhập số lượng chi nhánh: ")
            )

            branch_totals = []
            low_classes = []

            for branch in range(1, branch_quantity + 1):

                class_quantity = int(
                    input(
                        f"\nNhập số lớp của chi nhánh {branch}: "
                    )
                )

                total_students = 0

                for classroom in range(1, class_quantity + 1):

                    while True:

                        students = int(
                            input(
                                f"Nhập số học viên của lớp {classroom}: "
                            )
                        )

                        if students < 0:
                            print("Số học viên không hợp lệ")
                            continue

                        break

                    total_students += students

                    if students < 10:
                        low_classes.append(
                            f"Chi nhánh {branch} - Lớp {classroom}"
                        )

                branch_totals.append(total_students)

            print("\n===== BÁO CÁO THỐNG KÊ =====")

            for i in range(len(branch_totals)):

                print(
                    f"Chi nhánh {i + 1}: "
                    f"{branch_totals[i]} học viên"
                )

            max_students = max(branch_totals)

            best_branch = (
                branch_totals.index(max_students) + 1
            )

            print(
                f"\nChi nhánh có nhiều học viên nhất: "
                f"Chi nhánh {best_branch}"
            )

            if len(low_classes) > 0:

                print("\nCác lớp có sĩ số dưới 10:")

                for classroom in low_classes:
                    print(classroom)

            else:

                print(
                    "\nKhông có lớp nào dưới 10 học viên"
                )

        case 2:

            print("\n===== HƯỚNG DẪN =====")
            print("1. Chọn chức năng từ menu")
            print("2. Nhập số lượng chi nhánh")
            print("3. Nhập số lớp học")
            print("4. Nhập số học viên từng lớp")
            print("5. Hệ thống tự động thống kê")

        case 3:

            print("Thoát chương trình")
            break

        case _:

            print("Lựa chọn không hợp lệ")