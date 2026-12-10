#
# CDDL HEADER START
#
# The contents of this file are subject to the terms of the
# Common Development and Distribution License (the "License").
# You may not use this file except in compliance with the License.
#
# You can obtain a copy of the license at usr/src/OPENSOLARIS.LICENSE
# or http://www.opensolaris.org/os/licensing.
# See the License for the specific language governing permissions
# and limitations under the License.
#
# When distributing Covered Code, include this CDDL HEADER in each
# file and include the License file at usr/src/OPENSOLARIS.LICENSE.
# If applicable, add the following below this CDDL HEADER, with the
# fields enclosed by brackets "[]" replaced with your own identifying
# information: Portions Copyright [yyyy] [name of copyright owner]
#
# CDDL HEADER END
#

#
# Copyright (c) 2011, Oracle and/or its affiliates. All rights reserved.
# Copyright 2026 OmniOS Community Edition (OmniOSce) Association.
#

#
# A simple Makefile to build the dev-guide.
#
#   $ make		(makes both the PDF and the HTML versions)
#   $ make book		(makes the PDF using rst2pdf)
#   $ make html		(makes a page of HTML per chapter using sphinx)
#   $ make clean	(removes the generated files)
#   $ make clobber	(also removes the downloaded tools)
#
# The tools needed (rst2pdf, sphinx and their dependencies) are installed
# from PyPI into a python virtual environment beneath $(PROTO) the first time
# that the book is built. This requires network access, and a C compiler in
# order to build the python imaging module.
#
# The results are placed in $(PROTO): book.pdf, and the html directory, which
# also contains a copy of book.pdf and can be published as it is.
#

PYTHON=		python3

# set this to make the build ignore warnings from rst2pdf.
IGNORE_ERRORS=

BOOK_FRAGMENTS= developer-guide.txt	\
		chpt1.txt		\
		chpt2.txt		\
		chpt3.txt		\
		chpt4.txt		\
		chpt5.txt		\
		chpt6.txt		\
		chpt7.txt		\
		chpt8.txt		\
		chpt9.txt		\
		chpt10.txt		\
		chpt11.txt		\
		chpt12.txt		\
		chpt13.txt		\
		chpt14.txt		\
		appendix-a.txt		\
		appendix-b.txt

# Page headers and footers, which are only used for the PDF.
PDF_FRAGMENTS=	pagelayout.txt

IMAGES=		pkg-block-logo.png omnios-logo.png
STYLE=		dev-guide.yaml

# The sphinx configuration, the front page of the HTML version, and the
# script which prepares the fragments for sphinx.
SPHINX_CONF=	conf.py sphinx-static/custom.css \
		../../src/web/_themes/pkg-block-icon.png
SPHINX_INDEX=	sphinx-index.txt
SPHINX_PREP=	sphinx-prep.py

PROTO=		../../proto/dev-guide
VENV=		$(PROTO)/venv
HTMLDIR=	$(PROTO)/html
SPHINXSRC=	$(PROTO)/sphinx

RST2PDF=	$(VENV)/bin/rst2pdf
SPHINXBUILD=	$(VENV)/bin/sphinx-build

# The jpeg library, which the python imaging module requires in order to
# build, is delivered to /opt/ooce by ooce/library/libjpeg-turbo.
PIPENV=		CPATH=/opt/ooce/include \
		LIBRARY_PATH=/opt/ooce/lib/amd64 \
		LDFLAGS=-Wl,-R/opt/ooce/lib/amd64

SED=		/usr/bin/sed

VERSION_CMD=	git log --pretty=format:'%h' -1
VERSION=	$(VERSION_CMD:sh)
DATE_CMD=	date +%F
DATE=		$(DATE_CMD:sh)
VERSTAMP=	$(DATE) $(VERSION)

# Convert bold/italic mentions of "Chapter x" into hyperlinks
LINKIFY=	$(SED) -E \
		-e 's/\*\*(Chapter [0-9]+)\*\*/`\1`_/g' \
		-e 's/\*(Chapter [0-9]+)\*/`\1`_/g' \
		-e 's/\*\*(Appendix [AB])\*\*/`\1`_/g' \
		-e 's/\*(Appendix [AB])\*/`\1`_/g'

all:	book html

book:	$(PROTO)/book.pdf

html:	$(HTMLDIR)/index.html

$(PROTO):
	mkdir -p $@

# Install the documentation tools.
$(VENV)/.installed: requirements.txt
	mkdir -p $(PROTO)
	rm -rf $(VENV)
	$(PYTHON) -m venv $(VENV)
	$(PIPENV) $(VENV)/bin/pip install --quiet -r requirements.txt
	touch $@

tools:	$(VENV)/.installed

# The macros are appended to the end of each book.  Image paths in macros.txt
# are relative to $(PROTO), which is where the PDF is built.
$(PROTO)/macros.txt: $(PROTO) macros.txt FRC
	cp macros.txt $@
	echo ".. |version| replace:: $(VERSTAMP)" >> $@

$(PROTO)/book.txt: $(BOOK_FRAGMENTS) $(PDF_FRAGMENTS) $(PROTO)/macros.txt
	cat $(BOOK_FRAGMENTS) $(PDF_FRAGMENTS) | $(LINKIFY) > $@
	cat $(PROTO)/macros.txt >> $@

$(PROTO)/book.pdf: $(VENV)/.installed $(PROTO)/book.txt $(STYLE) $(IMAGES)
	$(RST2PDF) -s $(STYLE) -b1 -o $@ $(PROTO)/book.txt \
	    2> $(PROTO)/rst2pdf.err; \
	if [ -s $(PROTO)/rst2pdf.err ]; then \
		echo "Errors/warnings found building $@"; \
		cat $(PROTO)/rst2pdf.err; \
		if [ -z "$(IGNORE_ERRORS)" ]; then \
			rm -f $@; \
			exit 1; \
		fi; \
	fi

# For HTML, each fragment becomes a page.  The fragments are first copied to
# $(SPHINXSRC), with some changes; see $(SPHINX_PREP).  A copy of the PDF is
# placed alongside the pages, since the front page links to it.
$(HTMLDIR)/index.html: $(VENV)/.installed $(BOOK_FRAGMENTS) macros.txt \
    $(IMAGES) $(SPHINX_CONF) $(SPHINX_INDEX) $(SPHINX_PREP) $(PROTO)/book.pdf
	rm -rf $(SPHINXSRC) $(HTMLDIR)
	mkdir -p $(SPHINXSRC)
	$(PYTHON) $(SPHINX_PREP) $(SPHINXSRC) $(BOOK_FRAGMENTS)
	cp $(SPHINX_INDEX) $(SPHINXSRC)/index.rst
	cp pkg-block-logo.png $(SPHINXSRC)
	$(SPHINXBUILD) -q -W -b html -c . -d $(PROTO)/doctrees \
	    -D version="$(VERSION)" -D release="$(VERSTAMP)" \
	    $(SPHINXSRC) $(HTMLDIR)
	cp $(PROTO)/book.pdf $(HTMLDIR)

clean:
	rm -f $(PROTO)/book.txt $(PROTO)/book.pdf $(PROTO)/macros.txt
	rm -f $(PROTO)/rst2pdf.err
	rm -rf $(HTMLDIR) $(SPHINXSRC) $(PROTO)/doctrees

clobber:
	rm -rf $(PROTO)

FRC:
