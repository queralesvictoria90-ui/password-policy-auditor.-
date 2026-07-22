import re

def evaluar_fortaleza(password: str) -> None:
    """Evalúa el cumplimiento de políticas de seguridad para contraseñas."""
    criterios = {
        "Longitud mínima (8+ caracteres)": len(password) >= 8,
        "Contiene mayúsculas": bool(re.search(r'[A-Z]', password)),
        "Contiene minúsculas": bool(re.search(r'[a-z]', password)),
        "Contiene números": bool(re.search(r'\d', password)),
        "Contiene caracteres especiales": bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    }
    
    print("\n--- Auditoría de Seguridad de Credenciales ---")
    cumplidos = 0
    for regla, estado in criterios.items():
        indicador = "✅" if estado else "❌"
        print(f"{indicador} {regla}")
        if estado:
            cumplidos += 1
            
    nivel = (cumplidos / len(criterios)) * 100
    print(f"\nCumplimiento de política: {nivel:.0f}%\n")

if __name__ == "__main__":
    prueba = input("Ingresa la contraseña a evaluar: ")
    evaluar_fortaleza(prueba)
