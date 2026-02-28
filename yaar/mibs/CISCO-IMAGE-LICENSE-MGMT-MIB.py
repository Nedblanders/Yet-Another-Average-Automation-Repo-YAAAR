# SNMP MIB module (CISCO-IMAGE-LICENSE-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IMAGE-LICENSE-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:56 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoImageLicenseMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640)
)
if mibBuilder.loadTexts:
    ciscoImageLicenseMgmtMIB.setRevisions(
        ("2007-10-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoImageLicenseMgmtMIB.setLastUpdated("200710160000Z")
if mibBuilder.loadTexts:
    ciscoImageLicenseMgmtMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoImageLicenseMgmtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoImageLicenseMgmtMIB.setDescription("The MIB module for managing the running image level of a Cisco device. Cisco's licensing mechanism provides flexibility to run a device on a chosen image level. This mechanism is referred to as image level licensing. Image level licensing leverages the universal image based licensing solution. The image level licensing mechanism works as follows - A universal image that contains all levels of software packages is loaded on to the device. At boot time, the device determines the highest level of license and brings up the appropriate software features or subsystems. The user can configure the image level with which the device has to boot. The system will verify whether the appropriate license is available for the configured image level. The image level for the next boot will be determined based on the availability of the license. The following scenarios explains some use-cases of image level licensing: Scenario 1: - Customer selects advsecurityk9 based image. - Manufacturing installs advsecurity license on the device. - This device will run all features that are part of the base advsecurity license. - Customer upgrades to advipservicesk9 license. - The next boot level is set to advipservicesk9. - The device will run advsecurityk9 feature until the next reboot. After reboot the device will run advipservicesk9 features. Scenario 2: - Customer selects advipservicesk9 based image. - Manufacturing installs advipservices and advsecurity license on the device. - This device will run all features that are part of the base advipservices license. - No upgrades available for advipservices license. The user has to accept the End User License Agreement(EULA) before using this MIB to configure the image level. This MIB should be used in conjuntion with CISCO-LICENSE-MGMT-MIB module to achieve the image level licensing functionality. This MIB module defines objects which provides the different image levels supported by the device and the license required to enable a particular image level. It also defines objects to let the user configure the required image level. The MIB module contains notification which will be triggered when the user changes the image level for next boot. The CISCO-LICENSE-MGMT-MIB module should be used to export the EULA and to configure the required license. This MIB module is defined generically so it can be used for both stand-alone as well as stackable devices. The entPhysicalIndex imported from ENTITY-MIB is used to identify the device uniquely.")


# Types definitions


# TEXTUAL-CONVENTIONS



class BootImageLevel(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to define the image level. If the device is running at advipservices image level, then the boot image level will be 'advipservices'."


class LicenseNameList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to define the list of license names. If multiple licenses are present then this string will contain all the licenses seperated by the ',' character. If the license required to run a device at advipservices image level is advipservices and advsecurity, then the license name list will be 'advipservices,advsecurity'."


# MIB Managed Objects in the order of their OIDs

_CiscoImageLicenseMgmtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoImageLicenseMgmtMIBNotifs = _CiscoImageLicenseMgmtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 0)
)
_CiscoImageLicenseMgmtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoImageLicenseMgmtMIBObjects = _CiscoImageLicenseMgmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1)
)
_CilmBootImageLevelTable_Object = MibTable
cilmBootImageLevelTable = _CilmBootImageLevelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1)
)
if mibBuilder.loadTexts:
    cilmBootImageLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    cilmBootImageLevelTable.setDescription("A table that contains the configuration information of current and next boot image level. This table contains entries for each software module running in an image loaded in the device. The software module is identified by cilmModuleName and the device is identified by entPhysicalIndex.")
_CilmBootImageLevelEntry_Object = MibTableRow
cilmBootImageLevelEntry = _CilmBootImageLevelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1)
)
cilmBootImageLevelEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmModuleName"),
)
if mibBuilder.loadTexts:
    cilmBootImageLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cilmBootImageLevelEntry.setDescription("An entry in the table for each module containing the list of objects that define the configuration of next boot level. The following information is specified by the objects present in the table. - Current image level. - Configured image level for the next boot. - Actual image level for the next boot. - License store index for the current license. - License index of the current license. - License store index for the next boot license. - License index of the next boot license.")
_CilmModuleName_Type = SnmpAdminString
_CilmModuleName_Object = MibTableColumn
cilmModuleName = _CilmModuleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 1),
    _CilmModuleName_Type()
)
cilmModuleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cilmModuleName.setStatus("current")
if mibBuilder.loadTexts:
    cilmModuleName.setDescription("This object is used as one of the two indices in cilmBootImageLevelTable. This object indicates the module name of the software package. There can be multiple modules in an image performing specific functionality. For example, in a wireless image there can be two modules - a base image module and a wireless module.")
_CilmCurrentImageLevel_Type = BootImageLevel
_CilmCurrentImageLevel_Object = MibTableColumn
cilmCurrentImageLevel = _CilmCurrentImageLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 2),
    _CilmCurrentImageLevel_Type()
)
cilmCurrentImageLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmCurrentImageLevel.setStatus("current")
if mibBuilder.loadTexts:
    cilmCurrentImageLevel.setDescription("This object indicates the current image level that the module is running.")
_CilmConfiguredBootImageLevel_Type = BootImageLevel
_CilmConfiguredBootImageLevel_Object = MibTableColumn
cilmConfiguredBootImageLevel = _CilmConfiguredBootImageLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 3),
    _CilmConfiguredBootImageLevel_Type()
)
cilmConfiguredBootImageLevel.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cilmConfiguredBootImageLevel.setStatus("current")
if mibBuilder.loadTexts:
    cilmConfiguredBootImageLevel.setDescription("This object indicates the configured image level of the module for the next boot. Note: The configured next boot image level may not be the actual next boot image level. The actual next boot image level is denoted by cilmNextBootImageLevel which is determined based on the license availability.")
_CilmNextBootImageLevel_Type = BootImageLevel
_CilmNextBootImageLevel_Object = MibTableColumn
cilmNextBootImageLevel = _CilmNextBootImageLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 4),
    _CilmNextBootImageLevel_Type()
)
cilmNextBootImageLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmNextBootImageLevel.setStatus("current")
if mibBuilder.loadTexts:
    cilmNextBootImageLevel.setDescription("This object indicates the next boot image level. The next boot image level can be different from configured level. The next boot image level is determined based on the availability of required license.")
_CilmCurrentLicenseStoreIndex_Type = Unsigned32
_CilmCurrentLicenseStoreIndex_Object = MibTableColumn
cilmCurrentLicenseStoreIndex = _CilmCurrentLicenseStoreIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 5),
    _CilmCurrentLicenseStoreIndex_Type()
)
cilmCurrentLicenseStoreIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmCurrentLicenseStoreIndex.setStatus("current")
if mibBuilder.loadTexts:
    cilmCurrentLicenseStoreIndex.setDescription("This object indicates the license store index where the currently used license is stored. This object has the same value as clmgmtLicenseStoreIndex object and uniquely identifies an entry in clmgmtLicenseStoreInfoTable in CISCO-LICENSE-MGMT-MIB. Note: The license store index can be '0' if no license is installed and device is running base image.")
_CilmCurrentLicenseIndex_Type = Unsigned32
_CilmCurrentLicenseIndex_Object = MibTableColumn
cilmCurrentLicenseIndex = _CilmCurrentLicenseIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 6),
    _CilmCurrentLicenseIndex_Type()
)
cilmCurrentLicenseIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmCurrentLicenseIndex.setStatus("current")
if mibBuilder.loadTexts:
    cilmCurrentLicenseIndex.setDescription("This object indicates the license index of the currently used license. This object has the same value as clmgmtLicenseIndex and uniquely identifies an entry in clmgmtLicenseInfoTable in CISCO-LICENSE-MGMT-MIB. Note: The license index can be '0' if no license is installed and device is running base image.")
_CilmNextBootLicenseStoreIndex_Type = Unsigned32
_CilmNextBootLicenseStoreIndex_Object = MibTableColumn
cilmNextBootLicenseStoreIndex = _CilmNextBootLicenseStoreIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 7),
    _CilmNextBootLicenseStoreIndex_Type()
)
cilmNextBootLicenseStoreIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmNextBootLicenseStoreIndex.setStatus("current")
if mibBuilder.loadTexts:
    cilmNextBootLicenseStoreIndex.setDescription("This object indicates the license store index where the next boot license is stored. This object has the same value as clmgmtLicenseStoreIndex object and uniquely identifies an entry in clmgmtLicenseStoreInfoTable in CISCO-LICENSE-MGMT-MIB. Note: The license store index can be '0' if no license is installed for the next boot.")
_CilmNextBootLicenseIndex_Type = Unsigned32
_CilmNextBootLicenseIndex_Object = MibTableColumn
cilmNextBootLicenseIndex = _CilmNextBootLicenseIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 1, 1, 8),
    _CilmNextBootLicenseIndex_Type()
)
cilmNextBootLicenseIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmNextBootLicenseIndex.setStatus("current")
if mibBuilder.loadTexts:
    cilmNextBootLicenseIndex.setDescription("This object indicates the license index of the next boot license. This object has the same value as clmgmtLicenseIndex and uniquely identifies an entry in clmgmtLicenseInfoTable in CISCO-LICENSE-MGMT-MIB. Note: The license index can be '0' if no license is installed for the next boot.")
_CilmImageLevelToLicenseMapTable_Object = MibTable
cilmImageLevelToLicenseMapTable = _CilmImageLevelToLicenseMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 2)
)
if mibBuilder.loadTexts:
    cilmImageLevelToLicenseMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLevelToLicenseMapTable.setDescription("This table contains the mapping between different image levels of each modules in the image and the license required to run the modules at a particular image level. This table can be used to identify the different image levels and the appropriate licenses required for each.")
_CilmImageLevelToLicenseMapEntry_Object = MibTableRow
cilmImageLevelToLicenseMapEntry = _CilmImageLevelToLicenseMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 2, 1)
)
cilmImageLevelToLicenseMapEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmModuleName"),
    (0, "CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmImageLicenseMapIndex"),
)
if mibBuilder.loadTexts:
    cilmImageLevelToLicenseMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLevelToLicenseMapEntry.setDescription("An entry in the table containing the following information. - The image levels at the which the modules can be run. - The license required to the run a module at a particular image level. - The priority of the license.")
_CilmImageLicenseMapIndex_Type = Unsigned32
_CilmImageLicenseMapIndex_Object = MibTableColumn
cilmImageLicenseMapIndex = _CilmImageLicenseMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 2, 1, 1),
    _CilmImageLicenseMapIndex_Type()
)
cilmImageLicenseMapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cilmImageLicenseMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLicenseMapIndex.setDescription("This is a running index used to identify an entry of this table.")
_CilmImageLicenseImageLevel_Type = BootImageLevel
_CilmImageLicenseImageLevel_Object = MibTableColumn
cilmImageLicenseImageLevel = _CilmImageLicenseImageLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 2, 1, 2),
    _CilmImageLicenseImageLevel_Type()
)
cilmImageLicenseImageLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmImageLicenseImageLevel.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLicenseImageLevel.setDescription("This object indicates the image level at which a module can be run. A module can be run at different image levels. An entry will be created in this table for every module and image level combination.")
_CilmImageLicenseName_Type = LicenseNameList
_CilmImageLicenseName_Object = MibTableColumn
cilmImageLicenseName = _CilmImageLicenseName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 2, 1, 3),
    _CilmImageLicenseName_Type()
)
cilmImageLicenseName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmImageLicenseName.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLicenseName.setDescription("This object indicates the list of licenses needed to be installed for the module to run at the image level mentioned by cilmImageLicenseImageLevel object of this entry.")


class _CilmImageLicensePriority_Type(Unsigned32):
    """Custom type cilmImageLicensePriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CilmImageLicensePriority_Type.__name__ = "Unsigned32"
_CilmImageLicensePriority_Object = MibTableColumn
cilmImageLicensePriority = _CilmImageLicensePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 2, 1, 4),
    _CilmImageLicensePriority_Type()
)
cilmImageLicensePriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cilmImageLicensePriority.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLicensePriority.setDescription("This object indicates the priority of the image level mentioned by cilmImageLicenseImageLevel object of this entry. The image level with the highest priority license will be considered as the default level in the absense of next boot image level configuration. For example if there are three licenses l1, l2 and l3 in the ascending order of priority, then by default l1 will be the level at which the module will be running. If the next boot level is configured then the configuration will override the priority. The highest priority license supports a feature set which is a super set of all other licenses.")


class _CilmEULAAccepted_Type(TruthValue):
    """Custom type cilmEULAAccepted based on TruthValue"""
    defaultValue = 2


_CilmEULAAccepted_Type.__name__ = "TruthValue"
_CilmEULAAccepted_Object = MibScalar
cilmEULAAccepted = _CilmEULAAccepted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 3),
    _CilmEULAAccepted_Type()
)
cilmEULAAccepted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cilmEULAAccepted.setStatus("current")
if mibBuilder.loadTexts:
    cilmEULAAccepted.setDescription("This object when set to TRUE means that the user has accepted the END USER LICENSE AGREEMENT. This object has to be set to TRUE by the user before using the objects in the cilmBootImageLevelTable to configure the license.")
_CilmNotifCntl_ObjectIdentity = ObjectIdentity
cilmNotifCntl = _CilmNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 4)
)


class _CilmImageLevelChangedNotif_Type(TruthValue):
    """Custom type cilmImageLevelChangedNotif based on TruthValue"""
    defaultValue = 2


_CilmImageLevelChangedNotif_Type.__name__ = "TruthValue"
_CilmImageLevelChangedNotif_Object = MibScalar
cilmImageLevelChangedNotif = _CilmImageLevelChangedNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 1, 4, 1),
    _CilmImageLevelChangedNotif_Type()
)
cilmImageLevelChangedNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cilmImageLevelChangedNotif.setStatus("current")
if mibBuilder.loadTexts:
    cilmImageLevelChangedNotif.setReference("See also RFC3413 for explanation that notifications are under the ultimate control of the MIB module in this document.")
if mibBuilder.loadTexts:
    cilmImageLevelChangedNotif.setDescription("Specify whether or not a notification should be generated on the detection of change in next boot image level. If set to TRUE, cilmBootImageLevelChanged notification will be generated. It is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the notification to be delivered.")
_CiscoImageLicenseMgmtMIBConform_ObjectIdentity = ObjectIdentity
ciscoImageLicenseMgmtMIBConform = _CiscoImageLicenseMgmtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2)
)
_CilmModuleCompliances_ObjectIdentity = ObjectIdentity
cilmModuleCompliances = _CilmModuleCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2, 1)
)
_CilmModuleGroups_ObjectIdentity = ObjectIdentity
cilmModuleGroups = _CilmModuleGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2, 2)
)

# Managed Objects groups

cilmAdminGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2, 2, 1)
)
cilmAdminGroup.setObjects(
      *(("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmCurrentImageLevel"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmConfiguredBootImageLevel"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmNextBootImageLevel"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmCurrentLicenseStoreIndex"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmCurrentLicenseIndex"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmNextBootLicenseStoreIndex"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmNextBootLicenseIndex"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmEULAAccepted"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmImageLevelChangedNotif"))
)
if mibBuilder.loadTexts:
    cilmAdminGroup.setStatus("current")
if mibBuilder.loadTexts:
    cilmAdminGroup.setDescription("Objects for performing license set operation for setting next boot level.")

cilmOperGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2, 2, 2)
)
cilmOperGroup.setObjects(
      *(("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmImageLicenseImageLevel"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmImageLicenseName"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmImageLicensePriority"))
)
if mibBuilder.loadTexts:
    cilmOperGroup.setStatus("current")
if mibBuilder.loadTexts:
    cilmOperGroup.setDescription("Objects for getting current image level configuration data.")


# Notification objects

cilmBootImageLevelChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 0, 1)
)
cilmBootImageLevelChanged.setObjects(
      *(("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmCurrentImageLevel"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmConfiguredBootImageLevel"))
)
if mibBuilder.loadTexts:
    cilmBootImageLevelChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cilmBootImageLevelChanged.setDescription("This notification is triggered when next boot image level is changed in the management entity. The current and configured image level are indicated by cilmCurrentImageLevel and cilmConfiguredBootImageLevel objects respectively.")


# Notifications groups

cilmNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2, 2, 3)
)
cilmNotifGroup.setObjects(
    ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmBootImageLevelChanged")
)
if mibBuilder.loadTexts:
    cilmNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cilmNotifGroup.setDescription("Objects for getting current image level configuration data.")


# Agent capabilities


# Module compliance

cilmModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 640, 2, 1, 1)
)
cilmModuleCompliance.setObjects(
      *(("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmAdminGroup"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmNotifGroup"),
        ("CISCO-IMAGE-LICENSE-MGMT-MIB", "cilmOperGroup"))
)
if mibBuilder.loadTexts:
    cilmModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cilmModuleCompliance.setDescription("Compliance statement for Cisco Image level license mgmt MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IMAGE-LICENSE-MGMT-MIB",
    **{"BootImageLevel": BootImageLevel,
       "LicenseNameList": LicenseNameList,
       "ciscoImageLicenseMgmtMIB": ciscoImageLicenseMgmtMIB,
       "ciscoImageLicenseMgmtMIBNotifs": ciscoImageLicenseMgmtMIBNotifs,
       "cilmBootImageLevelChanged": cilmBootImageLevelChanged,
       "ciscoImageLicenseMgmtMIBObjects": ciscoImageLicenseMgmtMIBObjects,
       "cilmBootImageLevelTable": cilmBootImageLevelTable,
       "cilmBootImageLevelEntry": cilmBootImageLevelEntry,
       "cilmModuleName": cilmModuleName,
       "cilmCurrentImageLevel": cilmCurrentImageLevel,
       "cilmConfiguredBootImageLevel": cilmConfiguredBootImageLevel,
       "cilmNextBootImageLevel": cilmNextBootImageLevel,
       "cilmCurrentLicenseStoreIndex": cilmCurrentLicenseStoreIndex,
       "cilmCurrentLicenseIndex": cilmCurrentLicenseIndex,
       "cilmNextBootLicenseStoreIndex": cilmNextBootLicenseStoreIndex,
       "cilmNextBootLicenseIndex": cilmNextBootLicenseIndex,
       "cilmImageLevelToLicenseMapTable": cilmImageLevelToLicenseMapTable,
       "cilmImageLevelToLicenseMapEntry": cilmImageLevelToLicenseMapEntry,
       "cilmImageLicenseMapIndex": cilmImageLicenseMapIndex,
       "cilmImageLicenseImageLevel": cilmImageLicenseImageLevel,
       "cilmImageLicenseName": cilmImageLicenseName,
       "cilmImageLicensePriority": cilmImageLicensePriority,
       "cilmEULAAccepted": cilmEULAAccepted,
       "cilmNotifCntl": cilmNotifCntl,
       "cilmImageLevelChangedNotif": cilmImageLevelChangedNotif,
       "ciscoImageLicenseMgmtMIBConform": ciscoImageLicenseMgmtMIBConform,
       "cilmModuleCompliances": cilmModuleCompliances,
       "cilmModuleCompliance": cilmModuleCompliance,
       "cilmModuleGroups": cilmModuleGroups,
       "cilmAdminGroup": cilmAdminGroup,
       "cilmOperGroup": cilmOperGroup,
       "cilmNotifGroup": cilmNotifGroup}
)
