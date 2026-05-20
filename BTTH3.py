invoice_quantity = int(input("Nhập số lượng hóa đơn trong ca: "))

max_invoice = float(input("Nhập giá trị hóa đơn thứ 1: "))
min_invoice = max_invoice

for i in range(2, invoice_quantity + 1):
    invoice = float(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if invoice > max_invoice:
        max_invoice = invoice

    if invoice < min_invoice:
        min_invoice = invoice
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất là: {max_invoice}")
print(f"Hóa đơn có giá trị thấp nhất là: {min_invoice}")