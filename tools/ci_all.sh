#!/bin/sh
# The six simulator configurations CI runs, each on the exact CI command line.
set -u
cd "$(dirname "$0")/sim" || exit 1
export ASAN_OPTIONS=detect_leaks=0
B="gcc -O1 -g -w -fsanitize=address,undefined -fno-sanitize=object-size -fno-sanitize-recover=undefined"
INC="-I../.. -I../../vna_modules"
SRC="../../vna_modules/dt_screens.c ../../vna_modules/dt_gfx.c ../../vna_modules/dt_fonts.c"

run() {
  name="$1"; shift
  echo "===== $name ====="
  # shellcheck disable=SC2086
  $B "$@" -o "dt_$name" dt_sim.c $INC $SRC -lm 2>&1 | tail -5 || { echo "BUILD FAIL"; return; }
  ./dt_"$name" > "log_$name.txt" 2>&1
  echo "exit=$?"
  grep -c "^FAIL" "log_$name.txt" | sed 's/^/FAIL lines: /'
  grep "^FAIL" "log_$name.txt" | head -20
  tail -2 "log_$name.txt"
}

run h4
run v2 -DDT_V2
run v2_28 -DDT_V2 -DDT_V2_28