"""Topic hubs and the home page, written once the conflict pages exist.

A hub's Tensions section links the conflict pages of its concepts. Written before
them, as the first full compile did, the fifteen hubs linked none; the deployed hubs
linked 131.
"""

from __future__ import annotations

from beril_wiki.kb.jobs import topics

# The home page reads the hubs, so it is asked for after them.
PHASES = (topics.hubs, topics.home)
after = topics.after
