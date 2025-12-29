# Applied AI – Agentic Content Generation System

## Problem Statement
Design and implement a modular agentic system that converts structured product data
into multiple machine-readable content pages using autonomous agents.

## Solution Overview
The solution is built as a multi-agent architecture coordinated by a central orchestrator.
Each agent has a single responsibility and communicates through structured data.
The system generates FAQ, Product, and Comparison pages as JSON outputs.

## Scope & Assumptions
- Only the provided product data is used (no external data or research).
- A fictional Product B is created for comparison purposes.
- Output format is strictly machine-readable JSON.
- No UI or frontend is implemented.

## System Design
The system follows a pipeline-based orchestration model:

1. DataParserAgent extracts and structures product data.
2. QuestionGeneratorAgent generates categorized user questions.
3. FAQAgent builds the FAQ page using templates and logic blocks.
4. ProductPageAgent builds the product detail page.
5. ComparisonAgent generates a structured comparison page.
6. Orchestrator coordinates execution and saves outputs.

## Architecture Principles
- Clear agent boundaries (single responsibility per agent)
- Reusable logic blocks for content generation
- Template-driven output structure
- Central orchestration to avoid tight coupling

## Output
The system generates:
- faq.json
- product_page.json
- comparison_page.json

All outputs are stored in the `output/` directory.
