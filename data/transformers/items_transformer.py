import os
from .base_transformer import BaseTransformer


class ItemsTransformer(BaseTransformer):
    def transform(self):
        product_path = os.path.join(self.input_dir, 'Product.csv')
        products = self.read_csv(product_path)

        major_items = []
        subclass_items = []
        product_items = []

        seen_ids = set()

        major_types = set()
        subclass_types = {}

        for product in products:
            product_id = product.get('ID', '').strip()
            product_name = product.get('NAME', '').strip()
            product_subclass = product.get('PRODUCTSUBCLASSTYPE', '').strip()
            product_major = product.get('PRODUCTMAJORTYPE', '').strip()

            if product_major:
                major_types.add(product_major)

            if product_subclass:
                subclass_types[product_subclass] = product_major

            if product_id and product_id not in seen_ids:
                seen_ids.add(product_id)
                product_items.append({
                    'Name': product_id,
                    'Description': product_name,
                    'Owner': product_subclass,
                    'Cost': '1',
                    'Last Modified': self.get_current_date(),
                    'Count Of Late Demands': '',
                    'Quantity Of Late Demands': '',
                    'Value Of Late Demand': ''
                })

        for subclass, major in subclass_types.items():
            if subclass and subclass not in seen_ids:
                seen_ids.add(subclass)
                subclass_items.append({
                    'Name': subclass,
                    'Description': subclass,
                    'Owner': major,
                    'Cost': '1',
                    'Last Modified': self.get_current_date(),
                    'Count Of Late Demands': '',
                    'Quantity Of Late Demands': '',
                    'Value Of Late Demand': ''
                })

        for major in sorted(major_types):
            if major and major not in seen_ids:
                seen_ids.add(major)
                major_items.append({
                    'Name': major,
                    'Description': major,
                    'Owner': 'All products',
                    'Cost': '1',
                    'Last Modified': self.get_current_date(),
                    'Count Of Late Demands': '',
                    'Quantity Of Late Demands': '',
                    'Value Of Late Demand': ''
                })

        all_products_item = [{
            'Name': 'All products',
            'Description': 'All products',
            'Owner': '',
            'Cost': '1',
            'Last Modified': self.get_current_date(),
            'Count Of Late Demands': '',
            'Quantity Of Late Demands': '',
            'Value Of Late Demand': ''
        }]

        items = all_products_item + major_items + subclass_items + product_items

        fieldnames = self.get_template_fieldnames('items.csv')
        output_path = os.path.join(self.output_dir, 'items.csv')
        self.write_csv(output_path, fieldnames, items)

        print(f'Generated items.csv with {len(items)} items')
