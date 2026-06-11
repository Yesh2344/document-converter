import os
import sys

def check_dependencies:
 # Check if all dependencies are installed
 dependencies = ['beautifulsoup4', 'requests', 'markdownify']
 for dependency in dependencies:
 try:
 __import__(dependency)
 except ImportError:
 print(f'Dependency {dependency} not found.')
 sys.exit(1)

def main:
 check_dependencies
if __name__ == '__main__':
 main