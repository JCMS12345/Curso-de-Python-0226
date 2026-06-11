print("---- Calculadora de comisiones 😎----")
print()
print("-------------------------------------")
print()
nombre = input("Nombre del vendedor: ")
ventas = float(input("Totla de ventas del vendedor: Q."))

comision = ventas * 13/100;

print()
print("-------------------------------------")
print()
print(f"👨🏻‍💼💼Vendedor: {nombre}")
print(f"🤝🏻Ventas totales: {ventas}")
print(f"💯Commision del (13%) es de Q.{comision:.2f}")
