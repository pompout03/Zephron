from django import forms
from products.models import Product, Supplier

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'name', 'slug', 'category', 'supplier',
            'regular_price', 'sale_price', 'cost_price',
            'sku', 'barcode', 'stock', 'track_stock', 'low_stock_threshold',
            'description', 'image', 'available'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Premium Falcon-inspired Tailwind classes
        base_classes = "block w-full px-4 py-2.5 text-sm font-medium transition-all duration-200 border rounded-xl outline-none focus:ring-4"
        
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({
                    'class': 'w-5 h-5 text-falcon-blue border-slate-300 rounded focus:ring-falcon-blue focus:ring-offset-2 transition-all cursor-pointer'
                })
            else:
                field_style = f"{base_classes} bg-white border-slate-200 text-slate-900 placeholder:text-slate-400 focus:border-falcon-blue focus:ring-falcon-blue/10"
                
                if field_name == 'image':
                    field_style = f"{base_classes} bg-slate-50 border-dashed border-2 border-slate-300 hover:border-falcon-blue hover:bg-white cursor-pointer"
                
                field.widget.attrs.update({'class': field_style})

class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = ['name', 'contact_name', 'email', 'contact_phone', 'address', 'website']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        base_classes = "block w-full px-4 py-2.5 text-sm font-medium transition-all duration-200 border rounded-xl outline-none focus:ring-4"
        
        for field_name, field in self.fields.items():
            field_style = f"{base_classes} bg-white border-slate-200 text-slate-900 placeholder:text-slate-400 focus:border-falcon-blue focus:ring-falcon-blue/10"
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({'rows': '3'})
            field.widget.attrs.update({'class': field_style})
