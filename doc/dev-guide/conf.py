#
# This file and its contents are supplied under the terms of the
# Common Development and Distribution License ("CDDL"), version 1.0.
# You may only use this file in accordance with the terms of version
# 1.0 of the CDDL.
#
# A full copy of the text of the CDDL should have accompanied this
# source. A copy of the CDDL is also available via the Internet at
# http://www.illumos.org/license/CDDL.
#

#
# Copyright 2026 OmniOS Community Edition (OmniOSce) Association.
#

#
# Sphinx configuration for the HTML version of the developer guide.
# The sources that Sphinx reads are generated from the book fragments by
# sphinx-prep.py; see the Makefile in this directory.
#

import os

confdir = os.path.dirname(os.path.abspath(__file__))

project = "IPS Developers' Guide"
author = "Oracle and/or its affiliates; OmniOS Community Edition (OmniOSce) Association"
copyright = (
    "2011, Oracle and/or its affiliates. "
    "Copyright 2026 OmniOS Community Edition (OmniOSce) Association"
)

# Set on the sphinx-build command line by the Makefile.
version = ""
release = ""

extensions = []
root_doc = "index"
source_suffix = {".rst": "restructuredtext"}
exclude_patterns = ["*.inc"]

# The examples are manifests and command output, not source code.
highlight_language = "none"

# The man page references and other substitutions used throughout the book.
# The image substitutions are for the PDF title page and are not wanted here.
with open(os.path.join(confdir, "macros.txt")) as f:
    rst_epilog = "".join(
        line for line in f if not line.startswith((".. |logo|", ".. |ologo|", "   :width:"))
    )

html_theme = "furo"
html_title = "IPS Developers' Guide"
html_logo = os.path.join(confdir, "omnios-logo.png")
# The icon that the package depot uses for its own pages.
html_favicon = os.path.join(
    confdir, "..", "..", "src", "web", "_themes", "pkg-block-icon.png"
)
html_static_path = [os.path.join(confdir, "sphinx-static")]
html_css_files = ["custom.css"]
html_theme_options = {
    # A warm background for examples, in the light colour scheme only.
    "light_css_variables": {
        "color-code-background": "#faf3e8",
    },
}
html_show_sourcelink = False
html_copy_source = False
html_show_sphinx = False
