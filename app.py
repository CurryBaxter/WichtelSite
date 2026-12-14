from pathlib import Path

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from draw import NAMES, YEAR, draw

st.set_page_config(page_title=f"Familienwichteln {YEAR}", page_icon="🎁")
st.title(f"🎁 Familienwichteln {YEAR}")

try:
    seed = st.secrets["WICHTEL_SEED"]
except (StreamlitSecretNotFoundError, KeyError):
    seed = None

if not isinstance(seed, str) or not seed.strip():
    st.error("Die Runde ist noch nicht eingerichtet. Bitte WICHTEL_SEED in den Streamlit-Secrets hinterlegen.")
    st.stop()

assets = Path(__file__).parent / "reveal"
gift_card = st.components.v2.component(
    "wichtelgeschenk",
    html=(assets / "card.html").read_text(encoding="utf-8"),
    css=(assets / "card.css").read_text(encoding="utf-8"),
    js=(assets / "card.js").read_text(encoding="utf-8"),
)

if "giver" in st.session_state:
    giver = st.session_state.giver
    try:
        recipient = draw(seed)[giver]
    except ValueError as error:
        st.error(str(error))
        st.stop()
    with st.container(border=True):
        st.write(f"{giver}, du beschenkst dieses Jahr")
        st.header(recipient)
    if st.button("Ergebnis verbergen"):
        del st.session_state.giver
        st.rerun()
else:
    giver = st.selectbox("Wie heißt du?", NAMES, index=None, placeholder="Eigenen Namen auswählen")
    result = gift_card(data={"giver": giver}, key=f"geschenk_{giver}", on_drawn_change=lambda: None)
    if giver and result.drawn == giver:
        st.session_state.giver = giver
        st.rerun()
