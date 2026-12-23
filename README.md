
# AI-Powered E-commerce Data Analytics Agent

## Project Overview
An end-to-end data engineering and AI project
that processes e-commerce data and uses a local
AI model to answer business questions.

## Technologies
- Python
- Pandas
- PostgreSQL
- Ollama
- Qwen3 4B
- FastAPI
- Streamlit
- Git and GitHub

## Project Goals
- Build an ETL pipeline.
- Store and validate e-commerce data.
- Integrate a local AI model.
- Build an AI analytics agent.
- Provide business insights through an API and dashboard.

## Dataset

Source: UCI Online Retail Dataset

https://archive.ics.uci.edu/dataset/352/online+retail

A sample of 100 records is included in data/sample/.
The complete dataset is stored locally and is not committed.

## SQL Analytics using PostgreSQL

Successfully completed SQL analysis on 524,878 cleaned e-commerce transaction records.

### Business Insights

1. **Top country by revenue:** United Kingdom
2. **Top product by revenue:** Dotcom Postage
3. **Top product by quantity sold:** Paper Craft
4. **Highest-revenue month:** December 2010
5. **Highest-spending customer:** Customer ID 14646

### Business Performance Metrics

| Metric | Result |
|---|---:|
| Total orders | 19,960 |
| Total sales revenue | £10,642,110.80 |
| Average order value | £533.17 |

### SQL Skills Demonstrated

- GROUP BY and ORDER BY
- SUM, COUNT, AVG
- DATE_TRUNC and TO_TIMESTAMP
- Subqueries
- NULL handling
- Revenue and customer analysis