import pathlib, subprocess, sys
p=pathlib.Path(__file__).parents[1]
out=subprocess.check_output([sys.executable,str(p/'src/ai_slop_ui_copy_detector_20260707.py'),str(p/'examples/input.txt')],text=True)
assert 'seamless experience' in out and 'summary: 2' in out
print('self-check passed')
