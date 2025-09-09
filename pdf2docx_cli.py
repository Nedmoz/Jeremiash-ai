import sys
import os
from pathlib import Path
import traceback

import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn

try:
	from pdf2docx import Converter
except Exception as import_error:  # pragma: no cover
	print(Erro
