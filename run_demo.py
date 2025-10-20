#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
A minimal runnable demo for this repository.

This demo starts the thread-based EventEngine (no Qt dependency) and prints
one line per second for a few seconds.

Usage:
    python3 run_demo.py [seconds]
"""

import os
import sys
import time
from datetime import datetime

# Make the vn.event module importable
ROOT = os.path.dirname(os.path.abspath(__file__))
EVENT_MODULE_DIR = os.path.join(ROOT, 'vn.event')
if EVENT_MODULE_DIR not in sys.path:
    sys.path.insert(0, EVENT_MODULE_DIR)

from eventEngine import EventEngine2  # noqa: E402


def main(duration: int = 5) -> None:
    def on_timer(event):
        print('处理每秒触发的计时器事件：%s' % datetime.now())

    ee = EventEngine2()
    ee.registerGeneralHandler(on_timer)
    ee.start()

    try:
        time.sleep(duration)
    except KeyboardInterrupt:
        pass
    finally:
        ee.stop()


if __name__ == '__main__':
    # Parse optional duration argument
    try:
        dur = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    except Exception:
        dur = 5
    main(dur)
