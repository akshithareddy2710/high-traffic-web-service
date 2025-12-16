from app.database import engine, Base
from app.models import RequestLog

Base.metadata.create_all(bind=engine)
print("✅ SQLite tables created successfully")

