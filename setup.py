#!/usr/bin/env python
# -*- coding: utf-8 -*-
from kodos.version import VERSION
from setuptools import setup
from setuptools.command.build_ext import build_ext
import os
import sys
from glob import glob
import subprocess

args = sys.argv[1:]

if sys.platform == 'win32':
#     libpath = '.\\'
     libpath = r"lib\site-packages\kodos"
else:
     libpath = "/usr/share/kodos"

for arg in args:
    if arg == "--formats=wininst":
        libpath = "kodos"
        break

HELP_DIR = os.path.join(libpath, "help")
HELP_PY_DIR = os.path.join(libpath,  "help", "python")
IMAGES_DIR = os.path.join(libpath, "images")
SCREENSHOTS_DIR = os.path.join(libpath, "screenshots")
TRANSLATIONS_DIR = os.path.join(libpath, "translations")

class Build(build_ext):
  def run(self):
    subprocess.check_call(['make'])
    build_ext.run(self)

setup(name="kodos",
      version=VERSION,
      description="Kodos is a visual regular expression editor",
      author="Phil Schwartz",
      author_email="phil_schwartz@users.sourceforge.net",
      url="http://kodos.sourceforge.net",
      entry_points={
           'gui_scripts': ['kodos = kodos.py']
     },
      packages=['kodos'],
      data_files=[(HELP_DIR, glob(os.path.join("help", "*.*ml"))),
                  (HELP_PY_DIR, glob(os.path.join("help", "python", "*.html"))),
                  (IMAGES_DIR, glob(os.path.join("images", "*.png"))),
                  (SCREENSHOTS_DIR, glob(os.path.join("screenshots", "*.png"))),
                  (TRANSLATIONS_DIR, glob(os.path.join("translations", "*"))),
                  ],
      license="GPL",
      long_description="""
      Kodos is a visual regular expression editor and debugger.
      """,
      cmdclass={'build_ext': Build},
      )
