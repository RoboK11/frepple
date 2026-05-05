import os
from .base_transformer import BaseTransformer


class SalesOrderTransformer(BaseTransformer):
    def transform(self):
        customer_order_path = os.path.join(self.input_dir, 'CustomerOrder.csv')
        customer_orders = self.read_csv(customer_order_path)

        sales_orders = []

        for order in customer_orders:
            order_id = order.get('ID', '').strip()
            product_id = order.get('PRODUCTID', '').strip()
            location_id = order.get('STOCKINGPOINTID', '').strip()
            quantity = order.get('QUANTITY', '').strip()
            order_date = order.get('ORDERDATE', '').strip()

            if order_id:
                sales_orders.append({
                    'Name': order_id,
                    'Item': product_id,
                    'Location': location_id,
                    'Customer': 'Generic customer',
                    'Status': 'open',
                    'Quantity': quantity,
                    'Due': order_date,
                    'Delay': '',
                    'Planned Quantity': '',
                    'Quantity Planned Short': '',
                    'Delivery Date': '',
                    'Priority': '10',
                    'Last Modified': self.get_current_date()
                })

        fieldnames = self.get_template_fieldnames('sales orders.csv')
        output_path = os.path.join(self.output_dir, 'sales orders.csv')
        self.write_csv(output_path, fieldnames, sales_orders)

        print(f'Generated sales orders.csv with {len(sales_orders)} sales orders')
