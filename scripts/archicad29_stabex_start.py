"""
STABEX HUB — Archicad 29 starter modelling via Tapir JSON API (port 19723).
Schemas verified against local Tapir AC source (ElementCreationCommands.cpp):
- TapirCommand.CreateSlabs: {"slabsData":[{"level":0.0,"polygonCoordinates":[{"x":..,"y":..}]}]}
- TapirCommand.CreateColumns: {"columnsData":[{"coordinates":{"x":..,"y":..,"z":..}}]}
- TapirCommand.CreateZones: {"zonesData":[{"name":..,"numberStr":..,"geometry":{"polygonCoordinates":[...]}}]}
- Walls: Tapir has NO CreateWalls; official API.CreateElements not found on AC29 wrapper (probed below).
Coordinates in metres = Stabex brief plan (lounge x40-92 y74-88; service x6-22 y68-84; island line y38).
Run: python archicad29_stabex_start.py  (Archicad 29 open, Tapir add-on active)
"""
import json, urllib.request, sys

URL = "http://127.0.0.1:19723"

def send(command, parameters=None):
    body = json.dumps({"command": command, "parameters": parameters or {}}).encode("utf-8")
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read())
    except Exception as e:
        return {"error": str(e)}

def tapir(command, parameters=None):
    result = send("API.ExecuteAddOnCommand", {
        "addOnCommandId": {"commandNamespace": "TapirCommand", "commandName": command},
        "addOnCommandParameters": parameters or {}})
    if result and "result" in result:
        return result["result"].get("addOnCommandResponse", {})
    return result

def brief(tag, r):
    print("%s -> %s" % (tag, json.dumps(r)[:350]))
    return bool(r and r.get("succeeded"))

print("=" * 60)
print("  STABEX HUB - Archicad 29 starter via Tapir (AC29 schemas)")
print("=" * 60)
ping = send("API.GetProductInfo")
print("ping:", json.dumps(ping)[:300])
if not (ping and ping.get("succeeded")):
    sys.exit(1)

def slab(pts, name):
    coords = [{"x": p[0], "y": p[1]} for p in pts]
    return brief("slab " + name, tapir("CreateSlabs", {"slabsData": [{"level": 0.0, "polygonCoordinates": coords}]}))

ok_slab1 = slab([(40,74),(92,74),(92,88),(40,88)], "LOUNGE")
ok_slab2 = slab([(6,68),(22,68),(22,84),(6,84)], "SERVICE")

cols = [{"coordinates": {"x": float(x), "y": 38.0, "z": 0.0}} for x in (18,30,42,54,66)]
ok_cols = brief("columns x5 island-line y38", tapir("CreateColumns", {"columnsData": cols}))

def zone(name, num, x1, y1, x2, y2):
    coords = [{"x":x1,"y":y1},{"x":x2,"y":y1},{"x":x2,"y":y2},{"x":x1,"y":y2}]
    return brief("zone " + name, tapir("CreateZones", {"zonesData": [{
        "name": name, "numberStr": num, "floorIndex": 0,
        "geometry": {"polygonCoordinates": coords}}]}))

ok_z1 = zone("WC Prayer", "GF-04", 40, 74, 48, 88)
ok_z2 = zone("CB Mart", "GF-01", 48, 74, 68, 88)
ok_z3 = zone("Sta Cafe", "GF-02", 68, 74, 82, 88)
ok_z4 = zone("Sta Xpress", "GF-03", 82, 74, 92, 88)

# Wall route probes (AC29 official API name differs by version — log what exists)
wall_params = {"elements": [{"elementType": "Wall", "begCoordinate": {"x": 40, "y": 74},
                             "endCoordinate": {"x": 92, "y": 74}, "floorInd": 0,
                             "height": 4.0, "thickness": 0.23, "geometryMethod": "Straight"}]}
for cmd in ("API.CreateElements", "API.CreateElement"):
    r = send(cmd, wall_params)
    print("wall probe %s -> %s" % (cmd, json.dumps(r)[:250]))

all_el = send("API.GetAllElements", {})
els = (all_el.get("result") or {}).get("elements", []) if all_el else []
print("=" * 60)
print("GetAllElements count:", len(els))
print("slabs ok:", ok_slab1, ok_slab2, "| columns ok:", ok_cols, "| zones ok:", ok_z1, ok_z2, ok_z3, ok_z4)
print("element ids sample:", [e.get("elementId", {}).get("guid", e) if isinstance(e, dict) else e for e in els[:6]])
