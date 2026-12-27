#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

$(call inherit-product, $(SRC_TARGET_DIR)/product/non_ab_device.mk)

# Overlays
DEVICE_PACKAGE_OVERLAYS += \
    $(LOCAL_PATH)/overlay

PRODUCT_PACKAGES += \
    WifiOverlayM1882

# Inherit from sdm845-common
$(call inherit-product, device/meizu/sdm845-common/sdm845.mk)

# Inherit from the proprietary version
$(call inherit-product, vendor/meizu/m1882/m1882-vendor.mk)
