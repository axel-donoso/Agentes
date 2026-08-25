# Agentes

Sistema de agentes locales basado en Ollama, Qwen 2.5 y Open Interpreter.

## Objetivo

Construir una plataforma local de agentes capaces de razonar y ejecutar tareas directamente en el PC, con especialización por función y uso controlado del sistema de archivos.

## Primera etapa

- Ollama como motor local de modelos.
- Qwen 2.5 para agentes generales.
- Qwen 2.5 Coder para programación y terminal.
- Open Interpreter como capa de ejecución.
- Workspace local organizado.
- Logs de sesiones.
- Launcher Humenera para seleccionar y ejecutar agentes.

## Modelos objetivo

- `qwen2.5:3b`
- `qwen2.5:7b`
- `qwen2.5:14b`
- `qwen2.5-coder:3b`
- `qwen2.5-coder:7b`
- `qwen2.5-coder:14b`

En equipos con 8 GB de RAM se priorizan los modelos 3B y 7B.

## Estructura prevista

```text
Agentes/
├── agents/
├── config/
├── docs/
├── launcher/
├── prompts/
└── tests/
```

## Estado

Proyecto iniciado. El siguiente paso es incorporar el launcher y establecer la arquitectura de agentes, configuración y documentación.
