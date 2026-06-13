#  Big Data Pipeline — Hadoop · MapReduce · PySpark · Streamlit

Projet académique — ISAMM L2 Big Data & IA · 2025/2026

## Stack
`Hadoop 3.2.1` · `Docker` · `PySpark` · `Streamlit` · `Python 3.12` · `Ubuntu WSL2`

## Structure
```
├── docker-compose.yml       # Cluster Hadoop (1 NameNode + 3 DataNodes)
├── mapreduce/               # 3 jobs Python sur 4M+ transactions
├── pyspark/                 # Analyse Amazon Fine Food Reviews (568K avis)
└── dashboard/               # Dashboard Streamlit
```

## Résultats clés
- **1,03 Md$** de CA analysé via MapReduce
- **63.9%** d'avis 5 étoiles sur Amazon
- Cluster Hadoop : 3 DataNodes · 2.95 TB · 0 missing blocks

## Lancer le projet
```bash
docker compose up -d                          # Démarrer le cluster
python3 pyspark/amazon_reviews_analysis.py   # Analyse PySpark
streamlit run dashboard/app.py               # Dashboard
```
