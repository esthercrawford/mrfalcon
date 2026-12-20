#!/bin/sh
# Offline only. No flashing or device connections.
set -eu
cd "$(dirname "$0")/../outputs/pcb/A2"
tests=$(mktemp -d)
trap 'rm -rf "$tests"' EXIT
for name in faults exercise health_test; do
  "${CXX:-c++}" -std=c++17 -Ipod/src "$name.cpp" -o "$tests/$name"
  "$tests/$name"
done
