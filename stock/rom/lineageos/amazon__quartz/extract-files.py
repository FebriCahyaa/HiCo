#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/amazon/mt8168-common',
    'device/amazon/quartz',
    'hardware/amazon',
    'hardware/mediatek',
    'vendor/amazon/mt8168-common',
]

blob_fixups: blob_fixups_user_type = {
    ('vendor/bin/hw/android.hardware.keymaster@4.0-service.mtee', 'vendor/lib64/libkeymaster4-v30.so',
     'vendor/lib64/libkeymaster4support-v30.so', 'vendor/lib64/libkeymaster_messages-v30.so',
     'vendor/lib64/libkeymaster_portable-v30.so', 'vendor/lib64/libpuresoftkeymasterdevice-v30.so',
     'vendor/lib64/libsoft_attestation_cert-v30.so'): blob_fixup()
        .replace_needed('libkeymaster4.so', 'libkeymaster4-v30.so')
        .replace_needed('libkeymaster4support.so', 'libkeymaster4support-v30.so')
        .replace_needed('libkeymaster_messages.so', 'libkeymaster_messages-v30.so')
        .replace_needed('libkeymaster_portable.so', 'libkeymaster_portable-v30.so')
        .replace_needed('libpuresoftkeymasterdevice.so', 'libpuresoftkeymasterdevice-v30.so')
        .replace_needed('libsoft_attestation_cert.so', 'libsoft_attestation_cert-v30.so'),
    ('vendor/bin/hw/camerahalserver', 'vendor/lib64/libmtkcam_device3_hidlutils.so',
     'vendor/lib64/libmtkcam_device3_utils.so', 'vendor/lib64/libmtkcam_hwnode.so', 'vendor/lib64/libmtkcam_imgbuf.so'): blob_fixup()
        .replace_needed('libmtkcam_grallocutils.so', 'libmtkcam_grallocutils_mtk.so'),
    ('vendor/lib/android.hardware.audio.common@6.0-util-v30.so', 'vendor/lib/libasp.so',
     'vendor/lib/libaudioprimarydevicehalifclient.so'): blob_fixup()
        .replace_needed('android.hardware.audio.common-util.so', 'android.hardware.audio.common-util-v30.so')
        .replace_needed('android.hardware.audio.common@6.0-util.so', 'android.hardware.audio.common@6.0-util-v30.so')
        .replace_needed('libmedia_helper.so', 'libmedia_helper-v30.so'),
    'vendor/lib/hw/fireos.hardware.audio@6.0-impl.so': blob_fixup()
        .replace_needed('android.hardware.audio.common-util.so', 'android.hardware.audio.common-util-v30.so')
        .replace_needed('android.hardware.audio.common@6.0-util.so', 'android.hardware.audio.common@6.0-util-v30.so')
        .replace_needed('libmedia_helper.so', 'libmedia_helper-v30.so')
        .replace_needed('libutils.so', 'libutils-v32.so'),
    ('vendor/lib/libMtkOmxVdecEx.so', 'vendor/lib/libMtkOmxVenc.so'): blob_fixup()
        .replace_needed('libui.so', 'libui-v30.so'),
    ('vendor/lib/libmp4enc_sa.ca7.so', 'vendor/lib/libvc1dec_sa.ca7.so', 'vendor/lib/libvcodec_oal.so'): blob_fixup()
        .clear_symbol_version('__aeabi_memclr')
        .clear_symbol_version('__aeabi_memclr4')
        .clear_symbol_version('__aeabi_memcpy')
        .clear_symbol_version('__aeabi_memcpy4')
        .clear_symbol_version('__aeabi_memmove')
        .clear_symbol_version('__aeabi_memset')
        .clear_symbol_version('__gnu_Unwind_Find_exidx'),
    ('vendor/lib/libnvram.so', 'vendor/lib64/libnvram.so'): blob_fixup()
        .add_needed('libbase_shim.so'),
    'vendor/lib64/hw/android.hardware.camera.provider@2.6-impl-mediatek.so': blob_fixup()
        .replace_needed('libutils.so', 'libutils-v32.so'),
    'vendor/lib64/lib3a.flash.so': blob_fixup()
        .add_needed('liblog.so')
        .add_needed('libm.so'),
    'vendor/lib64/libcam.hal3a.v3.so': blob_fixup()
        .sig_replace('00 20 80 52 85 41 03 94 e8 f7 ff b0', '00 a6 81 52'),
    'vendor/lib64/libcam.utils.sensorprovider.so': blob_fixup()
        .replace_needed('libsensorndkbridge.so', 'android.hardware.sensors@1.0-convert-shared.so'),
    'vendor/lib64/libmtkcam_device3_app.so': blob_fixup()
        .replace_needed('libmtkcam_grallocutils.so', 'libmtkcam_grallocutils_mtk.so')
        .replace_needed('libutils.so', 'libutils-v32.so'),
    'vendor/lib64/libmtkcam_grallocutils_mtk.so': blob_fixup()
        .fix_soname(),
    'vendor/lib64/libmtkcam_stdutils.so': blob_fixup()
        .add_needed('libutils_shim.so'),
}  # fmt: skip

module = ExtractUtilsModule(
    'quartz',
    'amazon',
    blob_fixups=blob_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(module, 'mt8168-common', module.vendor)
    utils.run()
