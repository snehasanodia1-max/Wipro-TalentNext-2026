def process_purchase_file(filename):
    items_purchased = 0
    free_items = 0
    amount_to_pay = 0
    discount = 0

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split()
            if len(parts) < 2:
                raise ValueError(f"Invalid line format: {line}")

            if parts[0] == "Discount":
                try:
                    discount = int(parts[1])
                except ValueError:
                    raise ValueError(f"Invalid discount value: {parts[1]}")
            elif parts[-1].lower() == "free":
                free_items += 1
            else:
                try:
                    price = int(parts[-1])
                except ValueError:
                    raise ValueError(f"Invalid price for item: {line}")
                items_purchased += 1
                amount_to_pay += price

    final_amount = amount_to_pay - discount
    return items_purchased, free_items, amount_to_pay, discount, final_amount


def main():
    try:
        filename = input("Enter the file name: ")

        if not filename.endswith(".txt"):
            filename += ".txt"

        items_purchased, free_items, amount_to_pay, discount, final_amount = (
            process_purchase_file(filename)
        )

        print(f"No of items purchased: {items_purchased}")
        print(f"No of free items: {free_items}")
        print(f"Amount to pay: {amount_to_pay}")
        print(f"Discount given: {discount}")
        print(f"Final amount paid: {final_amount}")

    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except ValueError as error:
        print(f"Error: {error}")
    except IOError as error:
        print(f"Error reading file: {error}")


if __name__ == "_main_":
    main()