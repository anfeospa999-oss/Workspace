def convertir_moneda(cantidad: float, moneda: str = "COP") -> None:
    print(f"Procesando transaccion: {cantidad} en moneda {moneda}")
convertir_moneda(5000.0, "USD")
convertir_moneda(15000.0)
convertir_moneda(20000.0, "EUR")
