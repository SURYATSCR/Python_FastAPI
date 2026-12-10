from dataclasses import dataclass
from pydantic import BaseModel


@dataclass
class Product():
	name: str
	id: int
	type: str
	quantity: int

	def __init__(self, name: str, id: int, type: str, quantity: int):
		self.name = name
		self.id = id
		self.type = type
		self.quantity = quantity

