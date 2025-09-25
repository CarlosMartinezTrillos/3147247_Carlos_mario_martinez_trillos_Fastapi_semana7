
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, desc
from app.db.models_tipo_a import Plato
from typing import List, Optional

class TipoAQueries:

    @staticmethod
    async def get_platos_by_categoria(session: AsyncSession, categoria: str, limit: int = 50, offset: int = 0) -> List[Plato]:
        query = select(Plato).where(Plato.categoria == categoria).order_by(desc(Plato.fecha_creacion)).limit(limit).offset(offset)
        result = await session.execute(query)
        return result.scalars().all()
