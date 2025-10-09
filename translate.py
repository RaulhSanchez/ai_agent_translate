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
        # Obtener el nombre de la rama actual
        current_branch_result = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            capture_output=True, text=True, check=True
        )
        current_branch = current_branch_result.stdout.strip()
        
        if current_branch == target_branch:
            return "Estás en la rama destino, no hay PR que analizar."
        
        # Obtener el diff respecto a la rama target
        diff_result = subprocess.run(
            ["git", "diff", f"{target_branch}..{current_branch}"],
            capture_output=True, text=True, check=True
        )
        diff_text = diff_result.stdout.strip()
        
        if not diff_text:
            return "No se detectaron cambios respecto a la rama destino."
        
        return diff_text
    except subprocess.CalledProcessError as e:
        return f"Error ejecutando git: {e}"


def translate_diff_to_human(diff_text):
    """
    Traduce un diff de código a un lenguaje comprensible para humanos no técnicos.
    
    - Resume qué cambios se hicieron.
    - Explica el propósito sin tecnicismos innecesarios.
    - Limita el tamaño para no saturar el modelo si el diff es muy grande.
    """
    if not diff_text or "No se detectaron cambios" in diff_text:
        return "No hay cambios que explicar en esta PR."
    
    # Limitar el texto por si es muy largo
    diff_excerpt = diff_text[:4000]
    
    prompt = f"""
    Eres un asistente que traduce cambios de código a lenguaje humano.
    Resume los cambios y explica qué se hizo y por qué, evitando tecnicismos.
    
    Cambios:
    {diff_excerpt}
    """
    
    human_readable = llm.invoke(prompt)
    return human_readable