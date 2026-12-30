
import pandas as pd
import numpy as np

# =====================================
# 1. CREATE 1000 CUSTOMER RECORDS
# =====================================

np.random.seed(42)

df = pd.DataFrame({

    "Customer_ID": range(1, 1001),

    "Age": np.random.randint(18, 70, 1000),

    "Gender": np.random.choice(
        ["Male", "Female"], 1000
    ),

    "City": np.random.choice(
        ["Colombo", "Kandy", "Galle",
         "Jaffna", "Negombo", "Matara"], 1000
    ),

    "Income": np.random.randint(
        25000, 250001, 1000
    ),

    "Purchase_Amount": np.random.choice(
        [0, 5000, 10000, 15000, 25000,
         35000, 50000, 75000, 100000], 1000
    ),

    "Product_Category": np.random.choice(
        ["Electronics", "Clothing",
         "Food", "Furniture", "Beauty"], 1000
    )
})

print("\n================================")
print(" CUSTOMER SEGMENTATION SYSTEM")
print("================================")

print("\nCUSTOMER DATASET\n")

print(df.head(10))

print("\nTotal Customers:", len(df))


# =====================================
# 2. CUSTOMERS ABOVE AGE 40
# =====================================

age_customers = df[df["Age"] > 40]

print("\nCUSTOMERS ABOVE AGE 40\n")

print(age_customers)


# =====================================
# 3. CUSTOMERS WITH INCOME > 100000
# =====================================

high_income = df[df["Income"] > 100000]

print("\nHIGH INCOME CUSTOMERS\n")

print(high_income)


# =====================================
# 4. CUSTOMERS SPENDING > 50000
# =====================================

high_spending = df[
    df["Purchase_Amount"] > 50000
]

print("\nHIGH SPENDING CUSTOMERS\n")

print(high_spending)


# =====================================
# 5. COLOMBO CUSTOMERS
# =====================================

colombo_customers = df[
    df["City"] == "Colombo"
]

print("\nCOLOMBO CUSTOMERS\n")

print(colombo_customers)


# =====================================
# 6. HIGH INCOME + HIGH SPENDING
# =====================================

premium_customers = df[
    (df["Income"] > 100000) &
    (df["Purchase_Amount"] > 50000)
]

print("\nHIGH INCOME AND HIGH SPENDING CUSTOMERS\n")

print(premium_customers)


# =====================================
# 7. CUSTOMERS WHO NEVER PURCHASED
# =====================================

never_purchased = df[
    df["Purchase_Amount"] == 0
]

print("\nCUSTOMERS WHO NEVER PURCHASED\n")

print(never_purchased)


# =====================================
# 8. BONUS - CUSTOMER CATEGORIES
# =====================================

conditions = [

    df["Purchase_Amount"] > 50000,

    (df["Purchase_Amount"] >= 10000) &
    (df["Purchase_Amount"] <= 50000),

    df["Purchase_Amount"] < 10000

]

categories = [

    "Premium",

    "Regular",

    "Low Value"

]

# FIXED: Added default="Low Value"

df["Customer_Category"] = np.select(
    conditions,
    categories,
    default="Low Value"
)


print("\nCUSTOMER SEGMENTATION\n")

print(
    df[
        ["Customer_ID",
         "Purchase_Amount",
         "Customer_Category"]
    ].head(20)
)


print("\nCUSTOMER CATEGORY COUNTS")
print("------------------------\n")

print(
    df["Customer_Category"].value_counts()
)



print("\n=========== Customer Segmentation Report ===========\n")

print("Total Customers:", len(df))

print("Customers Above Age 40:",
      len(age_customers))

print("High Income Customers:",
      len(high_income))

print("High Spending Customers:",
      len(high_spending))

print("Colombo Customers:",
      len(colombo_customers))

print("High Income + High Spending:",
      len(premium_customers))

print("Never Purchased Customers:",
      len(never_purchased))

print("\nCUSTOMER CATEGORY SUMMARY")
print("-------------------------\n")

print(
    df["Customer_Category"].value_counts()
)


df.to_csv(
    "customer_segmentation_output.csv",
    index=False
)

print("\n\nDataset saved successfully!")
print("\n=================================================================================")

