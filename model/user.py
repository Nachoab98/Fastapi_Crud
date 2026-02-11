from sqlalchemy import Table, Column, Integer, String
from config.db import engine, meta_data

users = Table("users", meta_data,
              Column("id", Integer, primary_key=True),
              Column("name", String(255), nullable=False),
              Column("username", String(255), nullable=False),
              Column("user_pwd", String(255), nullable=False),)
meta_data.create_all(engine)