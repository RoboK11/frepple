import os
from .base_transformer import BaseTransformer


class LocationsTransformer(BaseTransformer):
    def transform(self):
        stocking_point_path = os.path.join(self.input_dir, 'StockingPoint.csv')
        stocking_points = self.read_csv(stocking_point_path)

        locations = []

        all_locations_item = {
            'Name': 'All locations',
            'Description': '',
            'Available': '',
            'Owner': '',
            'Last Modified': self.get_current_date()
        }
        locations.append(all_locations_item)

        for point in stocking_points:
            point_id = point.get('ID', '').strip()
            point_name = point.get('NAME', '').strip()

            if point_id:
                locations.append({
                    'Name': point_id,
                    'Description': point_name,
                    'Available': 'Working Days',
                    'Owner': 'All locations',
                    'Last Modified': self.get_current_date()
                })

        fieldnames = self.get_template_fieldnames('locations.csv')
        output_path = os.path.join(self.output_dir, 'locations.csv')
        self.write_csv(output_path, fieldnames, locations)

        print(f'Generated locations.csv with {len(locations)} locations')
