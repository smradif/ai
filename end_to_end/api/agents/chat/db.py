# type: ignore

from typing import Optional
from pydantic import BaseModel, ConfigDict
import asyncpg
from .constants import (
    create_table_sql,
    insert_vendors_sql,
    create_vendors_sql,
    select_vendors_sql,
    select_chat_sql,
    select_chat_ordered_by_date_sql,
    save_chat_sql,
)


class Vendor(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class BasicChat(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str


class Chat(BasicChat):
    model_config = ConfigDict(from_attributes=True)
    conversation: str
    vendor_id: int
    user_id: int


class ChatDatabase:
    def __init__(self, pool: Optional[asyncpg.Pool]):
        self.pool = pool

    async def _create_chat_tables(self, conn: asyncpg.Connection) -> None:

        await conn.execute(create_vendors_sql)

        await conn.execute(insert_vendors_sql)

        await conn.execute(create_table_sql)

    async def get_vendors(self) -> Optional[list[Vendor]]:
        try:
            async with self.pool.acquire() as conn:
                await self._create_chat_tables(conn)
                vendors = await conn.fetch(select_vendors_sql)
                return [Vendor(**dict(vendor)) for vendor in vendors]
        except Exception as error:
            print(error)
            return None

    async def get_chat(self, id: int):
        chat = None
        try:
            async with self.pool.acquire() as conn:
                await self._create_chat_tables(conn)
                chat = await conn.fetchrow(select_chat_sql, id)
                return Chat(**dict(chat))
        except Exception as error:
            print(error)
        finally:
            return chat

    async def get_chats(self, user_id: int, vendor_id: int):
        chats = None
        try:
            async with self.pool.acquire() as conn:
                await self._create_chat_tables(conn)
                chats = await conn.fetch(
                    select_chat_ordered_by_date_sql, user_id, vendor_id
                )
                return [BasicChat(**dict(chat)) for chat in chats]
        except Exception as error:
            print(error)
        finally:
            return chats

    async def save_chat(
        self,
        user_id: int,
        title: str,
        conversation: str,
        vendor_id: int,
        session_id: Optional[str] = None,
    ):
        chat = None
        try:
            async with self.pool.acquire() as conn:
                await self._create_chat_tables(conn)
                chat = await conn.fetchrow(
                    save_chat_sql, title, conversation, user_id, vendor_id, session_id
                )
                return Chat(**dict(chat))
        except Exception as error:
            print(error)
        finally:
            return chat
