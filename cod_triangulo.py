def verificar_triangulo():
    print("--- VERIFICADOR DE TRIÁNGULOS ---")
    try:
        lado_a = float(input("INGRESE EL LADO A DEL TRIANGULO: "))
        lado_b = float(input("INGRESE EL LADO B DEL TRIANGULO: "))
        lado_c = float(input("INGRESE EL LADO C DEL TRIANGULO: "))

        if (lado_a + lado_b > lado_c) and (lado_a + lado_c > lado_b) and (lado_b + lado_c > lado_a):
            if lado_a == lado_b and lado_b == lado_c:
                print("\nEL TRIANGULO ES EQUILATERO")
            elif lado_a == lado_b or lado_a == lado_c or lado_b == lado_c:
                print("\nEL TRIANGULO ES ISOSCELES")
            else:
                print("\nEL TRIANGULO ES ESCALENO")
        else:
            print("\nError: Las longitudes ingresadas no pueden formar un triángulo.")

    except ValueError:
        print("\nError: Por favor, ingrese solo valores numéricos válidos.")

if __name__ == "__main__":
    verificar_triangulo()