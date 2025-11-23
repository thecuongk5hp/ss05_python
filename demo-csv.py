import csv
# Thao tac doc file csv
with open("product.csv", mode="r", encoding="uft-8") as product_files:
    products = csv.reader(product_files)
    for product in products:
        print(product)

# Thao tac ghi file
with open("user.csv", mode="w", newline="", encoding="utf-8") as file:
    witer = csv.writer(file)
    witer.writerow(["Id", "Name", "Age", "Email"])
    witer.writerow([1, "NVA", 21, "nva@gmail.com"])
    witer.writerow([2, "NVB", 21, "nvb@gmail.com"])
    witer.writerow([3, "NVC", 21, "nvc@gmail.com"])