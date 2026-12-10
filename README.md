
<div align="center">

# 📊 Hacker News Analytics

### Technology News Intelligence & Engagement Analytics

*Transforming public technology news data into meaningful analytical insights.*

[![Live Dashboard](https://img.shields.io/badge/Live_Dashboard-Explore_Now-6366F1?style=for-the-badge&logo=googlechrome&logoColor=white)](https://saloni-1919.github.io/Hacker-News-Analytics/)
[![GitHub](https://img.shields.io/badge/Source_Code-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/saloni-1919/Hacker-News-Analytics)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

</div>

---

## 📌 Project Overview

Hacker News Analytics is an end-to-end data collection, processing and visualization platform that explores technology news, community engagement and content popularity using publicly available Hacker News data.

The project transforms raw story metadata into structured datasets and interactive visualizations, enabling users to understand engagement patterns, identify popular stories, examine score distributions and discover frequently referenced technology publications.

By combining Python-based data engineering, statistical analysis and an interactive web dashboard, the platform demonstrates how unstructured and semi-structured online information can be converted into accessible, actionable insights.

## 🌐 Live Dashboard

Explore the interactive analytics dashboard:

**[Hacker News Analytics — Live Dashboard](https://saloni-1919.github.io/Hacker-News-Analytics/)**

## 🎯 Project Objectives

- Collect publicly available technology news metadata efficiently.
- Transform raw information into clean, structured datasets.
- Identify highly engaged technology news stories.
- Analyze relationships between story scores and comment activity.
- Understand the distribution of community engagement.
- Identify frequently referenced publishing domains.
- Automate repetitive data collection and reporting tasks.
- Present statistical insights through an accessible interactive dashboard.

## ✨ Key Features

| Feature | Description |
|---|---|
| Automated Data Collection | Retrieves public story metadata through the official Hacker News API. |
| Web Scraping | Supports HTML-based data extraction using BeautifulSoup. |
| Data Validation | Identifies invalid, incomplete and duplicate records. |
| Statistical Analysis | Calculates descriptive statistics and engagement metrics. |
| Interactive Dashboard | Presents analytical findings through a responsive web interface. |
| Story Explorer | Allows users to search, filter and sort collected stories. |
| Domain Analysis | Identifies frequently appearing publishing domains. |
| Data Export | Provides structured datasets in CSV, Excel and JSON formats. |
| Automated Refresh | Supports scheduled data collection through GitHub Actions. |
| Failure Protection | Preserves the previous successful dataset when collection fails. |

## 🏗️ System Architecture

```text
              PUBLIC DATA SOURCES
                       |
          +------------+------------+
          |                         |
   Hacker News API            HTML Scraping
          |                         |
          +------------+------------+
                       |
              Python Data Pipeline
                       |
              Extraction & Validation
                       |
              Cleaning & Deduplication
                       |
               Structured Datasets
                       |
           +-----------+-----------+
           |           |           |
          CSV        Excel        JSON
           |           |           |
           +-----------+-----------+
                       |
             Interactive Dashboard
                       |
          Statistical & Visual Insights
```

The architecture separates data collection and transformation from data presentation, allowing the analytics dashboard to operate without requiring a continuously running backend server.

## 🔄 Data Engineering Pipeline

### 01 — Data Extraction

The pipeline collects publicly available story metadata from Hacker News.

Collected attributes include:

- Unique story identifier
- Story title
- Publishing domain
- Community score
- Comment count
- Story reference
- Collection timestamp

HTTP timeouts and retry mechanisms improve collection reliability and help handle temporary network failures.

### 02 — Data Cleaning and Validation

Raw records are processed before being included in the analytical dataset.

The transformation process includes:

- Duplicate record detection
- Missing-value handling
- Numeric field validation
- Domain extraction
- Invalid record filtering
- Structured data normalization

Missing scores and comment counts are excluded from their respective statistical calculations rather than incorrectly treated as zero.

### 03 — Data Transformation

Validated records are converted into structured, machine-readable datasets suitable for analysis, visualization and further processing.

The pipeline produces three complementary output formats:

| Format | Purpose |
|---|---|
| CSV | Spreadsheet analysis and data processing |
| Excel | Business reporting and tabular exploration |
| JSON | Dashboard integration and programmatic access |

### 04 — Data Presentation

The processed JSON dataset powers the interactive dashboard, allowing users to explore analytical findings through dynamic metrics, visualizations and searchable records.

## 📈 Analytics Dashboard

### Key Performance Indicators

| Metric | Analytical Purpose |
|---|---|
| Total Stories | Measures the size of the collected dataset. |
| Average Score | Represents the arithmetic mean of available story scores. |
| Median Score | Measures the central tendency of story scores with less sensitivity to extreme values. |
| Total Comments | Measures overall discussion activity within the collected dataset. |

### Top Stories Analysis

Identifies highly scored stories within the collected dataset, helping users discover content that has received significant community attention.

### Score Distribution

Groups story scores into numerical intervals to examine the distribution of popularity and identify differences between low-engagement and high-engagement stories.

This visualization provides insight into the concentration and variability of community scores.

### Domain Frequency Analysis

Identifies the most frequently appearing publishing domains within the dataset.

This helps users explore which websites, technology publications, repositories and independent sources appear most often in the collected stories.

### Score vs. Comments

A scatter plot visualizes the relationship between story scores and comment counts.

This analysis helps identify:

- Highly scored stories with limited discussion.
- Stories generating substantial discussion relative to their scores.
- General engagement patterns.
- Unusually popular or discussion-heavy stories.

The visualization supports exploratory analysis without assuming that story popularity causes discussion activity.

### Interactive Story Explorer

A searchable and sortable interface provides access to individual story records.

Users can:

- Search by story title or publishing domain.
- Filter stories by minimum score.
- Sort records by score, comment count or title.
- Access original Hacker News discussion pages.
- Download the collected datasets for further analysis.

## 📐 Statistical Methodology

| Statistical Concept | Application |
|---|---|
| Arithmetic Mean | Calculates the average available story score. |
| Median | Identifies the middle score of the observed distribution. |
| Frequency Analysis | Measures the occurrence of domains and score intervals. |
| Distribution Analysis | Examines the variation in community scores. |
| Bivariate Visualization | Explores score and comment-count relationships. |
| Exploratory Data Analysis | Supports the discovery of patterns and unusual observations. |

The analytical results describe the collected snapshot rather than the entire Hacker News population.

## ⚙️ Automation and Reliability

The project integrates an automated data collection workflow using GitHub Actions.

The workflow is designed to support:

- Scheduled data collection
- Automated data processing
- Dataset generation
- Automated testing
- Static dashboard publishing
- Collection failure handling

The previous successful dataset remains available when a new collection attempt fails, reducing the likelihood of an empty dashboard caused by temporary data-source problems.

A collection timestamp provides transparency regarding the freshness of the displayed information.

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Data extraction, transformation and processing |
| BeautifulSoup | HTML parsing and web scraping |
| OpenPyXL | Excel dataset generation |
| Hacker News API | Public story metadata collection |
| JavaScript | Interactive analytics and dashboard functionality |
| HTML5 | Dashboard structure and content |
| CSS3 | Responsive interface and visual presentation |
| JSON | Structured dashboard data exchange |
| CSV | Portable tabular datasets |
| GitHub Actions | Workflow automation and continuous integration |
| GitHub Pages | Static dashboard hosting |
| Python unittest | Automated functional testing |

## 🧪 Testing and Data Quality

The project includes six automated tests covering core pipeline functionality.

Validation areas include:

- Record validation
- Duplicate handling
- Missing-value processing
- Structured data generation
- CSV formula-injection protection
- Empty collection protection

These checks help maintain the reliability and consistency of the generated datasets.

## 📂 Project Structure

```text
Hacker-News-Analytics/
│
├── .github/
│   └── workflows/
│       └── hn-analytics-pages.yml
│
├── docs/
│   ├── data/
│   │   ├── stories.csv
│   │   ├── stories.json
│   │   └── stories.xlsx
│   │
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── hn_upgrade/
│   └── pipeline.py
│
├── tests/
│   └── test_hn_upgrade.py
│
├── requirements-hn.txt
└── README.md
```

## 📥 Dataset Access

The latest published datasets are available in multiple formats.

| Dataset | Download |
|---|---|
| CSV | [Download CSV](https://saloni-1919.github.io/Hacker-News-Analytics/data/stories.csv) |
| Excel | [Download Excel](https://saloni-1919.github.io/Hacker-News-Analytics/data/stories.xlsx) |
| JSON | [Download JSON](https://saloni-1919.github.io/Hacker-News-Analytics/data/stories.json) |

## 💡 Potential Applications

The analytical approach demonstrated in this project can be extended to several real-world use cases:

- Technology news monitoring
- Content engagement analysis
- Community interest exploration
- Digital publishing analytics
- Automated reporting
- Competitive intelligence research
- Exploratory data analysis
- Technology landscape monitoring

## 🔐 Responsible Data Usage

This project uses publicly available story metadata for analytical and portfolio purposes.

It does not collect private user information, reproduce full third-party articles or require user authentication.

Story references direct users to their corresponding Hacker News discussion pages.

The project operates as an independent analytics application and is not affiliated with Hacker News or Y Combinator.

## 📚 Data Source

**Official Hacker News API**

[Hacker News API Documentation](https://github.com/HackerNews/API)

[Hacker News Website](https://news.ycombinator.com/)

## ⚠️ Analytical Limitations

- The collected dataset represents a snapshot of available stories.
- Story scores and comment counts may change over time.
- Collection results depend on external data-source availability.
- Frequently appearing domains do not necessarily represent overall website popularity.
- Community scores indicate platform engagement rather than objective content quality.
- Observed relationships between metrics should not be interpreted as causal relationships.

## 🎓 Technical Competencies Demonstrated

- Data Engineering
- Web Scraping
- API Integration
- ETL Pipeline Development
- Data Cleaning and Transformation
- Data Quality Management
- Exploratory Data Analysis
- Descriptive Statistics
- Interactive Data Visualization
- Automated Reporting
- Continuous Integration
- Software Testing
- Responsive Web Development

## 👩‍💻 Project Development

**Saloni Nathani**

Data Engineering · Software Development · Data Analytics

This enhanced implementation builds upon an original collaborative Hacker News scraping and statistical analysis project completed in April 2025.

The original contributors and their contributions are acknowledged through the repository's historical project records.

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/saloni-1919)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/saloninathani/)
[![Portfolio](https://img.shields.io/badge/Portfolio-7C3AED?style=for-the-badge&logo=googlechrome&logoColor=white)](https://saloni-1919.github.io/saloni-portfolio/)

---

<div align="center">

### From Raw Data to Meaningful Intelligence

**Extract • Transform • Analyze • Visualize**

</div>
