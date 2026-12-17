# Online Shop Price Monitor Using Hadoop

## 1. Project Overview

The **Online Shop Price Monitor** is a Big Data engineering project developed as part of the Data Engineering course at SRH University Heidelberg.

The project collects product information and prices from multiple dynamic e-commerce websites, stores the collected data in a distributed Hadoop Distributed File System (HDFS), processes the data using Python and Pandas, and loads the cleaned information into a MySQL relational database.

The system demonstrates an end-to-end data engineering pipeline, including web scraping, distributed storage, data ingestion, ETL processing, database design, and business-oriented SQL analysis.

## 2. Problem Statement

Online product prices and product information can change frequently across shopping websites.

Manually monitoring these changes across multiple websites is time-consuming and inefficient.

This project provides an automated solution to collect product information periodically, store historical price records, and organize the collected information for analysis.

## 3. Project Objectives

- Automatically collect product information from multiple dynamic websites.
- Extract product names, prices, categories, descriptions, reviews, and image information where available.
- Automate data collection using Selenium.
- Store collected CSV files and product images in Hadoop HDFS.
- Build a distributed Hadoop storage environment using Docker.
- Process and clean the collected data using Python and Pandas.
- Design a relational MySQL database with five tables.
- Perform SQL queries to answer business questions.
- Demonstrate data availability through HDFS replication and failure testing.

## 4. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Web scraping and data processing |
| Selenium | Dynamic website automation |
| Google Chrome / ChromeDriver | Headless browser execution |
| Requests | Downloading product images |
| Pandas | Data cleaning and transformation |
| Apache Hadoop | Distributed data storage |
| HDFS | Distributed file storage |
| Docker | Containerisation and service deployment |
| MySQL | Relational database |
| SQLAlchemy | Database connection and data insertion |
| PyMySQL | MySQL connectivity |
| Ubuntu | Linux environment |
| Cron | Periodic execution of the pipeline |
| GitHub | Source code management and documentation |

## 5. Websites Used

The crawler is configured to collect product information from three website environments:

1. Webscraper test website
2. Scrapingcourse product website
3. Oxylabs e-commerce scraping sandbox

These environments are used to demonstrate automated extraction from different website structures.

The crawler uses website-specific CSS selectors to identify product cards, names, prices, descriptions, reviews, and images.

## 6. System Architecture

```mermaid
flowchart TD
    A[Dynamic Shopping Websites] --> B[Selenium Web Crawler]
    B --> C[Product Data and Images]
    C --> D[Local CSV and Image Storage]
    D --> E[Hadoop HDFS]
    E --> F[Pandas ETL Pipeline]
    F --> G[Data Cleaning and Transformation]
    G --> H[MySQL Database]
    H --> I[Seven SQL Business Queries]
    I --> J[Price Analysis and Insights]
```

### Architecture Explanation

**1. Data Collection**

Selenium launches a headless Chrome browser and visits the configured shopping websites. It extracts product information using CSS selectors and handles dynamically loaded content through scrolling and pagination.

**2. Local Data Storage**

The extracted product records are saved as CSV files. Product images are downloaded and stored separately.

**3. Distributed Storage**

The collected CSV files and images are uploaded to Hadoop HDFS, where the NameNode manages filesystem metadata and DataNodes store the actual data blocks.

**4. Data Processing**

The ingestion script retrieves raw CSV data from HDFS and processes it using Pandas.

**5. Database Storage**

The cleaned and transformed records are inserted into a MySQL database containing five relational tables.

**6. Business Analysis**

SQL queries are executed against the database to analyse products, categories, websites, and prices.

## 7. Hadoop Cluster Architecture

The project uses Docker-based Hadoop deployment across the team's Ubuntu environments.

### Hadoop Components

**NameNode**
- Acts as the master service of HDFS.
- Manages filesystem metadata.
- Tracks file names, directories, block information, and DataNode locations.
- Coordinates file access and storage operations.

**DataNodes**
- Store the actual HDFS data blocks.
- Serve read and write requests.
- Maintain replicated blocks according to the configured replication factor.
- Report their status to the NameNode.

### HDFS Replication

HDFS replication improves data availability and fault tolerance.

With a replication factor of 3, HDFS aims to maintain three copies of each data block across DataNodes, subject to available nodes and storage.

If one DataNode becomes unavailable, HDFS can read another available replica. It can also restore missing replicas when the cluster has sufficient healthy DataNodes.

### Why Docker?

Docker provides isolated and consistent environments for running Hadoop services.

It allows the project to deploy and manage services such as the NameNode and DataNodes in containers with their required configurations and dependencies.

It also makes deployment and troubleshooting easier across multiple computers.

## 8. HDFS Directory Structure

The project uses the following HDFS directories:

```text
/project
    |
    |--- raw/
    |      |--- Product CSV files
    |
    |--- images/
           |--- Downloaded product images
```

The `raw` directory stores collected CSV files, while the `images` directory stores downloaded product images.

## 9. Web Crawling and Data Collection

The crawler is implemented using Python and Selenium.

### Main Features

- Headless Chrome browser automation.
- Website-specific CSS selectors.
- Automatic scrolling for dynamically loaded products.
- Pagination handling.
- Product extraction from multiple websites.
- Product image downloading using Requests.
- Duplicate control and product URL tracking.
- Timestamping of collected records.

The crawler handles different page structures through separate extraction logic for each website.

## 10. Data Pipeline and ETL Process

The pipeline follows an Extract, Transform, Load (ETL) approach.

### Extract

- Run the Selenium crawler.
- Collect product information.
- Generate CSV files.
- Download product images.
- Upload CSV files and images to HDFS.

### Transform

Pandas is used to:

- Read CSV files retrieved from HDFS.
- Convert price and review fields into numeric formats.
- Handle invalid or missing values.
- Remove records with missing essential fields.
- Remove duplicate records using product URL and scrape timestamp.
- Prepare the cleaned data for database insertion.

### Load

The transformed records are inserted into MySQL using SQLAlchemy and PyMySQL.

The database is populated using structured insert operations.

## 11. MySQL Database Design

The project uses five relational tables.

| Table | Purpose |
|---|---|
| website | Stores information about source websites |
| category | Stores product categories |
| product | Stores product details |
| price | Stores product price records and timestamps |
| media | Stores product image and media references |

### Database Relationships

- One website can contain multiple products.
- One category can contain multiple products.
- One product can have multiple price records over time.
- One product can have associated media records.

The database separates product information from historical price records to support price monitoring and analysis.

## 12. Business Questions and SQL Analysis

Seven SQL queries are designed to extract useful information from the collected product data.

The analysis focuses on questions such as:

1. What products are available across the different websites?
2. What is the minimum and maximum price within each category?
3. What is the average product price by category?
4. Which products have the highest prices?
5. How do product prices differ between websites?
6. Which products have multiple recorded prices over time?
7. How do historical price records help identify price changes?

These queries demonstrate how raw collected data can be converted into useful business information.

## 13. Automation

The pipeline can be scheduled using Linux Cron.

The configured execution interval is every three hours.

The automated workflow runs the crawler, uploads the collected data to HDFS, and executes the ingestion process.

## 14. Execution Workflow

The main pipeline is coordinated through the `run.sh` shell script.

The workflow includes:

```bash
cd ~/project
```

Navigate to the project directory.

```bash
/usr/bin/python3 crawler.py
```

Execute the Selenium crawler.

```bash
docker exec namenode hdfs dfs -mkdir -p /project/raw /project/images
```

Create the required HDFS directories.

```bash
docker exec namenode bash -c "hdfs dfs -put -f /data/raw/*.csv /project/raw/"
```

Upload CSV files to HDFS.

```bash
docker exec namenode bash -c "hdfs dfs -put -f /data/images/* /project/images/"
```

Upload product images to HDFS.

```bash
docker exec namenode hdfs dfs -count /project/raw /project/images
```

Check the HDFS directory contents and storage counts.

```bash
/usr/bin/python3 ingest.py
```

Execute the ETL and MySQL ingestion process.

## 15. Hadoop Verification and Testing

The following commands can be used to verify the Hadoop environment.

### Check Running Docker Containers

```bash
docker ps
```

Displays the running containers.

### Check DataNode Status

```bash
docker exec namenode hdfs dfsadmin -report
```

Displays the live and dead DataNodes and their storage information.

### List HDFS Files

```bash
docker exec namenode hdfs dfs -ls -R /project
```

Displays files and directories stored in HDFS.

### Check HDFS Blocks and Replicas

```bash
docker exec namenode hdfs fsck /project/raw -files -blocks -locations
```

Displays file block information and their locations.

### Fault-Tolerance Test

A DataNode can be temporarily stopped to demonstrate the availability of replicated HDFS data.

The team can then verify whether the files remain readable through another available replica.

## 16. Expected Outcomes

The completed system demonstrates:

- Automated product data collection.
- Storage of CSV files and images in HDFS.
- Distributed storage using Hadoop.
- Data processing using Pandas.
- Structured database storage using MySQL.
- Historical price record management.
- Business analysis using SQL.
- Automated periodic execution.
- HDFS data availability through replication.

## 17. Project Structure

```text
Online-shop-price-monitor/
│
├── README.md
│
├── crawler/
│   └── crawler.py
│
├── ingestion/
│   └── ingest.py
│
├── scripts/
│   └── run.sh
│
├── database/
│   └── schema.sql
│
├── docker/
│   └── docker-compose.yml
│
└── screenshots/
    ├── docker-containers.png
    ├── hadoop-report.png
    ├── hdfs-files.png
    └── redundancy-test.png
```

*Note: The structure above describes the intended organisation. Add the folders and files to GitHub only when the corresponding files actually exist.*

## 18. Conclusion

The Online Shop Price Monitor demonstrates an end-to-end Big Data engineering solution.

It combines web scraping, distributed storage, data processing, database management, and SQL analysis into one automated pipeline.

The project highlights how Hadoop HDFS and Docker can be used to manage collected data in a distributed environment, while Python and MySQL support data transformation and structured analysis.

## 19. Academic Information

**University:** SRH University Heidelberg  
**Course:** Data Engineering  
**Project:** Online Shop Price Monitor Using Hadoop  
**Project Type:** Group Project
