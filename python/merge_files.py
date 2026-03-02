import pandas as pd

customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
geolocation = pd.read_csv("data/raw/olist_geolocation_dataset.csv")
order_items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
order_payments = pd.read_csv("data/raw/olist_order_payments_dataset.csv")
order_reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
sellers = pd.read_csv("data/raw/olist_sellers_dataset.csv")
product_category_name_translation = pd.read_csv("data/raw/product_category_name_translation.csv")

print("customers", customers.shape)
print("geolocation:", geolocation.shape)
print("order_items:", order_items.shape)
print("order_payments:", order_payments.shape)
print("order_reviews:", order_reviews.shape)
print("Orders:", orders.shape)
print("products:", products.shape)
print("sellers:", sellers.shape)
print("product_category_name_translation:", product_category_name_translation.shape)

orders_items = orders.merge(order_items, on="order_id", how="left")
print("After orders + items:", orders_items.shape)

orders_items_payments = orders_items.merge(order_payments, on="order_id", how="left")
print("After orders_items + order_payments:", orders_items_payments.shape)

full_df = orders_items_payments.merge(customers, on="customer_id", how="left")
print("After orders_items_payments + customers:", full_df.shape)

full_df = full_df.merge(products, on="product_id", how="left")
print("After full_df + products", full_df.shape)

full_df = full_df.merge(sellers, on="seller_id", how="left")
print("After full_df + sellers", full_df.shape)

full_df.to_csv("data/dirty_orders_dataset.csv", index=False)