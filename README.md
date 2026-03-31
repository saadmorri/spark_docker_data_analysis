# Spark Data Analysis with Docker

## 🚀 Project Overview

This project demonstrates how to run Apache Spark locally using Docker and perform large-scale data analysis on a real-world dataset.

The analysis is implemented using:

* Spark DataFrame API
* Spark SQL

Results are displayed in the console and saved in Parquet format.

---

## 🛠 Technologies Used

* Apache Spark
* PySpark
* Docker & Docker Compose
* Python

---

## 📥 Dataset Download

The dataset is too large to be included in this repository.

Download it from:
https://data.cityofnewyork.us/api/views/erm2-nwe9/rows.csv?accessType=DOWNLOAD

After downloading, place it in:

data/311.csv

---

## 📁 Project Structure

spark_assignment/
├── docker-compose.yml
├── README.md
├── spark_ui.png
├── jobs/
│   └── analysis.py
├── data/
│   └── 311.csv

---

## ⚙️ How to Run

```bash
docker-compose up -d
docker exec -it spark_assignment-spark-1 /opt/spark/bin/spark-submit /jobs/analysis.py
```

---

## 📊 Questions Answered

1. Top complaint types
2. Top agencies
3. Requests per month
4. Requests per borough
5. Requests by hour

---

## 💾 Output

Parquet file is saved in:

/data/output_parquet

---

## 🧩 Schema

The dataset schema is inferred and printed using `printSchema()` to inspect column types and structure.

---

## 📸 Spark UI

![Spark UI](spark_ui.png)

---

## 📝 Write-up

### What was fast

Group-by operations on categorical columns were efficient.

### What was slow

Timestamp parsing and time-based transformations required additional processing time.

### Observations

Real-world datasets may contain missing or inconsistent values, requiring preprocessing before analysis.
