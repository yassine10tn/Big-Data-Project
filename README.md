# ✈️ Airline Delay & Cancellation Analysis (2009–2018)

A Big Data analytics project focused on analyzing airline delays and flight cancellations in the United States between 2009 and 2018 using Hadoop and MapReduce with Python.

---

## 📌 Project Overview

This project processes large-scale airline datasets to extract useful insights about:

- Flight delays
- Flight cancellations
- Airline performance
- Airport efficiency
- Delay trends over the years
- Seasonal impacts on flights

The project uses a distributed computing environment with Hadoop and MapReduce to handle Big Data efficiently.

---

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Mapper & Reducer scripts |
| Hadoop | Distributed processing |
| HDFS | Distributed storage |
| Docker | Containerization |
| Docker Compose | Hadoop cluster setup |
| MapReduce | Big Data processing |
| VS Code | Development environment |

---

## 📂 Project Structure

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
```

---

## ⚙️ How the Project Works

1. The airline dataset is uploaded into HDFS.
2. Hadoop executes the MapReduce job.
3. `mapper.py` processes flight records.
4. `reducer.py` aggregates the results.
5. Hadoop generates output files containing the analysis.

---

## 🚀 Running the Project

### 1️⃣ Start Hadoop Containers

```bash
docker-compose up -d
```

---

### 2️⃣ Verify Running Containers

```bash
docker ps
```

---

### 3️⃣ Access the NameNode Container

```bash
docker exec -it namenode bash
```

---

### 4️⃣ Create HDFS Input Directory

```bash
hdfs dfs -mkdir -p /input
```

---

### 5️⃣ Upload Dataset to HDFS

```bash
hdfs dfs -put dataset.csv /input
```

---

### 6️⃣ Run MapReduce Job

```bash
mapred streaming \
-file /analyse/mapper.py \
-mapper mapper.py \
-file /analyse/reducer.py \
-reducer reducer.py \
-input /input/dataset.csv \
-output /output
```

---

### 7️⃣ Display Results

```bash
hdfs dfs -cat /output/part-00000
```

---

## 📊 Expected Analysis Results

The project can identify:

- Airlines with the highest delays
- Airports with poor performance
- Most common cancellation causes
- Delay trends by month/year
- Best and worst airline performance

---

## 🖥 Hadoop Architecture

The project uses:

- NameNode
- DataNode
- ResourceManager
- NodeManager

All services run inside Docker containers.

---

## 📸 Screenshots

You can add screenshots here later:

- Hadoop Web UI
- Docker containers
- HDFS directories
- Terminal execution
- MapReduce results

Example:

```markdown
![Hadoop UI](screenshots/hadoop-ui.png)
```

---

## 📚 Dataset

Dataset used:

**Airline Delay and Cancellation Data (2009–2018)**

Contains:
- Airlines
- Airports
- Departure delays
- Arrival delays
- Cancellation information
- Flight schedules

---

## 🎯 Project Objective

The objective of this project is to demonstrate how Big Data technologies can process and analyze massive airline datasets efficiently using distributed systems and parallel computing.

---

## 👨‍💻 Author

### Yassine Amri

- GitHub: https://github.com/yassine10tn

---

## ⭐ Repository

If you like this project, feel free to star the repository ⭐
