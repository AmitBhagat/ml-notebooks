import os
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
from nbconvert.preprocessors import CellExecutionError

def execute_notebooks(root_dir):
    ep = ExecutePreprocessor(timeout=600, kernel_name='python3')
    
    for root, dirs, files in os.walk(root_dir):
        for file in files:
            if file.endswith('.ipynb'):
                nb_path = os.path.join(root, file)
                print(f"Executing: {nb_path}")
                try:
                    with open(nb_path, 'r', encoding='utf-8') as f:
                        nb = nbformat.read(f, as_version=4)
                    
                    ep.preprocess(nb, {'metadata': {'path': root}})
                    
                    with open(nb_path, 'w', encoding='utf-8') as f:
                        nbformat.write(nb, f)
                    print(f"Successfully executed: {file}")
                except CellExecutionError as e:
                    print(f"Error executing {file}: {e}")
                except Exception as e:
                    print(f"Failed to process {file}: {e}")

if __name__ == "__main__":
    notebooks_dir = r"c:\Users\abbha\PycharmProjects\Mathematics\notebooks"
    execute_notebooks(notebooks_dir)
