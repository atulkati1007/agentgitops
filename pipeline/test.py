from pathlib import Path 

project_folder = Path(__file__).resolve().parent.parent

import sys  
sys.path.insert(0, str(project_folder))

print(sys.path[:3])
print(project_folder)