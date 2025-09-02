# Databricks notebook source


# COMMAND ----------

gold_df = spark.sql("""
SELECT
    ProductName,
    SUM(AvailableQuantity) AS TotalQuantity,
    AVG(MRP) AS AvgMRP,
    SUM(TotalMRP) AS TotalRevenue,
    SUM(TotalCTC) AS TotalCTCValue
FROM my_data.silver.stock_report_clean
GROUP BY ProductName
""")

gold_df.write.mode("overwrite").saveAsTable("my_data.gold.stock_report_summary")

# COMMAND ----------

print(var)

# COMMAND ----------


