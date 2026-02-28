# SNMP MIB module (CISCO-FABRICPATH-TOPOLOGY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FABRICPATH-TOPOLOGY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:38 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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

ciscoFabricPathTopologyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 801)
)
if mibBuilder.loadTexts:
    ciscoFabricPathTopologyMIB.setRevisions(
        ("2013-03-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFabricPathTopologyMIB.setLastUpdated("201303110000Z")
if mibBuilder.loadTexts:
    ciscoFabricPathTopologyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFabricPathTopologyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoFabricPathTopologyMIB.setDescription("This MIB module defines managed objects that facilitate the management of Cisco's FabricPath Topology technology.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoFabricPathTopologyMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFabricPathTopologyMIBNotifs = _CiscoFabricPathTopologyMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 0)
)
_CiscoFabricPathTopologyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFabricPathTopologyMIBObjects = _CiscoFabricPathTopologyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1)
)
_CfptTopologyTable_Object = MibTable
cfptTopologyTable = _CfptTopologyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1)
)
if mibBuilder.loadTexts:
    cfptTopologyTable.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTable.setDescription("A table containing a list of FabricPath topology information.")
_CfptTopologyEntry_Object = MibTableRow
cfptTopologyEntry = _CfptTopologyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1)
)
cfptTopologyEntry.setIndexNames(
    (0, "CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIndex"),
)
if mibBuilder.loadTexts:
    cfptTopologyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyEntry.setDescription("An entry containing management information of a particular FabricPath topology. An entry is created for each FabricPath topology that is managed by the system.")
_CfptTopologyIndex_Type = Unsigned32
_CfptTopologyIndex_Object = MibTableColumn
cfptTopologyIndex = _CfptTopologyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 1),
    _CfptTopologyIndex_Type()
)
cfptTopologyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfptTopologyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIndex.setDescription("An identifier that uniquely identifies a FabricPath topology.")
_CfptTopologyDescr_Type = SnmpAdminString
_CfptTopologyDescr_Object = MibTableColumn
cfptTopologyDescr = _CfptTopologyDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 2),
    _CfptTopologyDescr_Type()
)
cfptTopologyDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyDescr.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyDescr.setDescription("This object specifies the description of the FabricPath topology.")


class _CfptTopologyState_Type(Integer32):
    """Custom type cfptTopologyState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("down", 3))
    )


_CfptTopologyState_Type.__name__ = "Integer32"
_CfptTopologyState_Object = MibTableColumn
cfptTopologyState = _CfptTopologyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 3),
    _CfptTopologyState_Type()
)
cfptTopologyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyState.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyState.setDescription("This object indicates the state of the FabricPath topology. other - none of the followings up - topology is up down - topology is down")
_CfptTopologyStateChangeReason_Type = SnmpAdminString
_CfptTopologyStateChangeReason_Object = MibTableColumn
cfptTopologyStateChangeReason = _CfptTopologyStateChangeReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 4),
    _CfptTopologyStateChangeReason_Type()
)
cfptTopologyStateChangeReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyStateChangeReason.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyStateChangeReason.setDescription("This object indicates the reason of the current topology state that cfptTopologyState provides.")
_CfptTopologyVlansFirst2K_Type = Cisco2KVlanList
_CfptTopologyVlansFirst2K_Object = MibTableColumn
cfptTopologyVlansFirst2K = _CfptTopologyVlansFirst2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 5),
    _CfptTopologyVlansFirst2K_Type()
)
cfptTopologyVlansFirst2K.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyVlansFirst2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyVlansFirst2K.setDescription("A string of octets containing one bit per VLAN for VLANs 0 to 2047 that are configured for this FabricPath topology entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is configured in this FabricPath topology. If the bit is set to '0', then the VLAN is not configured in this FabricPath topology.")
_CfptTopologyVlansSecond2K_Type = Cisco2KVlanList
_CfptTopologyVlansSecond2K_Object = MibTableColumn
cfptTopologyVlansSecond2K = _CfptTopologyVlansSecond2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 6),
    _CfptTopologyVlansSecond2K_Type()
)
cfptTopologyVlansSecond2K.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyVlansSecond2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyVlansSecond2K.setDescription("A string of octets containing one bit per VLAN for VLANs 2048 to 4095 that are configured for this FabricPath topology entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is configured in this FabricPath topology. If the bit is set to '0', then the VLAN is not configured in this FabricPath topology.")
_CfptTopologyActiveVlansFirst2K_Type = Cisco2KVlanList
_CfptTopologyActiveVlansFirst2K_Object = MibTableColumn
cfptTopologyActiveVlansFirst2K = _CfptTopologyActiveVlansFirst2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 7),
    _CfptTopologyActiveVlansFirst2K_Type()
)
cfptTopologyActiveVlansFirst2K.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyActiveVlansFirst2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyActiveVlansFirst2K.setDescription("A string of octets containing one bit per VLAN for VLANs 0 to 2047 that are active in this FabricPath topology entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is active in this FabricPath topology. If the bit is set to '0', then the VLAN is not configured in this FabricPath topology.")
_CfptTopologyActiveVlansSecond2K_Type = Cisco2KVlanList
_CfptTopologyActiveVlansSecond2K_Object = MibTableColumn
cfptTopologyActiveVlansSecond2K = _CfptTopologyActiveVlansSecond2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 8),
    _CfptTopologyActiveVlansSecond2K_Type()
)
cfptTopologyActiveVlansSecond2K.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyActiveVlansSecond2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyActiveVlansSecond2K.setDescription("A string of octets containing one bit per VLAN for VLANs 2048 to 4095 that are active in this FabricPath topology entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is active in this FabricPath topology. If the bit is set to '0', then the VLAN is not active in this FabricPath topology.")


class _CfptTopologyStorageType_Type(StorageType):
    """Custom type cfptTopologyStorageType based on StorageType"""
    defaultValue = 2


_CfptTopologyStorageType_Type.__name__ = "StorageType"
_CfptTopologyStorageType_Object = MibTableColumn
cfptTopologyStorageType = _CfptTopologyStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 9),
    _CfptTopologyStorageType_Type()
)
cfptTopologyStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyStorageType.setDescription("This object specifies the storage type for this conceptual row.")
_CfptTopologyRowStatus_Type = RowStatus
_CfptTopologyRowStatus_Object = MibTableColumn
cfptTopologyRowStatus = _CfptTopologyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 1, 1, 10),
    _CfptTopologyRowStatus_Type()
)
cfptTopologyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyRowStatus.setDescription("The status of this conceptual row entry. This object is used to manage creation and deletion of rows in this table. When this object value is 'active', other writable objects in the same row may be modified.")
_CfptTopologyIfTable_Object = MibTable
cfptTopologyIfTable = _CfptTopologyIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 2)
)
if mibBuilder.loadTexts:
    cfptTopologyIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfTable.setDescription("A table containing a list of all FabricPath topology interfaces.")
_CfptTopologyIfEntry_Object = MibTableRow
cfptTopologyIfEntry = _CfptTopologyIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 2, 1)
)
cfptTopologyIfEntry.setIndexNames(
    (0, "CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfTopoIndex"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cfptTopologyIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfEntry.setDescription("An entry containing information of one interface in a FabricPath topology. An entry is created for a FabricPath capable interface that is a member of a particular FabricPath topology.")
_CfptTopologyIfTopoIndex_Type = Unsigned32
_CfptTopologyIfTopoIndex_Object = MibTableColumn
cfptTopologyIfTopoIndex = _CfptTopologyIfTopoIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 2, 1, 1),
    _CfptTopologyIfTopoIndex_Type()
)
cfptTopologyIfTopoIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfptTopologyIfTopoIndex.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfTopoIndex.setDescription("An identifier that uniquely identifies a FabricPath topology interface.")


class _CfptTopologyIfState_Type(Integer32):
    """Custom type cfptTopologyIfState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("up", 2),
          ("down", 3))
    )


_CfptTopologyIfState_Type.__name__ = "Integer32"
_CfptTopologyIfState_Object = MibTableColumn
cfptTopologyIfState = _CfptTopologyIfState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 2, 1, 2),
    _CfptTopologyIfState_Type()
)
cfptTopologyIfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyIfState.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfState.setDescription("This object indicates the state of a given FabricPath topology interface. other - none of the followings up - interface is up down - interface is down")


class _CfptTopologyIfStorageType_Type(StorageType):
    """Custom type cfptTopologyIfStorageType based on StorageType"""
    defaultValue = 2


_CfptTopologyIfStorageType_Type.__name__ = "StorageType"
_CfptTopologyIfStorageType_Object = MibTableColumn
cfptTopologyIfStorageType = _CfptTopologyIfStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 2, 1, 3),
    _CfptTopologyIfStorageType_Type()
)
cfptTopologyIfStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyIfStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfStorageType.setDescription("The objects specifies the storage type for this conceptual row.")
_CfptTopologyIfRowStatus_Type = RowStatus
_CfptTopologyIfRowStatus_Object = MibTableColumn
cfptTopologyIfRowStatus = _CfptTopologyIfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 2, 1, 4),
    _CfptTopologyIfRowStatus_Type()
)
cfptTopologyIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cfptTopologyIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfRowStatus.setDescription("The status of this conceptual row entry. This object is used to manage creation and deletion of rows in this table.")
_CfptTopologyIfVlanTable_Object = MibTable
cfptTopologyIfVlanTable = _CfptTopologyIfVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 3)
)
if mibBuilder.loadTexts:
    cfptTopologyIfVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfVlanTable.setDescription("A table containing a list of FabricPath interfaces and their VLAN information.")
_CfptTopologyIfVlanEntry_Object = MibTableRow
cfptTopologyIfVlanEntry = _CfptTopologyIfVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 3, 1)
)
cfptTopologyIfVlanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cfptTopologyIfVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfVlanEntry.setDescription("An entry containing VLAN information for each FabricPath interface. An entry is created for each FabricPath topology interface.")
_CfptTopologyIfVlansFirst2K_Type = Cisco2KVlanList
_CfptTopologyIfVlansFirst2K_Object = MibTableColumn
cfptTopologyIfVlansFirst2K = _CfptTopologyIfVlansFirst2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 3, 1, 1),
    _CfptTopologyIfVlansFirst2K_Type()
)
cfptTopologyIfVlansFirst2K.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyIfVlansFirst2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfVlansFirst2K.setDescription("A string of octets containing one bit per VLAN for VLANs 0 through 2047 that are configured for the FabricPath interface specified by ifIndex in this entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is configured for the interface, it is not otherwise.")
_CfptTopologyIfVlansSecond2K_Type = Cisco2KVlanList
_CfptTopologyIfVlansSecond2K_Object = MibTableColumn
cfptTopologyIfVlansSecond2K = _CfptTopologyIfVlansSecond2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 3, 1, 2),
    _CfptTopologyIfVlansSecond2K_Type()
)
cfptTopologyIfVlansSecond2K.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyIfVlansSecond2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfVlansSecond2K.setDescription("A string of octets containing one bit per VLAN for VLANs 2048 through 4095 that are configured for the FabricPath interface specified by ifIndex in this entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is configured for the interface, it is not otherwise.")
_CfptTopologyIfActiveVlansFirst2K_Type = Cisco2KVlanList
_CfptTopologyIfActiveVlansFirst2K_Object = MibTableColumn
cfptTopologyIfActiveVlansFirst2K = _CfptTopologyIfActiveVlansFirst2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 3, 1, 3),
    _CfptTopologyIfActiveVlansFirst2K_Type()
)
cfptTopologyIfActiveVlansFirst2K.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyIfActiveVlansFirst2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfActiveVlansFirst2K.setDescription("A string of octets containing one bit per VLAN for VLANs 0 through 2047 that are operational on the FabricPath interface specified by ifIndex in this entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is active on the interface, it is not otherwise.")
_CfptTopologyIfActiveVlansSecond2K_Type = Cisco2KVlanList
_CfptTopologyIfActiveVlansSecond2K_Object = MibTableColumn
cfptTopologyIfActiveVlansSecond2K = _CfptTopologyIfActiveVlansSecond2K_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 3, 1, 4),
    _CfptTopologyIfActiveVlansSecond2K_Type()
)
cfptTopologyIfActiveVlansSecond2K.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyIfActiveVlansSecond2K.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfActiveVlansSecond2K.setDescription("A string of octets containing one bit per VLAN for VLANs 2048 through 4095 that are operational on the FabricPath interface specified by ifIndex in this entry. If the bit corresponding to a VLAN is set to '1', then the VLAN is active on the interface, it is not otherwise.")
_CfptTopologyTreeTable_Object = MibTable
cfptTopologyTreeTable = _CfptTopologyTreeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 4)
)
if mibBuilder.loadTexts:
    cfptTopologyTreeTable.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeTable.setDescription("A table containing a list of forwarding tree information of the FabricPath topologies.")
_CfptTopologyTreeEntry_Object = MibTableRow
cfptTopologyTreeEntry = _CfptTopologyTreeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 4, 1)
)
cfptTopologyTreeEntry.setIndexNames(
    (0, "CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIndex"),
    (0, "CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyTreeId"),
)
if mibBuilder.loadTexts:
    cfptTopologyTreeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeEntry.setDescription("An entry containing one forwarding tree information in a particular FabricPath topology.")
_CfptTopologyTreeId_Type = Unsigned32
_CfptTopologyTreeId_Object = MibTableColumn
cfptTopologyTreeId = _CfptTopologyTreeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 4, 1, 1),
    _CfptTopologyTreeId_Type()
)
cfptTopologyTreeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cfptTopologyTreeId.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeId.setDescription("An index number that uniquely identifies forwarding tree of a particular FabricPath topology.")
_CfptTopologyTreeFtag_Type = Unsigned32
_CfptTopologyTreeFtag_Object = MibTableColumn
cfptTopologyTreeFtag = _CfptTopologyTreeFtag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 4, 1, 2),
    _CfptTopologyTreeFtag_Type()
)
cfptTopologyTreeFtag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyTreeFtag.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeFtag.setDescription("This object indicates the tree's forwarding tag.")


class _CfptTopologyTreeState_Type(Integer32):
    """Custom type cfptTopologyTreeState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("active", 2),
          ("inactive", 3))
    )


_CfptTopologyTreeState_Type.__name__ = "Integer32"
_CfptTopologyTreeState_Object = MibTableColumn
cfptTopologyTreeState = _CfptTopologyTreeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 4, 1, 3),
    _CfptTopologyTreeState_Type()
)
cfptTopologyTreeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyTreeState.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeState.setDescription("This object indicates the state of the tree. other - none of the followings active - the tree is active inactive - the tree is inactive.")


class _CfptTopologyTreeType_Type(Integer32):
    """Custom type cfptTopologyTreeType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("mixed", 2),
          ("multicast", 3))
    )


_CfptTopologyTreeType_Type.__name__ = "Integer32"
_CfptTopologyTreeType_Object = MibTableColumn
cfptTopologyTreeType = _CfptTopologyTreeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 1, 4, 1, 4),
    _CfptTopologyTreeType_Type()
)
cfptTopologyTreeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfptTopologyTreeType.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeType.setDescription("This object indicates the type of the tree. other - none of the followings mixed - unknown unicast, broadcast and multicast tree multicast - multicast tree")
_CiscoFabricPathTopologyMIBConformance_ObjectIdentity = ObjectIdentity
ciscoFabricPathTopologyMIBConformance = _CiscoFabricPathTopologyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2)
)
_CfptFabricPathTopologyMIBCompliances_ObjectIdentity = ObjectIdentity
cfptFabricPathTopologyMIBCompliances = _CfptFabricPathTopologyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 1)
)
_CfptFabricPathTopologyMIBGroups_ObjectIdentity = ObjectIdentity
cfptFabricPathTopologyMIBGroups = _CfptFabricPathTopologyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 2)
)

# Managed Objects groups

cfptTopologyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 2, 1)
)
cfptTopologyGroup.setObjects(
      *(("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyDescr"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyState"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyStateChangeReason"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyVlansFirst2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyVlansSecond2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyActiveVlansFirst2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyActiveVlansSecond2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyStorageType"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyRowStatus"))
)
if mibBuilder.loadTexts:
    cfptTopologyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyGroup.setDescription("A collection of objects providing FabricPath topology information.")

cfptTopologyIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 2, 2)
)
cfptTopologyIfGroup.setObjects(
      *(("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfState"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfStorageType"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfRowStatus"))
)
if mibBuilder.loadTexts:
    cfptTopologyIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfGroup.setDescription("A collection of objects providing per interface FabricPath topology information.")

cfptTopologyIfVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 2, 3)
)
cfptTopologyIfVlanGroup.setObjects(
      *(("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfVlansFirst2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfVlansSecond2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfActiveVlansFirst2K"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfActiveVlansSecond2K"))
)
if mibBuilder.loadTexts:
    cfptTopologyIfVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyIfVlanGroup.setDescription("A collection of objects providing VLAN information for each FabricPath interface.")

cfptTopologyTreeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 2, 4)
)
cfptTopologyTreeGroup.setObjects(
      *(("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyTreeFtag"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyTreeState"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyTreeType"))
)
if mibBuilder.loadTexts:
    cfptTopologyTreeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cfptTopologyTreeGroup.setDescription("A collection of objects providing FabricPath topology forwarding tree information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cfptFabricPathTopologyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 801, 2, 1, 1)
)
cfptFabricPathTopologyMIBCompliance.setObjects(
      *(("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyGroup"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfGroup"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyIfVlanGroup"),
        ("CISCO-FABRICPATH-TOPOLOGY-MIB", "cfptTopologyTreeGroup"))
)
if mibBuilder.loadTexts:
    cfptFabricPathTopologyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cfptFabricPathTopologyMIBCompliance.setDescription("Describes the requirements for conformance to the CISCO-FABRICPATH-TOPOLOGY-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FABRICPATH-TOPOLOGY-MIB",
    **{"ciscoFabricPathTopologyMIB": ciscoFabricPathTopologyMIB,
       "ciscoFabricPathTopologyMIBNotifs": ciscoFabricPathTopologyMIBNotifs,
       "ciscoFabricPathTopologyMIBObjects": ciscoFabricPathTopologyMIBObjects,
       "cfptTopologyTable": cfptTopologyTable,
       "cfptTopologyEntry": cfptTopologyEntry,
       "cfptTopologyIndex": cfptTopologyIndex,
       "cfptTopologyDescr": cfptTopologyDescr,
       "cfptTopologyState": cfptTopologyState,
       "cfptTopologyStateChangeReason": cfptTopologyStateChangeReason,
       "cfptTopologyVlansFirst2K": cfptTopologyVlansFirst2K,
       "cfptTopologyVlansSecond2K": cfptTopologyVlansSecond2K,
       "cfptTopologyActiveVlansFirst2K": cfptTopologyActiveVlansFirst2K,
       "cfptTopologyActiveVlansSecond2K": cfptTopologyActiveVlansSecond2K,
       "cfptTopologyStorageType": cfptTopologyStorageType,
       "cfptTopologyRowStatus": cfptTopologyRowStatus,
       "cfptTopologyIfTable": cfptTopologyIfTable,
       "cfptTopologyIfEntry": cfptTopologyIfEntry,
       "cfptTopologyIfTopoIndex": cfptTopologyIfTopoIndex,
       "cfptTopologyIfState": cfptTopologyIfState,
       "cfptTopologyIfStorageType": cfptTopologyIfStorageType,
       "cfptTopologyIfRowStatus": cfptTopologyIfRowStatus,
       "cfptTopologyIfVlanTable": cfptTopologyIfVlanTable,
       "cfptTopologyIfVlanEntry": cfptTopologyIfVlanEntry,
       "cfptTopologyIfVlansFirst2K": cfptTopologyIfVlansFirst2K,
       "cfptTopologyIfVlansSecond2K": cfptTopologyIfVlansSecond2K,
       "cfptTopologyIfActiveVlansFirst2K": cfptTopologyIfActiveVlansFirst2K,
       "cfptTopologyIfActiveVlansSecond2K": cfptTopologyIfActiveVlansSecond2K,
       "cfptTopologyTreeTable": cfptTopologyTreeTable,
       "cfptTopologyTreeEntry": cfptTopologyTreeEntry,
       "cfptTopologyTreeId": cfptTopologyTreeId,
       "cfptTopologyTreeFtag": cfptTopologyTreeFtag,
       "cfptTopologyTreeState": cfptTopologyTreeState,
       "cfptTopologyTreeType": cfptTopologyTreeType,
       "ciscoFabricPathTopologyMIBConformance": ciscoFabricPathTopologyMIBConformance,
       "cfptFabricPathTopologyMIBCompliances": cfptFabricPathTopologyMIBCompliances,
       "cfptFabricPathTopologyMIBCompliance": cfptFabricPathTopologyMIBCompliance,
       "cfptFabricPathTopologyMIBGroups": cfptFabricPathTopologyMIBGroups,
       "cfptTopologyGroup": cfptTopologyGroup,
       "cfptTopologyIfGroup": cfptTopologyIfGroup,
       "cfptTopologyIfVlanGroup": cfptTopologyIfVlanGroup,
       "cfptTopologyTreeGroup": cfptTopologyTreeGroup}
)
