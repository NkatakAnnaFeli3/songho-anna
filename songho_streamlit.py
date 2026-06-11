import streamlit as st
import time

# ── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Songho – 24G2913",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS ──────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

  html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }

  .stApp {
    background: linear-gradient(150deg, #1a5c2a 0%, #2d7a3e 45%, #1e6b30 100%);
    min-height: 100vh;
  }

  /* hide streamlit default header/footer */
  #MainMenu, footer, header { visibility: hidden; }

  /* ── HEADER ── */
  .game-header {
    background: rgba(0,0,0,0.38);
    border-radius: 12px;
    padding: 12px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
    border: 1px solid rgba(255,255,255,0.1);
  }
  .game-header h1 { color: #f0e68c; font-size: 28px; font-weight: 700; letter-spacing: 3px; margin:0; }
  .game-header .sub { color: #a8d5b0; font-size: 11px; margin-top: 3px; }
  .game-header .author { color: #f0e68c; font-size: 13px; font-weight: 600; text-align: right; }
  .game-header .univ   { color: #a8d5b0; font-size: 10px; text-align: right; margin-top: 3px; }

  /* ── STAT CARDS ── */
  .stat-row { display: flex; gap: 10px; margin-bottom: 12px; }
  .stat-card {
    background: rgba(0,0,0,0.30);
    border-radius: 10px;
    padding: 9px 14px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.12);
    flex: 1;
  }
  .stat-label { color: #a8d5b0; font-size: 10px; text-transform: uppercase; letter-spacing: 0.5px; }
  .stat-value { color: #f0e68c; font-size: 20px; font-weight: 700; margin-top: 3px; }

  /* ── TURN INDICATOR ── */
  .turn-box {
    background: rgba(0,0,0,0.30);
    border: 1px solid rgba(240,230,140,0.35);
    border-radius: 10px;
    padding: 9px;
    text-align: center;
    color: #f0e68c;
    font-size: 14px;
    font-weight: 600;
    margin-bottom: 12px;
  }

  /* ── BOARD ── */
  .board-wrap {
    background: rgba(0,0,0,0.30);
    border-radius: 12px;
    padding: 12px;
    border: 2px solid rgba(255,255,255,0.15);
  }
  .board-lbl {
    text-align: center;
    color: #a8d5b0;
    font-size: 10px;
    margin-bottom: 8px;
  }
  .pit-row { display: flex; gap: 8px; justify-content: center; margin-bottom: 6px; }
  .pit-btn {
    background: rgba(120,75,30,0.65);
    border: 2px solid rgba(255,255,255,0.18);
    border-radius: 50%;
    width: 72px; height: 72px;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    cursor: pointer;
    transition: transform 0.15s, border-color 0.15s;
    color: #fff;
    text-align: center;
  }
  .pit-btn:hover { transform: scale(1.1); border-color: #f0e68c; }
  .pit-btn.active { border-color: rgba(240,230,140,0.6); }
  .pit-btn.disabled { opacity: 0.55; cursor: not-allowed; }
  .pit-num  { font-size: 17px; font-weight: 700; }
  .pit-name { font-size: 9px; color: rgba(255,255,255,0.6); margin-top: 1px; }
  .seeds-dots { display:flex; flex-wrap:wrap; gap:2px; justify-content:center; max-width:44px; }
  .dot { width:6px; height:6px; border-radius:50%; background:#e8d5a3; border:1px solid rgba(0,0,0,0.3); }

  /* ── STORE ── */
  .store-box {
    background: rgba(0,0,0,0.38);
    border-radius: 10px;
    display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    padding: 14px 8px; gap: 5px;
    border: 2px solid rgba(255,255,255,0.18);
    height: 100%;
  }
  .store-box.active-store { border-color: #f0e68c; }
  .store-lbl  { color: #a8d5b0; font-size: 10px; }
  .store-num  { color: #f0e68c; font-size: 34px; font-weight: 700; }
  .store-seed { color: #a8d5b0; font-size: 10px; }

  /* ── LOG ── */
  .log-box {
    background: rgba(0,0,0,0.28);
    border-radius: 10px;
    padding: 10px 14px;
    border: 1px solid rgba(255,255,255,0.1);
    min-height: 100px;
  }
  .log-title { color: #a8d5b0; font-size: 10px; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 7px; }
  .log-text  { color: #e8f5e9; font-size: 12px; line-height: 1.6; }
  .hist-item { color: #a8d5b0; font-size: 11px; line-height: 1.9; }

  /* ── WIN BANNER ── */
  .win-banner {
    background: linear-gradient(135deg, #1a5c2a, #2d8a40);
    border: 2px solid #f0e68c;
    border-radius: 16px;
    padding: 30px 24px;
    text-align: center;
    margin: 10px 0;
  }
  .win-trophy { font-size: 60px; }
  .win-title  { color: #f0e68c; font-size: 26px; font-weight: 700; margin: 8px 0 6px; }
  .win-sub    { color: #a8d5b0; font-size: 14px; line-height: 1.6; }
  .win-scores { display:flex; justify-content:center; gap:30px; margin: 16px 0; }
  .win-score-item .ws-lbl { color:#a8d5b0; font-size:11px; }
  .win-score-item .ws-val { color:#f0e68c; font-size:32px; font-weight:700; }
  .win-time   { color: #a8d5b0; font-size: 12px; margin-top: 6px; }

  /* streamlit button overrides */
  div.stButton > button {
    background: rgba(0,0,0,0.35) !important;
    border: 1px solid rgba(255,255,255,0.25) !important;
    color: #f0e68c !important;
    border-radius: 8px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    width: 100% !important;
    transition: background 0.15s !important;
  }
  div.stButton > button:hover {
    background: rgba(0,0,0,0.55) !important;
    border-color: #f0e68c !important;
  }
  .separator { text-align:center; color:rgba(255,255,255,0.3); font-size:12px; padding:4px 0; }
</style>
""", unsafe_allow_html=True)

# ── SESSION STATE INIT ────────────────────────────────────────────────────────
def init_state():
    if "pits" not in st.session_state:
        st.session_state.pits         = [4] * 12
        st.session_state.store_sud    = 0
        st.session_state.store_nord   = 0
        st.session_state.current      = "sud"   # "sud" ou "nord"
        st.session_state.tour         = 1
        st.session_state.history      = []
        st.session_state.last_move    = "—"
        st.session_state.game_over    = False
        st.session_state.start_time   = time.time()
        st.session_state.elapsed      = 0
        st.session_state.winner_msg   = ""
        st.session_state.winner_emoji = "🏆"
        st.session_state.winner_title = ""

init_state()

# ── HELPERS ──────────────────────────────────────────────────────────────────
SUD_IDX  = [6, 7, 8, 9, 10, 11]
NORD_IDX = [5, 4, 3, 2, 1, 0]

def pit_label(i):
    return f"N{6-i}" if i < 6 else f"S{i-5}"

def format_time(sec):
    m = int(sec) // 60
    s = int(sec) % 60
    return f"{m:02d}:{s:02d}"

def make_move(pit_idx):
    s   = st.session_state
    if s.game_over: return
    player = s.current
    seeds  = s.pits[pit_idx]
    if seeds == 0: return

    s.pits[pit_idx] = 0
    idx      = pit_idx
    captured = 0

    while seeds > 0:
        idx = (idx + 1) % 12
        if player == "sud"  and idx == 6:  s.store_sud  += 1; seeds -= 1
        if seeds == 0: break
        if player == "nord" and idx == 0:  s.store_nord += 1; seeds -= 1
        if seeds == 0: break
        s.pits[idx] += 1
        seeds -= 1

    last = idx
    if s.pits[last] in (2, 3):
        on_nord = last < 6
        on_sud  = last >= 6
        if (player == "sud" and on_nord) or (player == "nord" and on_sud):
            captured = s.pits[last]
            s.pits[last] = 0
            if player == "sud": s.store_sud  += captured
            else:               s.store_nord += captured

    name = "Sud (J1)" if player == "sud" else "Nord (J2)"
    msg  = (f"{name} joue {pit_label(pit_idx)}, "
            f"dernière graine en {pit_label(last)}, "
            + (f"capture {captured}." if captured else "aucune capture."))
    s.last_move = msg
    s.history.insert(0, f"Tour {s.tour} : {msg}")
    if len(s.history) > 7: s.history.pop()

    # Check game over
    sud_empty  = all(s.pits[i] == 0 for i in SUD_IDX)
    nord_empty = all(s.pits[i] == 0 for i in NORD_IDX)
    if sud_empty or nord_empty:
        for i in SUD_IDX:  s.store_sud  += s.pits[i]; s.pits[i] = 0
        for i in NORD_IDX: s.store_nord += s.pits[i]; s.pits[i] = 0
        s.game_over = True
        s.elapsed   = time.time() - s.start_time
        if s.store_sud > s.store_nord:
            s.winner_emoji = "🏆"
            s.winner_title = "Félicitations !"
            s.winner_msg   = f"Bravo au joueur Sud (J1) qui remporte la partie avec {s.store_sud} graines !"
        elif s.store_nord > s.store_sud:
            s.winner_emoji = "🏆"
            s.winner_title = "Félicitations !"
            s.winner_msg   = f"Bravo au joueur Nord (J2) qui remporte la partie avec {s.store_nord} graines !"
        else:
            s.winner_emoji = "🤝"
            s.winner_title = "Égalité !"
            s.winner_msg   = f"Les deux joueurs terminent à {s.store_sud} graines chacun. Belle partie !"
        return

    s.current = "nord" if player == "sud" else "sud"
    s.tour   += 1

def reset_game():
    keys = ["pits","store_sud","store_nord","current","tour","history",
            "last_move","game_over","start_time","elapsed",
            "winner_msg","winner_emoji","winner_title"]
    for k in keys:
        if k in st.session_state: del st.session_state[k]
    init_state()

# ── CHRONO (live update) ──────────────────────────────────────────────────────
s = st.session_state
if not s.game_over:
    elapsed = time.time() - s.start_time
else:
    elapsed = s.elapsed

chrono_str = format_time(elapsed)

# ── RENDER ───────────────────────────────────────────────────────────────────

# HEADER
st.markdown(f"""
<div class="game-header">
  <div>
    <h1>🌱 SONGHO</h1>
    <div class="sub">Matricule : <strong>24G2913</strong> &nbsp;|&nbsp; Version 2 Distante</div>
  </div>
  <div>
    <div class="author">NKATAK BONG ANNA FELIX</div>
    <div class="univ">Université de Yaoundé 1 &nbsp;|&nbsp; Licence 2 – Cameroun</div>
  </div>
</div>
""", unsafe_allow_html=True)

# STAT CARDS
player_label = "Sud (J1)" if s.current == "sud" else "Nord (J2)"
st.markdown(f"""
<div class="stat-row">
  <div class="stat-card"><div class="stat-label">Tour en cours</div><div class="stat-value">{player_label}</div></div>
  <div class="stat-card"><div class="stat-label">Numéro de tour</div><div class="stat-value">{s.tour}</div></div>
  <div class="stat-card"><div class="stat-label">Score Sud (J1)</div><div class="stat-value">{s.store_sud}</div></div>
  <div class="stat-card"><div class="stat-label">Score Nord (J2)</div><div class="stat-value">{s.store_nord}</div></div>
  <div class="stat-card"><div class="stat-label">⏱ Chrono</div><div class="stat-value">{chrono_str}</div></div>
</div>
""", unsafe_allow_html=True)

# WIN BANNER
if s.game_over:
    st.markdown(f"""
    <div class="win-banner">
      <div class="win-trophy">{s.winner_emoji}</div>
      <div class="win-title">{s.winner_title}</div>
      <div class="win-sub">{s.winner_msg}</div>
      <div class="win-scores">
        <div class="win-score-item"><div class="ws-lbl">Sud (J1)</div><div class="ws-val">{s.store_sud}</div></div>
        <div class="win-score-item" style="align-self:center;color:#a8d5b0;font-size:22px;">vs</div>
        <div class="win-score-item"><div class="ws-lbl">Nord (J2)</div><div class="ws-val">{s.store_nord}</div></div>
      </div>
      <div class="win-time">Durée de la partie : {format_time(s.elapsed)}</div>
    </div>
    """, unsafe_allow_html=True)

    col_r1, col_r2, col_r3 = st.columns([2,2,2])
    with col_r2:
        if st.button("🔄 Nouvelle partie", key="restart"):
            reset_game()
            st.rerun()
    st.stop()

# TURN INDICATOR
turn_txt = f"🟡 Tour de Sud (Joueur 1) — Choisissez une case S1–S6" if s.current == "sud" \
      else f"🔵 Tour de Nord (Joueur 2) — Choisissez une case N1–N6"
st.markdown(f'<div class="turn-box">{turn_txt}</div>', unsafe_allow_html=True)

# ── BOARD ────────────────────────────────────────────────────────────────────
col_left, col_board, col_right = st.columns([1, 6, 1])

with col_left:
    st.markdown(f"""
    <div class="store-box {'active-store' if s.current=='nord' else ''}">
      <div class="store-lbl">Nord (J2)</div>
      <div class="store-num">{s.store_nord}</div>
      <div class="store-seed">graines</div>
    </div>
    """, unsafe_allow_html=True)

with col_board:
    st.markdown('<div class="board-wrap">', unsafe_allow_html=True)

    # NORD ROW (N6→N1 = indices 5,4,3,2,1,0)
    st.markdown('<div class="board-lbl">Nord (Joueur 2) — N6 à N1 →</div>', unsafe_allow_html=True)
    nord_cols = st.columns(6)
    for col_i, pit_i in enumerate(NORD_IDX):
        with nord_cols[col_i]:
            count   = s.pits[pit_i]
            lbl     = pit_label(pit_i)
            enabled = (s.current == "nord" and count > 0 and not s.game_over)
            dots    = "".join(['<div class="dot"></div>'] * min(count, 12))
            st.markdown(f"""
            <div style="text-align:center;margin-bottom:2px;">
              <span style="color:#a8d5b0;font-size:10px;">{lbl}</span>
            </div>
            <div style="display:flex;flex-wrap:wrap;gap:2px;justify-content:center;
                        min-height:20px;margin-bottom:2px;">{dots}</div>
            <div style="text-align:center;color:#fff;font-size:18px;font-weight:700;">{count}</div>
            """, unsafe_allow_html=True)
            if enabled:
                if st.button(f"Jouer", key=f"n_{pit_i}"):
                    make_move(pit_i)
                    st.rerun()
            else:
                st.markdown(
                    f'<div style="height:30px;background:rgba(0,0,0,0.2);'
                    f'border-radius:6px;margin-top:4px;opacity:0.4;"></div>',
                    unsafe_allow_html=True
                )

    st.markdown('<div class="separator">──────────────────────────────────────────────</div>',
                unsafe_allow_html=True)

    # SUD ROW (S1→S6 = indices 6,7,8,9,10,11)
    sud_cols = st.columns(6)
    for col_i, pit_i in enumerate(SUD_IDX):
        with sud_cols[col_i]:
            count   = s.pits[pit_i]
            lbl     = pit_label(pit_i)
            enabled = (s.current == "sud" and count > 0 and not s.game_over)
            dots    = "".join(['<div class="dot"></div>'] * min(count, 12))
            if enabled:
                if st.button(f"Jouer", key=f"s_{pit_i}"):
                    make_move(pit_i)
                    st.rerun()
            else:
                st.markdown(
                    f'<div style="height:30px;background:rgba(0,0,0,0.2);'
                    f'border-radius:6px;margin-bottom:4px;opacity:0.4;"></div>',
                    unsafe_allow_html=True
                )
            st.markdown(f"""
            <div style="text-align:center;color:#fff;font-size:18px;font-weight:700;">{count}</div>
            <div style="display:flex;flex-wrap:wrap;gap:2px;justify-content:center;
                        min-height:20px;margin-top:2px;">{dots}</div>
            <div style="text-align:center;margin-top:2px;">
              <span style="color:#a8d5b0;font-size:10px;">{lbl}</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="board-lbl" style="margin-top:8px;">← S1 à S6 — Sud (Joueur 1)</div>',
                unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)  # .board-wrap

with col_right:
    st.markdown(f"""
    <div class="store-box {'active-store' if s.current=='sud' else ''}">
      <div class="store-lbl">Sud (J1)</div>
      <div class="store-num">{s.store_sud}</div>
      <div class="store-seed">graines</div>
    </div>
    """, unsafe_allow_html=True)

# ── LOG + CONTROLS ────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
log_col, hist_col, btn_col = st.columns([3, 3, 2])

with log_col:
    st.markdown(f"""
    <div class="log-box">
      <div class="log-title">Dernier coup</div>
      <div class="log-text">{s.last_move}</div>
    </div>
    """, unsafe_allow_html=True)

with hist_col:
    hist_html = "<br>".join(
        [f'<div class="hist-item">{i+1}. {h}</div>' for i, h in enumerate(s.history)]
    ) or '<div class="hist-item">—</div>'
    st.markdown(f"""
    <div class="log-box">
      <div class="log-title">Historique</div>
      {hist_html}
    </div>
    """, unsafe_allow_html=True)

with btn_col:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Nouvelle partie"):
        reset_game()
        st.rerun()

# Auto-refresh chrono every 1 second while game is running
if not s.game_over:
    time.sleep(1)
    st.rerun()
