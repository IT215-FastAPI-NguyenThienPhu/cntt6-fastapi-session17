from sqlalchemy import create_engine
from supply_chain_models import Base

DATABASE_URL = "mysql+pymysql://root:123456@localhost:3306/logistics_db"

engine = create_engine(DATABASE_URL, echo=True)

def create_tables():
    print("Đang khởi tạo các bảng trong Database")
    Base.metadata.create_all(bind=engine)
    print("Khởi tạo thành công")

if __name__ == "__main__":
    create_tables()