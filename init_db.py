import asyncio
from models import init_orm

asyncio.run(init_orm())
