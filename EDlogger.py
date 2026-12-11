import sys

import colorlog
import datetime
import logging
import os
from pathlib import Path

_filename = 'autopilot.log'

# Rename existing log file to create new one.
if os.path.exists(_filename):
    filename_only = Path(_filename).stem
    t = os.path.getmtime(_filename)
    v = datetime.datetime.fromtimestamp(t)
    x = v.strftime('%Y-%m-%d %H-%M-%S')
    os.rename(_filename, f"{filename_only} {x}.log")

# Define the logging config.
logging.basicConfig(filename=_filename, level=logging.ERROR,
                    format='%(asctime)s.%(msecs)03d %(levelname)-8s %(message)s',
                    datefmt='%H:%M:%S')

logger = colorlog.getLogger('ed_log')

# Change this to debug if want to see debug lines in log file
logger.setLevel(logging.INFO)    # change to INFO for more... DEBUG for much more
logger.info(f'Python version: {sys.version}')

handler = logging.StreamHandler()
handler.setLevel(logging.WARNING)  # change this to what is shown on console
handler.setFormatter(
    colorlog.ColoredFormatter('%(log_color)s%(levelname)-8s%(reset)s %(white)s%(message)s', 
        log_colors={
            'DEBUG':    'fg_bold_cyan',
            'INFO':     'fg_bold_green',
            'WARNING':  'bg_bold_yellow,fg_bold_blue',
            'ERROR':    'bg_bold_red,fg_bold_white',
            'CRITICAL': 'bg_bold_red,fg_bold_yellow',
	},secondary_log_colors={}

    ))
logger.addHandler(handler)

# Keep focused navigation diagnostics separate from the main application log.
# The handler only records the alignment messages needed to investigate targets
# that appear behind the ship.
_diag_dir = Path('debug-output')
_diag_dir.mkdir(parents=True, exist_ok=True)
_diag_handler = logging.FileHandler(_diag_dir / 'behind-target.log', encoding='utf-8')
_diag_handler.setLevel(logging.DEBUG)
_diag_handler.addFilter(
    lambda record: any(
        marker in record.getMessage()
        for marker in ('[TARGET-DIAG]', '[COMPASS-ALIGN]', '[TARGET-ALIGN]')
    )
)
_diag_handler.setFormatter(logging.Formatter(
    '%(asctime)s.%(msecs)03d %(levelname)-8s %(message)s',
    datefmt='%H:%M:%S'
))
logger.addHandler(_diag_handler)

#logger.disabled = True
#logger.disabled = False

