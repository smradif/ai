# type: ignore
create_vendors_sql = """CREATE TABLE IF NOT EXISTS vendors(
                     id SERIAL PRIMARY KEY,
                     name VARCHAR(100) NOT NULL UNIQUE
                 )"""

insert_vendors_sql = """INSERT INTO vendors(name)
                     SELECT vendor_name
                     FROM (VALUES ('OpenAI'), ('Claude')) AS seed(vendor_name)
                     WHERE NOT EXISTS (
                         SELECT 1 FROM vendors AS existing
                         WHERE existing.name = seed.vendor_name
                     )"""


create_table_sql = """CREATE TABLE IF NOT EXISTS chat_history(
                             id SERIAL PRIMARY KEY,
                             title VARCHAR(255) NOT NULL,
                             conversation TEXT NOT NULL,
                             user_id INTEGER NOT NULL,
                             vendor_id INTEGER NOT NULL,
                             session_id VARCHAR(255) UNIQUE,
                             created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                         )"""

select_vendors_sql = """SELECT id, name FROM vendors"""

select_chat_sql = """SELECT id, title, conversation, vendor_id, user_id FROM chat_history WHERE id=$1"""

select_chat_ordered_by_date_sql = """SELECT id, title FROM chat_history WHERE user_id=$1 and vendor_id=$2 ORDER BY created_at DESC"""

save_chat_sql = """INSERT INTO chat_history(title, conversation, user_id, vendor_id, session_id)
                         VALUES($1, $2, $3, $4, $5)
                         ON CONFLICT (session_id) DO UPDATE SET conversation = EXCLUDED.conversation
                         RETURNING id, user_id, vendor_id, title, conversation"""
