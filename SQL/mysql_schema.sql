-- E-Commerce 360 | MySQL 8.0+
CREATE DATABASE IF NOT EXISTS ecommerce360;
USE ecommerce360;

-- Raw landing tables: import CSVs here first. Keep raw values to preserve auditability.
CREATE TABLE raw_customers (
 customer_id VARCHAR(20), first_name VARCHAR(100), last_name VARCHAR(100), email VARCHAR(255),
 phone VARCHAR(50), gender VARCHAR(30), date_of_birth VARCHAR(30), city VARCHAR(100), state VARCHAR(100),
 region VARCHAR(50), signup_date VARCHAR(30), customer_segment VARCHAR(50)
);
CREATE TABLE raw_products (
 product_id VARCHAR(20), product_name VARCHAR(255), category VARCHAR(100), subcategory VARCHAR(100),
 brand VARCHAR(100), unit_cost VARCHAR(50), list_price VARCHAR(50), supplier_id VARCHAR(20), product_status VARCHAR(50)
);
CREATE TABLE raw_orders (
 order_id VARCHAR(30), customer_id VARCHAR(20), order_date VARCHAR(40), order_status VARCHAR(50),
 sales_channel VARCHAR(100), campaign_name VARCHAR(150), shipping_city VARCHAR(100), shipping_state VARCHAR(100),
 shipping_fee VARCHAR(50), tax_amount VARCHAR(50), order_total VARCHAR(50), delivery_date VARCHAR(30)
);
CREATE TABLE raw_order_items (
 order_item_id VARCHAR(30), order_id VARCHAR(30), product_id VARCHAR(20), quantity VARCHAR(30),
 unit_price VARCHAR(50), discount_pct VARCHAR(50), line_total VARCHAR(50)
);
CREATE TABLE raw_payments (
 payment_id VARCHAR(30), order_id VARCHAR(30), payment_date VARCHAR(30), payment_method VARCHAR(100),
 payment_status VARCHAR(50), amount VARCHAR(50), transaction_reference VARCHAR(100)
);
CREATE TABLE raw_returns (
 return_id VARCHAR(30), order_id VARCHAR(30), return_date VARCHAR(30), return_reason VARCHAR(100),
 refund_amount VARCHAR(50), return_status VARCHAR(50)
);
CREATE TABLE raw_marketing_campaigns (
 campaign_id VARCHAR(20), campaign_name VARCHAR(150), channel VARCHAR(100), start_date VARCHAR(30),
 end_date VARCHAR(30), marketing_spend VARCHAR(50), target_audience VARCHAR(100)
);

-- After cleaning/validation, create typed model tables.
CREATE TABLE dim_customers (
 customer_id VARCHAR(20) PRIMARY KEY, first_name VARCHAR(100), last_name VARCHAR(100),
 email VARCHAR(255), phone VARCHAR(50), gender VARCHAR(30), date_of_birth DATE,
 city VARCHAR(100), state VARCHAR(100), region VARCHAR(50), signup_date DATE, customer_segment VARCHAR(50)
);
CREATE TABLE dim_products (
 product_id VARCHAR(20) PRIMARY KEY, product_name VARCHAR(255), category VARCHAR(100),
 subcategory VARCHAR(100), brand VARCHAR(100), unit_cost DECIMAL(12,2), list_price DECIMAL(12,2),
 supplier_id VARCHAR(20), product_status VARCHAR(50)
);
CREATE TABLE fact_orders (
 order_id VARCHAR(30) PRIMARY KEY, customer_id VARCHAR(20), order_date DATETIME, order_status VARCHAR(50),
 sales_channel VARCHAR(100), campaign_name VARCHAR(150), shipping_city VARCHAR(100), shipping_state VARCHAR(100),
 shipping_fee DECIMAL(12,2), tax_amount DECIMAL(12,2), order_total DECIMAL(12,2), delivery_date DATE,
 FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);
CREATE TABLE fact_order_items (
 order_item_id VARCHAR(30) PRIMARY KEY, order_id VARCHAR(30), product_id VARCHAR(20),
 quantity INT, unit_price DECIMAL(12,2), discount_pct DECIMAL(6,4), line_total DECIMAL(12,2),
 FOREIGN KEY (order_id) REFERENCES fact_orders(order_id),
 FOREIGN KEY (product_id) REFERENCES dim_products(product_id)
);
CREATE TABLE fact_payments (
 payment_id VARCHAR(30) PRIMARY KEY, order_id VARCHAR(30), payment_date DATE,
 payment_method VARCHAR(100), payment_status VARCHAR(50), amount DECIMAL(12,2), transaction_reference VARCHAR(100),
 FOREIGN KEY (order_id) REFERENCES fact_orders(order_id)
);
CREATE TABLE fact_returns (
 return_id VARCHAR(30) PRIMARY KEY, order_id VARCHAR(30), return_date DATE,
 return_reason VARCHAR(100), refund_amount DECIMAL(12,2), return_status VARCHAR(50),
 FOREIGN KEY (order_id) REFERENCES fact_orders(order_id)
);
CREATE TABLE dim_marketing_campaigns (
 campaign_id VARCHAR(20) PRIMARY KEY, campaign_name VARCHAR(150), channel VARCHAR(100),
 start_date DATE, end_date DATE, marketing_spend DECIMAL(12,2), target_audience VARCHAR(100)
);

-- Useful indexes for analysis
CREATE INDEX idx_orders_date ON fact_orders(order_date);
CREATE INDEX idx_orders_customer ON fact_orders(customer_id);
CREATE INDEX idx_items_product ON fact_order_items(product_id);
CREATE INDEX idx_payments_status ON fact_payments(payment_status);
CREATE INDEX idx_returns_order ON fact_returns(order_id);
