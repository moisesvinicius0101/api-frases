

from fastapi import APIRouter, status, HTTPException
from app.services.quote_service import get_random_quote, get_quotes, get_category, create_new_quote, quote_update, remove_quote
from app.schemas.quote import Quote
router = APIRouter(prefix='/quotes', tags=['Quotes'])

# Quotes endpoints
@router.get('/random', status_code=status.HTTP_200_OK)
async def get_random():
    quote_random = get_random_quote()
    if not quote_random:
        raise HTTPException(status_code=404, detail='Not found')
    return quote_random

@router.get('/', status_code=status.HTTP_200_OK)
async def get_quote_all():
    return get_quotes()

@router.get('/{category}', status_code=status.HTTP_200_OK)
async def get_quoetes_category(category: str):
    quotes = get_category(category)
    if not quotes:
        raise HTTPException(status_code=404, detail='Category not found')
    return quotes

@router.post('/', status_code=status.HTTP_201_CREATED)
async def create_quote(quote: Quote):
    return create_new_quote(quote.dict(exclude={'id'}))

@router.put('/{quote_id}', status_code=status.HTTP_200_OK)
async def update_quote(quote_id: int, quote: Quote):
    updated_quote = quote_update(quote_id, quote.dict(exclude_unset=True))
    if not updated_quote:
        raise HTTPException(status_code=404, detail='Quote not found')
    return updated_quote

@router.delete('/{quote_id}', status_code=status.HTTP_200_OK)
async def delete_quote(quote_id: int):
    result = remove_quote(quote_id)
    if not result:
        raise HTTPException(status_code=404, detail='Quote not found')
    return result