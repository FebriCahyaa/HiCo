#!/bin/bash
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

set -e

MY_DIR="$(cd "$(dirname "${0}")"; pwd -P)"

# The real script runs from device/google/spacecraft/grizzly (its shebang sets a
# relative PYTHONPATH), so make path arguments absolute first: a relative
# factory zip or dump path must stay relative to the caller's directory.
ARGS=()
for arg in "$@"; do
    if [ -e "${arg}" ]; then
        arg="$(cd "$(dirname "${arg}")"; pwd -P)/$(basename "${arg}")"
    fi
    ARGS+=("${arg}")
done

pushd "${MY_DIR}/../spacecraft/grizzly" > /dev/null
./extract-files.py "${ARGS[@]}"
popd > /dev/null
