# 01 — Visión y Objetivos

## Propósito

Desarrollar una aplicación Full Stack académica (TP Integrador Unidad 5 — Programación IV, UTN) que conecta un frontend React + TypeScript con un backend FastAPI, implementando CRUDs completos para un sistema de gestión de catálogo tipo restaurante/e-commerce.

## Objetivo general

El estudiante implementa el CRUD completo de **Categorías**, **Productos** e **Ingredientes** desde la interfaz de usuario (frontend React), integrando el backend mediante fetch nativo. Los módulos de **Pedido** y **DetallePedido** se construyen únicamente en el backend y se demuestran mediante un archivo REST Client (`.http`).

## Objetivos por actor

| Actor | Objetivo |
|-------|----------|
| Estudiante / desarrollador | Implementar el sistema completo según los requisitos del TP |
| Docente / evaluador | Verificar integración full stack, tipado, arquitectura y buenas prácticas |

## Alcance — dentro del TP

- CRUD Categorías: frontend + backend
- CRUD Productos: frontend + backend
- CRUD Ingredientes: frontend + backend
- CRUD Pedidos: solo backend, demostrado vía REST Client
- CRUD DetallePedido: solo backend, demostrado vía REST Client
- Configuración de CORS
- Routing con React Router DOM
- Tipado TypeScript en todo el frontend
- Estilos con Tailwind CSS

## Fuera de alcance

- Autenticación / autorización
- Pagos reales (solo backend de gestión)
- Deploy a producción
- Testing automatizado (no mencionado en el TP)
- Panel de administración avanzado
