
import json
import os

file_path = r'c:\Users\jaiadb\Downloads\AI_learning_module\04_matplotlib\03_subplots_customization.ipynb'

with open(file_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        
        # P12 Fix
        if "save_path = 'test_plot.png'" in source and "file_exists = fig.savefig" in source:
            cell['source'] = [
                "import os\n",
                "save_path = 'test_plot.png'\n",
                "fig, ax = plt.subplots()\n",
                "ax.plot([1, 2, 3])\n",
                "fig.savefig(save_path)\n",
                "file_exists = os.path.exists(save_path)\n",
                "# Clean up\n",
                "if file_exists:\n",
                "    os.remove(save_path)"
            ]
            
        # P16 Fix
        if "save_path = 'high_dpi_plot.png'" in source and "file_exists = None" in source:
            cell['source'] = [
                "import os\n",
                "save_path = 'high_dpi_plot.png'\n",
                "fig, ax = plt.subplots()\n",
                "ax.plot([1, 2, 3])\n",
                "fig.savefig(save_path, dpi=300)\n",
                "file_exists = os.path.exists(save_path)\n",
                "if file_exists:\n",
                "    file_size = os.path.getsize(save_path)\n",
                "    os.remove(save_path)"
            ]

with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
