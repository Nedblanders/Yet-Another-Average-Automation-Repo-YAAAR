# SNMP MIB module (CISCO-NPORT-VIRTUALIZATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NPORT-VIRTUALIZATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:56 2026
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

(InterfaceIndexList,) = mibBuilder.importSymbols(
    "CISCO-IF-EXTENSION-MIB",
    "InterfaceIndexList")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoNportVirtualizationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660)
)
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIB.setRevisions(
        ("2008-06-13 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIB.setLastUpdated("200806130000Z")
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIB.setDescription("The MIB module for the management of N_port Virtualization or NPV within the framework of Cisco's N_port virtualization (NPV) Architecture. N_Port virtualization reduces the number of Fibre Channel domain IDs in SANs. Switches operating in the NPV mode do not join a fabric; rather, they pass traffic between NPV core switch links and end-devices, which eliminates the domain IDs for these edge switches. Glossary of terms Used in this MIB: ---------------------------------- SAN - Storage Area Network VSAN - Virtual Storage Area Network, Similar to a VLAN. NPV - N Port Virtualization, a technique using which the number of domain IDs in fibre channel fabric can be reduced, leading to easier management. When operating in this mode, a fibre channel switch (typically, a fabric/blade switch) acts as a HBA with respect to the fibre channel fabric and as a switch with respect to the connected devices. NPV Device - A fibre channel switch working in NPV special mode. NPV Core Switch - A fibre channel edge switch connected to one or more NPV devices. Server - Host connected to the NPV device. Typically, a Blade Server connected to Blade switch in NPV mode in a Blade Chassis. Server Interface - Interface on the NPV Device that connects to end devices(hosts/disks). Also, known as F-port, as it operates in F port mode. External Interface - Interface on the NPV Device that connects to the NPV Core Switch. Also known as NP-port as it operates in NP port mode. Traffic Map - Traffic map is a way to restrict traffic flow from an interface to only a set of interfaces. In NPV device, traffic map can be used to present a server interface to the fibre channel fabric only through one of the valid external interfaces specified in the set of interfaces.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoNportVirtualizationMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNportVirtualizationMIBNotifs = _CiscoNportVirtualizationMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 0)
)
_CiscoNportVirtualizationMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNportVirtualizationMIBObjects = _CiscoNportVirtualizationMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1)
)
_CnpvConfiguration_ObjectIdentity = ObjectIdentity
cnpvConfiguration = _CnpvConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1)
)
_CnpvGlobal_ObjectIdentity = ObjectIdentity
cnpvGlobal = _CnpvGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 1)
)
_CnpvTrafficAutoLoadbalance_Type = TruthValue
_CnpvTrafficAutoLoadbalance_Object = MibScalar
cnpvTrafficAutoLoadbalance = _CnpvTrafficAutoLoadbalance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 1, 1),
    _CnpvTrafficAutoLoadbalance_Type()
)
cnpvTrafficAutoLoadbalance.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cnpvTrafficAutoLoadbalance.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficAutoLoadbalance.setDescription("This object enables/disables automatic rebalancing of the server to external interface assignments such that number of server interface assigned to the external interfaces are evenly distributed as much as possible. Redistribution of the server interfaces are done with the constraints of VSANs assigned to the interfaces and traffic maps specifying which external interface a server interface can take. When this feature is enabled or when an external interface comes up, then the switch reevaluates the current distribution and determines if a rebalancing is required. During the move of server interface from one external interface to another, there is a temporary traffic disruption for that server interface.")
_CnpvTrafficMap_ObjectIdentity = ObjectIdentity
cnpvTrafficMap = _CnpvTrafficMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2)
)
_CnpvTrafficMapTable_Object = MibTable
cnpvTrafficMapTable = _CnpvTrafficMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cnpvTrafficMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapTable.setDescription("A table containing information on the assignment of traffic map interfaces to an interface.")
_CnpvTrafficMapEntry_Object = MibTableRow
cnpvTrafficMapEntry = _CnpvTrafficMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1, 1)
)
cnpvTrafficMapEntry.setIndexNames(
    (0, "CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficMapFromIfIndex"),
)
if mibBuilder.loadTexts:
    cnpvTrafficMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapEntry.setDescription("An entry (conceptual row) in the cnpvTrafficMapTable. This table contains entries for each of the interfaces which has been assigned a set of interfaces for traffic mapping. Traffic mapping is a technique used in NPV device to restrict the usage of external interface(s) for forwarding the traffic from server interface to the fibre channel fabric. If an interface comes up as a server interface and finds a corresponding entry in this table, then the switch software will assign a valid external interface from this list, if any. Once assigned, that assigned external interface will be used for forwarding the traffic from the server interface to the fibre channel fabric. If an interface comes up as a server interface and finds an entry in this table, but with no valid list of external interfaces, then the switch software keeps the server interface in operationally down state until at least one of the interface in the list becomes a valid external interface. If an interface comes up as a server interface and it can not find an entry in this table, then any of the available external interfaces can be assigned to that server interface. Entries can be created and destroyed to this table via cnpvTrafficMapRowStatus object. Columnar objects can be modified when the corresponding cnpvTrafficMapRowStatus is 'active'.")
_CnpvTrafficMapFromIfIndex_Type = InterfaceIndex
_CnpvTrafficMapFromIfIndex_Object = MibTableColumn
cnpvTrafficMapFromIfIndex = _CnpvTrafficMapFromIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1, 1, 1),
    _CnpvTrafficMapFromIfIndex_Type()
)
cnpvTrafficMapFromIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cnpvTrafficMapFromIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapFromIfIndex.setDescription("The ifIndex of the interface for the traffic to be mapped from.")


class _CnpvTrafficMapToIfIndexList_Type(InterfaceIndexList):
    """Custom type cnpvTrafficMapToIfIndexList based on InterfaceIndexList"""
    subtypeSpec = InterfaceIndexList.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 256),
    )


_CnpvTrafficMapToIfIndexList_Type.__name__ = "InterfaceIndexList"
_CnpvTrafficMapToIfIndexList_Object = MibTableColumn
cnpvTrafficMapToIfIndexList = _CnpvTrafficMapToIfIndexList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1, 1, 2),
    _CnpvTrafficMapToIfIndexList_Type()
)
cnpvTrafficMapToIfIndexList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpvTrafficMapToIfIndexList.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapToIfIndexList.setDescription("The list of interfaces to which the traffic needs to be mapped to. This object is a list of interfaces presented as an Octet string of interface indices or ifindex-es. The list should contain at least one interface and at most all the interfaces in the switch up to 64 interfaces. The 64 interfaces max-limit is due to the size of this object. Specifying this object is mandatory for the creation of a row in cnpvTrafficMapTable.")
_CnpvTrafficMapLastChange_Type = TimeStamp
_CnpvTrafficMapLastChange_Object = MibTableColumn
cnpvTrafficMapLastChange = _CnpvTrafficMapLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1, 1, 3),
    _CnpvTrafficMapLastChange_Type()
)
cnpvTrafficMapLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cnpvTrafficMapLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapLastChange.setDescription("The value of sysUpTime at the time of the last change to this traffic map entry. When there has not been any change to the traffic map entry, the value of this field will be that of the entry creation time.")


class _CnpvTrafficMapStorageType_Type(StorageType):
    """Custom type cnpvTrafficMapStorageType based on StorageType"""
    defaultValue = 2


_CnpvTrafficMapStorageType_Type.__name__ = "StorageType"
_CnpvTrafficMapStorageType_Object = MibTableColumn
cnpvTrafficMapStorageType = _CnpvTrafficMapStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1, 1, 4),
    _CnpvTrafficMapStorageType_Type()
)
cnpvTrafficMapStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpvTrafficMapStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapStorageType.setDescription("The storage type for this conceptual row.")
_CnpvTrafficMapRowStatus_Type = RowStatus
_CnpvTrafficMapRowStatus_Object = MibTableColumn
cnpvTrafficMapRowStatus = _CnpvTrafficMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 1, 1, 2, 1, 1, 5),
    _CnpvTrafficMapRowStatus_Type()
)
cnpvTrafficMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cnpvTrafficMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapRowStatus.setDescription("The status of this conceptual row. The row can be made 'active' only if value of corresponding instance of cnpvTrafficMapToIfIndexList is provided.")
_CiscoNportVirtualizationMIBConform_ObjectIdentity = ObjectIdentity
ciscoNportVirtualizationMIBConform = _CiscoNportVirtualizationMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 2)
)
_CiscoNportVirtualizationMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNportVirtualizationMIBCompliances = _CiscoNportVirtualizationMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 2, 1)
)
_CiscoNportVirtualizationMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNportVirtualizationMIBGroups = _CiscoNportVirtualizationMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 2, 2)
)

# Managed Objects groups

cnpvTrafficMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 2, 2, 1)
)
cnpvTrafficMapGroup.setObjects(
      *(("CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficAutoLoadbalance"),
        ("CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficMapToIfIndexList"),
        ("CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficMapStorageType"),
        ("CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficMapRowStatus"),
        ("CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficMapLastChange"))
)
if mibBuilder.loadTexts:
    cnpvTrafficMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cnpvTrafficMapGroup.setDescription("A collection of objects for displaying and configuring NPV.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoNportVirtualizationMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 660, 2, 1, 1)
)
ciscoNportVirtualizationMIBCompliance.setObjects(
    ("CISCO-NPORT-VIRTUALIZATION-MIB", "cnpvTrafficMapGroup")
)
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNportVirtualizationMIBCompliance.setDescription("The compliance statement for entities which implement the NPV feature.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NPORT-VIRTUALIZATION-MIB",
    **{"ciscoNportVirtualizationMIB": ciscoNportVirtualizationMIB,
       "ciscoNportVirtualizationMIBNotifs": ciscoNportVirtualizationMIBNotifs,
       "ciscoNportVirtualizationMIBObjects": ciscoNportVirtualizationMIBObjects,
       "cnpvConfiguration": cnpvConfiguration,
       "cnpvGlobal": cnpvGlobal,
       "cnpvTrafficAutoLoadbalance": cnpvTrafficAutoLoadbalance,
       "cnpvTrafficMap": cnpvTrafficMap,
       "cnpvTrafficMapTable": cnpvTrafficMapTable,
       "cnpvTrafficMapEntry": cnpvTrafficMapEntry,
       "cnpvTrafficMapFromIfIndex": cnpvTrafficMapFromIfIndex,
       "cnpvTrafficMapToIfIndexList": cnpvTrafficMapToIfIndexList,
       "cnpvTrafficMapLastChange": cnpvTrafficMapLastChange,
       "cnpvTrafficMapStorageType": cnpvTrafficMapStorageType,
       "cnpvTrafficMapRowStatus": cnpvTrafficMapRowStatus,
       "ciscoNportVirtualizationMIBConform": ciscoNportVirtualizationMIBConform,
       "ciscoNportVirtualizationMIBCompliances": ciscoNportVirtualizationMIBCompliances,
       "ciscoNportVirtualizationMIBCompliance": ciscoNportVirtualizationMIBCompliance,
       "ciscoNportVirtualizationMIBGroups": ciscoNportVirtualizationMIBGroups,
       "cnpvTrafficMapGroup": cnpvTrafficMapGroup}
)
