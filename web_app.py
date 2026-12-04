"""
web_app.py - Web version of Save the Penny (Flask). Same class, module and CSV.
Course : PWP | Student: Harsh Parmar | Enrollment: 92500133012
Run    : python web_app.py   then open http://127.0.0.1:5000
"""
import io
import pandas as pd
import matplotlib
matplotlib.use("Agg")
from flask import Flask, request, redirect, send_file, render_template_string
from expense_tracker import ExpenseTracker
import piggy_module as pm

app = Flask(__name__)
state = {"tracker": None, "error": "", "info": ""}
FACE = {"Happy": "😄", "Okay": "🙂", "Worried": "😟", "Broke": "😵"}
COLOR = {"Happy": "#2f9e44", "Okay": "#f08c00", "Worried": "#e8590c", "Broke": "#e03131"}
ALL_BADGES = [("First Step", "Add your first expense"),
              ("Record Keeper", "Add 10 expenses"),
              ("Smart Saver", "10+ expenses and under 80% budget")]

PAGE = """<!doctype html><html><head><meta charset="utf-8"><title>Save the Penny</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;font-family:'Segoe UI',Arial,sans-serif;background:linear-gradient(135deg,#fff0f6,#e7f5ff);color:#212529;min-height:100vh}
.w{max-width:960px;margin:auto;padding:22px}
.top{text-align:center;margin-bottom:6px}.top h1{margin:0;font-size:38px;color:#c2255c}
.top small{color:#6c757d}
.card{background:#fff;border-radius:16px;padding:20px;margin:16px 0;box-shadow:0 4px 14px #0001}
.hero{text-align:center;border-top:8px solid var(--m)}.pig{font-size:84px;line-height:1}
.hero h2{margin:6px 0;color:var(--m)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-top:14px}
.st{background:#f8f9fa;border-radius:12px;padding:12px}.st b{display:block;font-size:22px}.st span{color:#6c757d;font-size:13px}
.bar{background:#e9ecef;border-radius:10px;height:20px;overflow:hidden;margin-top:14px}
.bar div{height:100%;background:var(--m);border-radius:10px}
.badges{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}
.bd{flex:1;min-width:200px;border-radius:12px;padding:12px;background:#fff3bf;border:2px solid #fab005}
.bd.off{background:#f1f3f5;border-color:#dee2e6;color:#868e96;filter:grayscale(1)}
.bd small{display:block}
.row{display:flex;gap:10px;flex-wrap:wrap}
input,select{padding:11px;font-size:15px;border:1px solid #ced4da;border-radius:8px;flex:1;min-width:120px}
button,.btn{padding:11px 18px;font-size:15px;border:0;border-radius:8px;background:#c2255c;color:#fff;cursor:pointer;text-decoration:none;display:inline-block}
.btn.g{background:#2f9e44}.btn.b{background:#1971c2}.btn.x{background:#868e96}
.msg{padding:12px 16px;border-radius:10px;margin:12px 0}.err{background:#ffe3e3;color:#c92a2a}.ok{background:#d3f9d8;color:#2b8a3e}
table{width:100%;border-collapse:collapse}th{background:#c2255c;color:#fff;text-align:left}
td,th{padding:9px 10px}tr:nth-child(even) td{background:#fff5f8}
.cat{display:flex;align-items:center;gap:10px;margin:6px 0}.cat span{width:70px}.cat i{display:block;height:14px;background:#c2255c;border-radius:8px}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
img{max-width:100%}h3{margin:0 0 10px}
</style></head><body><div class="w">
<div class="top"><h1>🐷 Save the Penny</h1><small>PWP | Harsh Parmar | 92500133012</small></div>
{% if error %}<div class="msg err">⚠ {{error}}</div>{% endif %}
{% if info %}<div class="msg ok">✔ {{info}}</div>{% endif %}
{% if not t %}
<div class="card"><h3>Enter your monthly budget</h3>
<form method="post" action="/budget" class="row"><input name="budget" placeholder="Example: 3000" required autofocus><button>Start</button></form></div>
{% else %}
<div class="card hero" style="--m:{{col}}"><div class="pig">{{face}}</div>
<h2>Piggy is {{mood}}: {{msg}}</h2>
<div class="bar"><div style="width:{{[pct,100]|min}}%"></div></div>
<div class="stats">
<div class="st"><span>Budget</span><b>{{budget}}</b></div>
<div class="st"><span>Spent</span><b>{{spent}}</b></div>
<div class="st"><span>Money left</span><b>{{left}}</b></div>
<div class="st"><span>Budget used</span><b>{{pct_txt}}%</b></div>
<div class="st"><span>Expenses</span><b>{{count}}</b></div></div></div>
<div class="card"><h3>🏅 Badges</h3><div class="badges">
{% for name, how, got in badges %}<div class="bd {{'' if got else 'off'}}"><b>{{'🏅' if got else '🔒'}} {{name}}</b><small>{{how}}</small></div>{% endfor %}</div></div>
<div class="card"><h3>➕ Add expense</h3>
<form method="post" action="/add" class="row"><input name="amount" placeholder="Amount" required>
<select name="category">{% for c in cats %}<option>{{c}}</option>{% endfor %}</select>
<input name="note" placeholder="Note"><button>Add</button></form></div>
<div class="card"><h3>📋 All expenses</h3><div style="overflow-x:auto"><table>
<tr><th>#</th><th>Date</th><th>Amount</th><th>Category</th><th>Note</th></tr>
{% for e in rows %}<tr><td>{{loop.index}}</td><td>{{e.date}}</td><td>{{e.amt}}</td><td>{{e.category}}</td><td>{{e.note}}</td></tr>
{% else %}<tr><td colspan=5>No expenses yet.</td></tr>{% endfor %}</table></div></div>
{% if rows %}<div class="two"><div class="card"><h3>🥧 Pie chart</h3><img src="/pie.png"></div>
<div class="card"><h3>📊 Spending by category</h3>
{% for name, amt, w in cat_rows %}<div class="cat"><span>{{name}}</span><i style="width:{{w}}%"></i><b>{{amt}}</b></div>{% endfor %}</div></div>{% endif %}
<div class="card"><h3>💾 Save & download</h3><div class="row">
<form method="post" action="/save"><button>Save to CSV</button></form>
<a class="btn g" href="/download">⬇ Download CSV</a>
<a class="btn b" href="/pie.png?download=1">⬇ Download pie chart</a>
<a class="btn x" href="/reset">Change budget</a></div></div>
{% endif %}</div></body></html>"""


@app.route("/")
def home():
    t = state["tracker"]
    err, info = state["error"], state["info"]
    state["error"] = state["info"] = ""
    if t is None:
        return render_template_string(PAGE, t=None, error=err, info=info)
    mood, msg = t.mood()
    earned = t.badges()
    badges = [(n, h, n in earned) for n, h in ALL_BADGES]
    rows = [dict(e, amt=pm.fmt(e["amount"])) for e in t.expenses]
    totals = {}
    for e in t.expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    top = max(totals.values()) if totals else 1
    cat_rows = [(c, pm.fmt(a), round(a / top * 60)) for c, a in sorted(totals.items(), key=lambda x: -x[1])]
    return render_template_string(
        PAGE, t=t, error=err, info=info, mood=mood, msg=msg, face=FACE[mood], col=COLOR[mood],
        badges=badges, cats=pm.CATEGORIES, rows=rows, cat_rows=cat_rows, count=len(rows),
        budget=pm.fmt(t.budget), spent=pm.fmt(t.total_spent()), left=pm.fmt(t.money_left()),
        pct=t.percent_used(), pct_txt=pm.fmt(round(t.percent_used(), 2)))


@app.route("/budget", methods=["POST"])
def budget():
    try:
        t = ExpenseTracker(pm.parse_amount(request.form["budget"]))
        state["info"] = t.load_csv()
        state["tracker"] = t
    except ValueError as error:
        state["error"] = str(error)
    return redirect("/")


@app.route("/add", methods=["POST"])
def add():
    try:
        state["tracker"].add_expense(request.form["amount"], request.form["category"], request.form["note"])
        state["info"] = "Expense added."
    except ValueError as error:
        state["error"] = str(error)
    return redirect("/")


@app.route("/save", methods=["POST"])
def save():
    state["tracker"].save_csv()
    state["info"] = "Saved to expenses.csv"
    return redirect("/")


@app.route("/download")
def download():
    t = state["tracker"]
    if t is None:
        return redirect("/")
    data = pd.DataFrame(t.expenses, columns=t.COLUMNS).to_csv(index=False)
    return send_file(io.BytesIO(data.encode("utf-8")), mimetype="text/csv",
                     as_attachment=True, download_name="expenses.csv")


@app.route("/reset")
def reset():
    state["tracker"] = None
    return redirect("/")


@app.route("/pie.png")
def pie():
    t = state["tracker"]
    fig = t.build_pie() if t else None
    if fig is None:
        return redirect("/")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110, bbox_inches="tight")
    matplotlib.pyplot.close(fig)
    buf.seek(0)
    return send_file(buf, mimetype="image/png", as_attachment=bool(request.args.get("download")),
                     download_name="piggy_pie_chart.png")


if __name__ == "__main__":
    app.run(debug=False)
