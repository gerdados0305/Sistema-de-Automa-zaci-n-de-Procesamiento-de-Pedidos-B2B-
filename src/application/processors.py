from datetime import datetime
from src.domain.entities import Order

class OrderProcessor:

    TAX_RATE = 0.18          
    DISCOUNT_THRESHOLD = 500 
    DISCOUNT_RATE = 0.10     

    def process(self, order: Order) -> dict:

        order.validate()

        subtotal = order.total_amount()
        discount = 0.0

        if subtotal > self.DISCOUNT_THRESHOLD:
            discount = subtotal * self.DISCOUNT_RATE
        
        taxable_amount = subtotal - discount

        taxes = taxable_amount * self.TAX_RATE
        total = taxable_amount + taxes

        return {
            "orderId": order.order_id,
            "processedAt": datetime.now().isoformat(),
            "customer": {
                "name": order.customer_name,
                "email": order.customer_email.value
            },
            "items": [
                {
                    "productCode": i.code,
                    "quantity": i.quantity,
                    "unitPrice": i.unit_price,
                    "subtotal": i.subtotal()
                } for i in order.items
            ],
            "subtotal": round(subtotal, 2),
            "discount": round(discount, 2),
            "taxes": round(taxes, 2),
            "total": round(total, 2),
            "status": "PROCESSED"
        }