# SNMP MIB module (CISCO-VLAN-GROUP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VLAN-GROUP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:11 2026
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

(Cisco2KVlanList,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "Cisco2KVlanList")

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
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVlanGroupMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 709)
)
if mibBuilder.loadTexts:
    ciscoVlanGroupMIB.setRevisions(
        ("2011-03-22 00:00",
         "2009-11-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVlanGroupMIB.setLastUpdated("201103220000Z")
if mibBuilder.loadTexts:
    ciscoVlanGroupMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVlanGroupMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVlanGroupMIB.setDescription("MIB module for monitoring and configuring VLAN Group Mapping information.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVlanGroupMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoVlanGroupMIBNotifs = _CiscoVlanGroupMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 0)
)
_CiscoVlanGroupMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVlanGroupMIBObjects = _CiscoVlanGroupMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1)
)
_CvgConfigTable_Object = MibTable
cvgConfigTable = _CvgConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1)
)
if mibBuilder.loadTexts:
    cvgConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigTable.setDescription("A list of VLAN groups configured in the system.")
_CvgConfigEntry_Object = MibTableRow
cvgConfigEntry = _CvgConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1, 1)
)
cvgConfigEntry.setIndexNames(
    (0, "CISCO-VLAN-GROUP-MIB", "cvgConfigGroupName"),
)
if mibBuilder.loadTexts:
    cvgConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigEntry.setDescription("An entry containing VLAN mapping configuration for a particular VLAN group. At least one VLAN must be associated with the group specified by cvgConfigGroupName when the entry is created.")


class _CvgConfigGroupName_Type(SnmpAdminString):
    """Custom type cvgConfigGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CvgConfigGroupName_Type.__name__ = "SnmpAdminString"
_CvgConfigGroupName_Object = MibTableColumn
cvgConfigGroupName = _CvgConfigGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1, 1, 1),
    _CvgConfigGroupName_Type()
)
cvgConfigGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvgConfigGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigGroupName.setDescription("The name of the VLAN group.")
_CvgConfigVlansFirst2K_Type = Cisco2KVlanList
_CvgConfigVlansFirst2K_Object = MibTableColumn
cvgConfigVlansFirst2K = _CvgConfigVlansFirst2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1, 1, 2),
    _CvgConfigVlansFirst2K_Type()
)
cvgConfigVlansFirst2K.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvgConfigVlansFirst2K.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigVlansFirst2K.setDescription("A string of octets containing one bit per VLAN for VLANs 0 to 2047.")
_CvgConfigVlansSecond2K_Type = Cisco2KVlanList
_CvgConfigVlansSecond2K_Object = MibTableColumn
cvgConfigVlansSecond2K = _CvgConfigVlansSecond2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1, 1, 3),
    _CvgConfigVlansSecond2K_Type()
)
cvgConfigVlansSecond2K.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvgConfigVlansSecond2K.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigVlansSecond2K.setDescription("A string of octets containing one bit per VLAN for VLANs 2048 to 4095.")


class _CvgConfigStorageType_Type(StorageType):
    """Custom type cvgConfigStorageType based on StorageType"""
    defaultValue = 2


_CvgConfigStorageType_Type.__name__ = "StorageType"
_CvgConfigStorageType_Object = MibTableColumn
cvgConfigStorageType = _CvgConfigStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1, 1, 4),
    _CvgConfigStorageType_Type()
)
cvgConfigStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvgConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigStorageType.setDescription("This object specifies the storage type for this conceptual row in ciscoVlanGroupTable.")
_CvgConfigRowStatus_Type = RowStatus
_CvgConfigRowStatus_Object = MibTableColumn
cvgConfigRowStatus = _CvgConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 1, 1, 5),
    _CvgConfigRowStatus_Type()
)
cvgConfigRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvgConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time.")
_CvgConfigTableSize_Type = Unsigned32
_CvgConfigTableSize_Object = MibScalar
cvgConfigTableSize = _CvgConfigTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 1, 2),
    _CvgConfigTableSize_Type()
)
cvgConfigTableSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvgConfigTableSize.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigTableSize.setDescription("Indicates the maximum number of entries that can be created in cvgConfigTable. A value of zero indicates no limit to the number of entries that can be created in cvgConfigTable.")
_CiscoVlanGroupMIBConform_ObjectIdentity = ObjectIdentity
ciscoVlanGroupMIBConform = _CiscoVlanGroupMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2)
)
_CiscoVlanGroupMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVlanGroupMIBCompliances = _CiscoVlanGroupMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2, 1)
)
_CiscoVlanGroupMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVlanGroupMIBGroups = _CiscoVlanGroupMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2, 2)
)

# Managed Objects groups

ciscoVlanGroupConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2, 2, 1)
)
ciscoVlanGroupConfigGroup.setObjects(
      *(("CISCO-VLAN-GROUP-MIB", "cvgConfigVlansFirst2K"),
        ("CISCO-VLAN-GROUP-MIB", "cvgConfigVlansSecond2K"),
        ("CISCO-VLAN-GROUP-MIB", "cvgConfigRowStatus"),
        ("CISCO-VLAN-GROUP-MIB", "cvgConfigStorageType"))
)
if mibBuilder.loadTexts:
    ciscoVlanGroupConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVlanGroupConfigGroup.setDescription("A collection of objects for VLAN Group configuration.")

cvgConfigTableSizeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2, 2, 2)
)
cvgConfigTableSizeGroup.setObjects(
    ("CISCO-VLAN-GROUP-MIB", "cvgConfigTableSize")
)
if mibBuilder.loadTexts:
    cvgConfigTableSizeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvgConfigTableSizeGroup.setDescription("A collection of objects which provides the limit information on the number of VLAN groups that can be created.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVlanGroupMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2, 1, 1)
)
ciscoVlanGroupMIBCompliance.setObjects(
    ("CISCO-VLAN-GROUP-MIB", "ciscoVlanGroupConfigGroup")
)
if mibBuilder.loadTexts:
    ciscoVlanGroupMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoVlanGroupMIBCompliance.setDescription("The compliance statement for entities which implement CISCO-VLAN-GROUP-MIB.")

ciscoVlanGroupMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 709, 2, 1, 2)
)
ciscoVlanGroupMIBCompliance2.setObjects(
      *(("CISCO-VLAN-GROUP-MIB", "ciscoVlanGroupConfigGroup"),
        ("CISCO-VLAN-GROUP-MIB", "cvgConfigTableSizeGroup"))
)
if mibBuilder.loadTexts:
    ciscoVlanGroupMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVlanGroupMIBCompliance2.setDescription("The compliance statement for entities which implement CISCO-VLAN-GROUP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VLAN-GROUP-MIB",
    **{"ciscoVlanGroupMIB": ciscoVlanGroupMIB,
       "ciscoVlanGroupMIBNotifs": ciscoVlanGroupMIBNotifs,
       "ciscoVlanGroupMIBObjects": ciscoVlanGroupMIBObjects,
       "cvgConfigTable": cvgConfigTable,
       "cvgConfigEntry": cvgConfigEntry,
       "cvgConfigGroupName": cvgConfigGroupName,
       "cvgConfigVlansFirst2K": cvgConfigVlansFirst2K,
       "cvgConfigVlansSecond2K": cvgConfigVlansSecond2K,
       "cvgConfigStorageType": cvgConfigStorageType,
       "cvgConfigRowStatus": cvgConfigRowStatus,
       "cvgConfigTableSize": cvgConfigTableSize,
       "ciscoVlanGroupMIBConform": ciscoVlanGroupMIBConform,
       "ciscoVlanGroupMIBCompliances": ciscoVlanGroupMIBCompliances,
       "ciscoVlanGroupMIBCompliance": ciscoVlanGroupMIBCompliance,
       "ciscoVlanGroupMIBCompliance2": ciscoVlanGroupMIBCompliance2,
       "ciscoVlanGroupMIBGroups": ciscoVlanGroupMIBGroups,
       "ciscoVlanGroupConfigGroup": ciscoVlanGroupConfigGroup,
       "cvgConfigTableSizeGroup": cvgConfigTableSizeGroup}
)
