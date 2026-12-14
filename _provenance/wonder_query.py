"""Query CDC WONDER D69 (Linked Birth/Infant Death 2007-2024) via the API, national data only.
Usage: wonder_query.py form.html out.xml B_1 [B_2 ...]"""
import re, sys, html, urllib.request, urllib.parse
form, out, *groups = sys.argv[1:]
t = open(form, encoding="utf-8", errors="ignore").read()
params = {}
for m in re.finditer(r'<select[^>]*name="([^"]+)"[^>]*>(.*?)</select>', t, re.S):
    name, body = m.group(1), m.group(2)
    sel = re.findall(r'<option[^>]*selected[^>]*value="([^"]*)"|<option[^>]*value="([^"]*)"[^>]*selected', body)
    vals = [a or b for a, b in sel] or [re.findall(r'value="([^"]*)"', body)[0]]
    params[name] = vals
for m in re.finditer(r'<input[^>]*>', t):
    tag = m.group(0)
    n = re.search(r'name="([^"]+)"', tag); v = re.search(r'value="([^"]*)"', tag)
    typ = re.search(r'type="([^"]+)"', tag)
    if not n: continue
    typ = typ.group(1).lower() if typ else "text"
    if typ in ("radio", "checkbox") and "checked" not in tag: continue
    if typ in ("submit", "button", "image"): continue
    params.setdefault(n.group(1), []).append(html.unescape(v.group(1)) if v else "")
for k in [k for k in params if k.startswith("B_")]:
    params[k] = ["*None*"]
for i, g in enumerate(groups, 1):
    params[f"B_{i}"] = [g]
params["V_D69.V9"] = ["*All*"]
params["accept_datause_restrictions"] = ["true"]
params["action-Send"] = ["Send"]
# location fields must stay at *All* for the API
xml = ["<request-parameters>"]
for k, vs in params.items():
    if k in ("stage", "saved_id", "action-I Agree"): continue
    xml.append("<parameter><name>%s</name>%s</parameter>" % (html.escape(k), "".join("<value>%s</value>" % html.escape(v) for v in vs)))
xml.append("</request-parameters>")
data = urllib.parse.urlencode({"request_xml": "".join(xml), "accept_datause_restrictions": "true"}).encode()
r = urllib.request.urlopen("https://wonder.cdc.gov/controller/datarequest/D69", data=data, timeout=180)
open(out, "wb").write(r.read())
print("ok")
