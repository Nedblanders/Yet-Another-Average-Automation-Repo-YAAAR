# SNMP MIB module (CISCO-ENTITY-ASSET-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-ASSET-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:04 2026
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

ciscoEntityAssetMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92)
)
if mibBuilder.loadTexts:
    ciscoEntityAssetMIB.setRevisions(
        ("2003-09-18 00:00",
         "2002-07-23 16:00",
         "1999-06-02 16:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityAssetMIB.setLastUpdated("200309180000Z")
if mibBuilder.loadTexts:
    ciscoEntityAssetMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityAssetMIB.setContactInfo("Cisco Systems Customer Service Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityAssetMIB.setDescription("Monitor the asset information of items in the ENTITY-MIB (RFC 2037) entPhysical table.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoEntityAssetMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntityAssetMIBObjects = _CiscoEntityAssetMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1)
)
_CeAssetTable_Object = MibTable
ceAssetTable = _CeAssetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1)
)
if mibBuilder.loadTexts:
    ceAssetTable.setStatus("current")
if mibBuilder.loadTexts:
    ceAssetTable.setDescription("This table lists the orderable part number, serial number, hardware revision, manufacturing assembly number and revision, firmwareID and revision if any, and softwareID and revision if any, of relevant entities listed in the ENTITY-MIB entPhysicalTable. Entities for which none of this data is available are not listed in this table. This is a sparse table so some of these variables may not exist for a particular entity at a particular time. For example, a powered-off module does not have softwareID and revision; a power-supply would probably never have firmware or software information. Although the data may have other items encoded in it (for example manufacturing-date in the serial number) please treat all data items as monolithic. Do not decompose them or parse them. Use only string equals and unequals operations on them.")
_CeAssetEntry_Object = MibTableRow
ceAssetEntry = _CeAssetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1)
)
ceAssetEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    ceAssetEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceAssetEntry.setDescription("An entAssetEntry entry describes the asset-tracking related data for an entity.")
_CeAssetOEMString_Type = SnmpAdminString
_CeAssetOEMString_Object = MibTableColumn
ceAssetOEMString = _CeAssetOEMString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 1),
    _CeAssetOEMString_Type()
)
ceAssetOEMString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetOEMString.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetOEMString.setDescription("This variable indicates the Original Equipment Manufacturer of the entity.")
_CeAssetSerialNumber_Type = SnmpAdminString
_CeAssetSerialNumber_Object = MibTableColumn
ceAssetSerialNumber = _CeAssetSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 2),
    _CeAssetSerialNumber_Type()
)
ceAssetSerialNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetSerialNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetSerialNumber.setDescription("This variable indicates the serial number of the entity.")
_CeAssetOrderablePartNumber_Type = SnmpAdminString
_CeAssetOrderablePartNumber_Object = MibTableColumn
ceAssetOrderablePartNumber = _CeAssetOrderablePartNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 3),
    _CeAssetOrderablePartNumber_Type()
)
ceAssetOrderablePartNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetOrderablePartNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetOrderablePartNumber.setDescription("This variable indicates the part number you can use to order the entity.")
_CeAssetHardwareRevision_Type = SnmpAdminString
_CeAssetHardwareRevision_Object = MibTableColumn
ceAssetHardwareRevision = _CeAssetHardwareRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 4),
    _CeAssetHardwareRevision_Type()
)
ceAssetHardwareRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetHardwareRevision.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetHardwareRevision.setDescription("This variable indicates the engineering design revision of the hardware of the entity.")
_CeAssetMfgAssyNumber_Type = SnmpAdminString
_CeAssetMfgAssyNumber_Object = MibTableColumn
ceAssetMfgAssyNumber = _CeAssetMfgAssyNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 5),
    _CeAssetMfgAssyNumber_Type()
)
ceAssetMfgAssyNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetMfgAssyNumber.setStatus("current")
if mibBuilder.loadTexts:
    ceAssetMfgAssyNumber.setDescription("This variable indicates the manufacturing assembly number, which is the 'hardware' identification.")
_CeAssetMfgAssyRevision_Type = SnmpAdminString
_CeAssetMfgAssyRevision_Object = MibTableColumn
ceAssetMfgAssyRevision = _CeAssetMfgAssyRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 6),
    _CeAssetMfgAssyRevision_Type()
)
ceAssetMfgAssyRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetMfgAssyRevision.setStatus("current")
if mibBuilder.loadTexts:
    ceAssetMfgAssyRevision.setDescription("This variable indicates the revision of the entity, within the ceAssetMfgAssyNumber.")
_CeAssetFirmwareID_Type = SnmpAdminString
_CeAssetFirmwareID_Object = MibTableColumn
ceAssetFirmwareID = _CeAssetFirmwareID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 7),
    _CeAssetFirmwareID_Type()
)
ceAssetFirmwareID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetFirmwareID.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetFirmwareID.setDescription("This variable indicates the firmware installed on this entity. For IOS devices, this variable's value is in the IOS Image Naming Convention format. IOS Image Naming Convention Software images are named according to a scheme that identifies what's in the image and what platform it runs on. The names have three parts, separated by dashes: e.g. xxxx-yyyy-ww. xxxx = Platform yyyy = Features ww = Where it executes from and if compressed ")
_CeAssetFirmwareRevision_Type = SnmpAdminString
_CeAssetFirmwareRevision_Object = MibTableColumn
ceAssetFirmwareRevision = _CeAssetFirmwareRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 8),
    _CeAssetFirmwareRevision_Type()
)
ceAssetFirmwareRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetFirmwareRevision.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetFirmwareRevision.setDescription("This variable indicates the revision of firmware installed on this entity. For IOS devices, this variable's value is in the NGRP external customer-visible format. NGRP external customer-visible revision strings have this format: 'x.y (z [p] ) [A] [ [ u ( v [ p ] ) ] ] [ q ]', where: - x.y Combination of two 1-2 digit numerics separated by a '.' that identify the Software major release - z 1-3 digit numeric that identifies the maintenance release of x.y - A 1-3 alpha letters, designator of the release train. - u 1-2 digit numeric that identifies the version of the ED-specific code - v 1-2 digit numeric that identifies the maintenance release of the ED-specific code - v 1-2 digit numeric that identifies the maintenance release of the ED-specific code - p 1 alpha letter that identifies the unusual special case SW Line Stop Fast Re-build by the Release Ops team to replace the posted/shipping release in CCO and Mfg with a version containing a critical catastrophic defect fix that cannot wait until the next maintenance release - q 3 alphanumeric optional suffix used as an indicator in the image banner by the SW Line Stop Re-build process used unusual special case situation when the renumber build has occurred but the images have not been released (value always blank unless these special circumstances require its use). ")
_CeAssetSoftwareID_Type = SnmpAdminString
_CeAssetSoftwareID_Object = MibTableColumn
ceAssetSoftwareID = _CeAssetSoftwareID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 9),
    _CeAssetSoftwareID_Type()
)
ceAssetSoftwareID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetSoftwareID.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetSoftwareID.setDescription("This variable indicates the software installed on this entity. For IOS devices, this variable's value is in the IOS Image Naming Convention format. IOS Image Naming Convention --------------------------- Software images are named according to a scheme that identifies what's in the image and what platform it runs on. The names have three parts, separated by dashes: e.g. xxxx-yyyy-ww. xxxx = Platform yyyy = Features ww = Where it executes from and if compressed ")
_CeAssetSoftwareRevision_Type = SnmpAdminString
_CeAssetSoftwareRevision_Object = MibTableColumn
ceAssetSoftwareRevision = _CeAssetSoftwareRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 10),
    _CeAssetSoftwareRevision_Type()
)
ceAssetSoftwareRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetSoftwareRevision.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetSoftwareRevision.setDescription("This variable indicates the revision of software installed on this entity. For IOS devices, this variable's value is in the NGRP external customer-visible format. NGRP external customer-visible revision strings have this format: 'x.y (z [p] ) [A] [ [ u ( v [ p ] ) ] ] [ q ]', where: - x.y Combination of two 1-2 digit numerics separated by a '.' that identify the Software major release - z 1-3 digit numeric that identifies the maintenance release of x.y - A 1-3 alpha letters, designator of the release train. - u 1-2 digit numeric that identifies the version of the ED-specific code - v 1-2 digit numeric that identifies the maintenance release of the ED-specific code - p 1 alpha letter that identifies the unusual special case SW Line Stop Fast Re-build by the Release Ops team to replace the posted/shipping release in CCO and Mfg with a version containing a critical catastrophic defect fix that cannot wait until the next maintenance release - q 3 alphanumeric optional suffix used as an indicator in the image banner by the SW Line Stop Re-build process used unusual special case situation when the renumber build has occurred but the images have not been released (value always blank unless these special circumstances require its use). ")


class _CeAssetCLEI_Type(SnmpAdminString):
    """Custom type ceAssetCLEI based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(10, 10),
    )


_CeAssetCLEI_Type.__name__ = "SnmpAdminString"
_CeAssetCLEI_Object = MibTableColumn
ceAssetCLEI = _CeAssetCLEI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 11),
    _CeAssetCLEI_Type()
)
ceAssetCLEI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetCLEI.setStatus("current")
if mibBuilder.loadTexts:
    ceAssetCLEI.setReference("Bellcore Technical reference GR-485-CORE, COMMON LANGUAGE Equipment Processes and Guidelines, Issue 2, October, 1995.")
if mibBuilder.loadTexts:
    ceAssetCLEI.setDescription("This object represents the CLEI (Common Language Equipment Identifier) code for the physical entity. If the physical entity is not present in the system, or does not have an associated CLEI code, then the value of this object will be a zero-length string.")


class _CeAssetAlias_Type(SnmpAdminString):
    """Custom type ceAssetAlias based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CeAssetAlias_Type.__name__ = "SnmpAdminString"
_CeAssetAlias_Object = MibTableColumn
ceAssetAlias = _CeAssetAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 12),
    _CeAssetAlias_Type()
)
ceAssetAlias.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceAssetAlias.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetAlias.setDescription("This object is an 'alias' name for the physical entity as specified by a network manager, and provides a non-volatile 'handle' for the physical entity. On the first instantiation of an physical entity, the value of entPhysicalAlias associated with that entity is set to the zero-length string. However, agent may set the value to a locally unique default value, instead of a zero-length string. If write access is implemented for an instance of entPhysicalAlias, and a value is written into the instance, the agent must retain the supplied value in the entPhysicalAlias instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value.")


class _CeAssetTag_Type(SnmpAdminString):
    """Custom type ceAssetTag based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CeAssetTag_Type.__name__ = "SnmpAdminString"
_CeAssetTag_Object = MibTableColumn
ceAssetTag = _CeAssetTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 13),
    _CeAssetTag_Type()
)
ceAssetTag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ceAssetTag.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetTag.setDescription("This object is a user-assigned asset tracking identifier for the physical entity as specified by a network manager, and provides non-volatile storage of this information. On the first instantiation of an physical entity, the value of ceasAssetID associated with that entity is set to the zero-length string. Not every physical component will have a asset tracking identifier, or even need one. Physical entities for which the associated value of the ceAssetIsFRU object is equal to 'false' (e.g., the repeater ports within a repeater module), do not need their own unique asset tracking identifier. An agent does not have to provide write access for such entities, and may instead return a zero-length string. If write access is implemented for an instance of ceasAssetID, and a value is written into the instance, the agent must retain the supplied value in the ceasAssetID instance associated with the same physical entity for as long as that entity remains instantiated. This includes instantiations across all re-initializations/reboots of the network management system, including those which result in a change of the physical entity's entPhysicalIndex value. If no asset tracking information is associated with the physical component, then this object will contain a zero- length string.")
_CeAssetIsFRU_Type = TruthValue
_CeAssetIsFRU_Object = MibTableColumn
ceAssetIsFRU = _CeAssetIsFRU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 1, 1, 1, 14),
    _CeAssetIsFRU_Type()
)
ceAssetIsFRU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceAssetIsFRU.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetIsFRU.setDescription("This object indicates whether or not this physical entity is considered a 'field replaceable unit' by the vendor. If this object contains the value 'true' then the corresponding entPhysicalEntry identifies a field replaceable unit. For all entPhysicalEntries which represent components that are permanently contained within a field replaceable unit, the value 'false' should be returned for this object.")
_CiscoEntityAssetMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoEntityAssetMIBNotificationsPrefix = _CiscoEntityAssetMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 2)
)
_CiscoEntityAssetMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoEntityAssetMIBNotifications = _CiscoEntityAssetMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 2, 0)
)
_CiscoEntityAssetMIBConformance_ObjectIdentity = ObjectIdentity
ciscoEntityAssetMIBConformance = _CiscoEntityAssetMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3)
)
_CiscoEntityAssetMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntityAssetMIBCompliances = _CiscoEntityAssetMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 1)
)
_CiscoEntityAssetMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntityAssetMIBGroups = _CiscoEntityAssetMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 2)
)

# Managed Objects groups

ceAssetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 2, 1)
)
ceAssetGroup.setObjects(
      *(("CISCO-ENTITY-ASSET-MIB", "ceAssetOEMString"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetSerialNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetOrderablePartNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetHardwareRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetMfgAssyNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetMfgAssyRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetFirmwareID"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetFirmwareRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetSoftwareID"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetSoftwareRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetCLEI"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetAlias"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetTag"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetIsFRU"))
)
if mibBuilder.loadTexts:
    ceAssetGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetGroup.setDescription("The collection of objects which are used to describe and monitor asset-related data of ENTITY-MIB entPhysicalTable items.")

ceAssetGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 2, 2)
)
ceAssetGroupRev1.setObjects(
      *(("CISCO-ENTITY-ASSET-MIB", "ceAssetOEMString"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetMfgAssyNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetMfgAssyRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetFirmwareID"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetSoftwareID"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetCLEI"))
)
if mibBuilder.loadTexts:
    ceAssetGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetGroupRev1.setDescription("The collection of objects which are used to describe and monitor asset-related extension data of ENTITY-MIB (RFC 2737) entPhysicalTable items.")

ceAssetEntityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 2, 3)
)
ceAssetEntityGroup.setObjects(
      *(("CISCO-ENTITY-ASSET-MIB", "ceAssetOrderablePartNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetSerialNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetHardwareRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetFirmwareRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetSoftwareRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetAlias"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetTag"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetIsFRU"))
)
if mibBuilder.loadTexts:
    ceAssetEntityGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ceAssetEntityGroup.setDescription("The collection of objects which are duplicated from the objects in the entPhysicalTable of ENTITY-MIB (RFC 2737).")

ceAssetGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 2, 4)
)
ceAssetGroupRev2.setObjects(
      *(("CISCO-ENTITY-ASSET-MIB", "ceAssetMfgAssyNumber"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetMfgAssyRevision"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetCLEI"))
)
if mibBuilder.loadTexts:
    ceAssetGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ceAssetGroupRev2.setDescription("The collection of objects which are used to describe and monitor asset-related extension data of ENTITY-MIB (RFC 2737) entPhysicalTable items.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoEntityAssetMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 1, 1)
)
ciscoEntityAssetMIBCompliance.setObjects(
    ("CISCO-ENTITY-ASSET-MIB", "ceAssetGroup")
)
if mibBuilder.loadTexts:
    ciscoEntityAssetMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityAssetMIBCompliance.setDescription("An ENTITY-MIB implementation that lists entities with asset information in its entPhysicalTable must implement this group.")

ciscoEntityAssetMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 1, 2)
)
ciscoEntityAssetMIBComplianceRev1.setObjects(
      *(("CISCO-ENTITY-ASSET-MIB", "ceAssetGroupRev1"),
        ("CISCO-ENTITY-ASSET-MIB", "ceAssetEntityGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntityAssetMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoEntityAssetMIBComplianceRev1.setDescription("An ENTITY-MIB implementation that lists entities with asset information in its entPhysicalTable must implement this group.")

ciscoEntityAssetMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 92, 3, 1, 3)
)
ciscoEntityAssetMIBComplianceRev2.setObjects(
    ("CISCO-ENTITY-ASSET-MIB", "ceAssetGroupRev2")
)
if mibBuilder.loadTexts:
    ciscoEntityAssetMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntityAssetMIBComplianceRev2.setDescription("An ENTITY-MIB implementation that lists entities with asset information in its entPhysicalTable must implement this group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-ASSET-MIB",
    **{"ciscoEntityAssetMIB": ciscoEntityAssetMIB,
       "ciscoEntityAssetMIBObjects": ciscoEntityAssetMIBObjects,
       "ceAssetTable": ceAssetTable,
       "ceAssetEntry": ceAssetEntry,
       "ceAssetOEMString": ceAssetOEMString,
       "ceAssetSerialNumber": ceAssetSerialNumber,
       "ceAssetOrderablePartNumber": ceAssetOrderablePartNumber,
       "ceAssetHardwareRevision": ceAssetHardwareRevision,
       "ceAssetMfgAssyNumber": ceAssetMfgAssyNumber,
       "ceAssetMfgAssyRevision": ceAssetMfgAssyRevision,
       "ceAssetFirmwareID": ceAssetFirmwareID,
       "ceAssetFirmwareRevision": ceAssetFirmwareRevision,
       "ceAssetSoftwareID": ceAssetSoftwareID,
       "ceAssetSoftwareRevision": ceAssetSoftwareRevision,
       "ceAssetCLEI": ceAssetCLEI,
       "ceAssetAlias": ceAssetAlias,
       "ceAssetTag": ceAssetTag,
       "ceAssetIsFRU": ceAssetIsFRU,
       "ciscoEntityAssetMIBNotificationsPrefix": ciscoEntityAssetMIBNotificationsPrefix,
       "ciscoEntityAssetMIBNotifications": ciscoEntityAssetMIBNotifications,
       "ciscoEntityAssetMIBConformance": ciscoEntityAssetMIBConformance,
       "ciscoEntityAssetMIBCompliances": ciscoEntityAssetMIBCompliances,
       "ciscoEntityAssetMIBCompliance": ciscoEntityAssetMIBCompliance,
       "ciscoEntityAssetMIBComplianceRev1": ciscoEntityAssetMIBComplianceRev1,
       "ciscoEntityAssetMIBComplianceRev2": ciscoEntityAssetMIBComplianceRev2,
       "ciscoEntityAssetMIBGroups": ciscoEntityAssetMIBGroups,
       "ceAssetGroup": ceAssetGroup,
       "ceAssetGroupRev1": ceAssetGroupRev1,
       "ceAssetEntityGroup": ceAssetEntityGroup,
       "ceAssetGroupRev2": ceAssetGroupRev2}
)
