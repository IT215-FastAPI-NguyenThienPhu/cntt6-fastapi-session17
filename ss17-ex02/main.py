from sqlalchemy import create_engine
from hospital_models import Base


DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/hospital_db"


engine = create_engine(DATABASE_URL)

def create_tables():
    print("Đang tạo các bảng trong database")
    Base.metadata.create_all(bind=engine)
    print("Khởi tạo bảng thành công")

if __name__ == "__main__":
    create_tables()