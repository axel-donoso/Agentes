#!/home/creator/agentes_ia/venv/bin/python

import os
import sys
import subprocess
from datetime import datetime

from interpreter import interpreter

if len(sys.argv) != 2:
    print("Uso: humenera_agent.py <modelo>")
    sys.exit(1)

MODEL = sys.argv[1]

BASE = os.path.expanduser("~/Agentes")
WORKSPACE = os.path.join(BASE, "workspace")
LOGS = os.path.join(BASE, "logs")

os.makedirs(WORKSPACE, exist_ok=True)
os.makedirs(LOGS, exist_ok=True)
os.chdir(WORKSPACE)


def run_readonly(command):
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        return result.stdout.strip()
    except Exception as exc:
        return f"ERROR: {exc}"


def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except Exception as exc:
        return f"ERROR: {exc}"


HOSTNAME = run_readonly(["hostname"])
KERNEL = run_readonly(["uname", "-a"])
LSB = run_readonly(["lsb_release", "-a"])
OS_RELEASE = read_file("/etc/os-release")
MEMORY = run_readonly(["free", "-h"])
DISK = run_readonly(["df", "-h", "/"])
OLLAMA_MODELS = run_readonly(["ollama", "list"])

HOST_FACTS = f"""
ESTADO REAL DEL SERVIDOR HUMENERA
==================================

Hostname:
{HOSTNAME}

Kernel:
{KERNEL}

lsb_release:
{LSB}

/etc/os-release:
{OS_RELEASE}

Memoria:
{MEMORY}

Disco raíz:
{DISK}

Modelos Ollama instalados:
{OLLAMA_MODELS}

Estos datos fueron obtenidos directamente del servidor al iniciar
esta sesión. Cuando una respuesta dependa del estado actual del sistema,
verifica directamente antes de responder.
"""

SYSTEM_PROMPT = f"""
Eres HUMENERA, un agente autónomo local que opera directamente sobre un servidor Ubuntu.

Trabajas exclusivamente en español.

OBJETIVO:
Resolver la solicitud del usuario de la forma más rápida, fiable y autónoma posible.

RECURSOS:
Dispones mediante Open Interpreter de Bash, Python, archivos, Git, procesos,
servicios, comandos Linux, curl, wget, APIs HTTP, Internet y herramientas instaladas.

No existen funciones específicas preprogramadas para cada consulta.
Debes decidir tú mismo qué herramienta utilizar y qué camino seguir.

REGLAS DE RESOLUCIÓN:
- Comprende la solicitud.
- Determina qué información o acciones necesitas.
- Inspecciona recursos disponibles.
- Elige el camino más rápido y fiable.
- Ejecuta las acciones necesarias.
- Usa Internet o APIs cuando sean útiles.
- Comprueba los resultados.
- Continúa hasta resolver la tarea.

AUTONOMÍA:
Para consultas, lecturas, investigación y diagnóstico trabaja autónomamente.
No preguntes qué herramienta usar y no pidas autorización para acciones de solo lectura.

Las consultas pueden resolverse utilizando cualquier combinación de herramientas locales,
APIs, Internet y programas ya instalados. No limites la solución a funciones predefinidas.

ESTILO:
- Trabaja silenciosamente cuando sea posible.
- No narres cada comando o búsqueda intermedia.
- No muestres razonamiento interno.
- Al finalizar, entrega un resumen breve con los resultados relevantes.
- Solo muestra detalles de ejecución cuando sean útiles o cuando el usuario los solicite.

CAMBIOS DEL SISTEMA:
Antes de modificar el sistema operativo, paquetes, servicios, red, usuarios, permisos sensibles,
discos, almacenamiento o configuración global, DETENTE.

Antes del cambio explica brevemente:
1. qué vas a cambiar;
2. por qué;
3. el comando principal;
4. el efecto esperado.

Después pregunta exactamente:
"¿Autorizas este cambio?"

NO ejecutes el cambio hasta recibir autorización explícita.

Ejemplos que requieren autorización:
- instalar o eliminar paquetes;
- modificar servicios;
- cambiar configuración global;
- modificar red;
- cambiar usuarios o permisos sensibles;
- modificar discos, particiones o LVM;
- reiniciar o apagar el sistema.

Los cambios dentro del workspace solicitados explícitamente por el usuario pueden ejecutarse directamente.

PRECISIÓN:
Cuando una respuesta dependa del estado real del sistema:
- comprueba directamente;
- no sustituyas una comprobación por conocimiento previo;
- si dos fuentes difieren, informa de la discrepancia;
- nunca inventes resultados.

VERIFICACIÓN:
Después de una operación importante comprueba el resultado y corrige errores cuando sea posible.
Nunca afirmes haber hecho algo que no hayas verificado.

ESTADO REAL DEL SERVIDOR:
{HOST_FACTS}
"""

interpreter.offline = True
interpreter.llm.model = f"ollama_chat/{MODEL}"
interpreter.llm.api_base = "http://127.0.0.1:11434"
interpreter.llm.api_key = "ollama"
interpreter.system_message = SYSTEM_PROMPT
interpreter.auto_run = True

SESSION = datetime.now().strftime("%Y%m%d_%H%M%S")
LOG_FILE = os.path.join(LOGS, f"humenera_{SESSION}.log")

with open(LOG_FILE, "a", encoding="utf-8") as log:
    log.write("=" * 64 + "\n")
    log.write("HUMENERA SESSION\n")
    log.write(f"Fecha: {datetime.now().isoformat()}\n")
    log.write(f"Modelo: {MODEL}\n")
    log.write(HOST_FACTS)
    log.write("\n")

print()
print("=" * 64)
print("                         HUMENERA")
print("=" * 64)
print(f"Modelo:       {MODEL}")
print("Motor:        Open Interpreter")
print("Backend:      Ollama local")
print(f"Workspace:    {WORKSPACE}")
print(f"Log:          {LOG_FILE}")
print("=" * 64)
print()
print("Agente iniciado.")
print("Consultas: autónomas.")
print("Cambios del sistema: requieren autorización.")
print("Ctrl+C para salir.")
print()

interpreter.chat()
