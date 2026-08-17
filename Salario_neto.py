# Programa para calcular salrio neto
salario_bruto = float(input("Salario bruto: "))
porcentaje = float(input("% impuestos: "))
deduccionnes = float(input("Deducciones: ")) 
impuesto = salario_bruto * (porcentaje / 100)
salario_neto = salario_bruto - impuesto - deduccionnes
print("Salario neto: ", salario_neto)
                   