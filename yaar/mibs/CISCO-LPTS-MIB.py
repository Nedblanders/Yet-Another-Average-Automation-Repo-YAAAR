# SNMP MIB module (CISCO-LPTS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LPTS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:15 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoLptsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 812)
)
if mibBuilder.loadTexts:
    ciscoLptsMIB.setRevisions(
        ("2013-09-03 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLptsMIB.setLastUpdated("201309030000Z")
if mibBuilder.loadTexts:
    ciscoLptsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLptsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-q-lpts-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoLptsMIB.setDescription("The MIB module for Local Packet Transport Services(LPTS) related information like the flows and the policer values related to various flows present in the system. The number of packets coming into the system is controlled by the policer values associated with the protocol. Each protocol is classified into different flows and a rate limit is associated with the flows. Policer is a numerical value controlling the number of packets entering the box. The flows represent individual, specific protocols. Flow types also represent the degree of trust for a given packet. Ex: BGP packets coming from established session is assigned one flow, packets from configured BGP peer are assigned different flow . Other BGP packets are assigned a third flow. Definitions: LPTS - Local Packet Transport Services. It is a network infrastructure subsystem that provides a common facility for transport of packets which are destined towards the router (for-us packets), to the exact applications. In addtion to that, it also provides policing of for-us packets FlowType - Represents individual, specific protocols. Flow also represents the degree of trust for a given packet. LC - Line Cards. Policer - Index to FlowType. CurrentRate - Number of packets allowed into the box in PPS (Packets Per Second). Type - Defines the scope of the flow applicable at a specific node or Line card. Precedence - Precedence is the selection mechanism for a specific Type if more than one Type is configured for the same flow. 'local' FlowType has higher precedence over 'global' and 'static' FlowTypes. 'global' FlowType has higher precedence over 'static' FlowType. nodeID - The line card for which the flow configuration is made.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ClFlowType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("global", 2),
          ("local", 3))
    )

    if mibBuilder.loadTexts:
        description = "An enumeration unsigned integer which indicates the scope of flow applicable at a specific node or Line Card (LC). Precedence is the selection mechanism for a specific Type if more than one Type is configured for the same flow. When Type 'local' and 'global' are configured for the same flow, then 'local' Type takes precedence. If 'local' Type is not configured, then 'global' Type would be applied if it is present. If neither the 'local' nor the 'global' Type is configured, then the ClFlowType is derived from the static configuration file which is of Type 'static'."


# MIB Managed Objects in the order of their OIDs

_CiscoLptsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLptsMIBNotifs = _CiscoLptsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 0)
)
_CiscoLptsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLptsMIBObjects = _CiscoLptsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1)
)
_ClGlobalFlowTable_Object = MibTable
clGlobalFlowTable = _ClGlobalFlowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 1)
)
if mibBuilder.loadTexts:
    clGlobalFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalFlowTable.setDescription("This table respresents the flows configured globally and the configuration will be reflected across all the linecards")
_ClGlobalFlowEntry_Object = MibTableRow
clGlobalFlowEntry = _ClGlobalFlowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 1, 1)
)
clGlobalFlowEntry.setIndexNames(
    (0, "CISCO-LPTS-MIB", "clGlobalFlowIndex"),
)
if mibBuilder.loadTexts:
    clGlobalFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalFlowEntry.setDescription("An entry will be added into clGlobalFlowTable when LPTS flows configured without any location specific details. Similarly when the global LPTS flow config is removed, then type and rate retained as per Static config file. The entries in this table can be of Type either 'global' or 'static'.")


class _ClGlobalFlowIndex_Type(Unsigned32):
    """Custom type clGlobalFlowIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ClGlobalFlowIndex_Type.__name__ = "Unsigned32"
_ClGlobalFlowIndex_Object = MibTableColumn
clGlobalFlowIndex = _ClGlobalFlowIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 1, 1, 1),
    _ClGlobalFlowIndex_Type()
)
clGlobalFlowIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clGlobalFlowIndex.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalFlowIndex.setDescription("An unique value used to represent a row in the clGlobalFlowTable")


class _ClGlobalFlowType_Type(SnmpAdminString):
    """Custom type clGlobalFlowType based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_ClGlobalFlowType_Type.__name__ = "SnmpAdminString"
_ClGlobalFlowType_Object = MibTableColumn
clGlobalFlowType = _ClGlobalFlowType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 1, 1, 2),
    _ClGlobalFlowType_Type()
)
clGlobalFlowType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clGlobalFlowType.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalFlowType.setDescription("This object indicates the flow type name associated with every flow. Eg. FlowType could be BGP-Known, BGP-configured BGP-default.")
_ClGlobalType_Type = ClFlowType
_ClGlobalType_Object = MibTableColumn
clGlobalType = _ClGlobalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 1, 1, 3),
    _ClGlobalType_Type()
)
clGlobalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clGlobalType.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalType.setDescription("This object indicates an enumeration which indicates whether LPTS flow configured across all the linecards are 'global' or 'static' depending on the predecedence")
_ClGlobalCurrentRate_Type = Unsigned32
_ClGlobalCurrentRate_Object = MibTableColumn
clGlobalCurrentRate = _ClGlobalCurrentRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 1, 1, 4),
    _ClGlobalCurrentRate_Type()
)
clGlobalCurrentRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clGlobalCurrentRate.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalCurrentRate.setUnits("PPS")
if mibBuilder.loadTexts:
    clGlobalCurrentRate.setDescription("This object specifies the rate associated with the flow type which is configured globally.")
_ClLocalFlowTable_Object = MibTable
clLocalFlowTable = _ClLocalFlowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2)
)
if mibBuilder.loadTexts:
    clLocalFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    clLocalFlowTable.setDescription("This table represents the configurations for the local flow types & affects a particular nodeID for which config is applied. When local flow type is not configured & we have a global configuration then the clLocalFlowTable has global flow value. If neither local flow nor the global flows are configured, then clLocalFlowTable will have static values derived from the config file. If both the local flow and global flow is configured, then the local flow information takes precedence over the global flow information.")
_ClLocalFlowEntry_Object = MibTableRow
clLocalFlowEntry = _ClLocalFlowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1)
)
clLocalFlowEntry.setIndexNames(
    (0, "CISCO-LPTS-MIB", "clGlobalFlowIndex"),
    (0, "CISCO-LPTS-MIB", "clLocalNodeID"),
)
if mibBuilder.loadTexts:
    clLocalFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    clLocalFlowEntry.setDescription("An entry in clLocalFlowTable will be added when LPTS flows are configured specific to a location. This table is indexed based on nodeID and clGlobalFlowIndex. When NMS polls for flow in clLocalFlowTable, the flow name is retrieved from the clGlobalFlowTable. When a local configuration is removed for a flow, then clGlobalCurrentRate will be applied if it is present, else static rate will be applied.")


class _ClLocalNodeID_Type(Unsigned32):
    """Custom type clLocalNodeID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_ClLocalNodeID_Type.__name__ = "Unsigned32"
_ClLocalNodeID_Object = MibTableColumn
clLocalNodeID = _ClLocalNodeID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1, 1),
    _ClLocalNodeID_Type()
)
clLocalNodeID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clLocalNodeID.setStatus("current")
if mibBuilder.loadTexts:
    clLocalNodeID.setDescription("The linecard for which the flow configuration is made.")
_ClLocalType_Type = ClFlowType
_ClLocalType_Object = MibTableColumn
clLocalType = _ClLocalType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1, 2),
    _ClLocalType_Type()
)
clLocalType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clLocalType.setStatus("current")
if mibBuilder.loadTexts:
    clLocalType.setDescription("This object indicates an enumeration which indicates LPTS flows configured specific to a linecard")
_ClLocalCurrentRate_Type = Unsigned32
_ClLocalCurrentRate_Object = MibTableColumn
clLocalCurrentRate = _ClLocalCurrentRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1, 3),
    _ClLocalCurrentRate_Type()
)
clLocalCurrentRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clLocalCurrentRate.setStatus("current")
if mibBuilder.loadTexts:
    clLocalCurrentRate.setUnits("PPS")
if mibBuilder.loadTexts:
    clLocalCurrentRate.setDescription("This object indicates the packet rate associated with the flow type with which packets are accepted or dropped specific to a linecard.")
_ClLocalAccepted_Type = Counter64
_ClLocalAccepted_Object = MibTableColumn
clLocalAccepted = _ClLocalAccepted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1, 4),
    _ClLocalAccepted_Type()
)
clLocalAccepted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clLocalAccepted.setStatus("current")
if mibBuilder.loadTexts:
    clLocalAccepted.setDescription("This object indicates the total number of packets accepted on a linecard for a specific flow.")
_ClLocalDropped_Type = Counter64
_ClLocalDropped_Object = MibTableColumn
clLocalDropped = _ClLocalDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1, 5),
    _ClLocalDropped_Type()
)
clLocalDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clLocalDropped.setStatus("current")
if mibBuilder.loadTexts:
    clLocalDropped.setDescription("This object indicates the total number of packets dropped on a linecard for a specific flow.")
_ClLocalTosValue_Type = Unsigned32
_ClLocalTosValue_Object = MibTableColumn
clLocalTosValue = _ClLocalTosValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 1, 2, 1, 6),
    _ClLocalTosValue_Type()
)
clLocalTosValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clLocalTosValue.setStatus("current")
if mibBuilder.loadTexts:
    clLocalTosValue.setDescription("This object indicates the type of service.")
_CiscoLptsMIBConform_ObjectIdentity = ObjectIdentity
ciscoLptsMIBConform = _CiscoLptsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 2)
)
_CiscoLptsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLptsMIBCompliances = _CiscoLptsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 2, 1)
)
_CiscoLptsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLptsMIBGroups = _CiscoLptsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 2, 2)
)

# Managed Objects groups

clGlobalFlowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 2, 2, 1)
)
clGlobalFlowGroup.setObjects(
      *(("CISCO-LPTS-MIB", "clGlobalFlowType"),
        ("CISCO-LPTS-MIB", "clGlobalCurrentRate"),
        ("CISCO-LPTS-MIB", "clGlobalType"))
)
if mibBuilder.loadTexts:
    clGlobalFlowGroup.setStatus("current")
if mibBuilder.loadTexts:
    clGlobalFlowGroup.setDescription("A collection of objects which provides information about flow type and current rate configured across all Linecards.")

clLocalFlowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 2, 2, 2)
)
clLocalFlowGroup.setObjects(
      *(("CISCO-LPTS-MIB", "clLocalCurrentRate"),
        ("CISCO-LPTS-MIB", "clLocalAccepted"),
        ("CISCO-LPTS-MIB", "clLocalDropped"),
        ("CISCO-LPTS-MIB", "clLocalType"),
        ("CISCO-LPTS-MIB", "clLocalTosValue"))
)
if mibBuilder.loadTexts:
    clLocalFlowGroup.setStatus("current")
if mibBuilder.loadTexts:
    clLocalFlowGroup.setDescription("A collection of objects which provides information about current rate and accept/drop statistics for a specific linecard.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLptsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 812, 2, 1, 1)
)
ciscoLptsMIBCompliance.setObjects(
      *(("CISCO-LPTS-MIB", "clLocalFlowGroup"),
        ("CISCO-LPTS-MIB", "clGlobalFlowGroup"))
)
if mibBuilder.loadTexts:
    ciscoLptsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLptsMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco LPTS MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LPTS-MIB",
    **{"ClFlowType": ClFlowType,
       "ciscoLptsMIB": ciscoLptsMIB,
       "ciscoLptsMIBNotifs": ciscoLptsMIBNotifs,
       "ciscoLptsMIBObjects": ciscoLptsMIBObjects,
       "clGlobalFlowTable": clGlobalFlowTable,
       "clGlobalFlowEntry": clGlobalFlowEntry,
       "clGlobalFlowIndex": clGlobalFlowIndex,
       "clGlobalFlowType": clGlobalFlowType,
       "clGlobalType": clGlobalType,
       "clGlobalCurrentRate": clGlobalCurrentRate,
       "clLocalFlowTable": clLocalFlowTable,
       "clLocalFlowEntry": clLocalFlowEntry,
       "clLocalNodeID": clLocalNodeID,
       "clLocalType": clLocalType,
       "clLocalCurrentRate": clLocalCurrentRate,
       "clLocalAccepted": clLocalAccepted,
       "clLocalDropped": clLocalDropped,
       "clLocalTosValue": clLocalTosValue,
       "ciscoLptsMIBConform": ciscoLptsMIBConform,
       "ciscoLptsMIBCompliances": ciscoLptsMIBCompliances,
       "ciscoLptsMIBCompliance": ciscoLptsMIBCompliance,
       "ciscoLptsMIBGroups": ciscoLptsMIBGroups,
       "clGlobalFlowGroup": clGlobalFlowGroup,
       "clLocalFlowGroup": clLocalFlowGroup}
)
