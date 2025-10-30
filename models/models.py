#
#  Import LIBRARIES
from sqlmodel import Field, SQLModel  # pyright: ignore[reportUnknownVariableType]

#  Import FILES
# #


class Item(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: float
    is_offer: bool = False
