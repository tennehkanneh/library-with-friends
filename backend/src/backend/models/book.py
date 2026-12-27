from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from backend.database import Base



class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    open_library_key: Mapped[str | None] = mapped_column(String(50), unique=True)
    title: Mapped[str] = mapped_column(String(500))
    author: Mapped[str | None] = mapped_column(String(300))
    first_publish_year: Mapped[int | None]
    cover_id: Mapped[int | None]

