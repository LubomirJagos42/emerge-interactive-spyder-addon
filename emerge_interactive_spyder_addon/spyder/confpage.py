# -*- coding: utf-8 -*-
# ----------------------------------------------------------------------------
# Copyright © 2026, Lubomir Jagos
#
# Licensed under the terms of the MIT license
# ----------------------------------------------------------------------------
"""
Interactive dockable pyvista for Spyder Preferences Page.
"""
from spyder.api.preferences import PluginConfigPage
from spyder.api.translations import get_translation

_ = get_translation("emerge_interactive_spyder_addon.spyder")


class EmergeInteractiveSpyderAddonConfigPage(PluginConfigPage):

    # --- PluginConfigPage API
    # ------------------------------------------------------------------------
    def setup_page(self):
        pass
