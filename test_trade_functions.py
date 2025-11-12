import asyncio
from database.engine import session_maker
from database.orm_query import (
    orm_create_trade, 
    orm_get_user_trades, 
    orm_get_pending_trades,
    orm_update_trade_target_card,
    orm_accept_trade,
    orm_decline_trade,
    orm_cancel_trade,
    orm_get_trade,
    orm_delete_user_card
)

async def test_trade_functions():
    async with session_maker() as session:
        print("🧪 Тестирование функций трейдов...")
        
        # Тест 1: Создание трейда
        print("\n1. Создание трейда...")
        try:
            trade = await orm_create_trade(session, creator_id=123456, target_id=789012, creator_card_id=1)
            print(f"✅ Трейд создан с ID: {trade.id}")
        except Exception as e:
            print(f"❌ Ошибка создания трейда: {e}")
        
        # Тест 2: Получение трейдов пользователя
        print("\n2. Получение трейдов пользователя...")
        try:
            user_trades = await orm_get_user_trades(session, user_id=123456)
            print(f"✅ Найдено трейдов: {len(user_trades)}")
        except Exception as e:
            print(f"❌ Ошибка получения трейдов: {e}")
        
        # Тест 3: Получение входящих трейдов
        print("\n3. Получение входящих трейдов...")
        try:
            pending_trades = await orm_get_pending_trades(session, user_id=789012)
            print(f"✅ Найдено входящих трейдов: {len(pending_trades)}")
        except Exception as e:
            print(f"❌ Ошибка получения входящих трейдов: {e}")
        
        # Тест 4: Обновление карты цели
        print("\n4. Обновление карты цели...")
        try:
            await orm_update_trade_target_card(session, trade_id=trade.id, target_card_id=2)
            print("✅ Карта цели обновлена")
        except Exception as e:
            print(f"❌ Ошибка обновления карты цели: {e}")
        
        # Тест 5: Получение конкретного трейда
        print("\n5. Получение конкретного трейда...")
        try:
            specific_trade = await orm_get_trade(session, trade_id=trade.id)
            print(f"✅ Трейд найден: {specific_trade.id}")
        except Exception as e:
            print(f"❌ Ошибка получения трейда: {e}")
        
        print("\n🎉 Тестирование завершено!")

if __name__ == "__main__":
    asyncio.run(test_trade_functions()) 