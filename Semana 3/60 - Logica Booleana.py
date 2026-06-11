edad = 25
tiene_licencia = True
puede_conducir = edad >= 18 and tiene_licencia
print(f"Puede conducir: {puede_conducir}")

es_fin_semana = False
es_feriado = False
puede_descansar = es_feriado or es_fin_semana
print(f"Puede_descansar: {puede_descansar}")

esta_lloviendo = False
puede_salir = not esta_lloviendo
print(f"Puede_salir: {puede_salir}")