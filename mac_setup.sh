#!/bin/bash
# Configuration script for macOS environment
# Usage: source mac_setup.sh

# Source the original setenv.bash to set up PYTHONPATH
# We assume setenv.bash is in the same directory
if [ -f "setenv.bash" ]; then
    source ./setenv.bash
else
    echo "Error: setenv.bash not found in current directory."
    return 1
fi

# Set compiler to system C++ compiler (clang behaving as g++)
export FORCE_CC=/usr/bin/g++

# Set Python variables to use Xcode Python 3.9 (System Python)
# Python 3.13 is too new for this codebase (accesses private structs)
export FORCE_PYTHON_VER=3.9
export FORCE_PYTHON_INC=/Applications/Xcode.app/Contents/Developer/Library/Frameworks/Python3.framework/Versions/3.9/Headers
export FORCE_PYTHON_LIB=/Applications/Xcode.app/Contents/Developer/Library/Frameworks/Python3.framework/Versions/3.9/lib

# We do not add Anaconda to PATH anymore to avoid picking up python 3.13
# But we need to make sure python3 command runs 3.9 if possible, 
# or at least that the build system uses FORCE_PYTHON_* vars.

echo "Environment configured for macOS (using Xcode Python 3.9)"
echo "Compiler: $FORCE_CC"
echo "Python: $FORCE_PYTHON_VER"
echo "  Inc: $FORCE_PYTHON_INC"
echo "  Lib: $FORCE_PYTHON_LIB"
