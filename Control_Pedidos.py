# Requerimiento 5: Control de pedidos de restaurante
# Pedido se guarda como un diccionario: {"mesa": int, "platos": list, "total": float}
pedidos_activos = []

def agregar_pedido(mesa, platos, total):
    """Agrega un nuevo pedido (diccionario) a la lista."""
    pedido = {
        "mesa": mesa,
        "platos": platos, # La lista de platos se guarda dentro del diccionario
        "total": total
    }
    pedidos_activos.append(pedido)
    print(f"PEDIDO CREADO: Mesa {mesa}, Total: ${total:.2f}")

def marcar_entregado(mesa_a_entregar):
    """Marca un pedido como entregado (lo elimina de la lista)."""
    # Recorremos la lista de pedidos buscando la mesa
    for i, pedido in enumerate(pedidos_activos):
        if pedido["mesa"] == mesa_a_entregar:
            # .pop(i) elimina el pedido por su índice
            pedido_entregado = pedidos_activos.pop(i) 
            print(f"ENTREGADO: Pedido de Mesa {mesa_a_entregar} ha sido completado y eliminado.")
            return pedido_entregado
    
    print(f"ERROR: No se encontró un pedido activo para la Mesa {mesa_a_entregar}.")
    return None

def mostrar_pendientes():
    """Muestra todos los pedidos que siguen en la lista activa."""
    print("\n--- Pedidos Pendientes ---")
    if pedidos_activos:
        for pedido in pedidos_activos:
            # Convertimos la lista de platos en un texto legible
            platos_str = ", ".join(pedido["platos"]) 
            print(f"-> Mesa {pedido['mesa']} | Platos: ({platos_str}) | Total: ${pedido['total']:.2f}")
    else:
        print("No hay pedidos activos en este momento.")
    print("----------------------------\n")

# --- Demostración y Ejecución (para la captura) ---
print("\n### 5. Control de Pedidos de Restaurante (Lista de Diccionarios) ###")
agregar_pedido(1, ["Lasaña", "Ensalada"], 25.50)
agregar_pedido(4, ["Hamburguesa", "Papas"], 15.00)
agregar_pedido(2, ["Sopa", "Jugo"], 10.75)

mostrar_pendientes()

marcar_entregado(4) # Entregamos el pedido de la Mesa 4
marcar_entregado(5) # Intentamos entregar una mesa que no existe
marcar_entregado(1) # Entregamos el pedido de la Mesa 1

mostrar_pendientes() # Solo debería quedar el pedido de la Mesa 2