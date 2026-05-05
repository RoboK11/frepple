import os
import sys
from transformers.items_transformer import ItemsTransformer
from transformers.locations_transformer import LocationsTransformer
from transformers.sales_order_transformer import SalesOrderTransformer


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(base_dir, 'input')
    output_dir = os.path.join(base_dir, 'output')
    template_dir = os.path.join(base_dir, 'template')

    transformers = [
        ItemsTransformer(input_dir, output_dir, template_dir),
        LocationsTransformer(input_dir, output_dir, template_dir),
        SalesOrderTransformer(input_dir, output_dir, template_dir)
    ]

    for transformer in transformers:
        transformer.transform()

    print('Data transformation complete!')


if __name__ == '__main__':
    main()
