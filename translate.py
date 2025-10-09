import subprocess
from langchain_ollama import OllamaLLM

# Inicializamos el modelo LLM (Mistral)
llm = OllamaLLM(model="qwen2.5-coder")

def get_pr_diff(target_branch="master"):
    """
    Obtiene los cambios que se introducirían al hacer un PR hacia la rama 'target_branch'.
    
    - Detecta la rama actual.
    - Ejecuta 'git diff' entre la rama actual y 'target_branch'.
    - Devuelve los cambios como texto.
    """
    try:
        current_branch_result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True, check=True
        )
        current_branch = current_branch_result.stdout.strip()
        
        if current_branch == target_branch:
            return "Estás en la rama destino, no hay PR que analizar."
        
        diff_result = subprocess.run(
            ["git", "diff", f"{target_branch}..{current_branch}"],
            capture_output=True, text=True, check=True
        )
        diff_text = diff_result.stdout.strip()
        
        # ✅ Filtrar archivos binarios y __pycache__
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
    Traduce un diff de código a un lenguaje comprensible para humanos no técnicos.
    
    - Resume qué cambios se hicieron.
    - Explica el propósito sin tecnicismos innecesarios.
    - Se centra únicamente en el cambio más reciente en el código fuente.
    """
    if not diff_text or "No se detectaron cambios" in diff_text:
        return "No hay cambios que explicar en esta PR."
    
    diff_excerpt = diff_text[:4000]  # límite de seguridad

    prompt = f"""
    Eres un revisor técnico que traduce cambios de código a un lenguaje comprensible
    para una persona que debe aprobar la subida del código (pull request).

    Analiza los cambios de código a continuación y genera una explicación clara y breve:
    - Qué se ha cambiado exactamente.
    - Qué efecto tiene en el funcionamiento del código.
    - Por qué puede haberse hecho este cambio (si se puede inferir).
    - Evita tecnicismos y no menciones archivos binarios ni metadatos de Git.

    Cambios detectados:
    {diff_excerpt}
    """
    
    human_readable = llm.invoke(prompt)
    return human_readable
