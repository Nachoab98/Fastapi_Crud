from sqlalchemy import create_engine, MetaData

engine = create_engine("sqlite:///./fastapi.db", connect_args={"check_same_thread": False})
meta_data = MetaData()
