#!/bin/bash
# Make .gcov Source: paths relative to the repository root
#
# gcov generates files with different Source: path formats:
#   - Local builds: "arduino/servo_mapping.h"
#   - CI builds: "/home/runner/work/halloween/halloween/hatching_egg/arduino/servo_mapping.h"
# Both become "hatching_egg/arduino/servo_mapping.h"
#
# USAGE:
#   Run from hatching_egg/ directory after gcov generation
#   Called automatically by pixi run test-cpp-coverage

set -e

echo "Fixing .gcov Source: paths..."

# Fix paths in all .gcov files that contain our project files
for gcov_file in *.gcov; do
    if [ -f "$gcov_file" ]; then
        # Transform CI absolute paths (GitHub Actions)
        # Pattern: /home/runner/work/halloween/halloween/hatching_egg/... → hatching_egg/...
        if grep -q "^        -:    0:Source:/home/runner/work/halloween/halloween/hatching_egg/" "$gcov_file" 2>/dev/null; then
            sed -i 's|^        -:    0:Source:/home/runner/work/halloween/halloween/hatching_egg/|        -:    0:Source:hatching_egg/|' "$gcov_file"
            echo "  ✓ Fixed (CI): $gcov_file"
        fi

        # Transform local absolute paths
        # Pattern: /home/<user>/personal/halloween/hatching_egg/... → hatching_egg/...
        # Uses regex to match any local path that ends with hatching_egg/
        if grep -q "^        -:    0:Source:.*/hatching_egg/" "$gcov_file" 2>/dev/null; then
            sed -i 's|^        -:    0:Source:.*/hatching_egg/|        -:    0:Source:hatching_egg/|' "$gcov_file"
            echo "  ✓ Fixed (local abs): $gcov_file"
        fi

        # Transform local relative paths
        # Pattern: arduino/... → hatching_egg/arduino/...
        if grep -q "^        -:    0:Source:arduino/" "$gcov_file" 2>/dev/null; then
            sed -i 's|^        -:    0:Source:arduino/|        -:    0:Source:hatching_egg/arduino/|' "$gcov_file"
            echo "  ✓ Fixed (local rel): $gcov_file"
        fi
    fi
done

echo "✅ .gcov Source: paths fixed"
echo ""
echo "Verification:"
echo "  Local check: grep 'Source:hatching_egg' *.gcov"
