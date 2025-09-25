
from fastapi import APIRouter
router = APIRouter()

@router.get('/hello')
async def hello():
    return {'msg': 'Hola MARTINEZ TRILLOS - Restaurante Sabor Gourmet'}
