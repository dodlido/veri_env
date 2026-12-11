import sys
import os
sys.path.append(f'{os.environ["tools_dir"]}')
{PACKAGES}
import logging
import cocotb
from cocotb.log import SimTimeContextFilter, SimColourLogFormatter, SimLogFormatter
strm_hdlr = logging.StreamHandler(sys.stdout)
strm_hdlr.addFilter(SimTimeContextFilter())
strm_hdlr.setFormatter(SimColourLogFormatter())
file_hdlr = logging.FileHandler('{logfile}')
file_hdlr.addFilter(SimTimeContextFilter())
file_hdlr.setFormatter(SimLogFormatter())
cocotb.logging.getLogger().handlers = [strm_hdlr, file_hdlr]