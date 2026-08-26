# 🎵 Music Data Analysis & Power BI Dashboard

## 📌 Project Overview

**Music Project** is a data analysis and visualization project focused on exploring music streaming data and identifying meaningful patterns across **artists, genres, release years, streams, song duration, and popularity**.

The project uses **Python for data analysis and exploration** and **Power BI for interactive dashboard development**. The main goal is to transform raw music data into clear and actionable insights through data cleaning, analysis, visualization, and dashboard reporting.

---

## 🎯 Project Objectives

* Analyze music streaming performance.
* Identify the most popular artists and songs.
* Compare streaming numbers across different genres.
* Analyze music trends by release year.
* Understand the relationship between song duration and streams.
* Analyze popularity scores.
* Create meaningful visualizations from the dataset.
* Build an interactive **Power BI dashboard** for business-style reporting.

---

## 📊 Dataset

The dataset contains information about music tracks, including:

| Column         | Description                   |
| -------------- | ----------------------------- |
| `Track_ID`     | Unique ID of each track       |
| `Track_Name`   | Name of the song              |
| `Artist`       | Artist who performed the song |
| `Genre`        | Music genre                   |
| `Release_Year` | Year the song was released    |
| `Duration_Min` | Song duration in minutes      |
| `Streams`      | Number of streams             |
| `Popularity`   | Popularity score of the song  |

### Sample Data

| Track_ID | Track_Name | Artist       | Genre   | Release_Year | Duration_Min |       Streams | Popularity |
| -------: | ---------- | ------------ | ------- | -----------: | -----------: | ------------: | ---------: |
|        1 | Song_1     | Doja Cat     | Hip Hop |         2019 |         2.72 | 2,305,281,088 |         86 |
|        2 | Song_2     | Shawn Mendes | Hip Hop |         2021 |         2.44 | 2,890,005,234 |         68 |
|        3 | Song_3     | Lil Nas X    | Latin   |         2017 |         3.64 | 2,876,172,795 |        100 |
|        4 | Song_4     | Drake        | Latin   |         2022 |         3.32 |    61,080,644 |         93 |
|        5 | Song_5     | Travis Scott | Indie   |         2021 |         3.02 | 2,243,805,573 |         90 |

---

## 🛠️ Tools & Technologies

### Python

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

### Data Analysis

* Data Cleaning
* Exploratory Data Analysis (EDA)
* Descriptive Statistics
* GroupBy Analysis
* Correlation Analysis
* Trend Analysis

### Visualization

* Matplotlib
* Seaborn
* Power BI

### Dashboard

* Microsoft Power BI
* Power Query
* DAX
* Interactive Charts & KPIs

---

## 🔄 Project Workflow

```text
Raw Dataset
     ↓
Data Cleaning
     ↓
Data Exploration
     ↓
Exploratory Data Analysis
     ↓
Data Visualization
     ↓
Power BI Data Preparation
     ↓
DAX Measures
     ↓
Interactive Dashboard
     ↓
Music Insights
```

---

## 🧹 Data Cleaning

The dataset was prepared before analysis by performing common data-cleaning operations such as:

* Checking for missing values.
* Checking duplicate records.
* Verifying data types.
* Validating numerical columns.
* Checking unusual or inconsistent values.
* Formatting the dataset for analysis.
* Preparing the data for Power BI visualization.

---

## 🔎 Exploratory Data Analysis

The analysis focuses on questions such as:

1. Which artists have the highest number of streams?
2. Which songs are the most popular?
3. Which genres generate the most streams?
4. Which year had the highest number of releases?
5. What is the average song duration?
6. Is there a relationship between popularity and streams?
7. Which artists have the highest average popularity?
8. Which genre has the highest average popularity?
9. Do longer songs receive more streams?
10. Which songs are the top performers?

---

## 📈 Power BI Dashboard

An interactive **Power BI dashboard** was created to provide a visual overview of the music dataset.

### Dashboard KPIs

The dashboard can include important KPIs such as:

* 🎵 Total Songs
* 👨‍🎤 Total Artists
* 🎧 Total Streams
* ⭐ Average Popularity
* ⏱️ Average Song Duration
* 🎼 Total Genres

### Dashboard Visualizations

The dashboard includes analysis such as:

* **Top Artists by Streams**
* **Top Songs by Streams**
* **Streams by Genre**
* **Popularity by Genre**
* **Songs Released by Year**
* **Streams vs Popularity**
* **Song Duration Analysis**
* **Artist Performance**

### Interactive Features

* Genre slicer
* Artist slicer
* Release year filter
* Interactive charts
* KPI cards
* Drill-down analysis

---

## 💡 Key Insights

The project helps identify:

* High-performing artists based on streaming numbers.
* Genres with stronger streaming performance.
* Highly popular songs.
* Changes in music releases over time.
* Differences between popularity and actual streaming performance.
* Potential relationships between song characteristics and performance.

> **Note:** Final insights and numerical findings should be updated based on the complete dataset and your Power BI dashboard results.

---

## 📁 Project Structure

```text
music_project/
│
├── data/
│   └── music_dataset.csv
│
├── notebooks/
│   └── music_analysis.ipynb
│
├── powerbi/
│   └── music_dashboard.pbix
│
├── images/
│   └── dashboard.png
│
├── README.md
│
└── requirements.txt
```

---

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/music_project.git
```

### 2. Navigate to the Project

```bash
cd music_project
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

### 4. Run the Analysis

Open the Jupyter Notebook:

```bash
jupyter notebook
```

Then open:

```text
music_analysis.ipynb
```

### 5. Open the Power BI Dashboard

Open the `.pbix` file using **Microsoft Power BI Desktop**.

---

## 📊 Skills Demonstrated

This project demonstrates practical experience in:

* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis
* Python Programming
* Pandas
* Data Visualization
* Statistical Analysis
* Power BI
* Power Query
* DAX
* Dashboard Development
* Data Storytelling
* Business Insights

---

## 👨‍💻 About the Project

This project was created as part of my **Data Analytics learning and portfolio development** to demonstrate how raw datasets can be transformed into meaningful insights using Python and Power BI.

My approach focuses on three main stages:

**Clean → Analyze → Visualize**

The objective is not only to create charts but to understand the data, identify patterns, and communicate insights clearly.

---

## 📌 Future Improvements

* Add a larger real-world music dataset.
* Perform advanced statistical analysis.
* Build predictive models for song popularity.
* Analyze artist-level performance over time.
* Add more advanced DAX measures.
* Improve Power BI dashboard interactivity.
* Deploy the dashboard or publish project insights online.

---

## ⭐ Conclusion

The **Music Data Analysis & Power BI Dashboard** project demonstrates an end-to-end data analytics workflow, starting from raw music data and progressing through data cleaning, exploratory analysis, visualization, and interactive dashboard development.

It provides practical experience in using **Python, Pandas, Matplotlib, Seaborn, Power BI, Power Query, and DAX** to convert data into understandable and actionable insights.

---

### 🔗 Project

**Project Name:** `music_project`

**Category:** Data Analysis / Data Visualization

**Tools:** Python • Pandas • Matplotlib • Seaborn • Power BI • DAX

**Focus:** Music Streaming Analysis & Interactive Dashboard
