# SNMP MIB module (CISCO-WAN-ATM-PREF-ROUTE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-PREF-ROUTE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:35 2026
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

(PnniNodeId,
 PnniPortId) = mibBuilder.importSymbols(
    "PNNI-MIB",
    "PnniNodeId",
    "PnniPortId")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWanATMPrefRouteMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996)
)
if mibBuilder.loadTexts:
    ciscoWanATMPrefRouteMIB.setRevisions(
        ("2002-06-25 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanATMPrefRouteMIB.setLastUpdated("200206250000Z")
if mibBuilder.loadTexts:
    ciscoWanATMPrefRouteMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoWanATMPrefRouteMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanATMPrefRouteMIB.setDescription("This MIB facilitates the maintenance of preferred routes configuration.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RouteId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A value that uniquely identifies a preferred route for an SPVC connection."


# MIB Managed Objects in the order of their OIDs

_CiscoWanATMPrefRouteMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoWanATMPrefRouteMIBNotifs = _CiscoWanATMPrefRouteMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 0)
)
_CiscoWanATMPrefRouteMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanATMPrefRouteMIBObjects = _CiscoWanATMPrefRouteMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1)
)
_CwaPrefRouteConfTable_Object = MibTable
cwaPrefRouteConfTable = _CwaPrefRouteConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 1)
)
if mibBuilder.loadTexts:
    cwaPrefRouteConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteConfTable.setDescription("This table contains a list of preferred routes configured at the master node.")
_CwaPrefRouteConfEntry_Object = MibTableRow
cwaPrefRouteConfEntry = _CwaPrefRouteConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 1, 1)
)
cwaPrefRouteConfEntry.setIndexNames(
    (0, "CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteId"),
)
if mibBuilder.loadTexts:
    cwaPrefRouteConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteConfEntry.setDescription("An entry in the preferred routes table. Each entry is keyed by a route identifier. The number of leading network elements to be used are specified by the object cwaPrefRouteNetwElemCount.")
_CwaPrefRouteId_Type = RouteId
_CwaPrefRouteId_Object = MibTableColumn
cwaPrefRouteId = _CwaPrefRouteId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 1, 1, 1),
    _CwaPrefRouteId_Type()
)
cwaPrefRouteId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaPrefRouteId.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteId.setDescription("A unique identifier to an entry of the preferred routes table. The identifier cannot be zero.")


class _CwaPrefRouteNwElemCount_Type(Unsigned32):
    """Custom type cwaPrefRouteNwElemCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CwaPrefRouteNwElemCount_Type.__name__ = "Unsigned32"
_CwaPrefRouteNwElemCount_Object = MibTableColumn
cwaPrefRouteNwElemCount = _CwaPrefRouteNwElemCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 1, 1, 2),
    _CwaPrefRouteNwElemCount_Type()
)
cwaPrefRouteNwElemCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemCount.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemCount.setDescription("A value that indicates in the preferred route entry the number of leading network elements which are integral to the preferred route.")
_CwaPrefRouteRowStatus_Type = RowStatus
_CwaPrefRouteRowStatus_Object = MibTableColumn
cwaPrefRouteRowStatus = _CwaPrefRouteRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 1, 1, 3),
    _CwaPrefRouteRowStatus_Type()
)
cwaPrefRouteRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaPrefRouteRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteRowStatus.setDescription("To create, modify and delete a preferred route entry. Only the value 'active', 'createAndGo', and 'destroy' are supported. The value of this variable is set to 'active' by the managed system for each valid entry. If a management station wants to delete an entry from the database, this value is set to 'destroy'. If a management station wants to create a new entry, this value is set to 'createAndGo'. The modification of an 'active' row is permitted.")
_CwaPrefRouteNwElemTable_Object = MibTable
cwaPrefRouteNwElemTable = _CwaPrefRouteNwElemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 2)
)
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemTable.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemTable.setDescription("The table contains a list of network elements, each of which is indexed by the route identifier and the position of the network element within the preferred route. Position 1 refers to the first network element, while position 20 refers to the last network element.")
_CwaPrefRouteNwElemEntry_Object = MibTableRow
cwaPrefRouteNwElemEntry = _CwaPrefRouteNwElemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 2, 1)
)
cwaPrefRouteNwElemEntry.setIndexNames(
    (0, "CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteId"),
    (0, "CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteNwElemPos"),
)
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemEntry.setDescription("An entry in the preferred route network element table. The entry can be modified on the fly. The entry will not be used in the preferred route if its position specified by cwaPrefRouteNwElemPos is greater than cwaPrefRouteNwElemCount.")


class _CwaPrefRouteNwElemPos_Type(Unsigned32):
    """Custom type cwaPrefRouteNwElemPos based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 20),
    )


_CwaPrefRouteNwElemPos_Type.__name__ = "Unsigned32"
_CwaPrefRouteNwElemPos_Object = MibTableColumn
cwaPrefRouteNwElemPos = _CwaPrefRouteNwElemPos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 2, 1, 1),
    _CwaPrefRouteNwElemPos_Type()
)
cwaPrefRouteNwElemPos.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemPos.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemPos.setReference("ATM Forum PNNI 1.1 Section 6.4.6.4")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemPos.setDescription("The network element position identifies the position of the network element within the preferred route.")
_CwaPrefRouteNwElemNodeId_Type = PnniNodeId
_CwaPrefRouteNwElemNodeId_Object = MibTableColumn
cwaPrefRouteNwElemNodeId = _CwaPrefRouteNwElemNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 2, 1, 2),
    _CwaPrefRouteNwElemNodeId_Type()
)
cwaPrefRouteNwElemNodeId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemNodeId.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemNodeId.setDescription("The 22-octet logical node identifier of a PNNI node.")
_CwaPrefRouteNwElemPortId_Type = PnniPortId
_CwaPrefRouteNwElemPortId_Object = MibTableColumn
cwaPrefRouteNwElemPortId = _CwaPrefRouteNwElemPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 2, 1, 3),
    _CwaPrefRouteNwElemPortId_Type()
)
cwaPrefRouteNwElemPortId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemPortId.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemPortId.setDescription("The 32-bit logical port identifier of an egress port on the associated PNNI node for the network element.")
_CwaPrefRouteNwElemRowStatus_Type = RowStatus
_CwaPrefRouteNwElemRowStatus_Object = MibTableColumn
cwaPrefRouteNwElemRowStatus = _CwaPrefRouteNwElemRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 1, 2, 1, 4),
    _CwaPrefRouteNwElemRowStatus_Type()
)
cwaPrefRouteNwElemRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteNwElemRowStatus.setDescription("To create, modify and delete a network element (node identifier and port identifier). Only the value 'active', 'createAndGo', and 'destroy' are supported. The value of this variable is set to 'active' by the managed system for each valid entry. If a management station wants to delete an entry from the database, this value is set to 'destroy'. If a management station wants to create a new entry, this value is set to 'createAndGo'. The modification of an 'active' row is permitted.")
_CwaPrefRouteConformance_ObjectIdentity = ObjectIdentity
cwaPrefRouteConformance = _CwaPrefRouteConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 2)
)
_CwaPrefRouteCompliances_ObjectIdentity = ObjectIdentity
cwaPrefRouteCompliances = _CwaPrefRouteCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 2, 1)
)
_CwaPrefMIBGroups_ObjectIdentity = ObjectIdentity
cwaPrefMIBGroups = _CwaPrefMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 2, 2)
)

# Managed Objects groups

cwaPrefRouteMIBGroups = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 2, 2, 1)
)
cwaPrefRouteMIBGroups.setObjects(
      *(("CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteNwElemCount"),
        ("CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteRowStatus"),
        ("CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteNwElemNodeId"),
        ("CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteNwElemPortId"),
        ("CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteNwElemRowStatus"))
)
if mibBuilder.loadTexts:
    cwaPrefRouteMIBGroups.setStatus("current")
if mibBuilder.loadTexts:
    cwaPrefRouteMIBGroups.setDescription("This group contains a list of objects which identify a preferred route.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cwaPrefMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 99996, 2, 1, 1)
)
cwaPrefMIBCompliance.setObjects(
    ("CISCO-WAN-ATM-PREF-ROUTE-MIB", "cwaPrefRouteMIBGroups")
)
if mibBuilder.loadTexts:
    cwaPrefMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwaPrefMIBCompliance.setDescription("The compliance statement for SNMPv2 entities which implement the preferred route.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-PREF-ROUTE-MIB",
    **{"RouteId": RouteId,
       "ciscoWanATMPrefRouteMIB": ciscoWanATMPrefRouteMIB,
       "ciscoWanATMPrefRouteMIBNotifs": ciscoWanATMPrefRouteMIBNotifs,
       "ciscoWanATMPrefRouteMIBObjects": ciscoWanATMPrefRouteMIBObjects,
       "cwaPrefRouteConfTable": cwaPrefRouteConfTable,
       "cwaPrefRouteConfEntry": cwaPrefRouteConfEntry,
       "cwaPrefRouteId": cwaPrefRouteId,
       "cwaPrefRouteNwElemCount": cwaPrefRouteNwElemCount,
       "cwaPrefRouteRowStatus": cwaPrefRouteRowStatus,
       "cwaPrefRouteNwElemTable": cwaPrefRouteNwElemTable,
       "cwaPrefRouteNwElemEntry": cwaPrefRouteNwElemEntry,
       "cwaPrefRouteNwElemPos": cwaPrefRouteNwElemPos,
       "cwaPrefRouteNwElemNodeId": cwaPrefRouteNwElemNodeId,
       "cwaPrefRouteNwElemPortId": cwaPrefRouteNwElemPortId,
       "cwaPrefRouteNwElemRowStatus": cwaPrefRouteNwElemRowStatus,
       "cwaPrefRouteConformance": cwaPrefRouteConformance,
       "cwaPrefRouteCompliances": cwaPrefRouteCompliances,
       "cwaPrefMIBCompliance": cwaPrefMIBCompliance,
       "cwaPrefMIBGroups": cwaPrefMIBGroups,
       "cwaPrefRouteMIBGroups": cwaPrefRouteMIBGroups}
)
