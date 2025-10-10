from translate import get_pr_diff, translate_diff_to_human


# Paso 1: obtener el diff de la PR (rama actual vs master)
diff_text = get_pr_diff(target_branch="master")
# print("----- DIFF OBTENIDO -----")
# print(diff_text[:1000])  # imprimimos solo los primeros 1000 caracteres para no saturar

# Paso 2: traducir a lenguaje humano
human_readable = translate_diff_to_human(diff_text)
print("\n----- EXPLICACION EN LENGUAJE HUMANO -----")
print(human_readable)
