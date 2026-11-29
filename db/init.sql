CREATE TABLE category (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL UNIQUE
);

CREATE TABLE expense (
    id SERIAL PRIMARY KEY,
    amount NUMERIC(10, 2) NOT NULL CHECK (amount > 0),
    spent_on DATE NOT NULL,
    payee VARCHAR NOT NULL,
    description VARCHAR NOT NULL DEFAULT '',
    category_id INTEGER REFERENCES category (id) ON DELETE SET NULL
);

INSERT INTO category (name) VALUES
    ('Groceries'),
    ('Rent'),
    ('Car'),
    ('Insurance'),
    ('Streaming');