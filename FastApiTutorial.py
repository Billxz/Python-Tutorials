# Type hint (this is to give the editor a hint about the data type of a value
# mostly in this format, variable colon data type - (first_name : str, age : int)

import asyncio
import os
from typing import Annotated
from pydantic import Field
from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from typing import Union


# def get_full_name(first_name: str, last_name: str):
#     full_name = first_name.title() + " " + last_name.title()
#     return full_name


# print(get_full_name("Bill", "Afriyie"))

# # list type hint
# # These types that have internal types are called "generic" types
# # Those internal types in the square brackets are called "type parameters".


# def process_items(items: list[str]):
#     for item in items:
#         print(item)

# # tuple and set type hints


# def process_items_t(items_t: tuple[int, int, str], items_s: set[bytes]):
#     return items_t, items_s

# # dictionary type hints
# # To define a dict, you pass 2 type parameters, separated by commas.
# # The first type parameter is for the keys of the dict.
# # The second type parameter is for the values of the dict:


# def process_items_d(prices: dict[str, float]):
#     for item_name, item_price in prices.items():
#         print(item_name)
#         print(item_price)

# # In Python 3.6 and above (including Python 3.10) you can use
# # the Union type from typing and put inside the square brackets
# # the possible types to accept.
# # from typing import Union


# def process_items_un(item: Union[int, str]):
#     print(item)


# In Python 3.10 there's also a new syntax where you can put the
# possible types separated by a vertical bar (|).

# def process_items_u(item: int | str):
#     print(item)


# You can declare that a value could have a type, like str,
# but that it could also be None.

# In Python 3.6 and above (including Python 3.10) you can
# declare it by importing and using Optional from the typing
# module.


# def say_hi(name: Optional[str] = None):
#     if name is not None:
#         print(f"Hey {name}")
#     else:
#         print("Hello World")


# Optional[Something] is actually a shortcut for
# Union[Something, None], they are equivalent.

# This also means that in Python 3.10, you can use
# Something | None:

# def say_hi_n(name: str | None = None):
#     if name is not None:
#         print(f"Hey {name}")
#     else:
#         print("Hello Big Brother")


# classes as type
# class Person:
#     def __init__(self, name: str):
#         self.name = name


# def get_person_name(one_person: Person):
#     return one_person.name


# p1 = Person("Bill")
# print(get_person_name(p1))


# from pydantic import BaseModel
# pydantic models
# Pydantic is a Python library to perform data validation.
# You declare the "shape" of the data as classes with attributes.
# Pydantic Validates data
# Pydantic Converts data when possible
# from pydantic import Field
# friends: list[int] = Field(default_factory=list)


# class User(BaseModel):
#     id: int
#     name: str = "Emmanuel"
#     signup_ts: datetime | None = None
#     # friends: list[int] = []
#     friends: list[int] = Field(default_factory=list)


# external_data = {
#     "id": "123",
#     "signup_ts": "2026-01-21 10:00",
#     "friends": [1, "2", b"3"],
# }
# user = User(**external_data)
# print(user)
# print(user.id)


# Python also has a feature that allows putting additional
# metadata in these type hints using Annotated.
# this adds additional information for fastAPI to use

# from typing import Annotated


# def say_hello(name: Annotated[str, "this is just metadata"]) -> str:
#     return f"Hello {name}"


# print(say_hello("Emmanuel"))


# name = os.getenv("MY_NAME", "World")
# print(f"Hello {name} from Python")


# Async and await
# A coroutine is a function that pauses
# and resumes an execution
# Without await the async function won't get executed


async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)
    print("Data fetched")
    return "Data"


async def you():
    result = await fetch_data()
    print(result)

asyncio.run(you())

print("\n")


async def connect_to_db():
    await asyncio.sleep(2)
    print("Connecting to DB...")
    await asyncio.sleep(2)
    print("Connected")
    return "DB_CONNECTION"


async def get_users():
    db = await connect_to_db()
    print(f"Fetching users using", db)
    await asyncio.sleep(2)
    return ["Mary", "John", "Alex"]


async def main():
    users = await get_users()
    print(users)

asyncio.run(main())
