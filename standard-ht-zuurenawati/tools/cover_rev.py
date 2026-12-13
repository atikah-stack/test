import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
from preview import render_range
render_range("B", 2.5, 2.5 + 1 / 30, "_cov_rev", ev_filter=lambda e: e["type"] == "hook", crf="1", preset="veryfast", video_only=True)
