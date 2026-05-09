import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')

    DB_HOST     = os.environ.get('DB_HOST', 'localhost')
    DB_PORT     = os.environ.get('DB_PORT', '5432')
    DB_NAME     = os.environ.get('DB_NAME', 'smart_task_db')
    DB_USER     = os.environ.get('DB_USER', 'prince')        # 'postgres' se 'prince' kiya
    DB_PASSWORD = os.environ.get('DB_PASSWORD', '')          # Mac pe default password blank hota hai

    DATABASE_URL = (
        f"postgresql://prince:@localhost:5432/smart_task_db"
    )

    DEBUG = os.environ.get('DEBUG', 'True') == 'True'