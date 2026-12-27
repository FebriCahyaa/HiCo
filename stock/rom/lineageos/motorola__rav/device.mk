#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

# AAPT
PRODUCT_AAPT_CONFIG := normal
PRODUCT_AAPT_PREF_CONFIG := xhdpi

# Boot animation
TARGET_SCREEN_HEIGHT := 1560
TARGET_SCREEN_WIDTH := 720

# Init
PRODUCT_PACKAGES += \
    fstab.qcom \
    fstab.qcom.ramdisk \
    init.mmi.overlay.rc

# Overlay
PRODUCT_PACKAGES += \
    FrameworkRes-Rav-Overlay \
    Regulatory-XT2045-1-Overlay \
    Regulatory-XT2045-2-Overlay \
    Regulatory-XT2045-3-Overlay \
    Regulatory-XT2045-6-Overlay \
    ServiceWifiRes-Rav-Overlay \
    ServiceWifiRes-XT2045-3-Overlay \
    SystemUIRes-Rav-Overlay

DEVICE_PACKAGE_OVERLAYS += \
    $(LOCAL_PATH)/overlay-lineage

# Partitions
PRODUCT_USE_DYNAMIC_PARTITIONS := true

# Properties
PRODUCT_PACKAGES += \
    hardware.sku.XT2045-3.prop

# Shipping API
PRODUCT_SHIPPING_API_LEVEL := 29

# Soong namespaces
PRODUCT_SOONG_NAMESPACES += \
    $(LOCAL_PATH)

# Inherit from the common OEM chipset makefile.
$(call inherit-product, device/motorola/sm6125-common/common.mk)

# Inherit from the proprietary files makefile.
$(call inherit-product, vendor/motorola/rav/rav-vendor.mk)
