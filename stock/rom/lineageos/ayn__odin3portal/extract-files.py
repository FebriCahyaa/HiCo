#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils:../../../hardware/ayn/extract-utils-ext python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

from extract_utils_ayn import (
    add_generated_mcuapp_firmware_txt,
)

namespace_imports = [
    'vendor/ayn/cq8725s-common',
]

module = ExtractUtilsModule(
    'odin3portal',
    'ayn',
    namespace_imports=namespace_imports,
    add_firmware_proprietary_file=True,
)

add_generated_mcuapp_firmware_txt(module)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(
        module, 'cq8725s-common', module.vendor
    )
    utils.run()
