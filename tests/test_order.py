import unittest
from datetime import datetime, timedelta
from src.domain.entities import Order, Product
from src.domain.value_objects import Email
from src.domain.exceptions import ValidationError
from src.application.processors import OrderProcessor  # <--- IMPORTANTE: Agregamos esto

class TestOrderRules(unittest.TestCase):
    
    def setUp(self):

        self.valid_item = Product("P1", "Laptop", 1, 1000.0)
        self.valid_email = Email("test@test.com")
    
    def test_order_total_must_be_over_50(self):

        cheap_item = Product("P2", "Mouse", 1, 10.0)
        order = Order("1", datetime.now(), "Cliente", self.valid_email, [cheap_item])

        with self.assertRaises(ValidationError):
            order.validate()

    def test_future_date_is_invalid(self):

        tomorrow = datetime.now() + timedelta(days=1)
        order = Order("2", tomorrow, "Cliente", self.valid_email, [self.valid_item])

        with self.assertRaises(ValidationError):
            order.validate()

    def test_processor_calculates_correct_totals(self):
        
        order = Order("OK01", datetime.now(), "Cliente", self.valid_email, [self.valid_item])
        processor = OrderProcessor()

        result = processor.process(order)

        self.assertEqual(result['subtotal'], 1000.0)
        self.assertEqual(result['discount'], 100.0)
        self.assertEqual(result['taxes'], 162.0)
        self.assertEqual(result['total'], 1062.0)
        self.assertEqual(result['status'], "PROCESSED")

if __name__ == '__main__':
    unittest.main()