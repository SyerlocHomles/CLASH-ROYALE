import streamlit as st
import time

# Inisialisasi State
if 'elixir' not in st.session_state:
    st.session_state.elixir = 5
    st.session_state.player_units = [] # List of {pos: [r,c], hp: 10, type: '⚔️'}
    st.session_state.enemy_units = []
    st.session_state.tower_hp = {"p": 100, "e": 100}

st.title("🏹 Streamlit Royale")

# Sidebar untuk Stats
st.sidebar.metric("Elixir", f"{int(st.session_state.elixir)}/10")
st.sidebar.progress(st.session_state.elixir / 10)

# Kolom Kartu (Deck)
cols = st.columns(3)
with cols[0]:
    if st.button("Spawn Knight (3💧)"):
        if st.session_state.elixir >= 3:
            st.session_state.player_units.append({"pos": [4, 0], "hp": 50, "icon": "🛡️"})
            st.session_state.elixir -= 3

# Logika Pergerakan (Backend sederhana)
def update_game():
    # Elixir Fill
    if st.session_state.elixir < 10:
        st.session_state.elixir += 0.5
    
    # Gerakkan unit Player ke atas (baris berkurang)
    for unit in st.session_state.player_units:
        if unit["pos"][0] > 0:
            unit["pos"][0] -= 1
        else:
            st.session_state.tower_hp["e"] -= 10 # Tabrak tower musuh

# Visualisasi Arena via HTML
grid_data = [["" for _ in range(2)] for _ in range(5)]

# Render Tower
grid_data[0][0] = "🏰" # Enemy Tower
grid_data[4][0] = "🏰" # Player Tower

# Render Units
for u in st.session_state.player_units:
    grid_data[u['pos'][0]][u['pos'][1]] = u['icon']

# Generate HTML
html_arena = "<div class='arena'>"
for r in range(5):
    for c in range(2):
        cell_class = "cell tower" if (r==0 or r==4) else "cell"
        html_arena += f"<div class='{cell_class}'>{grid_data[r][c]}</div>"
html_arena += "</div>"

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown(html_arena, unsafe_allow_html=True)

# Game Loop (Auto Refresh)
time.sleep(1)
update_game()
st.rerun()
