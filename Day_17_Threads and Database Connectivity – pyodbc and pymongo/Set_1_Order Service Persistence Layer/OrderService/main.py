
from order_dao import OrderDAO


def main():

    dao = OrderDAO()

    # CREATE
    dao.create("Sriram", 101, 2)

    # LIST
    print("\nAll Orders:")
    for order in dao.list():
        print(order)

    # GET BY ID
    print("\nSearch Order:")
    print(dao.get_by_id(1))

    # UPDATE
    print("\nUpdating Order:")
    dao.update_status(1, "Shipped")

    print(dao.get_by_id(1))

    # DELETE
    print("\nDeleting Order:")
    dao.delete(1)

    print("\nOrders after deletion:")
    print(dao.list())


if __name__ == "__main__":
    main()
