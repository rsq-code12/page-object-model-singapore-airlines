#!/usr/bin/env python
"""
Run script for executing tests
This script provides a simple way to run tests with various options.
"""

import os
import sys
import argparse
import subprocess

def parse_args():
    """
    Parse command line arguments
    
    Returns:
        Namespace: Parsed arguments
    """
    parser = argparse.ArgumentParser(description='Run Singapore Airlines tests')
    
    parser.add_argument(
        '--browser',
        choices=['chrome', 'firefox', 'edge', 'all'],
        default='chrome',
        help='Browser to run tests on (default: chrome)'
    )
    
    parser.add_argument(
        '--headless',
        action='store_true',
        help='Run in headless mode'
    )
    
    parser.add_argument(
        '--test',
        default='all',
        help='Specific test to run (default: all)'
    )
    
    parser.add_argument(
        '--parallel',
        action='store_true',
        help='Run tests in parallel'
    )
    
    return parser.parse_args()

def run_tests(args):
    """
    Run tests based on the provided arguments
    
    Args:
        args: Parsed arguments
    """
    # Set up command
    cmd = ['python', '-m', 'pytest']
    
    # Add test path
    if args.test == 'all':
        cmd.append('tests/')
    else:
        cmd.append(f'tests/test_{args.test}.py')
    
    # Add browser parameter
    if args.browser != 'all':
        cmd.extend(['-k', args.browser])
    
    # Add headless parameter
    if args.headless:
        cmd.append('--headless')
    
    # Add parallel parameter
    if args.parallel:
        cmd.extend(['-n', 'auto'])
    
    # Add verbose output
    cmd.append('-v')
    
    # Run command
    print(f"Running command: {' '.join(cmd)}")
    subprocess.run(cmd)

if __name__ == '__main__':
    args = parse_args()
    run_tests(args)