-- Inspect US EPA PPLS Pesticide Label Rules Sample Dataset sample locally with DuckDB
DESCRIBE SELECT * FROM 'data/sample.parquet';
SELECT * FROM 'data/sample.parquet' LIMIT 15;
