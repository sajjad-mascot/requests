import sys

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

if sys.version_info < (3, 10):  # noqa: UP036
    sys.stderr.write("Requests requires Python 3.10 or later.\n")
    sys.exit(1)

from setuptools import setup

setup()
