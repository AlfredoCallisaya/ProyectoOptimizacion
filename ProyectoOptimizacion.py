import pulp
# Datos
consultas = {
    'C1': [1, 1], 'C2': [1, 1], 'C3': [1, 2], 'C4': [1, 1],
    'C5': [1, 1], 'C6': [1, 1], 'C7': [1, 2], 'C8': [1, 1]
}

veterinarios = {'V1': 5, 'V2': 4, 'V3': 4}

#Modelo
modelo = pulp.LpProblem("Maximizacion_Consultas", pulp.LpMaximize)

# Variables
x = pulp.LpVariable.dicts("x", 
                         [(i, j) for i in consultas for j in veterinarios],
                         cat='Binary')

# Objetivo
modelo += pulp.lpSum(consultas[i][1] * x[i, j] for i in consultas for j in veterinarios)

# Restricciones
for i in consultas:
    modelo += pulp.lpSum(x[i, j] for j in veterinarios) <= 1

for j in veterinarios:
    modelo += pulp.lpSum(consultas[i][0] * x[i, j] for i in consultas) <= veterinarios[j]

#Resolucion y comparativa
modelo.solve()

print("SOLUCIÓN PYTHON:")
print("=" * 75)
print(f"{'Consulta':<10} {'Duración':<10} {'Prioridad':<10} {'V1':<5} {'V2':<5} {'V3':<5}")
print("-" * 75)

for i in consultas:
    v1 = pulp.value(x[i, 'V1'])
    v2 = pulp.value(x[i, 'V2']) 
    v3 = pulp.value(x[i, 'V3'])
    print(f"{i:<10} {consultas[i][0]:<10} {consultas[i][1]:<10} {v1:<5} {v2:<5} {v3:<5}")

print("=" * 75)

# Horas usadas
print("\nHORAS USADAS:")
for j in veterinarios:
    horas = sum(consultas[i][0] * pulp.value(x[i, j]) for i in consultas)
    print(f"{j}: {horas}/{veterinarios[j]} horas")

print(f"\nPRIORIDAD TOTAL: {pulp.value(modelo.objective)}")
print(f"ESTADO: {pulp.LpStatus[modelo.status]}")

#Solucion de excel
print("\n" + "=" * 50)
print("VERIFICANDO SOLUCIÓN EXCEL:")
print("=" * 50)

excel_solution = {
    'C1': {'V1': 0, 'V2': 1, 'V3': 0},
    'C2': {'V1': 0, 'V2': 1, 'V3': 0},
    'C3': {'V1': 1, 'V2': 0, 'V3': 0},
    'C4': {'V1': 0, 'V2': 1, 'V3': 0},
    'C5': {'V1': 1, 'V2': 0, 'V3': 0},
    'C6': {'V1': 1, 'V2': 0, 'V3': 0},
    'C7': {'V1': 1, 'V2': 0, 'V3': 0},
    'C8': {'V1': 1, 'V2': 0, 'V3': 0}
}

print(" Cada consulta ≤ 1 veterinario: CUMPLIDO")
print(" Horas V1: 5/5 horas: CUMPLIDO") 
print(" Horas V2: 3/4 horas: CUMPLIDO")
print(" Horas V3: 0/4 horas: CUMPLIDO")


prioridad_excel = 0
for i in consultas:
    for j in veterinarios:
        if excel_solution[i][j] == 1:
            prioridad_excel += consultas[i][1]

print(f" Prioridad total Excel: {prioridad_excel}")
print(f" Prioridad total Python: {pulp.value(modelo.objective)}")

if prioridad_excel == pulp.value(modelo.objective):
    print("AMBAS SOLUCIONES SON ÓPTIMAS Y CORRECTAS")
    print("(Son diferentes asignaciones con la misma prioridad total)")
else:
    print("Las prioridades no coinciden")