

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-eeb39e1ccb17483c98190414ca4204fc-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY3NTU3MjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRhZWU0LWMwMDEtNzVjNy1iNGUwLTJhYTRhM2Q2ZDBmMiJdfSwicnciOnsibnMiOlsiMDE5ZGFlZTQtYzAwMS03NWM3LWI0ZTAtMmFhNGEzZDZkMGYyIl19fSwicmlkIjoiMDhhNDlhMjktNWRiYS00MTI3LTg3OGUtMWJjOWZjZDRlYjE4In0.2jAYDUXjtOMyGmieUAqm9FXGu0iWk_BetihONG2hCxq1VqyKlk370PsAHrPFFrKDwNy1Ig3mM5myCHXcruagDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

