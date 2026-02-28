# SNMP MIB module (CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:22 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "InterfaceIndexOrZero")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoVlanIfTableRelationshipMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 128)
)
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelationshipMIB.setRevisions(
        ("2013-07-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelationshipMIB.setLastUpdated("9904010530Z")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelationshipMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelationshipMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVlanIfTableRelationshipMIB.setDescription("Cisco VLAN ifTable Relationship MIB lists VLAN-id and ifIndex information for routed VLAN interfaces. A routed VLAN interface is the router interface or sub-interface to which the router's IP address on the VLAN is attached. For example, an ISL, SDE, or 802.1Q encapsulated subinterface, or Switched Virtual Interface (SVI).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CviMIBObjects_ObjectIdentity = ObjectIdentity
cviMIBObjects = _CviMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1)
)
_CviGlobals_ObjectIdentity = ObjectIdentity
cviGlobals = _CviGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 1)
)
_CviVlanInterfaceIndexTable_Object = MibTable
cviVlanInterfaceIndexTable = _CviVlanInterfaceIndexTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cviVlanInterfaceIndexTable.setStatus("current")
if mibBuilder.loadTexts:
    cviVlanInterfaceIndexTable.setDescription("The cviVlanInterfaceIndexTable provides a way to translate a VLAN-id in to an ifIndex, so that the routed VLAN interface's routing configuration can be obtained from interface entry in ipRouteTable. Note that some routers can have interfaces to multiple VLAN management domains, and therefore can have multiple routed VLAN interfaces which connect to different VLANs having the same VLAN-id. Thus, it is possible to have multiple rows in this table for the same VLAN-id. The cviVlanInterfaceIndexTable also provides a way to find the VLAN-id from an ifTable VLAN's ifIndex.")
_CviVlanInterfaceIndexEntry_Object = MibTableRow
cviVlanInterfaceIndexEntry = _CviVlanInterfaceIndexEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 1, 1, 1)
)
cviVlanInterfaceIndexEntry.setIndexNames(
    (0, "CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB", "cviVlanId"),
    (0, "CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB", "cviPhysicalIfIndex"),
)
if mibBuilder.loadTexts:
    cviVlanInterfaceIndexEntry.setStatus("current")
if mibBuilder.loadTexts:
    cviVlanInterfaceIndexEntry.setDescription("Each entry represents a routed VLAN interface, its corresponding physical port if any, and the ifTable entry for the routed VLAN interface. Entries are created by the agent when the routed VLAN interface is created. Operational status of routing does not affect the entries listed here. For routing configuration please refer to ipRouteTable. Entries are deleted by the agent when the routed VLAN interface is removed from the system configuration.")
_CviVlanId_Type = VlanIndex
_CviVlanId_Object = MibTableColumn
cviVlanId = _CviVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 1, 1, 1, 1),
    _CviVlanId_Type()
)
cviVlanId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cviVlanId.setStatus("current")
if mibBuilder.loadTexts:
    cviVlanId.setDescription("The VLAN-id number of the routed VLAN interface.")
_CviPhysicalIfIndex_Type = InterfaceIndexOrZero
_CviPhysicalIfIndex_Object = MibTableColumn
cviPhysicalIfIndex = _CviPhysicalIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 1, 1, 1, 2),
    _CviPhysicalIfIndex_Type()
)
cviPhysicalIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cviPhysicalIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cviPhysicalIfIndex.setDescription("For subinterfaces, this object is the ifIndex of the physical interface for the subinterface. For Switch Virtual Interfaces (SVIs), this object is zero.")
_CviRoutedVlanIfIndex_Type = InterfaceIndex
_CviRoutedVlanIfIndex_Object = MibTableColumn
cviRoutedVlanIfIndex = _CviRoutedVlanIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 1, 1, 1, 3),
    _CviRoutedVlanIfIndex_Type()
)
cviRoutedVlanIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cviRoutedVlanIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cviRoutedVlanIfIndex.setDescription("The index for the ifTable entry associated with this routed VLAN interface.")
_CviMIBConformance_ObjectIdentity = ObjectIdentity
cviMIBConformance = _CviMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 3)
)
_CviMIBCompliances_ObjectIdentity = ObjectIdentity
cviMIBCompliances = _CviMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 3, 1)
)
_CviMIBGroups_ObjectIdentity = ObjectIdentity
cviMIBGroups = _CviMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 3, 2)
)

# Managed Objects groups

cviMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 3, 2, 1)
)
cviMIBGroup.setObjects(
    ("CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB", "cviRoutedVlanIfIndex")
)
if mibBuilder.loadTexts:
    cviMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cviMIBGroup.setDescription("A set of objects to obtain VLAN-ID and ifIndex information for routed VLAN interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cviMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 128, 1, 3, 1, 1)
)
cviMIBCompliance.setObjects(
    ("CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB", "cviMIBGroup")
)
if mibBuilder.loadTexts:
    cviMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cviMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-VLAN-INTERFACE-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VLAN-IFTABLE-RELATIONSHIP-MIB",
    **{"ciscoVlanIfTableRelationshipMIB": ciscoVlanIfTableRelationshipMIB,
       "cviMIBObjects": cviMIBObjects,
       "cviGlobals": cviGlobals,
       "cviVlanInterfaceIndexTable": cviVlanInterfaceIndexTable,
       "cviVlanInterfaceIndexEntry": cviVlanInterfaceIndexEntry,
       "cviVlanId": cviVlanId,
       "cviPhysicalIfIndex": cviPhysicalIfIndex,
       "cviRoutedVlanIfIndex": cviRoutedVlanIfIndex,
       "cviMIBConformance": cviMIBConformance,
       "cviMIBCompliances": cviMIBCompliances,
       "cviMIBCompliance": cviMIBCompliance,
       "cviMIBGroups": cviMIBGroups,
       "cviMIBGroup": cviMIBGroup}
)
