# __all__ = ['include']
from .include import test
import matplotlib.pyplot as plt
import numpy as np
import logging
def test1():
    print("test1")

logging.basicConfig(level=logging.INFO, filename='functions.log', filemode='w',)
logger = logging.getLogger(__name__)
logger.info(f"Package in initialized {__name__} {__file__}")