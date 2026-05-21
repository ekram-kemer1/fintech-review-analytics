CREATE TABLE banks (
    bank_id SERIAL PRIMARY KEY,
    bank_name VARCHAR(100) UNIQUE NOT NULL
);
CREATE TABLE reviews (
    review_id SERIAL PRIMARY KEY,
    review TEXT,
    rating INT,
    date DATE,
    source VARCHAR(50),
    sentiment_label VARCHAR(20),
    sentiment_score FLOAT,

    bank_id INT,
    FOREIGN KEY (bank_id) REFERENCES banks(bank_id)
);