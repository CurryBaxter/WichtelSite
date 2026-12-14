from pathlib import Path

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from access_codes import identify
from draw import YEAR, draw

st.set_page_config(page_title=f"Familienwichteln {YEAR}", page_icon="🎁")
st.title(f"🎁 Familienwichteln {YEAR}")

try:
    seed = st.secrets["WICHTEL_SEED"]
except (StreamlitSecretNotFoundError, KeyError):
    seed = None

if not isinstance(seed, str) or not seed.strip():
    st.error("Die Runde ist noch nicht eingerichtet. Bitte WICHTEL_SEED in den Streamlit-Secrets hinterlegen.")
    st.stop()

giver = identify(seed, st.session_state.get("access_code", ""))
if giver is None:
    with st.form("zugang", clear_on_submit=True):
        entered = st.text_input("Dein persönlicher Wichtelcode", type="password",
                                autocomplete="off", max_chars=64)
        submitted = st.form_submit_button("Los öffnen", type="primary")
    if submitted:
        if identify(seed, entered):
            st.session_state.access_code = entered
            st.session_state.pop("los_offen", None)
            st.rerun()
        st.error("Der Code stimmt nicht. Prüfe bitte den Code aus deiner Einladung.")
    st.stop()

assets = Path(__file__).parent / "reveal"
gift_card = st.components.v2.component(
    "wichtelgeschenk",
    html=(assets / "card.html").read_text(encoding="utf-8"),
    css=(assets / "card.css").read_text(encoding="utf-8"),
    js=(assets / "card.js").read_text(encoding="utf-8"),
)

if st.session_state.get("los_offen"):
    try:
        recipient = draw(seed)[giver]
    except ValueError as error:
        st.error(str(error))
        st.stop()
    with st.container(border=True):
        st.write(f"{giver}, du beschenkst dieses Jahr")
        st.header(recipient)
    close_label = "Ergebnis verbergen"
else:
    st.subheader(f"Dein Los, {giver}")
    result = gift_card(data={"giver": giver}, key=f"geschenk_{giver}", on_drawn_change=lambda: None)
    if result.drawn == giver:
        st.session_state.los_offen = True
        st.rerun()
    close_label = "Abmelden"

if st.button(close_label):
    st.session_state.pop("access_code", None)
    st.session_state.pop("los_offen", None)
    st.rerun()
