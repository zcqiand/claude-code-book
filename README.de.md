# Claude Code von den Grundlagen zur Projektpraxis - Codelistings

[English](README.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | Deutsch | [Español](README.es.md)

## Über dieses Buch

„Claude Code von den Grundlagen zur Projektpraxis“ ist ein Praxisleitfaden für agentisches Codieren (Agentic Coding), der Leserinnen und Leser dazu befähigt, echte Projekte gemeinsam mit Claude Code zu liefern: Statt Befehle aufzulisten, stellt es den Mensch-KI-Kollaborationsprozess in den Mittelpunkt und den Geschäftscode als Ergebnis; es begleitet Sie von der ersten Sitzung bis zur automatisierten Veröffentlichung und vermittelt den vollständigen Workflow, „ein Projekt gemeinsam mit KI umzusetzen“. Die 40 Kapitel des Buchs gliedern sich in vier Bände: Band 1 legt die Grundlagen zu Kernmechanismen und Basiskommandos (Installation, CLI, Kontextfenster, Speicher, Berechtigungen, Sandbox, Slash-Befehle, Skills, Werkzeuge und Subagenten); Band 2 behandelt Integration, Erweiterung und Unternehmenspraxis (Hooks, MCP, Plugins, Debugging, Agent SDK, Observability, CI/CD); Band 3 und Band 4 schließen mit zwei realen, von Grund auf erstellten Projekten ab — das eine durchläuft den gesamten Kollaborationslebenszyklus von der Anforderungsspezifikation über Domänenmodellierung, Aufgabenzerlegung und testgetriebene Entwicklung bis zu Build, Auslieferung und Retrospektive, das andere ist ein hochgradig reglementiertes Unternehmensprojekt vom Sicherheits-Baseline über die Durchsetzung von Richtlinien und parallele Entwicklung bis zur CI-Gate-freigegebenen Veröffentlichung.

Technologie-Stack und Versionen: Das Buch dreht sich um Anthropics Flaggschiff-Tool für agentisches Codieren, Claude Code, deckt verschiedene Einstiegspunkte wie Terminal, IDE, SDK, API und Web ab und behandelt Kernsubsysteme wie Kontext-Governance, CLAUDE.md und Auto Memory, das Berechtigungssystem, ereignisgetriebene Hooks, das MCP-Protokoll, das Agent SDK und CI/CD-Integration. Die beiden Praxisprojekte bauen auf Next.js 15.x (App Router), React 19.x und TypeScript 5.7 strict auf; die Datenschicht nutzt Drizzle ORM mit dem postgres-Treiber für PostgreSQL, als Laufzeitumgebung dient Node 24.

Zielgruppe: Einzelentwickler mit grundlegender Programmiererfahrung, die agentisches Codieren systematisch beherrschen wollen; technische Führungskräfte, die die Einführung KI-gestützter Entwicklung evaluieren; sowie Studierende und Lehrende, die ein strukturiertes Lehrwerk benötigen. Nach der Lektüre erhalten Sie keine Befehlsliste, sondern die Engineering-Fähigkeit, vollständige Projekte gemeinsam mit Claude Code zu liefern.

## Merkmale dieses Buchs

**Erstens: kollaborative Praxis statt Schnellreferenz.** Jeder Mechanismus wird auf die Frage gebracht, „wie man ihn im Projekt gemeinsam mit Claude Code einsetzt“ — Projektkonfiguration beim Start, Sitzungen und Checkpoints beim Archivieren, rollengetrennte Berechtigungsregeln, Hook-Durchsetzung für Prüfpfade — und hilft Ihnen, einen Workflow für die Zusammenarbeit mit KI aufzubauen, statt Befehle auswendig zu lernen.

**Zweitens: zwei reale Projekte von Grund auf ziehen sich durch das ganze Buch.** Eines durchläuft den vollständigen Lebenszyklus von der Anforderungsspezifikation bis zu Build und Auslieferung, das andere baut ein hochgradig reglementiertes Unternehmensprojekt vom Sicherheits-Baseline bis zur CI-Gate-freigegebenen Veröffentlichung auf; beide Repositories sind eingefrorene, klonbare und lauffähige Projekte, die zeigen, wie Claude Code in zwei Szenariotypen mit Menschen zusammenarbeitet.

**Drittens: die gesamte Kette der Mensch-KI-Entwicklung wird abgedeckt.** Von der ersten Sitzung über Kontext- und Speicher-Governance sowie Berechtigungs- und Sandbox-Grenzen bis zu Hooks, MCP, Agent SDK und CI/CD-Integration und schließlich zur Inbetriebnahme des Projekts entsteht ein fortschreitender Lernbogen (Konzepte, Bedienung, Integration, Praxis) mit einem klaren Kompetenzziel je Stufe.

**Viertens: jeder Mechanismus wird mit lauffähigen Beispielen begleitet.** Zentrale Mechanismen wie Berechtigungen, Sandbox, Hooks, Kontext-Governance und Speichersystem werden jeweils mit einem minimal lauffähigen Beispiel, einer Parametertabelle und einer Fehlerbehebung für typische Fehler vorgestellt — folgen Sie den Schritten, und sie laufen in der realen Entwicklung.

## Fall-Repositories

| Repository | Beschreibung |
| :--- | :--- |
| [lab-management-system-nextjs](https://github.com/zcqiand/lab-management-system-nextjs) @ v0.3.86-20260926 | Laborverwaltungssystem auf Basis von Next.js 15.x (App Router), React 19.x und TypeScript 5.7 strict; die Datenschicht nutzt Drizzle ORM mit dem postgres-Treiber für PostgreSQL, Laufzeitumgebung ist Node 24 |
| [saas-identity-platform-nextjs](https://github.com/zcqiand/saas-identity-platform-nextjs) @ v0.7.69-20260926 | SaaS-Plattform für Mandantenfähigkeit und Mehr-App-Identität auf Basis von Next.js 15.x (App Router), React 19.x und TypeScript 5.7 strict; die Datenschicht nutzt Drizzle ORM mit dem postgres-Treiber für PostgreSQL, Laufzeitumgebung ist Node 24 |

> Die begleitenden Fall-Repositories sind eigenständig lauffähige Projekte mit eingefrorenen Tags, vollständigen Tests und CI; klonen und loslegen.

## Zu den Codelistings

Alle Codelistings des Buchs sind in diesem Verzeichnis gesammelt und entsprechen den Überschriftenblöcken "代码清单 N-M" (Listing N-M) im Manuskript.

### Laufzeitumgebung

```bash
# Die Codelistings des Buchs sind überwiegend bash-Kommandos (Windows-spezifische Listings sind PowerShell-Skripte); vor dem Ausführen muss Claude Code installiert werden
npm install -g @anthropic-ai/claude-code
# Ein einzelnes Listing ausführen (Beispiel: Kapitel 2, „Nicht-interaktiver Modus“)
bash "src/代码清单2-2_ 非交互模式示例.sh"
```

### Verzeichnisstruktur

```
src/
├── 代码清单1-* … 代码清单40-*   # Kapitel 1–40, insgesamt 149 Listing-Dateien (benannt 「代码清单N-M_ 描述.扩展名」, d. h. ListingN-M_ Beschreibung.Endung)
└── extracted_code_manifest.json   # Index aller Listings (title/lang/chapter_file/line/extracted_file/source)
```
