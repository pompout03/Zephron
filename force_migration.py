
import os
import sys

# Hack: modify products/models.py to REMOVE the field, make migration, then ADD it back.
models_path = r"c:\Users\Marinus\Documents\DjangoProject\Zephron\products\models.py"

with open(models_path, 'r') as f:
    original_content = f.read()

# Step 1: Remove stock field
print("Step 1: Removing stock field temporarily...")
new_content = original_content.replace("    stock = models.PositiveIntegerField(default=50) # Added for inventory tracking", "")
with open(models_path, 'w') as f:
    f.write(new_content)

os.system("python manage.py makemigrations products")

# Step 2: Add it back
print("Step 2: Adding stock field back...")
with open(models_path, 'w') as f:
    f.write(original_content)

print("Step 3: Making migration for new field (should handle default automatically as it is in code)...")
os.system("python manage.py makemigrations products")

print("Step 4: Migrating...")
os.system("python manage.py migrate products")
