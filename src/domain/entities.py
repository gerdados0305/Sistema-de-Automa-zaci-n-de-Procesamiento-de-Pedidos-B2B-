from datetime import datetime
from typing import List
from dataclasses import dataclass, field
from src.domain.value_objects import Email
from src.domain.exceptions import ValidationError

@dataclass
class Product:
    code: str
    name: str
    quantity: int
    unit_price: float

    def subtotal(self) -> float:
        return self.quantity * self.unit_price

@dataclass
class Order:
    order_id: str
    date: datetime
    customer_name: str
    customer_email: Email
    items: List[Product] = field(default_factory=list)

    def total_amount(self) -> float:
        return sum(item.subtotal() for item in self.items)

    def validate(self):
        
        if not self.items:
            raise ValidationError("El pedido debe tener al menos un producto.")
        
        
        for item in self.items:
            if item.quantity <= 0 or item.unit_price <= 0:
                raise ValidationError(f"Producto {item.code} tiene precio o cantidad inválida.")

        
        if self.total_amount() < 50:
            raise ValidationError(f"El total del pedido es ${self.total_amount()}. El mínimo es $50.")

        
        if self.date > datetime.now():
            raise ValidationError("La fecha del pedido no puede ser futura.")