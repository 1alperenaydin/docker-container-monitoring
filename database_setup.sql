CREATE TABLE metrics (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP NOT NULL,
    container_name VARCHAR(100) NOT NULL,
    cpu_usage DOUBLE PRECISION NOT NULL,
    memory_usage BIGINT NOT NULL
);
