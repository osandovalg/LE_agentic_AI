import re
from datetime import datetime


def calcular_total_ventas(registros):
    total = 0
    for r in registros:
        if r.get("monto"):
            total += r["monto"]
    return round(total, 2)


def calcular_total_compras(registros):
    total = 0
    for r in registros:
        if r.get("monto"):
            total += r["monto"]
    return round(total, 2)


def generar_reporte(registros, titulo):
    temporal = []
    lineas = []
    lineas.append("=" * 40)
    lineas.append(titulo.upper())
    lineas.append("Generado: " + datetime.now().strftime("%Y-%m-%d %H:%M"))
    lineas.append("=" * 40)
    ventas = [r for r in registros if r.get("tipo") == "venta"]
    compras = [r for r in registros if r.get("tipo") == "compra"]
    lineas.append("Ventas registradas: " + str(len(ventas)))
    lineas.append("Compras registradas: " + str(len(compras)))
    total_ventas = calcular_total_ventas(ventas)
    total_compras = calcular_total_compras(compras)
    lineas.append("Total ventas: " + str(total_ventas))
    lineas.append("Total compras: " + str(total_compras))
    balance = total_ventas - total_compras
    lineas.append("Balance: " + str(balance))
    if balance > 0:
        lineas.append("Estado: positivo")
    elif balance < 0:
        lineas.append("Estado: negativo")
    else:
        lineas.append("Estado: neutro")
    lineas.append("-" * 40)
    lineas.append("Detalle de ventas")
    for v in ventas:
        cliente = v.get("cliente", "sin cliente")
        monto = v.get("monto", 0)
        lineas.append(" - " + cliente + ": " + str(monto))
    lineas.append("-" * 40)
    lineas.append("Detalle de compras")
    for c in compras:
        proveedor = c.get("proveedor", "sin proveedor")
        monto = c.get("monto", 0)
        lineas.append(" - " + proveedor + ": " + str(monto))
    lineas.append("-" * 40)
    mayor_venta = max([v.get("monto", 0) for v in ventas], default=0)
    mayor_compra = max([c.get("monto", 0) for c in compras], default=0)
    lineas.append("Mayor venta: " + str(mayor_venta))
    lineas.append("Mayor compra: " + str(mayor_compra))
    promedio_ventas = total_ventas / len(ventas) if ventas else 0
    promedio_compras = total_compras / len(compras) if compras else 0
    lineas.append("Promedio ventas: " + str(round(promedio_ventas, 2)))
    lineas.append("Promedio compras: " + str(round(promedio_compras, 2)))
    if promedio_ventas > promedio_compras:
        lineas.append("Las ventas promedio superan las compras promedio")
    else:
        lineas.append("Las compras promedio igualan o superan las ventas promedio")
    lineas.append("=" * 40)
    lineas.append("Fin del reporte")
    lineas.append("=" * 40)
    return "\n".join(lineas)
