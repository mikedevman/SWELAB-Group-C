import os
import argparse
import javalang
from typing import List 
from schema import IR_Project

def scan_java_files (directory: str) -> List[str]: # recursively scan for .java files
    java_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".java"):
                java_files.append(os.path.join(root, file))
    return java_files

def main():
    parser = argparse.ArgumentParser(description="DCSL Annotation Syntax Validator")
    parser.add_argument("path", help="Path to the Java source code directory")
    parser.add_argument("--output", default="ir_output.json", help="Output file for the IR JSON")
    args = parser.parse_args()

    if not os.path.isdir(args.path):
        print(f"Error: {args.path} is not a valid directory.")
        return
    
    java_files = scan_java_files(args.path)
    project_ir = IR_Project(name=os.path.basename(os.path.abspath(args.path)))

    global_error_found = False

    for file_path in java_files:
        path = os.path.relpath(file_path, args.path)

        with open(file_path, 'r', encoding='utf-8') as f:
            source_code = f.read()

        # GATE 0: Java Parse Check

        try:
            tree = javalang.parse.parse(source_code)
        except javalang.parser.JavaSyntaxError as e:
            


    
