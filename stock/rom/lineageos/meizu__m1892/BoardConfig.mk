#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

include device/meizu/sdm845-common/BoardConfigCommon.mk

DEVICE_PATH := device/meizu/m1892

# Assert
TARGET_OTA_ASSERT_DEVICE := m1892

# Display
TARGET_SCREEN_DENSITY := 370

# Kernel
TARGET_KERNEL_CONFIG += vendor/meizu/m1892.config

# Properties
TARGET_VENDOR_PROP += $(DEVICE_PATH)/vendor.prop

# Inherit from the proprietary version
include vendor/meizu/m1892/BoardConfigVendor.mk
