#!/bin/bash
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
echo "=== Running Security Checks (Bandit) ==="
bandit -r $DIR/../domains $DIR/../contracts
echo "=== Security Check Complete ==="
