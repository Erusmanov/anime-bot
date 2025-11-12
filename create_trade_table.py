import asyncio
from database.engine import session_maker
from database.models import Trade
from sqlalchemy import text

async def create_trade_table():
    async with session_maker() as session:
        # Создаем таблицу трейдов
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS trades (
            id SERIAL PRIMARY KEY,
            created TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            creator_id BIGINT NOT NULL,
            target_id BIGINT NOT NULL,
            creator_card_id INTEGER NOT NULL,
            target_card_id INTEGER,
            status TEXT DEFAULT 'pending'
        );
        """
        
        await session.execute(text(create_table_sql))
        await session.commit()
        print("Таблица трейдов создана успешно!")

if __name__ == "__main__":
    asyncio.run(create_trade_table()) 