from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
for script in ["detector.py","experiment.py","validate.py","followup.py","figures.py","build_results.py"]:
    subprocess.run([sys.executable,str(root/script)],cwd=root,check=True)
