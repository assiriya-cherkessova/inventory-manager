class InventoryManager:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, quantity):
                # Здесь нужно добавить проверку: if price < 0: raise ValueError
        item = {
            "name": name,
            "price": price,
            "quantity": quantity
        }
        self.items.append(item)

    def display_items(self):
        if not self.items:
            print("Склад пуст.")
            return

        for item in self.items:
            print(
                f"{item['name']} | "
                f"Цена: {item['price']} | "
                f"Количество: {item['quantity']}"
            )

            # TODO: добавить проверку на отрицательную цену.
    # FIXME: возможно переполнение.
    def calculate_total_value(self):
        total = 0
        for item in self.items:
            total += item["price"] * item["quantity"]
        return total


def main():
    inventory = InventoryManager()

    while True:
        print("\nСистема учёта товаров на складе")
        print("1. Добавить товар")
        print("2. Показать список товаров")
        print("3. Рассчитать общую стоимость")
        print("4. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            name = input("Название товара: ")
            price = float(input("Цена товара: "))
            quantity = int(input("Количество: "))
            inventory.add_item(name, price, quantity)
            print("Товар добавлен.")

        elif choice == "2":
            inventory.display_items()

        elif choice == "3":
            total = inventory.calculate_total_value()
            print(f"Общая стоимость товаров: {total:.2f}")

        elif choice == "4":
            break

        else:
            print("Неверная команда.")


if __name__ == "__main__":
    main()
