"""
archicad-uganda-mcp — our Archicad MCP server (re-engineered from Tapir schemas).

Bridge: Archicad JSON API + Tapir Add-On commands over http://127.0.0.1:19723
Schemas verified against local Tapir source (ElementCreationCommands.cpp, AC29):
  CreateSlabs   {"slabsData":[{"level":0.0,"polygonCoordinates":[{"x":..,"y":..}]}]}
  CreateColumns {"columnsData":[{"coordinates":{"x":..,"y":..,"z":..}}]}
  CreateZones   {"zonesData":[{"name":..,"numberStr":..,"floorIndex":0,
                                "geometry":{"polygonCoordinates":[...]}}]}
  CreatePolylines {"polylinesData":[{"floorInd":0,"coordinates":[{"x":..,"y":..}]}]}
  GetDetailsOfElements {"elements":[{"elementId":{"guid":..}}]}
  GetElementPreviewImage {"elementId":{"guid":..},"imageType":"3D","width":900,"height":650}
Official (wrapper-probed): API.GetProductInfo, API.GetAllElements, API.Get3DBoundingBoxes.
NOT available on AC29 wrapper: API.CreateElements/CreateElement (walls) — see README gap note.

Safety: every create_* tool requires confirm=true. This server never saves the project unless
a future save_project tool is explicitly added and confirmed. Studio pattern credited:
protocol handling follows the local tapir_mcp_server.py (MYTHOS) conventions.
"""
import json, sys, urllib.request, urllib.error, base64, math

TAPIR_URL = "http://127.0.0.1:19723"
SERVER_NAME = "archicad-uganda"
SERVER_VERSION = "1.0.0"

def send(obj):
    sys.stdout.write(json.dumps(obj) + "\n"); sys.stdout.flush()

def ok(req_id, result):
    send({"jsonrpc": "2.0", "id": req_id, "result": result})

def err(req_id, code, message):
    send({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}})

def run_command(command, parameters=None):
    body = json.dumps({"command": command, "parameters": parameters or {}}).encode("utf-8")
    req = urllib.request.Request(TAPIR_URL, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read())
    except urllib.error.URLError as e:
        return {"error": "Cannot reach Archicad via Tapir (is AC open with Tapir active?): %s" % e}
    except Exception as e:
        return {"error": str(e)}
    if not data.get("succeeded"):
        return {"error": data.get("error", "Command failed"), "raw": data}
    return data.get("result", {})

def tapir(command, parameters=None):
    result = run_command("API.ExecuteAddOnCommand", {
        "addOnCommandId": {"commandNamespace": "TapirCommand", "commandName": command},
        "addOnCommandParameters": parameters or {}})
    if isinstance(result, dict) and "addOnCommandResponse" in result:
        return result["addOnCommandResponse"]
    return result

def need_confirm(args):
    return args.get("confirm") is True

def pts2d(polygon):
    return [{"x": float(p[0]), "y": float(p[1])} for p in polygon]

TOOLS = [
    {"name": "ping_archicad", "description": "Check Archicad + Tapir are live; returns product version.", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_project_info", "description": "Tapir GetProjectInfo for the open project.", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_stories", "description": "List stories (name, level, index) in the open project.", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "list_elements", "description": "List all element GUIDs in the open project (official GetAllElements).", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_details", "description": "Full details for element GUIDs (Tapir GetDetailsOfElements).", "inputSchema": {"type": "object", "properties": {"guids": {"type": "array", "items": {"type": "string"}}}, "required": ["guids"]}},
    {"name": "get_bounding_boxes", "description": "3D bounding boxes (dimensions) for element GUIDs.", "inputSchema": {"type": "object", "properties": {"guids": {"type": "array", "items": {"type": "string"}}}, "required": ["guids"]}},
    {"name": "count_by_type", "description": "Count elements by type (Wall, Slab, Column, Zone, ...).", "inputSchema": {"type": "object", "properties": {"types": {"type": "array", "items": {"type": "string"}}}}, "required": ["types"]},
    {"name": "fit_window", "description": "Fit current Archicad window to all elements (Tapir FitInWindow).", "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_preview_image", "description": "Render a 3D preview PNG of one element; saves to output_path and returns its path.", "inputSchema": {"type": "object", "properties": {"guid": {"type": "string"}, "output_path": {"type": "string"}, "width": {"type": "integer"}, "height": {"type": "integer"}}, "required": ["guid", "output_path"]}},
    {"name": "create_slabs", "description": "Create slabs from polygons [[x,y],...] at level (confirm=true required).", "inputSchema": {"type": "object", "properties": {"polygons": {"type": "array", "items": {"type": "array", "items": {"type": "array", "items": {"type": "number"}}}}, "level": {"type": "number"}, "confirm": {"type": "boolean"}}, "required": ["polygons", "confirm"]}},
    {"name": "create_columns", "description": "Create columns at [[x,y,z],...] points (confirm=true required). Defaults from template; set profile/height afterwards via GUI or SetDetails.", "inputSchema": {"type": "object", "properties": {"points": {"type": "array", "items": {"type": "array", "items": {"type": "number"}}}, "confirm": {"type": "boolean"}}, "required": ["points", "confirm"]}},
    {"name": "create_zones", "description": "Create zones [{name,number,polygon:[[x,y],...]}] (confirm=true required).", "inputSchema": {"type": "object", "properties": {"zones": {"type": "array", "items": {"type": "object", "properties": {"name": {"type": "string"}, "number": {"type": "string"}, "polygon": {"type": "array", "items": {"type": "array", "items": {"type": "number"}}}}}}, "confirm": {"type": "boolean"}}, "required": ["zones", "confirm"]}},
    {"name": "create_polylines", "description": "Create 2D polylines from point lists (confirm=true required).", "inputSchema": {"type": "object", "properties": {"polylines": {"type": "array", "items": {"type": "array", "items": {"type": "array", "items": {"type": "number"}}}}, "confirm": {"type": "boolean"}}, "required": ["polylines", "confirm"]}},
    {"name": "create_walls", "description": "Create straight walls [{beg:[x,y],end:[x,y],thickness?,height?}] (confirm=true required). Requires Uganda native add-on build (CreateWalls command); fails cleanly on stock Tapir.", "inputSchema": {"type": "object", "properties": {"walls": {"type": "array", "items": {"type": "object", "properties": {"beg": {"type": "array", "items": {"type": "number"}}, "end": {"type": "array", "items": {"type": "number"}}, "thickness": {"type": "number"}, "height": {"type": "number"}}}}, "confirm": {"type": "boolean"}}, "required": ["walls", "confirm"]}},
]

def execute_tool(name, args):
    if name == "ping_archicad":
        r = send_official("API.GetProductInfo")
        return json.dumps(r, indent=1)[:2000]
    if name == "get_project_info":
        return json.dumps(tapir("GetProjectInfo", {}), indent=1)[:3000]
    if name == "get_stories":
        return json.dumps(tapir("GetStories", {}), indent=1)[:3000]
    if name == "list_elements":
        r = run_command("API.GetAllElements", {})
        els = r.get("elements", []) if isinstance(r, dict) else []
        return "Elements (%d):\n%s" % (len(els), "\n".join(str(e) for e in els[:200]))
    if name == "get_details":
        els = [{"elementId": {"guid": g}} for g in args.get("guids", [])]
        return json.dumps(tapir("GetDetailsOfElements", {"elements": els}), indent=1)[:6000]
    if name == "get_bounding_boxes":
        els = [{"elementId": {"guid": g}} for g in args.get("guids", [])]
        return json.dumps(run_command("API.Get3DBoundingBoxes", {"elements": els}), indent=1)[:4000]
    if name == "count_by_type":
        counts = {}
        for t in args.get("types", []):
            r = tapir("GetElementsByType", {"elementType": t, "filters": ["IsVisibleByLayer"]})
            counts[t] = len(r.get("elements", [])) if isinstance(r, dict) else 0
        return "Counts: " + json.dumps(counts)
    if name == "fit_window":
        return json.dumps(tapir("FitInWindow", {}))[:500]
    if name == "get_preview_image":
        r = tapir("GetElementPreviewImage", {
            "elementId": {"guid": args["guid"]}, "imageType": "3D", "format": "png",
            "width": int(args.get("width", 900)), "height": int(args.get("height", 650))})
        img = r.get("previewImage") if isinstance(r, dict) else None
        if not img:
            return "Preview failed: %s" % json.dumps(r)[:500]
        with open(args["output_path"], "wb") as f:
            f.write(base64.b64decode(img))
        return "Saved preview PNG -> %s (%d b64 chars)" % (args["output_path"], len(img))
    if name in ("create_slabs", "create_columns", "create_zones", "create_polylines", "create_walls"):
        if not need_confirm(args):
            return "REFUSED: %s is a write tool — pass confirm=true explicitly." % name
        if name == "create_slabs":
            data = [{"level": float(args.get("level", 0.0)), "polygonCoordinates": pts2d(p)} for p in args.get("polygons", [])]
            return json.dumps(tapir("CreateSlabs", {"slabsData": data}), indent=1)[:2500]
        if name == "create_columns":
            data = [{"coordinates": {"x": float(p[0]), "y": float(p[1]), "z": float(p[2] if len(p) > 2 else 0)}} for p in args.get("points", [])]
            return json.dumps(tapir("CreateColumns", {"columnsData": data}), indent=1)[:2500]
        if name == "create_zones":
            data = [{"name": z["name"], "numberStr": str(z.get("number", "")), "floorIndex": 0,
                     "geometry": {"polygonCoordinates": pts2d(z["polygon"])}} for z in args.get("zones", [])]
            return json.dumps(tapir("CreateZones", {"zonesData": data}), indent=1)[:2500]
        if name == "create_polylines":
            data = [{"floorInd": 0, "coordinates": pts2d(p)} for p in args.get("polylines", [])]
            return json.dumps(tapir("CreatePolylines", {"polylinesData": data}), indent=1)[:2500]
        if name == "create_walls":
            data = []
            for wl in args.get("walls", []):
                item = {"begCoordinate": {"x": float(wl["beg"][0]), "y": float(wl["beg"][1])},
                        "endCoordinate": {"x": float(wl["end"][0]), "y": float(wl["end"][1])}}
                if "thickness" in wl: item["thickness"] = float(wl["thickness"])
                if "height" in wl: item["height"] = float(wl["height"])
                data.append(item)
            return json.dumps(tapir("CreateWalls", {"wallsData": data}), indent=1)[:2500]
    return "Unknown tool: %s" % name

def send_official(command, parameters=None):
    return run_command(command, parameters or {})

def main():
    for raw_line in sys.stdin:
        raw_line = raw_line.strip()
        if not raw_line:
            continue
        try:
            req = json.loads(raw_line)
        except json.JSONDecodeError:
            continue
        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params", {}) or {}
        if method == "initialize":
            client_version = params.get("protocolVersion", "2025-11-25")
            ok(req_id, {"protocolVersion": client_version, "capabilities": {"tools": {}},
                        "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION}})
        elif method == "initialized":
            pass
        elif method == "tools/list":
            ok(req_id, {"tools": TOOLS})
        elif method == "tools/call":
            tool_name = params.get("name", "")
            tool_args = params.get("arguments", {}) or {}
            try:
                result_text = execute_tool(tool_name, tool_args)
                ok(req_id, {"content": [{"type": "text", "text": result_text}]})
            except Exception as e:
                ok(req_id, {"content": [{"type": "text", "text": "Tool error: %s" % e}], "isError": True})
        elif method == "ping":
            ok(req_id, {})
        else:
            if req_id is not None:
                err(req_id, -32601, "Method not found: %s" % method)

if __name__ == "__main__":
    main()
