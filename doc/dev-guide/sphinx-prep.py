#!/usr/bin/python3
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

"""Prepare the book fragments for Sphinx.

usage: sphinx-prep.py output-directory fragment ...

The fragments are written so that they can be concatenated into a single
document for the PDF version of the book.  For the HTML version each chapter
is a page of its own, so each fragment is copied to the output directory with
the following changes:

  - the "Chapter N" heading and the chapter title beneath it are combined
    into a single page title;

  - mentions of "Chapter N" and "Appendix X" in bold or italics become links
    to the page for that chapter;

  - developer-guide.txt, which holds the title page and the preface, has its
    title page removed and is written as an include file for the front page.
"""

import os
import re
import sys

FRONT = "developer-guide"
# The preface starts after this, the last of the PDF title page directives.
FRONT_START = "PageBreak oneColumn\n"

heading = re.compile(
    r"^(Chapter \d+|Appendix [AB])\n-+\n\n(.+)\n\.+\n", re.MULTILINE
)
chapter = re.compile(r"\*{1,2}Chapter (\d+)\*{1,2}")
appendix = re.compile(r"\*{1,2}Appendix ([AB])\*{1,2}")


def title(m):
    text = "{0}: {1}".format(m.group(1), m.group(2))
    return "{0}\n{1}\n".format(text, "-" * len(text))


def convert(text):
    text = heading.sub(title, text, count=1)
    text = chapter.sub(r":doc:`Chapter \1 <chpt\1>`", text)
    text = appendix.sub(
        lambda m: ":doc:`Appendix {0} <appendix-{1}>`".format(
            m.group(1), m.group(1).lower()
        ),
        text,
    )
    return text


def main():
    outdir = sys.argv[1]
    for path in sys.argv[2:]:
        name = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as f:
            text = f.read()
        if name == FRONT:
            text = text[text.index(FRONT_START) + len(FRONT_START):]
            suffix = ".inc"
        else:
            suffix = ".rst"
        with open(os.path.join(outdir, name + suffix), "w", encoding="utf-8") as f:
            f.write(convert(text))


if __name__ == "__main__":
    main()
