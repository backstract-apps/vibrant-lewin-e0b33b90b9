

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-13a28401b23b481eb8130b2d1276c9f5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1NDk2OTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2NzAyLTJlMDEtNzMzYi1hMGNlLTQyYWRhZjczM2ZmYyJdfSwicnciOnsibnMiOlsiMDE5ZDY3MDItMmUwMS03MzNiLWEwY2UtNDJhZGFmNzMzZmZjIl19fSwicmlkIjoiODU4NzIzN2UtNDFkZS00NWVlLWFkMTQtMzZhZGE4YTIzMmNkIn0.pWceCjlr4WQSY27jPzh2X0E92PJp4IFnrvWyHYJwhCbByrzyrsBiFV4eNTPqlomCQiydAxC4hor0rhOBDuoxCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

