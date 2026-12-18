#!/usr/bin/env python3
import os
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("WebKit2", "4.1")
from gi.repository import Gtk, WebKit2
GLib.set_prgname("structured-app") #for my scripting purposes

data_dir = os.path.expanduser("~/.local/share/structured-app")
os.makedirs(data_dir, exist_ok=True)

data_mgr = WebKit2.WebsiteDataManager(
    base_data_directory=data_dir,
    base_cache_directory=data_dir,
)

# Persist cookies to disk across restarts
cookie_mgr = data_mgr.get_cookie_manager()
cookie_mgr.set_persistent_storage(
    os.path.join(data_dir, "cookies.sqlite"),
    WebKit2.CookiePersistentStorage.SQLITE,
)

context = WebKit2.WebContext.new_with_website_data_manager(data_mgr)
webview = WebKit2.WebView.new_with_context(context)
webview.load_uri("https://web.structured.app")

win = Gtk.Window(title="Structured")
win.set_default_size(1100, 750)
win.connect("destroy", Gtk.main_quit)
win.add(webview)
win.show_all()
Gtk.main()
