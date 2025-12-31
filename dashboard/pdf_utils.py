from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from django.http import HttpResponse
from io import BytesIO
from datetime import datetime


def generate_invoice_pdf(order):
    """Generate a PDF invoice for an order"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=72, leftMargin=72,
                            topMargin=72, bottomMargin=18)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=30,
    )
    
    # Add company header
    elements.append(Paragraph("ZEPHRON", title_style))
    elements.append(Paragraph("E-Commerce Platform", styles['Normal']))
    elements.append(Spacer(1, 0.2*inch))
    
    # Invoice title and number
    invoice_title = f"<b>INVOICE #{order.invoice_number or order.generate_invoice_number()}</b>"
    elements.append(Paragraph(invoice_title, styles['Heading2']))
    elements.append(Spacer(1, 0.2*inch))
    
    # Order details
    order_date = order.created.strftime('%B %d, %Y')
    order_info = f"""
    <b>Order ID:</b> #{order.id}<br/>
    <b>Order Date:</b> {order_date}<br/>
    <b>Payment Status:</b> {'Paid' if order.paid else 'Unpaid'}<br/>
    <b>Order Status:</b> {order.get_status_display()}
    """
    elements.append(Paragraph(order_info, styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Customer information
    elements.append(Paragraph("<b>Bill To:</b>", styles['Heading3']))
    customer_info = f"""
    {order.first_name} {order.last_name}<br/>
    {order.email}<br/>
    {order.phone if order.phone else 'N/A'}<br/>
    {order.billing_address or order.address}<br/>
    {order.billing_city or order.city}, {order.billing_postal_code or order.postal_code}
    """
    elements.append(Paragraph(customer_info, styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Shipping address if different
    if order.billing_address and order.billing_address != order.address:
        elements.append(Paragraph("<b>Ship To:</b>", styles['Heading3']))
        shipping_info = f"""
        {order.address}<br/>
        {order.city}, {order.postal_code}
        """
        elements.append(Paragraph(shipping_info, styles['Normal']))
        elements.append(Spacer(1, 0.3*inch))
    
    # Order items table
    data = [['Product', 'Quantity', 'Unit Price', 'Total']]
    for item in order.items.all():
        data.append([
            item.product.name,
            str(item.quantity),
            f'${item.price:.2f}',
            f'${item.get_cost():.2f}'
        ])
    
    # Add total row
    data.append(['', '', '<b>TOTAL:</b>', f'<b>${order.get_total_cost():.2f}</b>'])
    
    # Create table
    table = Table(data, colWidths=[3.5*inch, 1*inch, 1.2*inch, 1.2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -2), colors.beige),
        ('GRID', (0, 0), (-1, -2), 1, colors.black),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#f1f5f9')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, -1), (-1, -1), 12),
        ('TOPPADDING', (0, -1), (-1, -1), 12),
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 0.5*inch))
    
    # Footer
    footer_text = f"<i>Thank you for your business!</i><br/>Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
    elements.append(Paragraph(footer_text, styles['Normal']))
    
    # Build PDF
    doc.build(elements)
    
    # Get the value of the BytesIO buffer and return it
    pdf = buffer.getvalue()
    buffer.close()
    return pdf


def generate_packing_slip_pdf(order):
    """Generate a PDF packing slip for an order"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=72, leftMargin=72,
                            topMargin=72, bottomMargin=18)
    
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e40af'),
        spaceAfter=30,
    )
    
    # Header
    elements.append(Paragraph("ZEPHRON", title_style))
    elements.append(Paragraph("PACKING SLIP", styles['Heading2']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Order information
    order_info = f"""
    <b>Order ID:</b> #{order.id}<br/>
    <b>Order Date:</b> {order.created.strftime('%B %d, %Y')}<br/>
    <b>Status:</b> {order.get_status_display()}
    """
    elements.append(Paragraph(order_info, styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Shipping information
    elements.append(Paragraph("<b>Ship To:</b>", styles['Heading3']))
    shipping_info = f"""
    {order.first_name} {order.last_name}<br/>
    {order.phone if order.phone else 'N/A'}<br/>
    {order.address}<br/>
    {order.city}, {order.postal_code}
    """
    elements.append(Paragraph(shipping_info, styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Items table
    data = [['SKU', 'Product Name', 'Quantity', 'Notes']]
    for item in order.items.all():
        data.append([
            item.product.sku or 'N/A',
            item.product.name,
            str(item.quantity),
            '☐ Packed'
        ])
    
    table = Table(data, colWidths=[1.2*inch, 3.5*inch, 1*inch, 1.2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 0.5*inch))
    
    # Notes section
    elements.append(Paragraph("<b>Packing Notes:</b>", styles['Heading3']))
    elements.append(Spacer(1, 0.1*inch))
    elements.append(Paragraph("_" * 80, styles['Normal']))
    elements.append(Spacer(1, 0.1*inch))
    elements.append(Paragraph("_" * 80, styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Footer
    footer_text = f"<i>Packed by: ____________  Date: ____________</i><br/>Printed on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
    elements.append(Paragraph(footer_text, styles['Normal']))
    
    doc.build(elements)
    
    pdf = buffer.getvalue()
    buffer.close()
    return pdf
