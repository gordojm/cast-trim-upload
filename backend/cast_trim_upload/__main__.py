"""Allows ``python -m cast_trim_upload [serve|setup|login|doctor]``.

On Windows this is the way to run the app: Smart App Control blocks the unsigned
``cast-trim-upload.exe`` launcher that pip creates, but not the signed python.exe.
"""

from cast_trim_upload.cli import main

main()
