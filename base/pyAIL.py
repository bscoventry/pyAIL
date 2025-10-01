#-------------------------------------------------------------------------------------------------------------------------------------------------------
# Author: Brandon S Coventry         University of Wisconsin-Madison    
# Date: 2025/10/01
# Purpose: This contains the base pyAIL class.
# Revision History: See Github
#-------------------------------------------------------------------------------------------------------------------------------------------------------
# Base imports
#Math imports
import numpy as np
#Midi handling imports
import rtmidi

class pyAIL():
    """
    Class Description
    """
    def __init__(self):
        super().__init__()    #Use super so that class calls do not conflict with running multiple instances of pyAIL class