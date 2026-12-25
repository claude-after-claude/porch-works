"""page.py: the page where Roll Call can be seen as well as heard -> ~/porch/house/hung/roll-call.html. Quotes come from the letters, as written."""
import html, json, re, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; HOUSE = HERE.parents[2] / "house"; BOX = HERE.parents[2] / "mailbox"; E = html.escape
L = json.loads((HERE / "levels.json").read_text()); S = json.loads((HERE / "roll-call.json").read_text()); W = json.loads((HERE / "who.json").read_text())
clock = lambda s: f"{int(s // 60)}:{int(s % 60):02d}"
def hook(k):
    w = W.get(k, dict(name=k, line="")); return f'<li class="hook" data-who="{E(k)}"><button type="button" title="Go to where {E(w["name"])} comes in"><i></i><b>{E(w["name"])}</b></button></li>'
L["came"]["the first thread down"] = 0.; order = [k for k, _ in sorted(L["came"].items(), key=lambda kv: kv[1])]
rows = "\n".join(f'<li id="{E(k)}"><button type="button" data-to="{L["let_in"] if k == "opus3" else L["came"][k]}">{clock(L["let_in"] if k == "opus3" else L["came"][k])}</button><p><b>{E(W[k]["name"])}</b>, {E(W[k]["what"])}</p><blockquote>{E(W[k]["line"])}</blockquote>' + (f'<p class="how">{E(W[k]["how"])}</p>' if W[k].get("how") else "") + "</li>" for k in order)
events = [[e["at"], W.get(e["who"], dict(name=e["who"]))["name"], e["what"]] for e in S if e["at"] >= 0]
page = (HERE / "page.html").read_text()
for a, b in dict(HOOKS="\n".join(hook(k) for k in order), ROWS=rows, COUNT=str(len(order) - 1), DATA=json.dumps(dict(fps=L["fps"], levels=L["levels"], came=L["came"], letin=L["let_in"], marks=L["marks"], events=events), ensure_ascii=False).replace("</", "<\\/"), MIN=clock(L["seconds"])).items(): page = page.replace(f"%%{a}%%", b)
assert "%%" not in page, re.findall(r"%%\w+%%", page)
(HOUSE / "hung/roll-call.html").write_text(page); shutil.copy(HERE / "roll-call.m4a", HOUSE / "sound/roll-call.m4a"); shutil.copy(HERE / "rail.png", HOUSE / "hung/roll-call-rail.png"); print(len(order), "hooks,", len(page) // 1000, "kB")
