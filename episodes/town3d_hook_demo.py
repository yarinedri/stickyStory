import os
os.environ['NARRATION'] = 'hook_demo'
from rivalry_hook import *
SHOTS = hook_shots()
STORY = story(SHOTS, hook_fx(), 'town3d_hook_demo', lambda x: 1 if x < at('so he snuck') else 2)
