#
# Copyright (c) 2026, DID Logic PTE. LTD.
#
# SPDX-License-Identifier: BSD-2-Clause
#

"""didlogic WebSocket call support for Pipecat.

Converts between Pipecat audio frames and the didlogic voice-stream protocol so
a Pipecat bot can answer and speak on a didlogic call.
"""

__version__ = "1.1.0"

from .serializer import DidlogicFrameSerializer

__all__ = ["DidlogicFrameSerializer"]
