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
# The software itself is built from the src directory; see README.md.
# This file exists to build the developer guide, "Packaging and Delivering
# Software with the Image Packaging System", as PDF and HTML:
#
#   $ make book
#
# The results are placed in proto/dev-guide.
#

book: FRC
	@cd doc/dev-guide; pwd; $(MAKE)

FRC:
