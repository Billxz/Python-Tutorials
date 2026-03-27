from typing import Optional, Annotated
from enum import Enum
from fastapi import FastAPI, Query
from pydantic import BaseModel

fake_items_db = [{"item_name": "Foo"}, {
    "item_name": "Bar"}, {"item_name": "Baz"}]


class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


class Product(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: Optional[float] = None


app = FastAPI()

# step 1: import FastAPI from fastapi
# FastAPI is a Python class that provides all the functionality for your API.
# FastAPI is a class that inherits directly from Starlette.

# step 2: create a FastAPI "instance"
# This will be the main point of interaction to create all your API.

# Step 3: create a path operation
# "Path" here refers to the last part of the URL starting from the first /.
# A "path" is also commonly called an "endpoint" or a "route".

# "Operation" here refers to one of the HTTP "methods".

# One of:

# POST: to create data.
# GET: to read data.
# PUT: to update data.
# DELETE: to delete data.
# ...and the more exotic ones:

# OPTIONS
# HEAD
# PATCH
# TRACE

# Step 4: define the path operation function¶
# This is our "path operation function":

# path: is /.
# operation: is get.
# function: is the function below the "decorator" (below @app.get("/")).

# Step 5: return the content
# You can return a dict, list, singular values as str, int, etc.

# path/ endpoint/ route ("/anything here")
# path operations (post, get, put, delete)
# decorator (@app)
# path operations function(Function below the path operations)


@app.get("/")
async def root():
    return "Message: Testing API Development"


@app.get("/items/{item_id}")
async def read_items(item_id: int):
    return {"item_id": item_id}

# Predefined values
# from enum import Enum


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}
    return {"model_name": model_name, "message": "Have some residuals"}


@app.get("/files/{file_path:path}")
def read_file(file_path: str):
    return {"file_path": file_path}

# The query is the set of key-value pairs that go after the ? in a URL, separated by & characters.


@app.get("/items1/")
async def read_item1(skip: int = 0, limit: int = 10):
    return fake_items_db[skip: skip + limit]


@app.get("items2/{item_id}")
async def read_item1(item_id: int, q: str | None = None):
    if q:
        return {"item_id": item_id, "q": q}
    return {"item_id": item_id}


@app.get("/items3/product/{item_id}")
async def read_item3(item_id: str, q: Optional[str] = None, long: bool = False):
    item = {"item_id": item_id}
    if q:
        item.update({"q": q})
    if not long:
        item.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item


@app.get("/users1/{user_id}/items4/{item_id}")
async def read_user_item(
    user_id: int, item_id: str, q: str | None = None, short: bool = False
):
    item = {"item_id": item_id, "owner_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item


@app.get("items5/{item_id}")
async def read_user_items1(
    item_id: str, needy: str, skip: int = 0, limit: int | None = None
):
    item = {"item_id": item_id, "needy": needy, "skip": skip, "limit": limit}
    return item


# A request body is data sent by the client to your API. A response body is the data your API sends to the client.
@app.post("/product/")
async def create_item(product: Product):
    item_dict = product.model_dump()
    if product.tax is not None:
        price_with_tax = product.price + product.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict

# Request body + path parameters


@app.put("/items6/{item_id}")
async def update_item(item_id: int, item: Product):
    return {"item_id": item_id, **item.model_dump()}


# Request body + path + query parameters


@app.put("/items7/{item_id}")
async def update_item(
    item_id: int, item: Product, q: Optional[str] = None
):
    item_dict = {"item_id": item_id, **item.model_dump()}
    if q:
        item_dict.update({"q": q})
    return item_dict


@app.get("/items8/")
async def read_items(q: Annotated[str | None, Query(max_length=50)] = None):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results
