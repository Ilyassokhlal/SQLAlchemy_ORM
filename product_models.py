from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from typing import Optional
from datetime import datetime


# --- Engine: Connects to a Sqlite database file ---
engine = create_engine(
    "sqlite:///product_catalog.db",
    echo = True
)


# --- Base class: all models inherit from this ---
class Base(DeclarativeBase):
    pass

# --- Defining the Category model ---

class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False, unique=True)
    description: Mapped[Optional[str]] = mapped_column(String(300))

    def __repr__(self) -> str:
        return f"Cateogry(id={self.id}, Name={self.name}, Description = {self.description})"

# --- Defining the Product model ---

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    price: Mapped[float] = mapped_column(nullable=False)
    in_stock: Mapped[bool] = mapped_column(default=True)
    category_name: Mapped[str] = mapped_column()

    def __repr__(self) -> str:
        status = "In Stock" if self.in_stock else "Out of Stock"
        return f"Product(id={self.id}, Name={self.name}, Price = {self.price}, Status = {status})"

# --- This creates all the tables that inherit from Base ---
Base.metadata.create_all(engine)
print("\nTables Created Successfully!")

# Creating a session and inserting data
with Session(engine) as session:
    # Creating 3 categories
    electronics = Category(name="Electronics", description = "All your favorite tech products in one place!")
    clothes = Category(name="Clothes", description ="Need something or looking for something new? you can find both here!")
    garden = Category(name="Garden", description ="All your needs for your green space!")

    #Adding them to the session
    session.add_all([electronics, clothes, garden])

    # Creating 6 products across all categories

    ps5 = Product(name="Ps5", price=499.99, category_name="Electronics")
    laptop = Product(name="Laptop", price=999.99, category_name="Electronics")
    shovel = Product(name="Shovel", price=19.99, category_name="Garden")
    pot = Product(name="Pot", price=5.99, category_name="Garden", in_stock = False)
    sneakers = Product(name="Sneakers", price=299.99, category_name="Clothes")
    jeans = Product(name="Jeans", price=49.99, category_name="Clothes")

    #Adding them to the session
    session.add_all([ps5, laptop, shovel, pot, sneakers, jeans])


    session.commit()

    print("\nData inserted successfully!")

# Queries
with Session(engine) as session:
    # Printing all the categories
    print("\n=== All Categories ===")
    categories = session.query(Category).all()
    for category in categories:
        print(f"  {category}")

    # Printing all products that are in stock
    print("\n=== In-Stock Products ===")
    in_stock_products = session.query(Product).filter_by(in_stock = True).all()
    for product in in_stock_products:
        print(f"  {product}")

    # Printing all products below $50
    print("\n=== Cheap Products ===")
    cheap_products = session.query(Product).filter(Product.price < 50).all()
    for product in cheap_products:
        print(f"  {product}")
