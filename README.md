# ✈️ Airline Delay & Cancellation Analysis (2009–2018)

A Big Data analytics project focused on analyzing airline delays and flight cancellations in the United States between 2009 and 2018 using Hadoop and MapReduce with Python.

---

# 📌 Project Overview

This project processes large-scale airline datasets to extract useful insights about:

- Flight delays
- Flight cancellations
- Airline performance
- Airport efficiency
- Delay trends over the years
- Seasonal impacts on flights

The project uses a distributed computing environment with Hadoop and MapReduce to handle Big Data efficiently.

---

# 🛠 Technologies Used

- Python
- Hadoop
- HDFS
- Docker
- Docker Compose
- MapReduce
- VS Code

---

# 📂 Project Structure

```bash
PROJET/
│
├── analyse/
│   ├── mapper.py
│   └── reducer.py
│
├── dataset/
│   └── lien dataset.txt
│
├── resultats_hadoop/
│   └── output/
│       ├── _SUCCESS
│       └── part-00000
│
├── docker-compose.yml
├── hdfs-site.xml
└── README.md