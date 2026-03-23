from dataclasses import dataclass
from turtle import st


@dataclass
class Categories:
    id_: int
    name: str


@dataclass
class Producers:
    id_: int
    name: str


@dataclass
class Units:
    id_: int
    name: str


@dataclass
class Creator:
    id_: int
    name: str


@dataclass
class Deliveries:
    id_: int
    post: int
    street: str
    building: str


@dataclass
class Products:
    article: str
    name: str
    unit_id: int
    price: int
    producer_id: int
    creator_id: int
    category_id: int
    discount: int
    count: int
    description: str
    photo_url: str


@dataclass
class ProductsView:
    article: str
    name: str
    unit: str
    price: int
    producer: str
    creator: str
    category: str
    discount: int 
    count: int
    description: str
    photo_url: str


@dataclass
class Roles:
    id_: int
    name: str


@dataclass
class Users:
    id_: int
    fio: str
    role_id: int
    login: str
    password: str


@dataclass
class UserView:
    id_: int
    fio: str
    role: str
    login: str
    password: str


@dataclass
class Statuses:
    id_: int
    name: str
    

@dataclass
class Orders:
    id_: int
    create_date: str
    delivery_date: str
    customer_id: int
    code: int
    status_id: int
   

@dataclass
class OrdersView:
    id_: int
    create_date: str
    delivery_date: str
    customer_id: int
    code: int
    status: str
 
    
@dataclass
class OrdersProducts:
    id_: int
    order_id: int
    product_id: int
    count: int


@dataclass
class OrderProductsView:
    id_: int
    order_id: str
    product: str
    count: int
