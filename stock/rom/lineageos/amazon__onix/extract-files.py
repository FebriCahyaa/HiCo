#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

import os

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.tools import patchelf_version_path_map
from extract_utils.utils import run_cmd


def rename_dynamic_symbol(ctx, file, file_path, old, new, *args, tmp_dir=None, **kwargs):
    map_path = os.path.join(tmp_dir, 'symbols.map')
    with open(map_path, 'w') as f:
        f.write(f'{old} {new}\n')
    run_cmd([patchelf_version_path_map['0_18'], '--rename-dynamic-symbols', map_path, file_path])


namespace_imports = [
    'device/amazon/mt8168-common',
    'device/amazon/onix',
    'hardware/amazon',
    'hardware/mediatek',
    'vendor/amazon/mt8168-common',
]

blob_fixups: blob_fixups_user_type = {
    'vendor/bin/rpmb_svc': blob_fixup()
        .binary_regex_replace(b'/dev/block/mmcblk0rpmb', b'/dev/mmcblk0rpmb\x00\x00\x00\x00\x00\x00'),
    ('vendor/lib/hw/audio.primary_amazon.mt8168.so', 'vendor/lib/vendor.mediatek.hardware.camera.ccap@1.0.so',
     'vendor/lib/vendor.mediatek.hardware.camera.lomoeffect@1.0.so', 'vendor/lib/vendor.mediatek.hardware.power@1.1.so',
     'vendor/lib/vendor.mediatek.hardware.power@2.0.so'): blob_fixup()
        .add_needed('libhidlbase_shim.so'),
    'vendor/lib/hw/keystore.mt8168.so': blob_fixup()
        .replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-v28.so'),
    'vendor/lib/libMtkOmxVdecEx.so': blob_fixup()
        .remove_needed('libmhalImageCodec.so')
        .replace_needed('libdpframework.so', 'libdpframework_compat.so')
        .replace_needed('libui.so', 'libui-v30.so')
        .add_needed('libion_mtk_compat.so')
        .binary_regex_replace(b'\x00ion_custom_ioctl\x00', b'\x00ion_compat_ioctl\x00')
        .call(rename_dynamic_symbol, '_ZN7android19GraphicBufferMapper4lockEPK13native_handlejRKNS_4RectEPPv',
              '_ZN7android19GraphicBufferMapper4lockEPK13native_handlejRKNS_4RectEPPvPiS9_')
        .sig_replace('04 98 00 22 d0 e9 08 01 cd e9 05 22 03 22 cd e9 07 01 03 a8 39 46 00 90 05 ab 28 46 09 f0 d7 fc',
                     '04 9b d3 e9 08 ce 00 21 00 22 05 ab 83 e8 06 50 cd e9 01 12 03 a9 00 91 39 46 03 22 09 f0 d7 fc')
        .sig_replace('04 20 08 f0 10 fe',
                     '08 20 08 f0 10 fe')
        .sig_replace('01 d2 01 00 3c 00 00 00 22 00 ?? 00',
                     '00 00 00 00 00 00 00 00 12 00 00 00'),
    'vendor/lib/libMtkOmxVenc.so': blob_fixup()
        .replace_needed('libdpframework.so', 'libdpframework_compat.so')
        .replace_needed('libui.so', 'libui-v30.so')
        .add_needed('libion_mtk_compat.so')
        .binary_regex_replace(b'\x00ion_custom_ioctl\x00', b'\x00ion_compat_ioctl\x00')
        .sig_replace('90 20 0e f0 ec fa',
                     '98 20 0e f0 ec fa')
        .sig_replace('90 20 0e f0 a1 fa',
                     '98 20 0e f0 a1 fa')
        .sig_replace('90 20 0c f0 78 f9',
                     '98 20 0c f0 78 f9')
        .sig_replace('cd c2 01 00 3c 00 00 00 22 00 ?? 00',
                     '00 00 00 00 00 00 00 00 12 00 00 00'),
    'vendor/lib/lib_uree_mtk_modular_drm.so': blob_fixup()
        .add_needed('libion_mtk_compat.so')
        .binary_regex_replace(b'\x00ion_custom_ioctl\x00', b'\x00ion_compat_ioctl\x00'),
    'vendor/lib/lib_uree_mtk_video_secure_al.so': blob_fixup()
        .replace_needed('libtz_uree.so', 'libtz_uree-v28.so'),
    'vendor/lib/libaudio_param_parser-vnd.so': blob_fixup()
        .replace_needed('libxml2.so', 'libxml2-v28.so'),
    'vendor/lib/libaudioprimarydevicehalifclient.so': blob_fixup()
        .replace_needed('android.hardware.audio.common@4.0-util.so', 'android.hardware.audio.common@4.0-util-v28.so')
        .replace_needed('libmedia_helper.so', 'libmedia_helper-v28.so'),
    ('vendor/lib/libbessound_hd_mtk_vendor.so', 'vendor/lib/libcvsd_mtk.so', 'vendor/lib/libmsbc_mtk.so',
     'vendor/lib/libmtklimiter_vendor.so', 'vendor/lib/libmtkshifter_vendor.so'): blob_fixup()
        .add_needed('liblog.so'),
    ('vendor/lib/libcam.feature_utils.so', 'vendor/lib/libcam.iopipe.so', 'vendor/lib/libfeature.face.so',
     'vendor/lib/libimageio_plat_drv.so', 'vendor/lib/libmtkcam.featurepipe.capture.so',
     'vendor/lib/libmtkcam.featurepipe.streaming.so', 'vendor/lib/libmtkcam.featurepipe.vsdof_util.so',
     'vendor/lib/libmtkcam_3rdparty.mtk.so', 'vendor/lib/libmtkcam_3rdparty.so', 'vendor/lib/libmtkcam_hwnode.so'): blob_fixup()
        .replace_needed('libdpframework.so', 'libdpframework_compat.so'),
    'vendor/lib/libcam.hal3a.v3.so': blob_fixup()
        .sig_replace('58 b1 df f8 58 19 df f8 58 29 df f8 58 39 03 20 79 44 7a 44 7b 44 86 f0 c4 fa 04 20 86 f0 01 fb 07 46 90 20 c7 f8 00 b0',
                     '48 b1 df f8 58 19 df f8 58 29 df f8 58 39 03 20 79 44 7a 44 7b 44 04 20 86 f0 03 fb 07 46 c7 f8 00 b0 4f f4 df 60 00 bf')
        .sig_replace('86 f0 d8 fc 5d 99 01 22 00 23 4f f0 01 08 00 27 08 68 c6 6d',
                     '86 f0 d8 fc 04 27 4f f0 01 08 26 e0 00 bf 00 bf 00 bf 00 bf'),
    'vendor/lib/libcam.utils.sensorprovider.so': blob_fixup()
        .replace_needed('libsensorndkbridge.so', 'android.hardware.sensors@1.0-convert-shared.so'),
    ('vendor/lib/libcam3a_imem.so', 'vendor/lib/libcamdrv.so', 'vendor/lib/libmtkcam_imgbuf.so'): blob_fixup()
        .add_needed('libion_mtk_compat.so')
        .binary_regex_replace(b'\x00ion_custom_ioctl\x00', b'\x00ion_compat_ioctl\x00'),
    ('vendor/lib/libmp4enc_sa.ca7.so', 'vendor/lib/libthha.so', 'vendor/lib/libvc1dec_sa.ca7.so',
     'vendor/lib/libvcodec_oal.so'): blob_fixup()
        .clear_symbol_version('__aeabi_memclr')
        .clear_symbol_version('__aeabi_memclr4')
        .clear_symbol_version('__aeabi_memcpy')
        .clear_symbol_version('__aeabi_memcpy4')
        .clear_symbol_version('__aeabi_memmove')
        .clear_symbol_version('__aeabi_memset')
        .clear_symbol_version('__gnu_Unwind_Find_exidx'),
    'vendor/lib/libmtkcam_stdutils.so': blob_fixup()
        .add_needed('libutils_shim.so'),
    ('vendor/lib/libnvram.so', 'vendor/lib64/libnvram.so'): blob_fixup()
        .add_needed('libbase_shim.so'),
    ('vendor/lib/libvcodec_utility.so', 'vendor/lib/libvpud_vcodec.so'): blob_fixup()
        .add_needed('libion_mtk_compat.so')
        .binary_regex_replace(b'\x00ion_custom_ioctl\x00', b'\x00ion_compat_ioctl\x00'),
}  # fmt: skip

module = ExtractUtilsModule(
    'onix',
    'amazon',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(module, 'mt8168-common', module.vendor)
    utils.run()
