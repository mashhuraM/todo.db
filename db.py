import asyncpg
from config import DATABASE_URL

def get_connection():
    return asyncpg.create_pool(
        DATABASE_URL,
        max_size=10,
        min_size=2
    )

async def create_tables(pool):
    await pool.execute('''
    CREATE TABLE IF NOT EXISTS tasks(
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    priority INT NOT NULL DEFAULT 2 CHECK(priority IN (1,2,3)),
    is_done BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT NOW()
    );
    ''')