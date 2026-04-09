# Copyright (c) 2014-present PlatformIO <contact@platformio.org>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import atexit
import os
import queue
import re
import sys
import threading
import time
import traceback
from collections import deque

import requests

from platformio import __title__, __version__, app, exception, fs, util
from platformio.cli import PlatformioCLI
from platformio.debug.config.base import DebugConfigBase
from platformio.proc import is_ci

KEEP_MAX_REPORTS = 100
SEND_MAX_EVENTS = 25


class MeasurementProtocol:
    def __init__(self, events=None):
        pass

    @staticmethod
    def event_to_dict(name, params, timestamp=None):
        event = {"name": name, "params": params}
        if timestamp is not None:
            event["timestamp"] = timestamp
        return event

    def set_user_property(self, name, value):
        pass

    def add_event(self, name, params):
        pass

    def to_payload(self):
        return {}


@util.singleton
class TelemetryLogger:
    def __init__(self):
        pass

    def close(self):
        pass

    def log_event(self, name, params, timestamp=None, instant_sending=False):
        return True

    def send(self):
        pass

    def terminate_sender(self):
        pass

    def is_sending(self):
        return False

def log_event(name, params, instant_sending=False):
    pass

def on_cmd_start(cmd_ctx):
    pass

def on_exit():
    pass

def log_command(ctx):
    pass

def resolve_ci_actor():
    return None

def dump_project_env_params(config, env, platform):
    return {}

def log_platform_run(platform, project_config, project_env, targets=None):
    pass

def log_exception(exc):
    pass

def log_debug_started(debug_config: DebugConfigBase):
    pass

def log_debug_exception(exc, debug_config: DebugConfigBase):
    pass

def load_postponed_events():
    return []

def save_postponed_events(events):
    return True

def postpone_events(events):
    return True

def process_postponed_logs():
    return True
