"""Interactive demo of the Inifín method with generic placeholders.

Run with:
    uv run --with streamlit streamlit run inifin_app.py
"""

import hashlib

import streamlit as st

MIN_CARDS, MAX_CARDS = 3, 5
MIN_INDICES, MAX_INDICES = 1, 6


def level_shape(path):
    """Return how many indices each card has in the level reached by `path`.

    The shape is derived from the path, so a level always looks the same
    when the user comes back to it.
    """
    digest = hashlib.sha256(repr(path).encode()).digest()
    n_cards = MIN_CARDS + digest[0] % (MAX_CARDS - MIN_CARDS + 1)
    counts = [
        MIN_INDICES + digest[k + 1] % (MAX_INDICES - MIN_INDICES + 1)
        for k in range(n_cards)
    ]
    if len(set(counts)) == 1:
        # Keep the demo showing that cards do not need equal counts.
        counts[0] = counts[0] % MAX_INDICES + 1
    return counts


def format_address(path):
    return " › ".join(f"{card}.{index}" for card, index in path)


def unfold(card, index):
    st.session_state.path.append((card, index))


def go_up():
    st.session_state.path.pop()


def go_to_root():
    st.session_state.path.clear()


def centered(text, size="1rem"):
    st.markdown(
        f"<div style='text-align:center;font-size:{size}'>{text}</div>",
        unsafe_allow_html=True,
    )


st.set_page_config(page_title="Inifín", layout="wide")
path = st.session_state.setdefault("path", [])

st.title("Inifín")
st.caption(
    "Los nombres son genéricos: reemplaza «NOMBRE DE CARD» e «Índice» por los "
    "de tu tema. Haz clic en un índice para desplegar su nivel."
)

if path:
    st.subheader(f"Nivel {len(path) + 1}: despliegue del índice {format_address(path)}")
    up_column, root_column, _ = st.columns([1, 1, 4])
    up_column.button("← Subir un nivel", on_click=go_up, width="stretch")
    root_column.button("Volver al nivel 1", on_click=go_to_root, width="stretch")
else:
    st.subheader("Nivel 1: asunto completo")

counts = level_shape(tuple(path))
# One wide column per card and one narrow column per arrow between cards.
column_spec = [5, 1] * (len(counts) - 1) + [5]

event_columns = st.columns(column_spec)
with event_columns[0]:
    centered("● INICIO<br>↓")
with event_columns[-1]:
    centered("◉ FIN<br>↑")

flow_columns = st.columns(column_spec)
for position, n_indices in enumerate(counts):
    card = position + 1
    with flow_columns[2 * position].container(border=True):
        st.markdown(f"**{card}. NOMBRE DE CARD**")
        for index in range(1, n_indices + 1):
            st.button(
                f"{index}. Índice {card}.{index}",
                key=f"{format_address(path)}|{card}.{index}",
                on_click=unfold,
                args=(card, index),
                width="stretch",
            )
    if card < len(counts):
        with flow_columns[2 * position + 1]:
            centered("→", size="2rem")
