import csv
import os
from abc import ABC, abstractmethod
from datetime import datetime


class BaseTransformer(ABC):
    def __init__(self, input_dir, output_dir, template_dir):
        self.input_dir = input_dir
        self.output_dir = output_dir
        self.template_dir = template_dir
        os.makedirs(self.output_dir, exist_ok=True)

    @abstractmethod
    def transform(self):
        pass

    def read_csv(self, filepath):
        data = []
        with open(filepath, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
        return data

    def write_csv(self, filepath, fieldnames, rows):
        with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def get_template_fieldnames(self, template_filename):
        template_path = os.path.join(self.template_dir, template_filename)
        with open(template_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            return next(reader)

    def get_current_date(self):
        return datetime.now().strftime('%Y-%m-%d')
