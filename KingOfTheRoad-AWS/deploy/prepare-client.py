#!/usr/bin/env python3
"""Run from the game repository root. Browser-only GWT build; local dev should use a reverse proxy too."""
from pathlib import Path
http = Path("core/src/main/java/com/badlogic/drop/BackendClient.java")
ws = Path("core/src/main/java/com/badlogic/drop/multiplayer/MultiplayerClient.java")
old_http = 'private static final String BASE_URL = "http://localhost:8081";'
new_http = 'private static final String BASE_URL = "";'
old_ws = 'socket = WebSockets.newSocket("ws://localhost:8081/KOTR");'
new_ws = 'socket = WebSockets.newSocket(browserSocketUrl());'
method = '''    // GWT JSNI: this branch targets browsers.
    private static native String browserSocketUrl() /*-{
        var loc = $wnd.location;
        return (loc.protocol === "https:" ? "wss://" : "ws://") + loc.host + "/KOTR";
    }-*/;

'''
a, b = http.read_text(), ws.read_text()
if a.count(old_http) != 1 or b.count(old_ws) != 1 or b.count("    private WebSocket socket;") != 1:
    raise SystemExit("Expected prototype source not found; review diff manually; no files changed.")
http.write_text(a.replace(old_http,new_http))
ws.write_text(b.replace(old_ws,new_ws).replace("    private WebSocket socket;",method+"    private WebSocket socket;"))
print("Updated client endpoints. Review git diff and compile GWT.")
