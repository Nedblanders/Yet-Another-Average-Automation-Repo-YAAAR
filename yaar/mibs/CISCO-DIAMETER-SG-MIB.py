# SNMP MIB module (CISCO-DIAMETER-SG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DIAMETER-SG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:50 2026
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

ciscoDiameterSGMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132)
)
if mibBuilder.loadTexts:
    ciscoDiameterSGMIB.setRevisions(
        ("2006-09-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDiameterSGMIB.setLastUpdated("200609060000Z")
if mibBuilder.loadTexts:
    ciscoDiameterSGMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDiameterSGMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoDiameterSGMIB.setDescription("The MIB module for Cisco's Diameter Server Group Entities. This MIB describes the SNMP MIB objects that are supported in order to provide the ability to fetch/configure the Diameter Server Groups.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDiameterSGMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDiameterSGMIBNotifs = _CiscoDiameterSGMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 0)
)
_CiscoDiameterSGMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDiameterSGMIBObjects = _CiscoDiameterSGMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1)
)
_CdsgHostCfgs_ObjectIdentity = ObjectIdentity
cdsgHostCfgs = _CdsgHostCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1)
)
_CdsgServerGroupTable_Object = MibTable
cdsgServerGroupTable = _CdsgServerGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdsgServerGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerGroupTable.setDescription("The table listing the Diameter server group information. Entries are added to this table via cdsgServerGroupRowStatus in accordance with the RowStatus convention.")
_CdsgServerGroupEntry_Object = MibTableRow
cdsgServerGroupEntry = _CdsgServerGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 1, 1)
)
cdsgServerGroupEntry.setIndexNames(
    (0, "CISCO-DIAMETER-SG-MIB", "cdsgServerGroupIndex"),
)
if mibBuilder.loadTexts:
    cdsgServerGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerGroupEntry.setDescription("A row entry representing a Diameter server group entry.")


class _CdsgServerGroupIndex_Type(Unsigned32):
    """Custom type cdsgServerGroupIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdsgServerGroupIndex_Type.__name__ = "Unsigned32"
_CdsgServerGroupIndex_Object = MibTableColumn
cdsgServerGroupIndex = _CdsgServerGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 1, 1, 1),
    _CdsgServerGroupIndex_Type()
)
cdsgServerGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsgServerGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerGroupIndex.setDescription("A number uniquely identifying each Diameter Server Group. An index that uniquely represents a Server Group. This index is assigned arbitrarily by the SNMP engine and is not saved over reloads.")
_CdsgServerGroupName_Type = SnmpAdminString
_CdsgServerGroupName_Object = MibTableColumn
cdsgServerGroupName = _CdsgServerGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 1, 1, 2),
    _CdsgServerGroupName_Type()
)
cdsgServerGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsgServerGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerGroupName.setDescription("The Server Group Name. It has to be unique and not an empty string.")


class _CdsgServerGroupStorageType_Type(StorageType):
    """Custom type cdsgServerGroupStorageType based on StorageType"""
    defaultValue = 3


_CdsgServerGroupStorageType_Type.__name__ = "StorageType"
_CdsgServerGroupStorageType_Object = MibTableColumn
cdsgServerGroupStorageType = _CdsgServerGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 1, 1, 3),
    _CdsgServerGroupStorageType_Type()
)
cdsgServerGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsgServerGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerGroupStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdsgServerGroupStorageType.setDescription("The storage type for this conceptual row. An agent implementing the table must allow adding cdsgServerGroupName into the table. None of the columnar objects is writable when the conceptual row is permanent.")
_CdsgServerGroupRowStatus_Type = RowStatus
_CdsgServerGroupRowStatus_Object = MibTableColumn
cdsgServerGroupRowStatus = _CdsgServerGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 1, 1, 4),
    _CdsgServerGroupRowStatus_Type()
)
cdsgServerGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsgServerGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerGroupRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdsgServerGroupRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdsgServerGroupName has been set. cdsgServerGroupName may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdsgServerGroupRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdsgServerGroupRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdsgServerGroupRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes). Upon reload, cdsgServerGroupIndex values may be changed.")
_CdsgServerTable_Object = MibTable
cdsgServerTable = _CdsgServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdsgServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerTable.setDescription("The table listing information regarding the server which are part of the Diameter server groups. Entries are added to this table via cdsgServerRowStatus in accordance with the RowStatus convention. ")
_CdsgServerEntry_Object = MibTableRow
cdsgServerEntry = _CdsgServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 2, 1)
)
cdsgServerEntry.setIndexNames(
    (0, "CISCO-DIAMETER-SG-MIB", "cdsgServerGroupIndex"),
    (0, "CISCO-DIAMETER-SG-MIB", "cdsgServerIndex"),
)
if mibBuilder.loadTexts:
    cdsgServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerEntry.setDescription("A row entry representing a Diameter server group.")


class _CdsgServerIndex_Type(Unsigned32):
    """Custom type cdsgServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdsgServerIndex_Type.__name__ = "Unsigned32"
_CdsgServerIndex_Object = MibTableColumn
cdsgServerIndex = _CdsgServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 2, 1, 1),
    _CdsgServerIndex_Type()
)
cdsgServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdsgServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerIndex.setDescription("A number uniquely identifying each Diameter Server. An index that uniquely represents a Server within a Server Group. This index is assigned arbitrarily by the SNMP engine and is not saved over reloads.")
_CdsgServerName_Type = SnmpAdminString
_CdsgServerName_Object = MibTableColumn
cdsgServerName = _CdsgServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 2, 1, 2),
    _CdsgServerName_Type()
)
cdsgServerName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsgServerName.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerName.setDescription("The Server Name. It has to be unique and not an empty string.")


class _CdsgServerStorageType_Type(StorageType):
    """Custom type cdsgServerStorageType based on StorageType"""
    defaultValue = 3


_CdsgServerStorageType_Type.__name__ = "StorageType"
_CdsgServerStorageType_Object = MibTableColumn
cdsgServerStorageType = _CdsgServerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 2, 1, 3),
    _CdsgServerStorageType_Type()
)
cdsgServerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsgServerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdsgServerStorageType.setDescription("The storage type for this conceptual row. An agent implementing the table must allow adding cdsgServerName into the table. None of the columnar objects is writable when the conceptual row is permanent.")
_CdsgServerRowStatus_Type = RowStatus
_CdsgServerRowStatus_Object = MibTableColumn
cdsgServerRowStatus = _CdsgServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 1, 1, 2, 1, 4),
    _CdsgServerRowStatus_Type()
)
cdsgServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdsgServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdsgServerRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). This table is an extended table to the cdsgServerGroupTable and so an entry here must have a corresponding parent entry in the cdsgServerGroupTable as well. This would map all such entries with the same cdsgServerEntry under one single cdsgServerGroupEntry i.e these servers are under the server group represented by the cdsgServerGroupEntry. Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdsgServerRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdsgServerName has been set. cdsgServerName may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdsgServerRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdsgServerRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdsgServerRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes). Upon reload, cdsgServerIndex values may be changed.")
_CiscoDiameterSGMIBConform_ObjectIdentity = ObjectIdentity
ciscoDiameterSGMIBConform = _CiscoDiameterSGMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 2)
)
_CiscoDiameterSGMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDiameterSGMIBCompliances = _CiscoDiameterSGMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 2, 1)
)
_CiscoDiameterSGMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDiameterSGMIBGroups = _CiscoDiameterSGMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 2, 2)
)

# Managed Objects groups

ciscoDiameterSGHostCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 2, 2, 1)
)
ciscoDiameterSGHostCfgGroup.setObjects(
      *(("CISCO-DIAMETER-SG-MIB", "cdsgServerGroupName"),
        ("CISCO-DIAMETER-SG-MIB", "cdsgServerGroupRowStatus"),
        ("CISCO-DIAMETER-SG-MIB", "cdsgServerGroupStorageType"),
        ("CISCO-DIAMETER-SG-MIB", "cdsgServerName"),
        ("CISCO-DIAMETER-SG-MIB", "cdsgServerRowStatus"),
        ("CISCO-DIAMETER-SG-MIB", "cdsgServerStorageType"))
)
if mibBuilder.loadTexts:
    ciscoDiameterSGHostCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterSGHostCfgGroup.setDescription("A collection of objects providing configuration common to the server.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDiameterSGMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 132, 2, 1, 1)
)
ciscoDiameterSGMIBCompliance.setObjects(
    ("CISCO-DIAMETER-SG-MIB", "ciscoDiameterSGHostCfgGroup")
)
if mibBuilder.loadTexts:
    ciscoDiameterSGMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiameterSGMIBCompliance.setDescription("The compliance statement for Diameter Server Group entities.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DIAMETER-SG-MIB",
    **{"ciscoDiameterSGMIB": ciscoDiameterSGMIB,
       "ciscoDiameterSGMIBNotifs": ciscoDiameterSGMIBNotifs,
       "ciscoDiameterSGMIBObjects": ciscoDiameterSGMIBObjects,
       "cdsgHostCfgs": cdsgHostCfgs,
       "cdsgServerGroupTable": cdsgServerGroupTable,
       "cdsgServerGroupEntry": cdsgServerGroupEntry,
       "cdsgServerGroupIndex": cdsgServerGroupIndex,
       "cdsgServerGroupName": cdsgServerGroupName,
       "cdsgServerGroupStorageType": cdsgServerGroupStorageType,
       "cdsgServerGroupRowStatus": cdsgServerGroupRowStatus,
       "cdsgServerTable": cdsgServerTable,
       "cdsgServerEntry": cdsgServerEntry,
       "cdsgServerIndex": cdsgServerIndex,
       "cdsgServerName": cdsgServerName,
       "cdsgServerStorageType": cdsgServerStorageType,
       "cdsgServerRowStatus": cdsgServerRowStatus,
       "ciscoDiameterSGMIBConform": ciscoDiameterSGMIBConform,
       "ciscoDiameterSGMIBCompliances": ciscoDiameterSGMIBCompliances,
       "ciscoDiameterSGMIBCompliance": ciscoDiameterSGMIBCompliance,
       "ciscoDiameterSGMIBGroups": ciscoDiameterSGMIBGroups,
       "ciscoDiameterSGHostCfgGroup": ciscoDiameterSGHostCfgGroup}
)
