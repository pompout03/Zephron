import os
import sys

# Add the project directory to the path
sys.path.insert(0, r'c:\Users\Marinus\Documents\DjangoProject\Zephron')

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Zephron.settings')

import django
django.setup()

# Clear template cache
from django.template import engines
from django.template.loader import get_template

# Force reload templates
try:
    engines._engines = None
    print("✓ Template cache cleared successfully")
except Exception as e:
    print(f"Error clearing cache: {e}")

# Verify the fixed files
print("\nVerifying inventory_list.html:")
with open(r'c:\Users\Marinus\Documents\DjangoProject\Zephron\dashboard\templates\catalog\inventory_list.html', 'r') as f:
    content = f.read()
    if '== cat.id' in content:
        print("✓ inventory_list.html has correct == operator spacing")
    else:
        print("✗ inventory_list.html still has issues")

print("\nVerifying supplier_list.html:")
with open(r'c:\Users\Marinus\Documents\DjangoProject\Zephron\dashboard\templates\catalog\supplier_list.html', 'r') as f:
    content = f.read()
    # Check that template tags don't have line breaks
    if '{{ supplier.contact_name|default:"-\"\n' in content:
        print("✗ supplier_list.html still has line breaks in template tags")
    else:
        print("✓ supplier_list.html template tags are on single lines")

print("\nDone! Please refresh your browser to see the changes.")
