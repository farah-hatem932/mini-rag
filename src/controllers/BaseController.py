from helpers.config import get_settings, Settings
import os
import random
import string

class BaseController:
    
    def __init__(self):

        self.app_settings = get_settings()
        
        self.base_dir = os.path.dirname( os.path.dirname(__file__) )#ygeb masar el file ely wa2fa feh 
        self.files_dir = os.path.join(
            self.base_dir,
            "assets/files"
        )#masar el assets ely feha el files 3lshan a3raf el makan ely hakhazen feh el files
        
    def generate_random_string(self, length: int=12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))