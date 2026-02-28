# SNMP MIB module (CISCO-PMON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PMON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:28 2026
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

(CiscoInterfaceIndexList,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoInterfaceIndexList")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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

ciscoPmonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779)
)
if mibBuilder.loadTexts:
    ciscoPmonMIB.setRevisions(
        ("2012-01-03 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoPmonMIB.setLastUpdated("201201030000Z")
if mibBuilder.loadTexts:
    ciscoPmonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPmonMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoPmonMIB.setDescription("This MIB module is for providing the port monitoring information.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPmonMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPmonMIBNotifs = _CiscoPmonMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 0)
)
_CiscoPmonMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPmonMIBObjects = _CiscoPmonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1)
)
_CiscoPmonStatsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPmonStatsMIBObjects = _CiscoPmonStatsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1)
)
_CiscoPmonPortGroupStatsTable_Object = MibTable
ciscoPmonPortGroupStatsTable = _CiscoPmonPortGroupStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsTable.setDescription("Contains statistics information for the physical modules and port groups.")
_CiscoPmonPortGroupStatsEntry_Object = MibTableRow
ciscoPmonPortGroupStatsEntry = _CiscoPmonPortGroupStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1, 1, 1)
)
ciscoPmonPortGroupStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-PMON-MIB", "ciscoPmonPortGroupStatsType"),
    (0, "CISCO-PMON-MIB", "ciscoPmonPortGroupIndex"),
)
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsEntry.setDescription("Each entry contains the statistics information for a a specific physical module as indicated by the value of entPhysicalIndex, statistics type, and a port group.")


class _CiscoPmonPortGroupStatsType_Type(Integer32):
    """Custom type ciscoPmonPortGroupStatsType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("errPktsFromPort", 1),
          ("errPktsToXbar", 2),
          ("errPktsFromXbar", 3))
    )


_CiscoPmonPortGroupStatsType_Type.__name__ = "Integer32"
_CiscoPmonPortGroupStatsType_Object = MibTableColumn
ciscoPmonPortGroupStatsType = _CiscoPmonPortGroupStatsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1, 1, 1, 1),
    _CiscoPmonPortGroupStatsType_Type()
)
ciscoPmonPortGroupStatsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsType.setDescription("Indicates the type of statistics. This object has three defined values: - 'errPktsFromPort', which indicates a counter of error packets received from a port; - 'errPktsToXbar', which indicates a counter of error packets sent to XBAR; - 'errPktsFromXbar', which indicates a counter of error packets received from XBAR.")


class _CiscoPmonPortGroupIndex_Type(Unsigned32):
    """Custom type ciscoPmonPortGroupIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CiscoPmonPortGroupIndex_Type.__name__ = "Unsigned32"
_CiscoPmonPortGroupIndex_Object = MibTableColumn
ciscoPmonPortGroupIndex = _CiscoPmonPortGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1, 1, 1, 2),
    _CiscoPmonPortGroupIndex_Type()
)
ciscoPmonPortGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupIndex.setDescription("A unique value assigned to a specific port group for a given module and statistics type.")
_CiscoPmonPortGroupIfIndexList_Type = CiscoInterfaceIndexList
_CiscoPmonPortGroupIfIndexList_Object = MibTableColumn
ciscoPmonPortGroupIfIndexList = _CiscoPmonPortGroupIfIndexList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1, 1, 1, 3),
    _CiscoPmonPortGroupIfIndexList_Type()
)
ciscoPmonPortGroupIfIndexList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupIfIndexList.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupIfIndexList.setDescription("Contains ifIndex values for the list of the ports in the port group.")
_CiscoPmonPortGroupStatsValue_Type = Counter64
_CiscoPmonPortGroupStatsValue_Object = MibTableColumn
ciscoPmonPortGroupStatsValue = _CiscoPmonPortGroupStatsValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 1, 1, 1, 1, 4),
    _CiscoPmonPortGroupStatsValue_Type()
)
ciscoPmonPortGroupStatsValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsValue.setDescription("The statistics value counted on this module, statistics type, port group.")
_CiscoPmonMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPmonMIBConformance = _CiscoPmonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 2)
)
_CiscoPmonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPmonMIBCompliances = _CiscoPmonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 2, 1)
)
_CiscoPmonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPmonMIBGroups = _CiscoPmonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 2, 2)
)

# Managed Objects groups

ciscoPmonPortGroupStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 2, 2, 1)
)
ciscoPmonPortGroupStatsGroup.setObjects(
      *(("CISCO-PMON-MIB", "ciscoPmonPortGroupIfIndexList"),
        ("CISCO-PMON-MIB", "ciscoPmonPortGroupStatsValue"))
)
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPmonPortGroupStatsGroup.setDescription("A collection of objects that provides port group statistics information.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPmonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 779, 2, 1, 1)
)
ciscoPmonMIBCompliance.setObjects(
    ("CISCO-PMON-MIB", "ciscoPmonPortGroupStatsGroup")
)
if mibBuilder.loadTexts:
    ciscoPmonMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPmonMIBCompliance.setDescription("The compliance statement for entities implementing the Port Monitor MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PMON-MIB",
    **{"ciscoPmonMIB": ciscoPmonMIB,
       "ciscoPmonMIBNotifs": ciscoPmonMIBNotifs,
       "ciscoPmonMIBObjects": ciscoPmonMIBObjects,
       "ciscoPmonStatsMIBObjects": ciscoPmonStatsMIBObjects,
       "ciscoPmonPortGroupStatsTable": ciscoPmonPortGroupStatsTable,
       "ciscoPmonPortGroupStatsEntry": ciscoPmonPortGroupStatsEntry,
       "ciscoPmonPortGroupStatsType": ciscoPmonPortGroupStatsType,
       "ciscoPmonPortGroupIndex": ciscoPmonPortGroupIndex,
       "ciscoPmonPortGroupIfIndexList": ciscoPmonPortGroupIfIndexList,
       "ciscoPmonPortGroupStatsValue": ciscoPmonPortGroupStatsValue,
       "ciscoPmonMIBConformance": ciscoPmonMIBConformance,
       "ciscoPmonMIBCompliances": ciscoPmonMIBCompliances,
       "ciscoPmonMIBCompliance": ciscoPmonMIBCompliance,
       "ciscoPmonMIBGroups": ciscoPmonMIBGroups,
       "ciscoPmonPortGroupStatsGroup": ciscoPmonPortGroupStatsGroup}
)
