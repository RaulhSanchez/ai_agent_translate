import subprocess
from langchain_ollama import OllamaLLM

# Inicializamos el modelo LLM (por ejemplo, Qwen 2.5 Coder)
llm = OllamaLLM(model="qwen2.5-coder", temperature=0)


def get_pr_diff(target_branch="master"):
    """Obtiene las diferencias entre la rama actual y la rama destino."""
    try:
        current_branch = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True, check=True
        ).stdout.strip()

        if current_branch == target_branch:
            return "Estás en la rama destino, no hay PR que analizar."
        
        diff_result = subprocess.run(
            ["git", "diff", f"{target_branch}..{current_branch}"],
            capture_output=True, text=True, check=True
        )
        diff_text = diff_result.stdout.strip()

        # ✅ Filtramos archivos binarios y __pycache__
        filtered_diff = "\n".join(
            line for line in diff_text.splitlines()
            if not any(skip in line for skip in ["__pycache__", "Binary files"])
        )

        if not filtered_diff.strip():
            return "No se detectaron cambios relevantes en el código fuente."

        return filtered_diff

    except subprocess.CalledProcessError as e:
        return f"Error ejecutando git: {e}"




def translate_diff_to_human(diff_text):
    """
    Explica los cambios de código en un lenguaje profesional, claro y comprensible
    para un CEO o persona sin conocimientos técnicos. Es determinista y CEO-friendly.
    """
    if not diff_text or "No se detectaron cambios" in diff_text:
        return "No hay cambios que explicar en esta PR."

    diff_excerpt = diff_text[:4000]

    prompt = f"""
    Imagina que eres un asistente que debe explicar los cambios de un proyecto
    a un CEO o a alguien sin conocimientos técnicos en programación.

    REGLAS ESTRICTAS:
    1. Usa un único párrafo.
    2. No menciones nombres de funciones, archivos, variables ni fragmentos de código.
    3. No expliques cómo se implementa algo técnicamente.
    4. No uses metáforas ni comparaciones informales.
    5. Solo describe el impacto y la finalidad del cambio de forma profesional y clara.
    6. Enfócate en los beneficios y mejoras que aporta al proyecto o a su gestión.
    7. Solo menciona riesgos o posibles problemas si son evidentes; de lo contrario, ignóralos.
    8. Sé conciso, directo y consistente. La salida debe ser determinista.
     9. Solo si hay algún error claro, añádelo explícitamente.
    Cambios detectados:
    {diff_excerpt}

    Escribe la explicación siguiendo exactamente estas reglas.
    """

    human_readable = llm.invoke(prompt)
    return human_readable