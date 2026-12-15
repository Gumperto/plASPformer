#!/usr/bin/env bash

########################
# Directory management #
########################

# Base dirs
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="$ROOT_DIR/output"
SRC_DIR="$ROOT_DIR/src"
GAME_DIR="$ROOT_DIR/game"

# Important files
RESULTS="$OUTPUT_DIR/results"
RAW_RESULTS="$OUTPUT_DIR/raw_results.txt"
PARSED_RESULTS="$OUTPUT_DIR/parsed_results.txt"

# Write to .env
cat > "$ROOT_DIR/.env" << EOF
ROOT_DIR=$ROOT_DIR
OUTPUT_DIR=$OUTPUT_DIR
SRC_DIR=$SRC_DIR
GAME_DIR=$GAME_DIR

RESULTS=$RESULTS
RAW_RESULTS=$RAW_RESULTS
PARSED_RESULTS=$PARSED_RESULTS
EOF

echo "Finished writing directories to .env"
