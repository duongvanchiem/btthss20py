import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {
        "ticket_id": "T01",
        "buyer_name": "Nguyen Van A",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 1)
    },
    {
        "ticket_id": "T02",
        "buyer_name": "Tran Thi B",
        "price": 300.0,
        "status": "Cancelled",
        "seat": ("B", 5)
    },
    {
        "ticket_id": "T03",
        "buyer_name": "Le Van C",
        "price": 500.0,
        "status": "Booked",
        "seat": ("A", 2)
    }
]


def display_tickets(tickets):
    logging.info("User viewed ticket list.")

    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")

    for ticket in tickets:
        try:
            seat = f"{ticket['seat'][0]}-{ticket['seat'][1]}"

            status = ticket["status"]

            if status == "Cancelled":
                status += " [ĐÃ HỦY]"

            print(
                ticket["ticket_id"],
                ticket["buyer_name"],
                ticket["price"],
                seat,
                status
            )

        except KeyError as error:
            print("Lỗi: Một vé đang bị thiếu dữ liệu.")
            logging.error(
                f"Missing key while displaying ticket: {error}"
            )


def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ").strip().upper()

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print("Mã vé đã tồn tại.")

            logging.warning(
                f"Duplicate ticket ID entered: {ticket_id}"
            )
            return

    buyer_name = input("Nhập tên khách hàng: ")

    while True:
        try:
            price = float(input("Nhập giá vé: "))

            if price <= 0:
                print("Giá vé phải lớn hơn 0.")
                continue

            break

        except ValueError:
            print("Giá vé phải là số.")

            logging.warning(
                "Invalid price input while booking ticket"
            )

    area = input("Nhập khu vực ghế: ").upper()

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            break

        except ValueError:
            print("Số ghế phải là số nguyên.")

    seat = (area, seat_number)

    tickets.append({
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": seat
    })

    print("Đặt vé thành công.")

    logging.info(
        f"Booked new ticket {ticket_id} for {buyer_name}"
    )


def change_seat(tickets):
    print("\n--- ĐỔI CHỖ NGỒI ---")

    ticket_id = input(
        "Nhập mã vé cần đổi chỗ: "
    ).strip().upper()

    for ticket in tickets:

        if ticket["ticket_id"] == ticket_id:

            new_area = input(
                "Nhập khu vực ghế mới: "
            ).upper()

            while True:
                try:
                    new_number = int(
                        input("Nhập số ghế mới: ")
                    )
                    break

                except ValueError:
                    print(
                        "Số ghế phải là số nguyên."
                    )

            # tạo tuple mới
            ticket["seat"] = (
                new_area,
                new_number
            )

            print(
                f"Đã đổi sang {new_area}-{new_number}"
            )

            logging.info(
                f"Seat changed for ticket "
                f"{ticket_id} to "
                f"{new_area}-{new_number}"
            )

            return

    print("Không tìm thấy vé.")

    logging.warning(
        f"Change seat failed - Ticket {ticket_id} not found"
    )


def cancel_ticket(tickets):
    print("\n--- HỦY VÉ ---")

    ticket_id = input(
        "Nhập mã vé cần hủy: "
    ).strip().upper()

    for ticket in tickets:

        if ticket["ticket_id"] == ticket_id:

            if ticket["status"] == "Cancelled":
                print("Vé đã hủy trước đó.")
                return

            ticket["status"] = "Cancelled"

            print("Hủy vé thành công.")

            logging.warning(
                f"Ticket {ticket_id} has been cancelled."
            )

            return

    print("Không tìm thấy vé.")

    logging.warning(
        f"Cancel ticket failed - Ticket {ticket_id} not found"
    )


def calculate_total_revenue(ticket_list):
    total = 0.0

    for ticket in ticket_list:

        if ticket["status"] == "Booked":
            total += ticket["price"]

    return total


def calculate_revenue(tickets):
    print("\n--- BÁO CÁO DOANH THU ---")

    booked = 0
    cancelled = 0

    try:
        for ticket in tickets:

            if ticket["status"] == "Booked":
                booked += 1

            else:
                cancelled += 1

        total = calculate_total_revenue(tickets)

        print("Tổng số vé đã đặt:", booked)
        print("Tổng số vé đã hủy:", cancelled)
        print("Tổng doanh thu hợp lệ:", total)

        logging.info(
            f"Revenue report generated. Total: {total}"
        )

    except KeyError as error:
        print(
            "Lỗi: Một vé đang bị thiếu dữ liệu doanh thu."
        )

        logging.error(
            f"Missing key while calculating revenue: {error}"
        )


if __name__ == "__main__":

    while True:

        print("\n=== HỆ THỐNG QUẢN LÝ VÉ ===")
        print("1. Xem danh sách vé")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":
            logging.info(
                "Ticket management system closed."
            )

            print(
                "Cảm ơn bạn đã sử dụng hệ thống."
            )

            break

        else:
            print("Lựa chọn không hợp lệ.")