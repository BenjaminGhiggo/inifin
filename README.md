# Inifín

Inifín es un método para estructurar cualquier cosa (un tema, un proyecto, un documento, un proceso) como un flujo de cards horizontales que va de un evento de inicio a un evento de fin. Cada card tiene un nombre y una lista de índices numerados. Entre todas las cards contienen el asunto completo.

Cada índice se puede desplegar: al abrirlo aparece un nuevo flujo Inifín con sus propias cards e índices, y así de forma sucesiva hasta el nivel de detalle que haga falta.

## Ejemplo

Nivel 1, el asunto completo ("Preparar el almuerzo"):

```
  ( ● INICIO )                                          ( ◉ FIN )
       │                                                     ▲
       ▼                                                     │
┌───────────────────┐    ┌───────────────────┐    ┌───────────────────┐
│ 1. COMPRAR        │ ─► │ 2. COCINAR        │ ─► │ 3. SERVIR         │
├───────────────────┤    ├───────────────────┤    ├───────────────────┤
│ 1. Hacer la lista │    │ 1. Lavar          │    │ 1. Emplatar       │
│ 2. Ir al mercado  │    │ 2. Picar          │    │ 2. Poner la mesa  │
└───────────────────┘    │ 3. Sofreír        │    │ 3. Llamar a comer │
                         │ 4. Hervir         │    └───────────────────┘
                         │ 5. Sazonar        │
                         └───────────────────┘
```

Nivel 2, al desplegar el índice 2.3 (card 2, índice 3: "Sofreír"):

```
  ( ● INICIO )                                                      ( ◉ FIN )
       │                                                                    ▲
       ▼                                                                    │
┌─────────────────────────┐    ┌─────────────────────────┐    ┌─────────────────────────┐
│ 1. CALENTAR             │ ─► │ 2. DORAR                │ ─► │ 3. RETIRAR              │
├─────────────────────────┤    ├─────────────────────────┤    ├─────────────────────────┤
│ 1. Encender la hornilla │    │ 1. Echar la cebolla     │    │ 1. Apagar la hornilla   │
│ 2. Poner la sartén      │    │ 2. Echar el ajo         │    └─────────────────────────┘
│ 3. Añadir aceite        │    │ 3. Remover              │
└─────────────────────────┘    │ 4. Bajar el fuego       │
                               └─────────────────────────┘
```

Cualquier índice del nivel 2 se puede desplegar de la misma manera. Por ejemplo, `2.3 › 2.4` es "Bajar el fuego".

## Cómo se navega

| Concepto | Significado |
|---|---|
| Nivel | Un flujo completo de cards, de inicio a fin. El nivel 1 es el asunto entero. |
| Índice | Cada línea numerada dentro de una card. |
| Dirección | Número de card y número de índice: `2.3`. Los niveles se encadenan con `›`: `2.3 › 2.4`. |
| Desplegar | Abrir un índice para ver su propio nivel. En un medio interactivo es un clic; en una conversación basta con indicar la dirección. |

## Las reglas

| N.º | Regla | Qué exige |
|---|---|---|
| 1 | Horizontal | Las cards van en una sola fila, de izquierda a derecha, unidas por flechas. Nunca en tabla ni apiladas en vertical. |
| 2 | Inicio y fin | Cada nivel abre con un evento de inicio y cierra con un evento de fin. |
| 3 | Todo numerado | Se numera el nombre de cada card y cada índice dentro de ella. |
| 4 | Conteo libre | Cada card tiene los índices que necesita. No se igualan ni se rellenan. |
| 5 | Un índice, un tema | No se fusionan dos temas o pasos en un solo índice para acortar. |
| 6 | Temas, no detalle | Un índice nombra un tema; el detalle vive en el nivel que se despliega. Se conservan los nombres propios del asunto. |
| 7 | Contiene todo | Las cards de un nivel contienen completo aquello que despliegan. Lo que se excluye se declara con su motivo. |
| 8 | Origen marcado | Si los índices vienen de más de un origen, los del segundo llevan `*`. |
| 9 | Verificar antes de afirmar | No se dice "está completo" sin comprobarlo. Si hay un documento fuente, se cruza línea por línea y se reportan los conteos reales. |
| 10 | Generado por script | El diagrama se genera con un script, para que las cajas queden alineadas. |
| 11 | Abreviaturas declaradas | Se indica qué nombres se acortaron y qué significan. |
| 12 | Despliegue sucesivo | Todo índice se puede desplegar en un nuevo nivel, que cumple estas mismas reglas. |

## Cómo aplicarlo

1. Definir el asunto y qué marca su inicio y su fin.
2. Dividirlo en cards según el orden en que se recorre.
3. Listar dentro de cada card sus índices, uno por tema.
4. Generar el diagrama del nivel con un script.
5. Comprobar que el nivel contiene todo el asunto y declarar las exclusiones.
6. Desplegar los índices que necesiten más detalle, repitiendo los pasos 1 a 5 para cada uno.

## Lista de verificación

Antes de entregar un nivel Inifín:

- [ ] Las cards están en una sola fila horizontal.
- [ ] Hay un evento de inicio y un evento de fin.
- [ ] Todos los nombres de card y todos los índices están numerados.
- [ ] Ningún índice une dos temas con "y" para ahorrar espacio.
- [ ] Si todas las cards tienen el mismo número de índices, se revisó que no sea un conteo forzado.
- [ ] Ningún índice baja a un detalle que corresponde al nivel siguiente.
- [ ] El nivel contiene completo aquello que despliega.
- [ ] Si hay documento fuente, cada línea que pide algo está cubierta por al menos un índice.
- [ ] Las exclusiones y las abreviaturas están declaradas.

## Errores que evita

| Error | Regla que lo evita |
|---|---|
| Presentar el flujo como una tabla que fuerza relaciones entre filas | 1 |
| Apilar las cards en vertical | 1 |
| Dejar índices sin numerar | 3 |
| Dar a todas las cards la misma cantidad de índices | 4 |
| Fusionar pasos y esconder alguno | 5 |
| Meter el detalle en la card en lugar de desplegarlo | 6 y 12 |
| Reemplazar el nombre de una herramienta por un término genérico | 6 |
| Afirmar que está completo sin haberlo comprobado | 7 y 9 |

## Herramienta

[`inifin_tool.py`](inifin_tool.py) solo usa la biblioteca estándar de Python y tiene dos comandos.

**`render`** genera el diagrama desde un esquema de texto (regla 10). Cada línea sin guion abre una card y cada línea con `- ` es un índice; un índice que termina en ` *` viene de una segunda fuente.

```
python3 inifin_tool.py render examples/esquema.txt
```

**`check`** comprueba todos los diagramas de un archivo markdown: numeración en orden, ningún índice que una dos temas con "y" y ningún índice repetido dentro de una card.

```
python3 inifin_tool.py check examples/ejemplo.md
```

Si el nivel sale de un documento fuente, `check` también verifica la trazabilidad del primer diagrama (regla 9): que cada frase citada esté en su línea, que cada índice citado exista y que todo índice sin `*` tenga al menos una línea que lo respalde.

```
python3 inifin_tool.py check <diagrama.md> <trazabilidad.md> <fuente.txt>
```

La trazabilidad es una tabla markdown con una fila por requisito:

```
| <número de línea> | <frase copiada de esa línea> | Nombre del índice (card.índice), ... |
```

## Contenido del repositorio

| Archivo | Qué es |
|---|---|
| [`inifin_tool.py`](inifin_tool.py) | Genera diagramas desde un esquema de texto y comprueba los que están en markdown. |
| [`inifin_app.py`](inifin_app.py) | Demostración interactiva en Streamlit con nombres genéricos: cada índice se despliega con un clic. |
| [`docs/`](docs/) | Hub web: todos tus proyectos Inifín en una página, publicada con GitHub Pages. |
| [`examples/`](examples/) | Un esquema de texto y un proyecto de ejemplo en tres niveles, generado con la herramienta. |

## Uso

Generar o comprobar un diagrama: ver [Herramienta](#herramienta).

Abrir la demostración interactiva (necesita [uv](https://docs.astral.sh/uv/)):

```
uv run --with streamlit streamlit run inifin_app.py
```

Ver el hub: <https://benjaminghiggo.github.io/inifin/>

Para agregar un proyecto al hub, crea `docs/projects/<id>.json` con la forma de [`docs/projects/ejemplo.json`](docs/projects/ejemplo.json) y agrega el id en [`docs/projects/index.json`](docs/projects/index.json).

## Licencia

[MIT](LICENSE).

## Origen del nombre

Inifín es una palabra inventada a partir de INIcio y FIN, los dos eventos que abren y cierran cada nivel.
