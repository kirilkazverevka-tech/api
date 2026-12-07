
import json
import random
import time

def fetch_prices():
    return [
        {"id": 1, "name": "Видеокарта GeForce RTX 4070", "price": random.randint(50000, 60000), "inStock": True},
        {"id": 2, "name": "Процессор Intel Core i7", "price": random.randint(30000, 40000), "inStock": True}
    ]

if __name__ == "__main__":
    new_data = fetch_prices()
    
    with open('api/products.json', 'w', encoding='utf-8') as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)
    
    print(f"Данные обновлены: {time.ctime()}")
