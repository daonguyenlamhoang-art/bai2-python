# Toán tử ở đây phải sử dụng and thay cho or
# or 1 đk đúng thì sẽ True, and thì 2 đk đúng thì sẽ True

print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE.")
    if donor_age < 18:
        print("donor_age must be over 18")
    if donor_weight < 50:
        print("donor_weight must be above 50")