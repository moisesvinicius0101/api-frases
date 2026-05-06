
import random as ra
from app.data.quotes_data import quotes_db

last_id = max([q['id'] for q in quotes_db]) if quotes_db else 0

def get_random_quote():
    if not quotes_db:
        return None
    else:
        return {'quote': ra.choice(quotes_db)}
        

def get_quotes():
    return quotes_db

def get_category(category: str):
    return [quote for quote in quotes_db if quote['category'].lower() == category.lower()]

def create_new_quote(quote_data: dict):
    global last_id
    last_id += 1
    
    new_quote = {"id": last_id, **quote_data}
    quotes_db.append(new_quote)
    return new_quote

def quote_update(quote_id: int, new_data: dict):
    for quote in quotes_db:
        if quote['id'] == quote_id:
            for key, value in new_data.items():
                if key in quote:
                    quote[key] = value
            return quote 
    return None

def remove_quote(quote_id: int):
    for quote in quotes_db:
        if quote['id'] == quote_id:
            quotes_db.remove(quote)
            return True
    return False