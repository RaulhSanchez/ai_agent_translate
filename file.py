# file.py

def process_orders(orders, tax_rate=0.21, discount_threshold=100):
    """
    Procesa una lista de órdenes de compra y devuelve un resumen.

    Parámetros:
    - orders: lista de diccionarios con keys 'item', 'quantity' y 'price'
    - tax_rate: porcentaje de impuestos aplicado a cada orden
    - discount_threshold: importe mínimo para aplicar un descuento del 10%

    Retorna:
    - dict con keys 'total_before_tax', 'total_tax', 'total_discount', 'total_final'
    """
    if not isinstance(orders, list):
        raise ValueError("Orders debe ser una lista de diccionarios")

    # ✅ Nuevo control: manejar lista vacía
    if not orders:
        return {
            'total_before_tax': 0,
            'total_tax': 0,
            'total_discount': 0,
            'total_final': 0
        }

    total_before_tax = 0
    total_tax = 0
    total_discount = 0

    for order in orders:
        try:
            subtotal = order['quantity'] * order['price']
        except KeyError:
            print(f"Orden inválida: {order}")
            continue

        # ⚠️ Nuevo control: evitar valores negativos
        if order['quantity'] < 0 or order['price'] < 0:
            print(f"⚠️ Orden con valores negativos ignorada: {order}")
            continue

        # Aplicar descuento si aplica
        discount = 0
        if subtotal >= discount_threshold:
            discount = subtotal * 0.1
        total_discount += discount

        subtotal_after_discount = subtotal - discount
        tax = subtotal_after_discount * tax_rate
        total_before_tax += subtotal_after_discount
        total_tax += tax

    total_final = total_before_tax + total_tax

    summary = {
        'total_before_tax': round(total_before_tax, 2),
        'total_tax': round(total_tax, 2),
        'total_discount': round(total_discount, 2),
        'total_final': round(total_final, 2)
    }

    return summary
