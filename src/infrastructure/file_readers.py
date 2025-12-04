import csv
import json
from abc import ABC, abstractmethod
from datetime import datetime
from src.domain.entities import Order, Product
from src.domain.value_objects import Email

# Interfaz Base (Strategy)
class OrderReader(ABC):
    @abstractmethod
    def read(self, file_path: str) -> Order:
        pass


class CsvOrderReader(OrderReader):
    def read(self, file_path: str) -> Order:
        items = []
        order_data = None
        
        with open(file_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f, skipinitialspace=True)
            
            for row in reader:

                row = {k.strip(): v.strip() for k, v in row.items()}

                if not order_data:
                    try:
                        # Mapeamos las columnas del CSV a variables
                        order_data = {
                            'id': row['OrderId'],
                            'date': row['OrderDate'],
                            'name': row['CustomerName'],
                            'email': row['CustomerEmail']
                        }
                    except KeyError as e:
                        raise KeyError(f"Columna faltante o mal escrita en CSV: {e}")
                
                # Crear productos
                try:
                    items.append(Product(
                        code=row['ProductCode'],
                        name=row['ProductName'],
                        quantity=int(row['Quantity']),
                        unit_price=float(row['UnitPrice'])
                    ))
                except KeyError as e:
                     raise KeyError(f"Error en datos del producto: {e}")

        if not order_data:
            raise ValueError("Archivo CSV vacío")

        return Order(
            order_id=order_data['id'],
            date=datetime.strptime(order_data['date'], "%Y-%m-%d"),
            customer_name=order_data['name'],
            customer_email=Email(order_data['email']),
            items=items
        )


class JsonOrderReader(OrderReader):
    def read(self, file_path: str) -> Order:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        items = [
            Product(
                code=i['productCode'],
                name=i['productName'],
                quantity=i['quantity'],
                unit_price=i['unitPrice']
            ) for i in data['items']
        ]

        return Order(
            order_id=data['orderId'],
            date=datetime.strptime(data['orderDate'], "%Y-%m-%d"),
            customer_name=data['customer']['name'],
            customer_email=Email(data['customer']['email']),
            items=items
        )