
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL


DATABASE_URL = URL.create(

    drivername='postgresql+psycopg2',

    username='neondb_owner',
    password='npg_c8Y5jpHZDVeE',
    host='ep-hidden-sun-a1fw5ux9-pooler.ap-southeast-1.aws.neon.tech',
    port=5432,
    database='neondb'
)
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
