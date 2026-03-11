from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Todos(BaseModel):
    owner_id: str
    task: str
    is_complete: bool
    inserted_at: datetime.time


class ReadTodos(BaseModel):
    owner_id: str
    task: str
    is_complete: bool
    inserted_at: datetime.time
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    class Config:
        from_attributes = True


class AbgUsers(BaseModel):
    email: str
    mobile: int
    password: str


class ReadAbgUsers(BaseModel):
    email: str
    mobile: int
    password: str
    class Config:
        from_attributes = True


class Products(BaseModel):
    product: Optional[str]=None
    price: Optional[Union[int, float]]=None


class ReadProducts(BaseModel):
    product: Optional[str]=None
    price: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    product: Optional[str]=None
    price: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    product: Optional[str]=None
    price: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthOtpEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
