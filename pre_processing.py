import numpy as np
import os
from pathlib import Path

#

class InconsistentFileFixer():
    def __init__(self):


    # Checks through all the .txt data_files in its current working directory to see if there are ones with multiple runs
    def is_multiple_in_one(self,
                           path: Path | str,
                           encoding = 'latin1') -> bool:

        beginning_index = []         #the line numbers that correspond to the beginning of a dataset

        with open(path, "r", encoding = encoding) as f:
            all_lines_list = f.readlines()
            start_line_str = all_lines_list[0].strip()
            for i, line in enumerate(all_lines_list):
                if line.strip() == (start_line_str):
                    beginning_index.append(i)
            if(len(beginning_index) > 1):
                return True
            else: 
                return False
    

    #Obtains the line index number, if any, that matches exactly with the desired string
    def find_matching_line_indices(self,
                        filepath: str,
                        target: str) -> list[int]:
        lineNumbers = []
        all_lines = self.get_lines(filepath = filepath)

        for line_count, line in enumerate(all_lines):
            if line.strip() == (target):
                lineNumbers.append(line_count)
        return lineNumbers
    

    def get_lines(self, filepath) -> list[str]:
        with open(filepath, "r", encoding = 'latin1') as f:
            all_lines = f.readlines()
        
        return all_lines

        
    def split_file(self,
                   filepath: str,
                   begin_line: str) -> None:

        all_lines = self.get_lines(filepath)
        repeat_indices = self.find_matching_line_indices(filepath, begin_line)



        for i in range(len(repeat_indices) - 1):
            new_file = all_lines[repeat_indices[i]: repeat_indices[i + 1]]
            new_path = Path(filepath).stem + "_Run" + str(i+1) + ".txt"
        
            with open(new_path, "w", encoding = 'latin1') as f:
                for line in new_file:
                    f.write(line)
        
        new_file = all_lines[repeat_indices[-1]:]
        new_path = Path(filepath).stem + "_Run" + str(len(repeat_indices)) + ".txt"
        
        with open(new_path, "w", encoding = 'latin1') as f:
            for line in new_file:
                f.write(line)
        
    def fix_files(self,
                  files: list[Path],
                  begin_line: str = "»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»» Hysteresis ««««««««««««««««««««««««««««««««««««") -> None:
        
        for file in files:
            if self.is_multiple_in_one(file):
                self.split_file(file)

        