# Ejemplo de Inifín

Generado con `inifin_tool.py`. Es el mismo proyecto que muestra el hub.

## Nivel 1

```
  ( ● INICIO )                                                                   ( ◉ FIN )
       │                                                                              ▲
       ▼                                                                              │
┌───────────────────┐    ┌───────────────────┐    ┌───────────────────┐    ┌───────────────────┐
│ 1. NOMBRE DE CARD │ ─► │ 2. NOMBRE DE CARD │ ─► │ 3. NOMBRE DE CARD │ ─► │ 4. NOMBRE DE CARD │
├───────────────────┤    ├───────────────────┤    ├───────────────────┤    ├───────────────────┤
│ 1. Índice 1.1     │    │ 1. Índice 2.1     │    │ 1. Índice 3.1     │    │ 1. Índice 4.1     │
│ 2. Índice 1.2     │    │ 2. Índice 2.2     │    │ 2. Índice 3.2     │    │ 2. Índice 4.2     │
│ 3. Índice 1.3     │    │ 3. Índice 2.3     │    └───────────────────┘    │ 3. Índice 4.3     │
└───────────────────┘    │ 4. Índice 2.4 *   │                             │ 4. Índice 4.4     │
                         │ 5. Índice 2.5     │                             └───────────────────┘
                         └───────────────────┘
```

## Nivel 2: despliegue del índice 2.3

```
  ( ● INICIO )                                          ( ◉ FIN )
       │                                                     ▲
       ▼                                                     │
┌───────────────────┐    ┌───────────────────┐    ┌───────────────────┐
│ 1. NOMBRE DE CARD │ ─► │ 2. NOMBRE DE CARD │ ─► │ 3. NOMBRE DE CARD │
├───────────────────┤    ├───────────────────┤    ├───────────────────┤
│ 1. Índice 1.1     │    │ 1. Índice 2.1     │    │ 1. Índice 3.1     │
│ 2. Índice 1.2     │    │ 2. Índice 2.2     │    └───────────────────┘
└───────────────────┘    │ 3. Índice 2.3     │
                         │ 4. Índice 2.4     │
                         └───────────────────┘
```

## Nivel 3: despliegue del índice 2.3 › 1.2

```
  ( ● INICIO )                                          ( ◉ FIN )
       │                                                     ▲
       ▼                                                     │
┌───────────────────┐    ┌───────────────────┐    ┌───────────────────┐
│ 1. NOMBRE DE CARD │ ─► │ 2. NOMBRE DE CARD │ ─► │ 3. NOMBRE DE CARD │
├───────────────────┤    ├───────────────────┤    ├───────────────────┤
│ 1. Índice 1.1     │    │ 1. Índice 2.1     │    │ 1. Índice 3.1     │
│ 2. Índice 1.2     │    │ 2. Índice 2.2     │    │ 2. Índice 3.2     │
│ 3. Índice 1.3     │    └───────────────────┘    │ 3. Índice 3.3     │
└───────────────────┘                             │ 4. Índice 3.4     │
                                                  └───────────────────┘
```

`*` = índice que viene de una segunda fuente.
