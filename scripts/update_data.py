import json
import random
import time

def update_prices():
    file_path = 'products.json'
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            products = json.load(f)
            
        for product in products:
            current_price = product.get('price', 10000)
            new_price = random.randint(int(current_price * 0.95), int(current_price * 1.05))
            product['price'] = new_price
            
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(products, f, ensure_ascii=False, indent=2)
            
        print(f"Цены успешно обновлены: {time.ctime()}")
        
    except FileNotFoundError:
        print("Ошибка: файл products.json не найден!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    update_prices()
