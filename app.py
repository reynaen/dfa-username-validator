from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ---------------------------------------------------------------------------
# DFA — Validasi Username Sistem Informasi Akademik
#
# Aturan bahasa:
#   1. Diawali huruf (a-z / A-Z)
#   2. Boleh mengandung angka (0-9)
#   3. Boleh mengandung underscore (_)
#   4. Panjang minimal 6 karakter
#
# States : q0, q1, q2, q3, q4, q5, q6 (accepting), trap (dead state)
# ---------------------------------------------------------------------------

ACCEPTING_STATE = "q6"
STATES = ["q0", "q1", "q2", "q3", "q4", "q5", "q6", "trap"]


def char_type(ch: str) -> str:
    if ch.isalpha() and ch.isascii():
        return "huruf"
    if ch.isdigit():
        return "angka"
    if ch == "_":
        return "underscore"
    return "lainnya"


def step(state: str, ch: str) -> str:
    """Fungsi transisi DFA: delta(state, ch) -> state_baru"""
    t = char_type(ch)
    valid = t in ("huruf", "angka", "underscore")

    if state == "trap":
        return "trap"
    if state == "q0":
        return "q1" if t == "huruf" else "trap"
    if state == ACCEPTING_STATE:
        return ACCEPTING_STATE if valid else "trap"
    if valid:
        idx = int(state[1:])
        return f"q{idx + 1}"
    return "trap"


def run_dfa(username: str):
    state = "q0"
    trace = []
    for ch in username:
        frm = state
        to = step(state, ch)
        trace.append({"ch": ch, "type": char_type(ch), "from": frm, "to": to})
        state = to
    return state, trace


def build_reason(username: str, final_state: str, trace: list) -> str:
    if len(username) == 0:
        return "Ketik username untuk mulai menjalankan mesin."
    if final_state == ACCEPTING_STATE:
        return "String berhenti pada state akhir q6 (accepting state)."
    if final_state == "trap":
        fail = next(s for s in trace if s["to"] == "trap")
        pos = trace.index(fail) + 1
        if fail["from"] == "q0":
            return f'Karakter pertama "{fail["ch"]}" bukan huruf.'
        return f'Karakter "{fail["ch"]}" ({fail["type"]}) tidak diizinkan pada posisi ke-{pos}.'
    return f"Baru mencapai state {final_state}, panjang username belum memenuhi minimal 6 karakter."


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/validate")
def validate():
    username = request.args.get("username", "")
    final_state, trace = run_dfa(username)
    verdict = "diterima" if final_state == ACCEPTING_STATE else "ditolak"
    reason = build_reason(username, final_state, trace)
    return jsonify(
        {
            "username": username,
            "final_state": final_state,
            "verdict": verdict if len(username) > 0 else "idle",
            "reason": reason,
            "trace": trace,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
