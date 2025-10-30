#
#  Import LIBRARIES
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Sequence

import uvicorn
from fastapi import FastAPI  # , Depends
from sqlalchemy import Engine
from sqlmodel import Session, SQLModel, create_engine, select

#  Import FILES
from models.models import Item

# #


# SQLModel
sqlite_file_name: str = "database.db"
sqlite_url: str = f"sqlite:///{sqlite_file_name}"
engine: Engine = create_engine(url=sqlite_url, echo=True, future=True)


def create_db_and_tables() -> None:
    # The bind=engine is important for SQLModel to know which DB to connect to
    SQLModel.metadata.create_all(bind=engine)


#  FastAPI
app: FastAPI = FastAPI()  # (lifespan=lifespan)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # Startup tasks
    print("Application startup...")
    create_db_and_tables()
    yield
    # Shutdown tasks
    print("Application shutdown...")


@app.get(path="/")
def root() -> dict[str, str]:
    return {"Message": "Hello, World!"}


@app.post(path="/items/")
def create_item(item: Item) -> Item:
    with Session(bind=engine) as session:
        session.add(instance=item)
        session.commit()
        session.refresh(instance=item)
        return item


@app.get(path="/items/", response_model=list[Item])
def read_items() -> Sequence[Item]:
    with Session(bind=engine) as session:
        items: Sequence[Item] = session.exec(statement=select(Item)).all()
        return items


if __name__ == "__main__":
    uvicorn.run(app="main:app", host="0.0.0.0", port=8000, reload=True)
