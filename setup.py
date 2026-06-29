# -*- coding: utf-8 -*-
# ----------------------------------------------------------------------------
# Copyright © 2023, Emerge
#
# Licensed under the terms of the MIT license
# ----------------------------------------------------------------------------
"""
Emerge Interactive Spyder Addon setup.
"""
from setuptools import find_packages
from setuptools import setup

from emerge_interactive_spyder_addon import __version__


setup(
    # See: https://setuptools.readthedocs.io/en/latest/setuptools.html
    name="emerge-interactive-spyder-addon",
    version=__version__,
    author="Emerge",
    author_email="lubomir.jagos@gmail.com",
    description="An interactive Spyder addon with PyVista.",
    license="MIT license",
    url="https://github.com/emerge-interactive/emerge-interactive-spyder-addon",
    python_requires='>= 3.7',
    install_requires=[
        "qtpy",
        "qtawesome",
        "spyder>=5.0.1",
        "pyvista",
        "vtk"
    ],
    packages=find_packages(),
    entry_points={
        "spyder.plugins": [
            "emerge_interactive_spyder_addon = emerge_interactive_spyder_addon.spyder.plugin:EmergeInteractiveSpyderAddon"
        ],
    },
    classifiers=[
        "Operating System :: MacOS",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering",
    ],
)
