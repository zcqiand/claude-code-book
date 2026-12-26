# Claude Code de los fundamentos a la práctica de proyectos - Listados de código

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Deutsch](README.de.md) | Español

## Sobre este libro

«Claude Code de los fundamentos a la práctica de proyectos» es una guía práctica de programación agéntica (Agentic Coding) que enseña al lector a entregar proyectos reales en colaboración con Claude Code: no enumera comandos, sino que pone en primer plano el proceso de colaboración persona-IA y el código de negocio como entregable, y lo acompaña desde la primera sesión hasta la publicación automatizada para dominar el flujo de trabajo completo de «construir un proyecto junto con la IA». Sus 40 capítulos se organizan en cuatro volúmenes: el volumen 1 consolida los mecanismos centrales y los comandos básicos (instalación, CLI, ventana de contexto, memoria, permisos, sandbox, comandos de barra diagonal, skills, herramientas y subagentes); el volumen 2 aborda la integración, la extensión y la práctica empresarial (Hooks, MCP, plugins, depuración, Agent SDK, observabilidad, CI/CD); los volúmenes 3 y 4 cierran con dos proyectos reales creados desde cero: uno recorre el ciclo colaborativo completo desde la especificación de requisitos, el modelado de dominio, la descomposición de tareas y el desarrollo guiado por pruebas hasta la compilación, la entrega y la retrospectiva; el otro es un proyecto empresarial de alta exigencia que va desde la línea base de seguridad y la aplicación de normas y el desarrollo en paralelo hasta la publicación con controles de CI.

Tecnologías y versiones: el libro gira en torno a Claude Code, la herramienta insignia de programación agéntica de Anthropic, cubre múltiples entradas como terminal, IDE, SDK, API y Web, y explica subsistemas centrales como la gobernanza del contexto, CLAUDE.md y Auto Memory, el sistema de permisos, los Hooks basados en eventos, el protocolo MCP, el Agent SDK y la integración con CI/CD. Los dos proyectos prácticos se construyen sobre Next.js 15.x (App Router), React 19.x y TypeScript 5.7 strict; la capa de datos usa Drizzle ORM con el driver postgres para conectar con PostgreSQL, y el entorno de ejecución es Node 24.

Lectores objetivo: desarrolladores individuales con experiencia básica en programación que quieran dominar sistemáticamente la programación agéntica; responsables técnicos que evalúan cómo llevar la IA al desarrollo; y estudiantes y docentes que necesitan un material didáctico estructurado. Al terminar no obtendrá una lista de comandos, sino la capacidad de ingeniería para entregar proyectos completos en colaboración con Claude Code.

## Características del libro

**Primero, práctica colaborativa y no un manual de consulta rápida.** Cada mecanismo se aterriza en «cómo usarlo con Claude Code dentro del proyecto»: configuración del proyecto al inicio, sesiones y checkpoints al archivar, reglas de permisos con aislamiento de roles, aplicación de Hooks para pistas de auditoría; le ayuda a construir un flujo de trabajo para colaborar con la IA en lugar de memorizar comandos.

**Segundo, dos proyectos reales creados desde cero recorren todo el libro.** Uno completa el ciclo de vida completo desde la especificación de requisitos hasta la compilación y la entrega; el otro construye un proyecto empresarial de alta exigencia desde la línea base de seguridad hasta la publicación con controles de CI. Ambos repositorios son proyectos congelados, clonables y ejecutables que le muestran cómo Claude Code colabora con las personas en dos tipos de escenarios.

**Tercero, se cubre toda la cadena del desarrollo colaborativo persona-IA.** Desde la primera sesión, la gobernanza del contexto y la memoria, y los límites de permisos y sandbox, hasta Hooks, MCP, el Agent SDK y la integración con CI/CD, y finalmente la puesta en producción del proyecto, se forma un arco de aprendizaje progresivo (conceptos, operación, integración, práctica) con una meta de capacidad clara en cada etapa.

**Cuarto, cada mecanismo incluye ejemplos ejecutables.** Los mecanismos centrales como permisos, sandbox, Hooks, gobernanza del contexto y el sistema de memoria incluyen un ejemplo mínimo ejecutable, una tabla de valores de parámetros y la solución de errores frecuentes; siga los pasos y funcionarán en el desarrollo real.

## Repositorios de ejemplo

| Repositorio | Descripción |
| :--- | :--- |
| [lab-management-system-nextjs](https://github.com/zcqiand/lab-management-system-nextjs) @ v0.3.86-20260926 | Sistema de gestión de laboratorio basado en Next.js 15.x (App Router), React 19.x y TypeScript 5.7 strict; la capa de datos usa Drizzle ORM con el driver postgres para conectar con PostgreSQL y el entorno de ejecución es Node 24 |
| [saas-identity-platform-nextjs](https://github.com/zcqiand/saas-identity-platform-nextjs) @ v0.7.69-20260926 | Plataforma de identidad SaaS multiinquilino y multiaplicación basada en Next.js 15.x (App Router), React 19.x y TypeScript 5.7 strict; la capa de datos usa Drizzle ORM con el driver postgres para conectar con PostgreSQL y el entorno de ejecución es Node 24 |

> Los repositorios de ejemplo que lo acompañan son proyectos ejecutables de forma independiente, con etiquetas congeladas, pruebas completas y CI; clone y ejecute.

## Sobre los listados de código

Todos los listados de código del libro están recopilados en este directorio y corresponden a los bloques de título "代码清单 N-M" (Listado N-M) del manuscrito.

### Entorno de ejecución

```bash
# Los listados de código del libro son principalmente comandos de bash (los listados exclusivos de Windows son scripts de PowerShell); antes de ejecutar, instale Claude Code
npm install -g @anthropic-ai/claude-code
# Ejecutar un archivo de listado individual (por ejemplo, el «Ejemplo de modo no interactivo» del capítulo 2)
bash "src/代码清单2-2_ 非交互模式示例.sh"
```

### Estructura de directorios

```
src/
├── 代码清单1-* … 代码清单40-*   # Capítulos 1-40, 149 archivos de listado en total (nombrados 「代码清单N-M_ 描述.扩展名」, es decir, ListadoN-M_ descripción.extensión)
└── extracted_code_manifest.json   # Índice de todos los listados (title/lang/chapter_file/line/extracted_file/source)
```
