# -*- coding: utf-8 -*-
# Copyright © 2026, Lubomir Jagos — MIT License

import os
import sys
from qtpy.QtWidgets import QVBoxLayout
from qtpy.QtCore import QUrl
from qtpy.QtWebEngineWidgets import QWebEngineView, QWebEngineProfile
from spyder.api.widgets.main_widget import PluginMainWidget
from spyder.api.translations import get_translation

_ = get_translation("emerge_interactive_spyder_addon.spyder")

# =============================================================================
# CRITICAL CHROMIUM ENVIRONMENT FLAGS
# Must be set BEFORE the QWebEngineView or QApplication initializes
# =============================================================================
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = (
    "--allow-insecure-localhost "
    "--disable-web-security "
    "--ignore-certificate-errors "
    "--enable-gpu-rasterization "
    "--enable-native-gpu-memory-buffers"
)


class EMergeWebView(QWebEngineView):
    def __init__(self, parent=None):
        super().__init__(parent)

        # Configure a custom profile to lift local file/iframe origin sandboxing
        profile = QWebEngineProfile.defaultProfile()
        settings = profile.settings()

        # Safely resolve the WebAttribute enum across both PyQt5 and PyQt6 layers
        if hasattr(settings, 'WebAttribute'):
            attr = settings.WebAttribute
        else:
            # Fallback wrapper handle path if mapped differently by the binding
            from qtpy.QtWebEngineWidgets import QWebEngineSettings
            attr = QWebEngineSettings

        # Enable all required web features for Trame's VTK pipeline
        settings.setAttribute(attr.LocalContentCanAccessRemoteUrls, True)
        settings.setAttribute(attr.LocalContentCanAccessFileUrls, True)
        settings.setAttribute(attr.WebGLEnabled, True)
        settings.setAttribute(attr.Accelerated2dCanvasEnabled, True)

    def connect_frontend_to_url(self, url_str):
        """This matches the target RPC method name emitted by the kernel patch."""
        q_url = QUrl(url_str)
        self.setUrl(q_url)


class EmergeInteractiveSpyderAddonWidget(PluginMainWidget):
    """
    Main widget container layout panel for the EMerge visualization window.
    Subclasses Spyder's PluginMainWidget to integrate smoothly into the IDE dock.
    """
    def __init__(self, name, plugin, parent=None):
        # PluginMainWidget handles layouts internally. We define visual layouts inside setup()
        super().__init__(name, plugin, parent=parent)
        self.webview = None

    # Mandatory Spyder API implementation
    def get_title(self):
        return _("PyVISTA - EMerge Remote")

    # Mandatory Spyder API implementation
    def get_focus_widget(self):
        return self.webview if self.webview else self

    # Mandatory Spyder API implementation
    def setup(self):
        """Initializes structural visual component layout parameters inside the dock panel."""
        # 1. Instantiate your custom, hardware-accelerated viewport engine exactly once here
        self.webview = EMergeWebView(self)

        # 2. Add it directly to Spyder's built-in main layout manager framework
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.webview)
        self.setLayout(layout)

    # Mandatory Spyder API implementation
    def update_actions(self):
        pass

    def load_remote_url(self, url_str):
        """
        Receives the extracted Trame engine WebSocket string from the
        plugin's RPC bridge handler and directs the WebView to render it.
        """
        if self.webview:
            self.webview.connect_frontend_to_url(url_str)

    def clear_pane(self):
        """Safely resets the tab view frame buffer context."""
        if self.webview:
            # We use a blank page route layout to cleanly tear down the canvas pipeline
            self.webview.setUrl(QUrl("about:blank"))


