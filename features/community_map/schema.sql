CREATE TABLE IF NOT EXISTS food_listings (
    id          SERIAL PRIMARY KEY,
    title       TEXT NOT NULL,
    description TEXT,
    place_name  TEXT NOT NULL,
    latitude    DOUBLE PRECISION NOT NULL,
    longitude   DOUBLE PRECISION NOT NULL,
    starts_at   TIMESTAMPTZ NOT NULL,
    ends_at     TIMESTAMPTZ NOT NULL,
    status      TEXT NOT NULL DEFAULT 'pending',  -- pending, active, hidden
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS food_listings_location_idx ON food_listings (latitude, longitude);
CREATE INDEX IF NOT EXISTS food_listings_ends_at_idx ON food_listings (ends_at);

CREATE TABLE IF NOT EXISTS food_listing_reports (
    id         SERIAL PRIMARY KEY,
    listing_id INTEGER NOT NULL REFERENCES food_listings (id) ON DELETE CASCADE,
    reason     TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
