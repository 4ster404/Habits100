from security import config
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(config.settings.database_url)
sessionmaker(autocommit = False, autoflush = False, bind = engine)

Base = declarative_base()

