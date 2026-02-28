# SNMP MIB module (CISCO-SIBU-FLASH-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SIBU-FLASH-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:14 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSibuFlashMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45)
)
if mibBuilder.loadTexts:
    ciscoSibuFlashMIB.setRevisions(
        ("1998-10-23 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSibuFlashMIB.setLastUpdated("9810230000Z")
if mibBuilder.loadTexts:
    ciscoSibuFlashMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoSibuFlashMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sibu@cisco.com")
if mibBuilder.loadTexts:
    ciscoSibuFlashMIB.setDescription("The MIB module that provides a simple mechanism to support firmware upgrade on Cisco low end devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSibuFlashMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSibuFlashMIBObjects = _CiscoSibuFlashMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1)
)
_CsfUpgrade_ObjectIdentity = ObjectIdentity
csfUpgrade = _CsfUpgrade_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1)
)


class _CsfUpgradeFirmwareVersion_Type(DisplayString):
    """Custom type csfUpgradeFirmwareVersion based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )


_CsfUpgradeFirmwareVersion_Type.__name__ = "DisplayString"
_CsfUpgradeFirmwareVersion_Object = MibScalar
csfUpgradeFirmwareVersion = _CsfUpgradeFirmwareVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 1),
    _CsfUpgradeFirmwareVersion_Type()
)
csfUpgradeFirmwareVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfUpgradeFirmwareVersion.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeFirmwareVersion.setDescription("Returns the version number of the device system firmware residing in flash. The string has a 'V1.2.3' format.")


class _CsfUpgradeFlashSize_Type(Integer32):
    """Custom type csfUpgradeFlashSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CsfUpgradeFlashSize_Type.__name__ = "Integer32"
_CsfUpgradeFlashSize_Object = MibScalar
csfUpgradeFlashSize = _CsfUpgradeFlashSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 2),
    _CsfUpgradeFlashSize_Type()
)
csfUpgradeFlashSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfUpgradeFlashSize.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeFlashSize.setUnits("kbytes")
if mibBuilder.loadTexts:
    csfUpgradeFlashSize.setDescription("The size of available FLASH memory in the system, in kilobytes. For example: 128 equals 131072 bytes (128 bytes times 1024).")


class _CsfUpgradeTFTPServerAddress_Type(IpAddress):
    """Custom type csfUpgradeTFTPServerAddress based on IpAddress"""
    defaultHexValue = "00000000"


_CsfUpgradeTFTPServerAddress_Type.__name__ = "IpAddress"
_CsfUpgradeTFTPServerAddress_Object = MibScalar
csfUpgradeTFTPServerAddress = _CsfUpgradeTFTPServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 3),
    _CsfUpgradeTFTPServerAddress_Type()
)
csfUpgradeTFTPServerAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csfUpgradeTFTPServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeTFTPServerAddress.setDescription("The IP address of a TFTP server from which a firmware image can be downloaded. The download may be initiated by setting the upgradeTFTPInitiate to upgrade(1), or via an out-of-band management action.")


class _CsfUpgradeTFTPLoadFilename_Type(DisplayString):
    """Custom type csfUpgradeTFTPLoadFilename based on DisplayString"""
    defaultValue = OctetString("")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 80),
    )


_CsfUpgradeTFTPLoadFilename_Type.__name__ = "DisplayString"
_CsfUpgradeTFTPLoadFilename_Object = MibScalar
csfUpgradeTFTPLoadFilename = _CsfUpgradeTFTPLoadFilename_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 4),
    _CsfUpgradeTFTPLoadFilename_Type()
)
csfUpgradeTFTPLoadFilename.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csfUpgradeTFTPLoadFilename.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeTFTPLoadFilename.setDescription("The name of the file containing a firmware upgrade image on the host whose address is given by upgradeTFTPServerAddress. The default value is an empty string, or no filename.")


class _CsfUpgradeTFTPInitiate_Type(Integer32):
    """Custom type csfUpgradeTFTPInitiate based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("upgrade", 1),
          ("noUpgrade", 2))
    )


_CsfUpgradeTFTPInitiate_Type.__name__ = "Integer32"
_CsfUpgradeTFTPInitiate_Object = MibScalar
csfUpgradeTFTPInitiate = _CsfUpgradeTFTPInitiate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 5),
    _CsfUpgradeTFTPInitiate_Type()
)
csfUpgradeTFTPInitiate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csfUpgradeTFTPInitiate.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeTFTPInitiate.setDescription("Setting this object to noUpgrade(2) results in no action. When set to upgrade(1), the switch will attempt to download a firmware upgrade image from the server whose address is given by upgradeTFTPServerAddress. The image is found in the file whose name is given by sibuFlashTFTPLoadFilename. Both sibuFlashTFTPServerAddress and sibuFlashTFTPLoadFilename must be non-empty for the upgrade to proceed. This object always returns noUpgrade(2) when read.")


class _CsfUpgradeFlashMode_Type(Integer32):
    """Custom type csfUpgradeFlashMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("permanent", 1),
          ("temporary", 2))
    )


_CsfUpgradeFlashMode_Type.__name__ = "Integer32"
_CsfUpgradeFlashMode_Object = MibScalar
csfUpgradeFlashMode = _CsfUpgradeFlashMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 6),
    _CsfUpgradeFlashMode_Type()
)
csfUpgradeFlashMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csfUpgradeFlashMode.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeFlashMode.setDescription("Indicates whether a newly upgraded firmware version should write to flash. When this object is temporary(2), following a successful upgrade the system will switch to run the new firmware but will not upgrade the new firmware to flash. That means after a power cycle, system will run the firmware residing the flash. When this object is permanent(1), following a successful firmware upgrade, the flash will be upgraded and the system will automatically switch to run the new firmware.")


class _CsfUpgradeFirmwareStatus_Type(Integer32):
    """Custom type csfUpgradeFirmwareStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("inProgress", 2),
          ("succeeded", 3),
          ("failed", 4))
    )


_CsfUpgradeFirmwareStatus_Type.__name__ = "Integer32"
_CsfUpgradeFirmwareStatus_Object = MibScalar
csfUpgradeFirmwareStatus = _CsfUpgradeFirmwareStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 1, 1, 7),
    _CsfUpgradeFirmwareStatus_Type()
)
csfUpgradeFirmwareStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csfUpgradeFirmwareStatus.setStatus("current")
if mibBuilder.loadTexts:
    csfUpgradeFirmwareStatus.setDescription("Status of last upgrade attempt via TFTP: none - no upgrade has ever been attempted since initialization. inProgress - an upgrade is in progress. succeeded - the previous attempt succeeded. failed - the previous attempt failed. ")
_CiscoSibuFlashMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoSibuFlashMIBNotificationsPrefix = _CiscoSibuFlashMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 2)
)
_CiscoSibuFlashMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoSibuFlashMIBNotifications = _CiscoSibuFlashMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 2, 0)
)
_CiscoSibuFlashMIBComformance_ObjectIdentity = ObjectIdentity
ciscoSibuFlashMIBComformance = _CiscoSibuFlashMIBComformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 3)
)
_CiscoSibuFlashMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSibuFlashMIBCompliances = _CiscoSibuFlashMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 3, 1)
)
_CiscoSibuFlashMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSibuFlashMIBGroups = _CiscoSibuFlashMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 3, 2)
)

# Managed Objects groups

ciscoSibuFlashMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 3, 2, 1)
)
ciscoSibuFlashMIBGroup.setObjects(
      *(("CISCO-SIBU-FLASH-MIB", "csfUpgradeFirmwareVersion"),
        ("CISCO-SIBU-FLASH-MIB", "csfUpgradeFlashSize"),
        ("CISCO-SIBU-FLASH-MIB", "csfUpgradeTFTPServerAddress"),
        ("CISCO-SIBU-FLASH-MIB", "csfUpgradeTFTPLoadFilename"),
        ("CISCO-SIBU-FLASH-MIB", "csfUpgradeTFTPInitiate"),
        ("CISCO-SIBU-FLASH-MIB", "csfUpgradeFlashMode"),
        ("CISCO-SIBU-FLASH-MIB", "csfUpgradeFirmwareStatus"))
)
if mibBuilder.loadTexts:
    ciscoSibuFlashMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSibuFlashMIBGroup.setDescription("A collection of image upgrade objects for use with the devices that supports simple upgrade mechanism.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSibuFlashCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 45, 3, 1, 1)
)
ciscoSibuFlashCompliance.setObjects(
    ("CISCO-SIBU-FLASH-MIB", "ciscoSibuFlashMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoSibuFlashCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSibuFlashCompliance.setDescription("The compliance statement for the Cisco SIBU Flash MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SIBU-FLASH-MIB",
    **{"ciscoSibuFlashMIB": ciscoSibuFlashMIB,
       "ciscoSibuFlashMIBObjects": ciscoSibuFlashMIBObjects,
       "csfUpgrade": csfUpgrade,
       "csfUpgradeFirmwareVersion": csfUpgradeFirmwareVersion,
       "csfUpgradeFlashSize": csfUpgradeFlashSize,
       "csfUpgradeTFTPServerAddress": csfUpgradeTFTPServerAddress,
       "csfUpgradeTFTPLoadFilename": csfUpgradeTFTPLoadFilename,
       "csfUpgradeTFTPInitiate": csfUpgradeTFTPInitiate,
       "csfUpgradeFlashMode": csfUpgradeFlashMode,
       "csfUpgradeFirmwareStatus": csfUpgradeFirmwareStatus,
       "ciscoSibuFlashMIBNotificationsPrefix": ciscoSibuFlashMIBNotificationsPrefix,
       "ciscoSibuFlashMIBNotifications": ciscoSibuFlashMIBNotifications,
       "ciscoSibuFlashMIBComformance": ciscoSibuFlashMIBComformance,
       "ciscoSibuFlashMIBCompliances": ciscoSibuFlashMIBCompliances,
       "ciscoSibuFlashCompliance": ciscoSibuFlashCompliance,
       "ciscoSibuFlashMIBGroups": ciscoSibuFlashMIBGroups,
       "ciscoSibuFlashMIBGroup": ciscoSibuFlashMIBGroup}
)
