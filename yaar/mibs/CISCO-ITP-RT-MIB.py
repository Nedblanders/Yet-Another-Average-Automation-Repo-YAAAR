# SNMP MIB module (CISCO-ITP-RT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-RT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:38 2026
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

(CItpTcLinksetId,
 CItpTcPointCode,
 CItpTcQos,
 CItpTcRouteTableName,
 CItpTcTableLoadStatus) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcLinksetId",
    "CItpTcPointCode",
    "CItpTcQos",
    "CItpTcRouteTableName",
    "CItpTcTableLoadStatus")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoItpRtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228)
)
if mibBuilder.loadTexts:
    ciscoItpRtMIB.setRevisions(
        ("2003-07-10 00:00",
         "2002-01-07 00:00",
         "2001-08-29 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpRtMIB.setLastUpdated("200307100000Z")
if mibBuilder.loadTexts:
    ciscoItpRtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpRtMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7s@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpRtMIB.setDescription("This MIB is for managing information required to route messages transported over Signalling System No. 7 (SS7) Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides the functions necessary to act as a SS7 signalling point. Each signalling point is connected to other signalling point using IP based or traditional TDM links. The relevant ITU documents describing this technology are the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7. Definitions and overview: Route: A route consists of one or more linksets used to transport MTP3 Message Signal Units(MSU) between signalling points. A route is an association between a destination point code(DPC) and a linkset, i.e., a linkset that can be used to send an MSU to the given DPC. Routeset: A routeset is a set of routes to a given DPC. Each route within a routeset is on a possible path toward the DPC. Each route within the routeset has associated with it a route priority. In the following simple configuration, two routes exist that can be used to transport MSUs from STP1 to STP4. --------- STP1-STP2 --------- - STP1 ----------------------------- STP2 - --------- --------- | | | STP1-STP3 STP2-STP4 | | | --------- STP3-STP4 --------- - STP3 ----------------------------- STP4 - --------- --------- Routeset on STP1 for DPC = STP4: STP1-STP2, STP1-STP3 Linkset: A linkset is a set of signalling links connecting two signalling points. Combined Linkset: Two linksets with equal number of links and capacity that form routes of equal priority to a given DPC are called Combined Linksets. It is primarily used for load sharing and redundancy. In the following, example, linksets 'SSP1-STP1' and 'SSP1-STP2' form a combined linsket. SSP1-STP1 --------- |------------------------- STP1 - | --------- - - - - - SSP1 - - - - - | SSP1-STP2 --------- |------------------------ STP2 - --------- Routing: The routing of SS7 Message signalling Units(MSU) is based on the DPC. Message Signalling Units are sent from an originating point code(OPC) to DPC. Each MSU will traverse one or more linksets as it is routed to its final destination. When an MSU arrives at a signalling point and the DPC does not match the signalling point's point code the MSU must be directed toward the DPC. Each signalling point has enough routing information to determine which linkset should be used to transmit the MSU toward its final destination. Route statement: Each ITP Signalling Point has route statements needed to determine which linkset should be used to transmit message signalling units to destinations. Each route statement consists of a destination, a priority and a linkset name. The destination is specified as a combination of DPC and mask. The priority, also know as cost, is used to define the order in which the routes are selected. The linkset name specifies which linkset to use to reach the destination. Route table: Each ITP Signalling Point has a table of routes. These route entries are used to determine which linkset should be selected to transmit message signalling units to a given destination. There are two basic type of routing. The first type is fully-qualified and uses all bits of the target DPC. The other type is summary routing that uses a subset of the bits in the target DPC and is used to represent groups of point codes rather than a single point code. Example of route table entries. Example 1: variant = ITU DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.5/14 3 STP1-STP2 5.5.5/14 7 STP1-STP3 Description: Two route table entries that define a primary route using linkset 'STP1-STP2' and an alternate route using linkset 'STP1-STP3' to point-code 5.5.5. Example 2: variant = ITU DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.5/14 3 STP1-STP2 5.5.5/14 3 STP1-STP3 5.5.5/14 7 STP1-STP4 Description: Two route table entrys that define a combined linkset consisting of linkset 'STP1-STP2' and 'STP1-STP3' to point code 5.5.5. An alternate route is also defined using linkset 'STP1-STP4'. Example 3: variant = ANSI DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.0/16 3 STP1-STP2 Description: A route table entry that defines routing to a cluster. The cluster represents all point codes in the range from 5.5.0-5.5.255. Example 4: variant = ANSI DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.0/16 3 STP1-STP3 5.5.5/24 3 STP1-STP2 Description: The mixing of fully-qualified and summary route table entrys allow for different routes to be defined for certain DPC in a cluster. In this configuration, the fully-qualified route will be the primary and the summary route will act as a backup. Route table: A group of route table entrys used to route MSU for a particular instance of a signalling point. A sample route table. DPC/MASK Priority Linkset-name -------- -------- ----------------------- 0.0.0/0 7 STP1-STP4 5.5.0/16 3 STP1-STP3 5.5.5/24 3 STP1-STP2 . . 122.5.5 5 STP1-STP2 . . 243.200.1 6 STP1-STP3 ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CItpRouteNotifications_ObjectIdentity = ObjectIdentity
cItpRouteNotifications = _CItpRouteNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 0)
)
_CItpRtMIBObjects_ObjectIdentity = ObjectIdentity
cItpRtMIBObjects = _CItpRtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1)
)
_CItpRtScalars_ObjectIdentity = ObjectIdentity
cItpRtScalars = _CItpRtScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1)
)
_CItpRtConfigLastChanged_Type = TimeStamp
_CItpRtConfigLastChanged_Object = MibScalar
cItpRtConfigLastChanged = _CItpRtConfigLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 1),
    _CItpRtConfigLastChanged_Type()
)
cItpRtConfigLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRtConfigLastChanged.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtConfigLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the cItpRouteTable. If the local network management subsystem is re-initialization, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the cItpRouteTable.")
_CItpRtConfigLoad_Type = TimeStamp
_CItpRtConfigLoad_Object = MibScalar
cItpRtConfigLoad = _CItpRtConfigLoad_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 2),
    _CItpRtConfigLoad_Type()
)
cItpRtConfigLoad.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRtConfigLoad.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtConfigLoad.setDescription("The value of sysUpTime at the time of the last load of the route table using file format.")
_CItpRtConfigLoadStatus_Type = CItpTcTableLoadStatus
_CItpRtConfigLoadStatus_Object = MibScalar
cItpRtConfigLoadStatus = _CItpRtConfigLoadStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 3),
    _CItpRtConfigLoadStatus_Type()
)
cItpRtConfigLoadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRtConfigLoadStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtConfigLoadStatus.setDescription("The status of the current load or status from the prior load operation. This object will have a value of loadInProgress while the load operation is in progress. The cItpRtConfigLoad contains a timestamp indicating when the load operation completed.")
_CItpRtStateChangeCount_Type = Counter32
_CItpRtStateChangeCount_Object = MibScalar
cItpRtStateChangeCount = _CItpRtStateChangeCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 4),
    _CItpRtStateChangeCount_Type()
)
cItpRtStateChangeCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRtStateChangeCount.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtStateChangeCount.setDescription("A count of the number of routes that have changed states. This value is incremented whenever the destination state of a route changes. This value is used to provide an indicator of the stability of the routing table information.")


class _CItpRtStateChangeNotifEnabled_Type(TruthValue):
    """Custom type cItpRtStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CItpRtStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CItpRtStateChangeNotifEnabled_Object = MibScalar
cItpRtStateChangeNotifEnabled = _CItpRtStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 5),
    _CItpRtStateChangeNotifEnabled_Type()
)
cItpRtStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpRtStateChangeNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtStateChangeNotifEnabled.setDescription("A control to enable or disable cItpRouteStateChange notifications as follows: 'true' Indicates that the cItpRouteStateChange notification should be generated when the state of any route changes. That is, the notification generation is enabled. 'false' Indicates that cItpRouteStateChange notification generation is disabled.")


class _CItpRtChangeNotifDelayTime_Type(Unsigned32):
    """Custom type cItpRtChangeNotifDelayTime based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CItpRtChangeNotifDelayTime_Type.__name__ = "Unsigned32"
_CItpRtChangeNotifDelayTime_Object = MibScalar
cItpRtChangeNotifDelayTime = _CItpRtChangeNotifDelayTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 6),
    _CItpRtChangeNotifDelayTime_Type()
)
cItpRtChangeNotifDelayTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpRtChangeNotifDelayTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtChangeNotifDelayTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cItpRtChangeNotifDelayTime.setDescription("This object specifies the maximum amount of time to delay before generating the cItpRouteStateChange notification. The delay is introduced to allow multiple route state changes to be bundled into a single notification. If the value of this object is equal to 0, the device will generate cItpRouteStateChange notification as each route changes states. If the value of this object is greater than 0, the device will not generate notifications as routes change state. As routes changes state they are accumulated until the time specified in cItpRtChangeNotifDelayTime has elapsed or enough state changes have been accumulated to fill up the cItprtNotifInfoStateChanges object. This object is ignored by the agent when the cItpRtStateChangeNotifEnabled object is set to the 'false' value.")


class _CItpRtMaxDynamicRoutes_Type(Integer32):
    """Custom type cItpRtMaxDynamicRoutes based on Integer32"""
    defaultValue = 500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CItpRtMaxDynamicRoutes_Type.__name__ = "Integer32"
_CItpRtMaxDynamicRoutes_Object = MibScalar
cItpRtMaxDynamicRoutes = _CItpRtMaxDynamicRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 7),
    _CItpRtMaxDynamicRoutes_Type()
)
cItpRtMaxDynamicRoutes.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpRtMaxDynamicRoutes.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtMaxDynamicRoutes.setDescription("The maximum number of dynamic SS7 routes. This object is used to limit the size of the route table by preventing unbounded growth of dynamic entries. Dynamic entries are created when certain MTP3 management messages are received or sent. The removal of dynamic routes is performed periodically and the older dynamic routes are removed until the specified number is reached.")


class _CItpRtChangeNotifWindowTime_Type(Integer32):
    """Custom type cItpRtChangeNotifWindowTime based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 900),
    )


_CItpRtChangeNotifWindowTime_Type.__name__ = "Integer32"
_CItpRtChangeNotifWindowTime_Object = MibScalar
cItpRtChangeNotifWindowTime = _CItpRtChangeNotifWindowTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 8),
    _CItpRtChangeNotifWindowTime_Type()
)
cItpRtChangeNotifWindowTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpRtChangeNotifWindowTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtChangeNotifWindowTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cItpRtChangeNotifWindowTime.setDescription("This object specifies the time interval used to monitor the rate of route state changes notifications. This object in combination with cItpRtChangeNotifMaxPerWindow are used to determine the notification transit rate and suppress route state notifications.")


class _CItpRtChangeNotifMaxPerWindow_Type(Integer32):
    """Custom type cItpRtChangeNotifMaxPerWindow based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 9000),
    )


_CItpRtChangeNotifMaxPerWindow_Type.__name__ = "Integer32"
_CItpRtChangeNotifMaxPerWindow_Object = MibScalar
cItpRtChangeNotifMaxPerWindow = _CItpRtChangeNotifMaxPerWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 1, 9),
    _CItpRtChangeNotifMaxPerWindow_Type()
)
cItpRtChangeNotifMaxPerWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpRtChangeNotifMaxPerWindow.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtChangeNotifMaxPerWindow.setDescription("This object specifies the maximum number of route state changes that can occur in the time interval specified in the cItpRtChangeNotifMaxPerWindow object. If additional state changes can occur in the specified time interval the notifications are suppressed.")
_CItpRtTables_ObjectIdentity = ObjectIdentity
cItpRtTables = _CItpRtTables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2)
)
_CItpRouteTable_Object = MibTable
cItpRouteTable = _CItpRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cItpRouteTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteTable.setDescription("The route table for determining the linkset that a packet must traverse to arrive at its destination node given by the destination point code.")
_CItpRouteTableEntry_Object = MibTableRow
cItpRouteTableEntry = _CItpRouteTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1)
)
cItpRouteTableEntry.setIndexNames(
    (0, "CISCO-ITP-RT-MIB", "cItpRouteTableName"),
    (0, "CISCO-ITP-RT-MIB", "cItpRouteDpc"),
    (0, "CISCO-ITP-RT-MIB", "cItpRouteMask"),
    (0, "CISCO-ITP-RT-MIB", "cItpRouteDestLsCost"),
    (0, "CISCO-ITP-RT-MIB", "cItpRouteDestLinkset"),
)
if mibBuilder.loadTexts:
    cItpRouteTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteTableEntry.setDescription("Each table entry represents a configured route statement.")
_CItpRouteTableName_Type = CItpTcRouteTableName
_CItpRouteTableName_Object = MibTableColumn
cItpRouteTableName = _CItpRouteTableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 1),
    _CItpRouteTableName_Type()
)
cItpRouteTableName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpRouteTableName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteTableName.setDescription("The configured name for this route table.")
_CItpRouteDpc_Type = CItpTcPointCode
_CItpRouteDpc_Object = MibTableColumn
cItpRouteDpc = _CItpRouteDpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 2),
    _CItpRouteDpc_Type()
)
cItpRouteDpc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpRouteDpc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteDpc.setDescription("The destination point code.")


class _CItpRouteDestLsCost_Type(Unsigned32):
    """Custom type cItpRouteDestLsCost based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 9),
    )


_CItpRouteDestLsCost_Type.__name__ = "Unsigned32"
_CItpRouteDestLsCost_Object = MibTableColumn
cItpRouteDestLsCost = _CItpRouteDestLsCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 3),
    _CItpRouteDestLsCost_Type()
)
cItpRouteDestLsCost.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpRouteDestLsCost.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteDestLsCost.setDescription("The cost assigned to this linkset matching this route. Higher numbers represent higher cost.")
_CItpRouteDestLinkset_Type = CItpTcLinksetId
_CItpRouteDestLinkset_Object = MibTableColumn
cItpRouteDestLinkset = _CItpRouteDestLinkset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 4),
    _CItpRouteDestLinkset_Type()
)
cItpRouteDestLinkset.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpRouteDestLinkset.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteDestLinkset.setDescription("The linkset that the packet is to be forwarded to on matching this route.")


class _CItpRouteMask_Type(Unsigned32):
    """Custom type cItpRouteMask based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CItpRouteMask_Type.__name__ = "Unsigned32"
_CItpRouteMask_Object = MibTableColumn
cItpRouteMask = _CItpRouteMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 5),
    _CItpRouteMask_Type()
)
cItpRouteMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpRouteMask.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteMask.setDescription("The mask used to define which part of cItpRouteDpc is significant when comparing the cItpRouteDpc to the destination code point in the packet to be routed.")
_CItpRouteQos_Type = CItpTcQos
_CItpRouteQos_Object = MibTableColumn
cItpRouteQos = _CItpRouteQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 6),
    _CItpRouteQos_Type()
)
cItpRouteQos.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRouteQos.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteQos.setDescription("The quality of service classification to be assigned to the ip packets used to transport the SS7 messages. The value to specify for packets when they will be transported on SCTP/IP based linkset.")


class _CItpRouteStatus_Type(Integer32):
    """Custom type cItpRouteStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("available", 2),
          ("restricted", 3),
          ("unavailable", 4))
    )


_CItpRouteStatus_Type.__name__ = "Integer32"
_CItpRouteStatus_Object = MibTableColumn
cItpRouteStatus = _CItpRouteStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 7),
    _CItpRouteStatus_Type()
)
cItpRouteStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRouteStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteStatus.setDescription("List of the possible route status values. 'unknown' : Status can not be determined. 'available' : Route is available. 'restricted' : Traffic is restricted on route. 'unavailable' : Route is unable to service traffic.")


class _CItpRouteNonAdjStatus_Type(Integer32):
    """Custom type cItpRouteNonAdjStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("allowed", 2),
          ("restricted", 3),
          ("prohibited", 4))
    )


_CItpRouteNonAdjStatus_Type.__name__ = "Integer32"
_CItpRouteNonAdjStatus_Object = MibTableColumn
cItpRouteNonAdjStatus = _CItpRouteNonAdjStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 2, 1, 1, 8),
    _CItpRouteNonAdjStatus_Type()
)
cItpRouteNonAdjStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRouteNonAdjStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteNonAdjStatus.setDescription("List of the possible non-adjacent status values. 'unknown' : Status can not be determined. 'allowed' : traffic is allowed. 'restricted' : Traffic is restricted on route. 'prohibited' : Route is prohibited from providing traffic.")
_CItpRtNotificationsInfo_ObjectIdentity = ObjectIdentity
cItpRtNotificationsInfo = _CItpRtNotificationsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 3)
)
_CItpRtNotifInfoSuppressedFlag_Type = TruthValue
_CItpRtNotifInfoSuppressedFlag_Object = MibScalar
cItpRtNotifInfoSuppressedFlag = _CItpRtNotifInfoSuppressedFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 3, 1),
    _CItpRtNotifInfoSuppressedFlag_Type()
)
cItpRtNotifInfoSuppressedFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRtNotifInfoSuppressedFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtNotifInfoSuppressedFlag.setDescription("A flag to indicate whether cItpRouteStateChange notifications have been suppressed in the current time interval specified by the cItpRtChangeNotifWindowTime object. 'true' Indicates that the device has suppressed the sending of cItpRouteStateChange notifications for the remainder of the time interval. 'false' Indicates that the device has not suppressed the sending of cItpRouteStateChange notifications in the current time interval.")


class _CItpRtNotifInfoStateChanges_Type(OctetString):
    """Custom type cItpRtNotifInfoStateChanges based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 480),
    )


_CItpRtNotifInfoStateChanges_Type.__name__ = "OctetString"
_CItpRtNotifInfoStateChanges_Object = MibScalar
cItpRtNotifInfoStateChanges = _CItpRtNotifInfoStateChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 1, 3, 2),
    _CItpRtNotifInfoStateChanges_Type()
)
cItpRtNotifInfoStateChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpRtNotifInfoStateChanges.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtNotifInfoStateChanges.setDescription("This object contains a list of route state changes accumulated until the list is full or the time time interval specified in cItpRtChangeNotifDelayTime has passed. It consists of one or more tuples packed together in the format of '<tuple1><tuple2>...<tuple15>'. Each tuple consist of 32 octets in the following format. '<cItpRouteTableName> 20 octets null padded <cItpRouteDpc> 4 octets <cItpRouteMask> 4 octets destination status 1 octet 1 - unknown state 2 - route is accessible 3 - route is inaccessible 4 - route is restricted' reserved1 1 octet(set to null) reserved2 1 octet(set to null) reserved3 1 octet(set to null) The maximum number of tuples is 15.")
_CItpRtMIBConformance_ObjectIdentity = ObjectIdentity
cItpRtMIBConformance = _CItpRtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2)
)
_CItpRtMIBCompliances_ObjectIdentity = ObjectIdentity
cItpRtMIBCompliances = _CItpRtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 1)
)
_CItpRtMIBGroups_ObjectIdentity = ObjectIdentity
cItpRtMIBGroups = _CItpRtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 2)
)

# Managed Objects groups

cItpRtScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 2, 1)
)
cItpRtScalarGroup.setObjects(
    ("CISCO-ITP-RT-MIB", "cItpRtConfigLastChanged")
)
if mibBuilder.loadTexts:
    cItpRtScalarGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtScalarGroup.setDescription("Route scalars Group.")

cItpRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 2, 2)
)
cItpRouteGroup.setObjects(
      *(("CISCO-ITP-RT-MIB", "cItpRouteQos"),
        ("CISCO-ITP-RT-MIB", "cItpRouteStatus"),
        ("CISCO-ITP-RT-MIB", "cItpRouteNonAdjStatus"))
)
if mibBuilder.loadTexts:
    cItpRouteGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRouteGroup.setDescription("Route table group.")

cItpRtScalarGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 2, 4)
)
cItpRtScalarGroupRev1.setObjects(
      *(("CISCO-ITP-RT-MIB", "cItpRtConfigLoad"),
        ("CISCO-ITP-RT-MIB", "cItpRtConfigLoadStatus"),
        ("CISCO-ITP-RT-MIB", "cItpRtStateChangeCount"),
        ("CISCO-ITP-RT-MIB", "cItpRtStateChangeNotifEnabled"),
        ("CISCO-ITP-RT-MIB", "cItpRtChangeNotifDelayTime"),
        ("CISCO-ITP-RT-MIB", "cItpRtMaxDynamicRoutes"),
        ("CISCO-ITP-RT-MIB", "cItpRtChangeNotifWindowTime"),
        ("CISCO-ITP-RT-MIB", "cItpRtChangeNotifMaxPerWindow"),
        ("CISCO-ITP-RT-MIB", "cItpRtNotifInfoSuppressedFlag"),
        ("CISCO-ITP-RT-MIB", "cItpRtNotifInfoStateChanges"))
)
if mibBuilder.loadTexts:
    cItpRtScalarGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpRtScalarGroupRev1.setDescription("Route revision one scalars group.")


# Notification objects

cItpRouteStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 0, 1)
)
cItpRouteStateChange.setObjects(
      *(("CISCO-ITP-RT-MIB", "cItpRtStateChangeCount"),
        ("CISCO-ITP-RT-MIB", "cItpRtNotifInfoSuppressedFlag"),
        ("CISCO-ITP-RT-MIB", "cItpRtNotifInfoStateChanges"))
)
if mibBuilder.loadTexts:
    cItpRouteStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpRouteStateChange.setDescription("This notification is generated whenever one or more route destination status changes states and includes the count of all route state changes. This notification contains a list of route state changes in the cItpRtNotifInfoStateChanges object. State changes are accumulated until the cItpRtNotifInfoStateChanges is full or the maximum delay time is reached. The delay time is specified by the cItpRtChangeNotifDelayTime object. It may be necessary to suppress the sending of notification when a large number route change state, due the failure of some common resource. The number of notifications can be controlled by specifying values for cItpRtChangeNotifWindowTime and cItpRtChangeNotifMaxPerWindow objects. When the number of route state changes exceed the specified value the last notification will indicate that notifications are suppressed for the remainder of the window.")


# Notifications groups

cItpRtNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 2, 3)
)
cItpRtNotificationsGroup.setObjects(
    ("CISCO-ITP-RT-MIB", "cItpRouteStateChange")
)
if mibBuilder.loadTexts:
    cItpRtNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpRtNotificationsGroup.setDescription("Route notification objects.")


# Agent capabilities


# Module compliance

cItpRtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 1, 1)
)
cItpRtMIBCompliance.setObjects(
      *(("CISCO-ITP-RT-MIB", "cItpRtScalarGroup"),
        ("CISCO-ITP-RT-MIB", "cItpRouteGroup"))
)
if mibBuilder.loadTexts:
    cItpRtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpRtMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-RT-MIB.my MIB")

cItpRtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 228, 2, 1, 2)
)
cItpRtMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-RT-MIB", "cItpRtScalarGroup"),
        ("CISCO-ITP-RT-MIB", "cItpRouteGroup"),
        ("CISCO-ITP-RT-MIB", "cItpRtNotificationsGroup"),
        ("CISCO-ITP-RT-MIB", "cItpRtScalarGroupRev1"))
)
if mibBuilder.loadTexts:
    cItpRtMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpRtMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-RT-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-RT-MIB",
    **{"ciscoItpRtMIB": ciscoItpRtMIB,
       "cItpRouteNotifications": cItpRouteNotifications,
       "cItpRouteStateChange": cItpRouteStateChange,
       "cItpRtMIBObjects": cItpRtMIBObjects,
       "cItpRtScalars": cItpRtScalars,
       "cItpRtConfigLastChanged": cItpRtConfigLastChanged,
       "cItpRtConfigLoad": cItpRtConfigLoad,
       "cItpRtConfigLoadStatus": cItpRtConfigLoadStatus,
       "cItpRtStateChangeCount": cItpRtStateChangeCount,
       "cItpRtStateChangeNotifEnabled": cItpRtStateChangeNotifEnabled,
       "cItpRtChangeNotifDelayTime": cItpRtChangeNotifDelayTime,
       "cItpRtMaxDynamicRoutes": cItpRtMaxDynamicRoutes,
       "cItpRtChangeNotifWindowTime": cItpRtChangeNotifWindowTime,
       "cItpRtChangeNotifMaxPerWindow": cItpRtChangeNotifMaxPerWindow,
       "cItpRtTables": cItpRtTables,
       "cItpRouteTable": cItpRouteTable,
       "cItpRouteTableEntry": cItpRouteTableEntry,
       "cItpRouteTableName": cItpRouteTableName,
       "cItpRouteDpc": cItpRouteDpc,
       "cItpRouteDestLsCost": cItpRouteDestLsCost,
       "cItpRouteDestLinkset": cItpRouteDestLinkset,
       "cItpRouteMask": cItpRouteMask,
       "cItpRouteQos": cItpRouteQos,
       "cItpRouteStatus": cItpRouteStatus,
       "cItpRouteNonAdjStatus": cItpRouteNonAdjStatus,
       "cItpRtNotificationsInfo": cItpRtNotificationsInfo,
       "cItpRtNotifInfoSuppressedFlag": cItpRtNotifInfoSuppressedFlag,
       "cItpRtNotifInfoStateChanges": cItpRtNotifInfoStateChanges,
       "cItpRtMIBConformance": cItpRtMIBConformance,
       "cItpRtMIBCompliances": cItpRtMIBCompliances,
       "cItpRtMIBCompliance": cItpRtMIBCompliance,
       "cItpRtMIBComplianceRev1": cItpRtMIBComplianceRev1,
       "cItpRtMIBGroups": cItpRtMIBGroups,
       "cItpRtScalarGroup": cItpRtScalarGroup,
       "cItpRouteGroup": cItpRouteGroup,
       "cItpRtNotificationsGroup": cItpRtNotificationsGroup,
       "cItpRtScalarGroupRev1": cItpRtScalarGroupRev1}
)
