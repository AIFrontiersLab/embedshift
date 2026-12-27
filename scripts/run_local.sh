#!/usr/bin/env bash
set -euo pipefail
export INSTRUCTION_DATASET_BUILDER_CONFIG=${INSTRUCTION_DATASET_BUILDER_CONFIG:-config/development.toml}
PYTHONPATH=src exec python -m instruction_dataset_builder serve "$@"
