import os
import sys

os.environ['POSTGRES_HOST'] = 'localhost'
os.environ['POSTGRES_PORT'] = '5432'
os.environ['POSTGRES_USER'] = 'postgres'
os.environ['POSTGRES_PASSWORD'] = 'P@ssw0rd'
os.environ['POSTGRES_DBNAME'] = 'frepple'

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "freppledb.settings")

import django
django.setup()

from django.core.management import execute_from_command_line
execute_from_command_line(['frepplectl.py', 'loaddata', 'demo'])
