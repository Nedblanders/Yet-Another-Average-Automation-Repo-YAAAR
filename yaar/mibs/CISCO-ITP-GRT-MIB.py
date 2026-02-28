# SNMP MIB module (CISCO-ITP-GRT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-GRT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:48 2026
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

(cgspCLLICode,
 cgspEventSequenceNumber,
 cgspInstDisplayName,
 cgspInstNetwork) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspCLLICode",
    "cgspEventSequenceNumber",
    "cgspInstDisplayName",
    "cgspInstNetwork")

(CItpTcDisplayPC,
 CItpTcLinksetId,
 CItpTcPointCode,
 CItpTcQos,
 CItpTcRouteTableName,
 CItpTcServiceIndicator,
 CItpTcTableLoadStatus,
 CItpTcURL) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcDisplayPC",
    "CItpTcLinksetId",
    "CItpTcPointCode",
    "CItpTcQos",
    "CItpTcRouteTableName",
    "CItpTcServiceIndicator",
    "CItpTcTableLoadStatus",
    "CItpTcURL")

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
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoGrtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334)
)
if mibBuilder.loadTexts:
    ciscoGrtMIB.setRevisions(
        ("2008-05-01 00:00",
         "2003-03-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGrtMIB.setLastUpdated("200805010000Z")
if mibBuilder.loadTexts:
    ciscoGrtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGrtMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7s@cisco.com")
if mibBuilder.loadTexts:
    ciscoGrtMIB.setDescription("This MIB is for managing information required to route messages transported over Signalling System No. 7 (SS7) Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides the functions necessary to act as a SS7 signalling point. Each signalling point is connected to other signalling point using IP based or traditional TDM links. The relevant ITU documents describing this technology are the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7. Definitions and overview: Route: A route consists of one or more linksets used to transport MTP3 Message Signal Units(MSU) between signalling points. A route is an association between a destination point code(DPC) and a linkset, i.e., a linkset that can be used to send an MSU to the given DPC. Routeset: A routeset is a set of routes to a given DPC. Each route within a routeset is on a possible path toward the DPC. Each route within the routeset has associated with it a route priority. In the following simple configuration, two routes exist that can be used to transport MSUs from STP1 to STP4. --------- STP1-STP2 --------- - STP1 ----------------------------- STP2 - --------- --------- | | | STP1-STP3 STP2-STP4 | | | --------- STP3-STP4 --------- - STP3 ----------------------------- STP4 - --------- --------- Routeset on STP1 for DPC = STP4: STP1-STP2, STP1-STP3 Linkset: A linkset is a set of signalling links connecting two signalling points. Combined Linkset: Two linksets with equal number of links and capacity that form routes of equal priority to a given DPC are called Combined Linksets. It is primarily used for load sharing and redundancy. In the following, example, linksets 'SSP1-STP1' and 'SSP1-STP2' form a combined linsket. SSP1-STP1 --------- |------------------------- STP1 - | --------- - - - - - SSP1 - - - - - | SSP1-STP2 --------- |------------------------ STP2 - --------- Routing: The routing of SS7 Message signalling Units(MSU) is based on the DPC. Message Signalling Units are sent from an originating point code(OPC) to DPC. Each MSU will traverse one or more linksets as it is routed to its final destination. When an MSU arrives at a signalling point and the DPC does not match the signalling point's point code the MSU must be directed toward the DPC. Each signalling point has enough routing information to determine which linkset should be used to transmit the MSU toward its final destination. Route statement: Each ITP Signalling Point has route statements needed to determine which linkset should be used to transmit message signalling units to destinations. Each route statement consists of a destination, a priority and a linkset name. The destination is specified as a combination of DPC and mask. The priority, also know as cost, is used to define the order in which the routes are selected. The linkset name specifies which linkset to use to reach the destination. Route table: Each ITP Signalling Point has a table of routes. These route entries are used to determine which linkset should be selected to transmit message signalling units to a given destination. There are two basic type of routing. The first type is fully-qualified and uses all bits of the target DPC. The other type is summary routing that uses a subset of the bits in the target DPC and is used to represent groups of point codes rather than a single point code. Example of route table entries. Example 1: variant = ITU DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.5/14 3 STP1-STP2 5.5.5/14 7 STP1-STP3 Description: Two route table entries that define a primary route using linkset 'STP1-STP2' and an alternate route using linkset 'STP1-STP3' to point-code 5.5.5. Example 2: variant = ITU DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.5/14 3 STP1-STP2 5.5.5/14 3 STP1-STP3 5.5.5/14 7 STP1-STP4 Description: Two route table entries that define a combined linkset consisting of linkset 'STP1-STP2' and 'STP1-STP3' to point code 5.5.5. An alternate route is also defined using linkset 'STP1-STP4'. Example 3: variant = ANSI DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.0/16 3 STP1-STP2 Description: A route table entry that defines routing to a cluster. The cluster represents all point codes in the range from 5.5.0-5.5.255. Example 4: variant = ANSI DPC/MASK Priority Linkset-name -------- -------- ----------------------- 5.5.0/16 3 STP1-STP3 5.5.5/24 3 STP1-STP2 Description: The mixing of fully-qualified and summary route table entries allow for different routes to be defined for certain DPC in a cluster. In this configuration, the fully-qualified route will be the primary and the summary route will act as a backup. Route table: A group of route table entries used to route MSU for a particular instance of a signalling point. A sample route table. DPC/MASK Priority Linkset-name -------- -------- ----------------------- 0.0.0/0 7 STP1-STP4 5.5.0/16 3 STP1-STP3 5.5.5/24 3 STP1-STP2 . . 122.5.5 5 STP1-STP2 . . 243.200.1 6 STP1-STP3 ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CgrtDisplayPCSI(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )

    if mibBuilder.loadTexts:
        description = "The point code and service indicator information formatted for display. Point code will be formatted based on the variant and the customer defined parameters."


# MIB Managed Objects in the order of their OIDs

_CiscoGrtNotifications_ObjectIdentity = ObjectIdentity
ciscoGrtNotifications = _CiscoGrtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0)
)
_CiscoGrtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGrtMIBObjects = _CiscoGrtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1)
)
_CgrtScalars_ObjectIdentity = ObjectIdentity
cgrtScalars = _CgrtScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1)
)


class _CgrtRouteMaxDynamic_Type(Integer32):
    """Custom type cgrtRouteMaxDynamic based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_CgrtRouteMaxDynamic_Type.__name__ = "Integer32"
_CgrtRouteMaxDynamic_Object = MibScalar
cgrtRouteMaxDynamic = _CgrtRouteMaxDynamic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 7),
    _CgrtRouteMaxDynamic_Type()
)
cgrtRouteMaxDynamic.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtRouteMaxDynamic.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteMaxDynamic.setDescription("The maximum number of dynamic SS7 routes. This object is used to limit the size of the route table by preventing unbounded growth of dynamic entries. Dynamic entries are created when certain MTP3 management messages are received or sent. The removal of dynamic routes is performed periodically and the older dynamic routes are removed until the specified number is reached.")


class _CgrtDestNotifDelayTime_Type(Unsigned32):
    """Custom type cgrtDestNotifDelayTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CgrtDestNotifDelayTime_Type.__name__ = "Unsigned32"
_CgrtDestNotifDelayTime_Object = MibScalar
cgrtDestNotifDelayTime = _CgrtDestNotifDelayTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 11),
    _CgrtDestNotifDelayTime_Type()
)
cgrtDestNotifDelayTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifDelayTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtDestNotifDelayTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtDestNotifDelayTime.setDescription("This object specifies the maximum amount of time to delay before generating the ciscoGrtDestStateChange notification. The delay is introduced to allow multiple destination state changes to be bundled into a single notification. If the value of this object is equal to 0, the device will generate ciscoGrtDestStateChange notification as each route changes states. If the value of this object is greater than 0, the device will not generate notifications as destinations change state. As each destination changes state they are accumulated until the time specified in cgrtDestNotifDelayTime has elapsed or enough state changes have been accumulated to fill up the cgrtDestNotifChanges object. This object is ignored by the agent when the cgrtDestNotifEnabled object is set to the 'false' value.")


class _CgrtDestNotifWindowTime_Type(Integer32):
    """Custom type cgrtDestNotifWindowTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 900),
    )


_CgrtDestNotifWindowTime_Type.__name__ = "Integer32"
_CgrtDestNotifWindowTime_Object = MibScalar
cgrtDestNotifWindowTime = _CgrtDestNotifWindowTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 12),
    _CgrtDestNotifWindowTime_Type()
)
cgrtDestNotifWindowTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifWindowTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtDestNotifWindowTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtDestNotifWindowTime.setDescription("This object specifies the time interval used to monitor the rate of destination state changes notifications. This object in combination with cgrtDestNotifMaxPerWindow is used to determine the notification transit rate and suppress destination state notifications.")


class _CgrtDestNotifMaxPerWindow_Type(Integer32):
    """Custom type cgrtDestNotifMaxPerWindow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 9000),
    )


_CgrtDestNotifMaxPerWindow_Type.__name__ = "Integer32"
_CgrtDestNotifMaxPerWindow_Object = MibScalar
cgrtDestNotifMaxPerWindow = _CgrtDestNotifMaxPerWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 13),
    _CgrtDestNotifMaxPerWindow_Type()
)
cgrtDestNotifMaxPerWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifMaxPerWindow.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtDestNotifMaxPerWindow.setDescription("This object specifies the maximum number of destination state changes that can occur in the time interval specified in the cgrtDestNotifWindowTime object. If additional state changes can occur in the specified time interval the notifications are suppressed.")


class _CgrtDestNotifEnabled_Type(TruthValue):
    """Custom type cgrtDestNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgrtDestNotifEnabled_Type.__name__ = "TruthValue"
_CgrtDestNotifEnabled_Object = MibScalar
cgrtDestNotifEnabled = _CgrtDestNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 14),
    _CgrtDestNotifEnabled_Type()
)
cgrtDestNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtDestNotifEnabled.setDescription("A control to enable or disable ciscoGrtDestStateChange notifications as follows: 'true' Indicates that the ciscoGrtDestStateChange notification should be generated when the state of any destination changes. That is, the notification generation is enabled. 'false' Indicates that ciscoGrtDestStateChange notification generation is disabled.")


class _CgrtMgmtNotifDelayTime_Type(Unsigned32):
    """Custom type cgrtMgmtNotifDelayTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CgrtMgmtNotifDelayTime_Type.__name__ = "Unsigned32"
_CgrtMgmtNotifDelayTime_Object = MibScalar
cgrtMgmtNotifDelayTime = _CgrtMgmtNotifDelayTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 16),
    _CgrtMgmtNotifDelayTime_Type()
)
cgrtMgmtNotifDelayTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifDelayTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtMgmtNotifDelayTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtMgmtNotifDelayTime.setDescription("This object specifies the maximum amount of time to delay before generating the ciscoGrtMgmtStateChange notification. The delay is introduced to allow multiple route state changes to be bundled into a single notification. If the value of this object is equal to 0, the device will generate ciscoGrtMgmtStateChange notification as each route changes states. If the value of this object is greater than 0, the device will not generate notifications as routes change state. As routes change state they are accumulated until the time specified in cgrtMgmtNotifDelayTime has elapsed or enough state changes have been accumulated to fill up the cgrtRouteNotifChanges object. This object is ignored by the agent when the cgrtMgmtNotifEnabled object is set to the 'false' value.")


class _CgrtMgmtNotifWindowTime_Type(Integer32):
    """Custom type cgrtMgmtNotifWindowTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 900),
    )


_CgrtMgmtNotifWindowTime_Type.__name__ = "Integer32"
_CgrtMgmtNotifWindowTime_Object = MibScalar
cgrtMgmtNotifWindowTime = _CgrtMgmtNotifWindowTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 17),
    _CgrtMgmtNotifWindowTime_Type()
)
cgrtMgmtNotifWindowTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifWindowTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtMgmtNotifWindowTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtMgmtNotifWindowTime.setDescription("This object specifies the time interval used to monitor the rate of route state changes notifications. This object in combination with cgrtMgmtNotifMaxPerWindow is used to determine the notification transit rate and suppress route management state notifications.")


class _CgrtMgmtNotifMaxPerWindow_Type(Integer32):
    """Custom type cgrtMgmtNotifMaxPerWindow based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 9000),
    )


_CgrtMgmtNotifMaxPerWindow_Type.__name__ = "Integer32"
_CgrtMgmtNotifMaxPerWindow_Object = MibScalar
cgrtMgmtNotifMaxPerWindow = _CgrtMgmtNotifMaxPerWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 18),
    _CgrtMgmtNotifMaxPerWindow_Type()
)
cgrtMgmtNotifMaxPerWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifMaxPerWindow.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtMgmtNotifMaxPerWindow.setDescription("This object specifies the maximum number of route management state changes that can occur in the time interval specified in the cgrtMgmtNotifWindowTime object. If additional state changes can occur in the specified time interval the notifications are suppressed.")


class _CgrtMgmtNotifEnabled_Type(TruthValue):
    """Custom type cgrtMgmtNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgrtMgmtNotifEnabled_Type.__name__ = "TruthValue"
_CgrtMgmtNotifEnabled_Object = MibScalar
cgrtMgmtNotifEnabled = _CgrtMgmtNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 19),
    _CgrtMgmtNotifEnabled_Type()
)
cgrtMgmtNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtMgmtNotifEnabled.setDescription("A control to enable or disable ciscoGrtMgmtStateChange notifications as follows: 'true' Indicates that the ciscoGrtMgmtStateChange notification should be generated when the state of any route changes. That is, the notification generation is enabled. 'false' Indicates that ciscoGrtMgmtStateChange notification generation is disabled.")


class _CgrtRouteTableLoadNotifEnabled_Type(TruthValue):
    """Custom type cgrtRouteTableLoadNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgrtRouteTableLoadNotifEnabled_Type.__name__ = "TruthValue"
_CgrtRouteTableLoadNotifEnabled_Object = MibScalar
cgrtRouteTableLoadNotifEnabled = _CgrtRouteTableLoadNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 20),
    _CgrtRouteTableLoadNotifEnabled_Type()
)
cgrtRouteTableLoadNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtRouteTableLoadNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteTableLoadNotifEnabled.setDescription("A control to enable or disable ciscoGrtRouteTableLoad notifications as follows: 'true' Indicates that the ciscoGrtRouteTableLoad notification should be generated when the load operations is started or completed. That is, the notification generation is enabled. 'false' Indicates that ciscoGrtRouteTableLoad notification generation is disabled.")
_CgrtDynamicRoutes_Type = Gauge32
_CgrtDynamicRoutes_Object = MibScalar
cgrtDynamicRoutes = _CgrtDynamicRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 21),
    _CgrtDynamicRoutes_Type()
)
cgrtDynamicRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDynamicRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDynamicRoutes.setDescription("The number of dynamic route entries created in response to MTP3 management messages. The maximum number for dynamic route entries is defined by the cgrtRouteMaxDynamic object. When a MTP3 management message is received and this limit is reached the request is dropped. The cgrtDynamicRoutesDropped object will be incremented in these situations.")
_CgrtDynamicRoutesDropped_Type = Counter32
_CgrtDynamicRoutesDropped_Object = MibScalar
cgrtDynamicRoutesDropped = _CgrtDynamicRoutesDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 22),
    _CgrtDynamicRoutesDropped_Type()
)
cgrtDynamicRoutesDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDynamicRoutesDropped.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDynamicRoutesDropped.setDescription("The number of dynamic route entries that could not be created because the limit specified by the cgrtRouteMaxDynamic object had been reached.")


class _CgrtDestNotifWindowTimeRev1_Type(Integer32):
    """Custom type cgrtDestNotifWindowTimeRev1 based on Integer32"""
    defaultValue = 900

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(60, 86400),
    )


_CgrtDestNotifWindowTimeRev1_Type.__name__ = "Integer32"
_CgrtDestNotifWindowTimeRev1_Object = MibScalar
cgrtDestNotifWindowTimeRev1 = _CgrtDestNotifWindowTimeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 23),
    _CgrtDestNotifWindowTimeRev1_Type()
)
cgrtDestNotifWindowTimeRev1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifWindowTimeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestNotifWindowTimeRev1.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtDestNotifWindowTimeRev1.setDescription("This object specifies the time interval used to monitor the rate of destination state changes notifications. This object in combination with cgrtDestNotifMaxPerWindowRev1 is used to determine the notification transit rate and suppress destination state notifications.")


class _CgrtDestNotifMaxPerWindowRev1_Type(Integer32):
    """Custom type cgrtDestNotifMaxPerWindowRev1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 9000),
    )


_CgrtDestNotifMaxPerWindowRev1_Type.__name__ = "Integer32"
_CgrtDestNotifMaxPerWindowRev1_Object = MibScalar
cgrtDestNotifMaxPerWindowRev1 = _CgrtDestNotifMaxPerWindowRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 24),
    _CgrtDestNotifMaxPerWindowRev1_Type()
)
cgrtDestNotifMaxPerWindowRev1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifMaxPerWindowRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestNotifMaxPerWindowRev1.setDescription("This object specifies the maximum number of destination state changes that can occur in the time interval specified in the cgrtDestNotifWindowTimeRev1 object. If additional state changes do occur in the specified time interval the notifications are suppressed.")


class _CgrtDestNotifEnabledRev1_Type(TruthValue):
    """Custom type cgrtDestNotifEnabledRev1 based on TruthValue"""
    defaultValue = 2


_CgrtDestNotifEnabledRev1_Type.__name__ = "TruthValue"
_CgrtDestNotifEnabledRev1_Object = MibScalar
cgrtDestNotifEnabledRev1 = _CgrtDestNotifEnabledRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 25),
    _CgrtDestNotifEnabledRev1_Type()
)
cgrtDestNotifEnabledRev1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtDestNotifEnabledRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestNotifEnabledRev1.setDescription("A control to enable or disable ciscoGrtDestStateChangeRev1 notifications as follows: 'true' Indicates that the ciscoGrtDestStateChangeRev1 notification should be generated when the state of any destination changes. That is, the notification generation is enabled. 'false' Indicates that ciscoGrtDestStateChangeRev1 notification generation is disabled.")


class _CgrtMgmtNotifWindowTimeRev1_Type(Integer32):
    """Custom type cgrtMgmtNotifWindowTimeRev1 based on Integer32"""
    defaultValue = 900

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(60, 86400),
    )


_CgrtMgmtNotifWindowTimeRev1_Type.__name__ = "Integer32"
_CgrtMgmtNotifWindowTimeRev1_Object = MibScalar
cgrtMgmtNotifWindowTimeRev1 = _CgrtMgmtNotifWindowTimeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 26),
    _CgrtMgmtNotifWindowTimeRev1_Type()
)
cgrtMgmtNotifWindowTimeRev1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifWindowTimeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgrtMgmtNotifWindowTimeRev1.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtMgmtNotifWindowTimeRev1.setDescription("This object specifies the time interval used to monitor the rate of route state changes notifications. This object in combination with cgrtMgmtNotifMaxPerWindowRev1 is used to determine the notification transit rate and suppress route management state notifications.")


class _CgrtMgmtNotifMaxPerWindowRev1_Type(Integer32):
    """Custom type cgrtMgmtNotifMaxPerWindowRev1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 9000),
    )


_CgrtMgmtNotifMaxPerWindowRev1_Type.__name__ = "Integer32"
_CgrtMgmtNotifMaxPerWindowRev1_Object = MibScalar
cgrtMgmtNotifMaxPerWindowRev1 = _CgrtMgmtNotifMaxPerWindowRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 27),
    _CgrtMgmtNotifMaxPerWindowRev1_Type()
)
cgrtMgmtNotifMaxPerWindowRev1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifMaxPerWindowRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgrtMgmtNotifMaxPerWindowRev1.setDescription("This object specifies the maximum number of route management state changes that can occur in the time interval specified in the cgrtMgmtNotifWindowTimeRev1 object. If additional state changes can occur in the specified time interval the notifications are suppressed.")


class _CgrtMgmtNotifEnabledRev1_Type(TruthValue):
    """Custom type cgrtMgmtNotifEnabledRev1 based on TruthValue"""
    defaultValue = 2


_CgrtMgmtNotifEnabledRev1_Type.__name__ = "TruthValue"
_CgrtMgmtNotifEnabledRev1_Object = MibScalar
cgrtMgmtNotifEnabledRev1 = _CgrtMgmtNotifEnabledRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 28),
    _CgrtMgmtNotifEnabledRev1_Type()
)
cgrtMgmtNotifEnabledRev1.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtMgmtNotifEnabledRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgrtMgmtNotifEnabledRev1.setDescription("A control to enable or disable ciscoGrtMgmtStateChangeRev1 notifications as follows: 'true' Indicates that the ciscoGrtMgmtStateChangeRev1 notification should be generated when the state of any route changes. That is, the notification generation is enabled. 'false' Indicates that ciscoGrtMgmtStateChangeRev1 notification generation is disabled.")


class _CgrtOrigTableEnabled_Type(TruthValue):
    """Custom type cgrtOrigTableEnabled based on TruthValue"""
    defaultValue = 2


_CgrtOrigTableEnabled_Type.__name__ = "TruthValue"
_CgrtOrigTableEnabled_Object = MibScalar
cgrtOrigTableEnabled = _CgrtOrigTableEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 29),
    _CgrtOrigTableEnabled_Type()
)
cgrtOrigTableEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtOrigTableEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigTableEnabled.setDescription("A control to enable or disable the support of optional cgrtOrigTable. 'true' Enables the OrigTable optional feature. 'false' Disables the OrigTable optional feature.")


class _CgrtPCStatsInterval_Type(Unsigned32):
    """Custom type cgrtPCStatsInterval based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(900, 3600),
    )


_CgrtPCStatsInterval_Type.__name__ = "Unsigned32"
_CgrtPCStatsInterval_Object = MibScalar
cgrtPCStatsInterval = _CgrtPCStatsInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 30),
    _CgrtPCStatsInterval_Type()
)
cgrtPCStatsInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtPCStatsInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgrtPCStatsInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtPCStatsInterval.setDescription("This object indicates the allowed values for the statistics sampling interval. A value of zero is only valid for a single processor platform. For distributed platforms, the value in seconds specifies how often information on measurements will be refreshed on supervisor. The valid range for distributed platforms is from 15 minutes., i.e., 900 seconds to 1 hour.")


class _CgrtNoRouteMSUsNotifEnabled_Type(TruthValue):
    """Custom type cgrtNoRouteMSUsNotifEnabled based on TruthValue"""
    defaultValue = 2


_CgrtNoRouteMSUsNotifEnabled_Type.__name__ = "TruthValue"
_CgrtNoRouteMSUsNotifEnabled_Object = MibScalar
cgrtNoRouteMSUsNotifEnabled = _CgrtNoRouteMSUsNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 31),
    _CgrtNoRouteMSUsNotifEnabled_Type()
)
cgrtNoRouteMSUsNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsNotifEnabled.setDescription("A control to enable or disable ciscoGrtNoRouteMSUDiscards notifications as follows: 'true' Indicates that the ciscoGrtNoRouteMSUDiscards notification generation is enabled. 'false' Indicates that ciscoGrtNoRouteMSUDiscards notification generation is disabled.")


class _CgrtNoRouteMSUsNotifWindowTime_Type(Integer32):
    """Custom type cgrtNoRouteMSUsNotifWindowTime based on Integer32"""
    defaultValue = 900

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CgrtNoRouteMSUsNotifWindowTime_Type.__name__ = "Integer32"
_CgrtNoRouteMSUsNotifWindowTime_Object = MibScalar
cgrtNoRouteMSUsNotifWindowTime = _CgrtNoRouteMSUsNotifWindowTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 1, 32),
    _CgrtNoRouteMSUsNotifWindowTime_Type()
)
cgrtNoRouteMSUsNotifWindowTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsNotifWindowTime.setStatus("current")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsNotifWindowTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsNotifWindowTime.setDescription("This object specifies the time interval used to monitor the ciscoGrtNoRouteMSUDiscards notifications generated for a signalling point instance. The first occurrence of ciscoGrtNoRouteMSUDiscards notifications in this interval is sent and the further occurrences of notifications in this interval are suppressed. At the end of this interval, a notification is sent with total number of MSUs discarded due to routing data error during this interval.")
_CgrtObjects_ObjectIdentity = ObjectIdentity
cgrtObjects = _CgrtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2)
)
_CgrtInstTable_Object = MibTable
cgrtInstTable = _CgrtInstTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cgrtInstTable.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstTable.setDescription("A route table exist per instance of signalling point. This table defines the routes defined for a particular instance.")
_CgrtInstEntry_Object = MibTableRow
cgrtInstEntry = _CgrtInstEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1)
)
cgrtInstEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
)
if mibBuilder.loadTexts:
    cgrtInstEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstEntry.setDescription("A collection of route statements used to forward packets to requested destinations. Each table entry represents a route statement that was either configured or added in response to events in the network.")
_CgrtInstLastChanged_Type = TimeStamp
_CgrtInstLastChanged_Object = MibTableColumn
cgrtInstLastChanged = _CgrtInstLastChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 1),
    _CgrtInstLastChanged_Type()
)
cgrtInstLastChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstLastChanged.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstLastChanged.setDescription("The value of sysUpTime at the time of the last creation or deletion of an entry in the route table defined for this signalling point. If the local network management subsystem is re-initialized, then this object contains the sysUpTime at the time when this occurred. This value can be used to prevent unnecessary walks of the cgrtRouteTable.")
_CgrtInstLastLoadTime_Type = TimeStamp
_CgrtInstLastLoadTime_Object = MibTableColumn
cgrtInstLastLoadTime = _CgrtInstLastLoadTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 2),
    _CgrtInstLastLoadTime_Type()
)
cgrtInstLastLoadTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstLastLoadTime.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstLastLoadTime.setDescription("The value of sysUpTime at the time of the last load of the route table using file format.")
_CgrtInstLoadStatus_Type = CItpTcTableLoadStatus
_CgrtInstLoadStatus_Object = MibTableColumn
cgrtInstLoadStatus = _CgrtInstLoadStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 3),
    _CgrtInstLoadStatus_Type()
)
cgrtInstLoadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstLoadStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstLoadStatus.setDescription("The status of the current load or status from the prior load operation. This object will have a value of loadInProgress while the load operation is in progress. The cgrtInstLastLoadTime contains a timestamp indicating when the load operation is completed.")
_CgrtInstTableName_Type = CItpTcRouteTableName
_CgrtInstTableName_Object = MibTableColumn
cgrtInstTableName = _CgrtInstTableName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 4),
    _CgrtInstTableName_Type()
)
cgrtInstTableName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstTableName.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstTableName.setDescription("The system generated name for the route table for this signalling point instance.")
_CgrtInstLastURL_Type = CItpTcURL
_CgrtInstLastURL_Object = MibTableColumn
cgrtInstLastURL = _CgrtInstLastURL_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 5),
    _CgrtInstLastURL_Type()
)
cgrtInstLastURL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstLastURL.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstLastURL.setDescription("The url used to load route table.")
_CgrtInstNumberDestinations_Type = Gauge32
_CgrtInstNumberDestinations_Object = MibTableColumn
cgrtInstNumberDestinations = _CgrtInstNumberDestinations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 6),
    _CgrtInstNumberDestinations_Type()
)
cgrtInstNumberDestinations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstNumberDestinations.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstNumberDestinations.setUnits("entries")
if mibBuilder.loadTexts:
    cgrtInstNumberDestinations.setDescription("The number of destination in the cgrtDestTable Table.")
_CgrtInstNumberRoutes_Type = Gauge32
_CgrtInstNumberRoutes_Object = MibTableColumn
cgrtInstNumberRoutes = _CgrtInstNumberRoutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 7),
    _CgrtInstNumberRoutes_Type()
)
cgrtInstNumberRoutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstNumberRoutes.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstNumberRoutes.setUnits("entries")
if mibBuilder.loadTexts:
    cgrtInstNumberRoutes.setDescription("The number of routes in the cgrtRouteTable Table.")
_CgrtInstUnknownOrigPCs_Type = Counter32
_CgrtInstUnknownOrigPCs_Object = MibTableColumn
cgrtInstUnknownOrigPCs = _CgrtInstUnknownOrigPCs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 8),
    _CgrtInstUnknownOrigPCs_Type()
)
cgrtInstUnknownOrigPCs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstUnknownOrigPCs.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstUnknownOrigPCs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtInstUnknownOrigPCs.setDescription("The number of MSUs with unknown origination point codes arrived to this signalling point instance. MSUs originated from local pointcode will not be counted as unknown OPCs.")
_CgrtInstNoRouteDrops_Type = Counter32
_CgrtInstNoRouteDrops_Object = MibTableColumn
cgrtInstNoRouteDrops = _CgrtInstNoRouteDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 1, 1, 9),
    _CgrtInstNoRouteDrops_Type()
)
cgrtInstNoRouteDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtInstNoRouteDrops.setStatus("current")
if mibBuilder.loadTexts:
    cgrtInstNoRouteDrops.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtInstNoRouteDrops.setReference("ANSI GR-82-CORE 6.4.2 System Total Measurements Item 32.")
if mibBuilder.loadTexts:
    cgrtInstNoRouteDrops.setDescription("The number of MSUs dropped due to no corresponding entry in the destination table for this signalling point instance Q752/5.5.")
_CgrtDestTable_Object = MibTable
cgrtDestTable = _CgrtDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cgrtDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestTable.setDescription("The destination table provides state information on the ability to route MTP packets to a particular destination point code.")
_CgrtDestEntry_Object = MibTableRow
cgrtDestEntry = _CgrtDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1)
)
cgrtDestEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteDpc"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteMask"),
)
if mibBuilder.loadTexts:
    cgrtDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestEntry.setDescription("Each table entry represents a specific destination point code(DPC).")


class _CgrtDestStatus_Type(Integer32):
    """Custom type cgrtDestStatus based on Integer32"""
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
          ("accessible", 2),
          ("inaccessible", 3),
          ("restricted", 4))
    )


_CgrtDestStatus_Type.__name__ = "Integer32"
_CgrtDestStatus_Object = MibTableColumn
cgrtDestStatus = _CgrtDestStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 1),
    _CgrtDestStatus_Type()
)
cgrtDestStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestStatus.setDescription("List of the possible route state values. 'unknown' : A destination state of unknown occurs when the destination is a summary route. Unknown state is presented to indicate the protocols do not exchange state information for summary routes in certain configurations. 'accessible' : The destination can be reached by one or more routes specified for the destination. When summary routing is enabled, a destination status will also depend on route table entries that specify less specific matches. See Example 4 in the DESCRIPTION section for such a configuration. 'inaccessible' : Destination can not be reached by any route known to this signalling point. 'restricted' : Traffic has been restricted from being sent to the destination. The restricted state indicates that the primary route for the destination is unavailable or that it is impacted by some network event or failure of resource.")


class _CgrtDestCongestion_Type(Unsigned32):
    """Custom type cgrtDestCongestion based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_CgrtDestCongestion_Type.__name__ = "Unsigned32"
_CgrtDestCongestion_Object = MibTableColumn
cgrtDestCongestion = _CgrtDestCongestion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 2),
    _CgrtDestCongestion_Type()
)
cgrtDestCongestion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestCongestion.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestCongestion.setReference("ITU Q.704 Signalling network functions and messages. ANSI T1.111 Telecommunications - Signalling system No. 7 (SS7)-Signalling network functions and messages 2.3.5.2.")
if mibBuilder.loadTexts:
    cgrtDestCongestion.setDescription("The congestion status of this destination. The value indicates congestion on one or more links in one of the linksets used to route traffic to the signalling point specified by the cgrtRouteDpc object. 0 is the least congestion level, 3 is the highest congestion level.")
_CgrtDestAccessibleSeconds_Type = Counter32
_CgrtDestAccessibleSeconds_Object = MibTableColumn
cgrtDestAccessibleSeconds = _CgrtDestAccessibleSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 3),
    _CgrtDestAccessibleSeconds_Type()
)
cgrtDestAccessibleSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestAccessibleSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestAccessibleSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtDestAccessibleSeconds.setDescription("Duration in seconds that this destination was in the accessible state.")
_CgrtDestInaccessibleSeconds_Type = Counter32
_CgrtDestInaccessibleSeconds_Object = MibTableColumn
cgrtDestInaccessibleSeconds = _CgrtDestInaccessibleSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 4),
    _CgrtDestInaccessibleSeconds_Type()
)
cgrtDestInaccessibleSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestInaccessibleSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestInaccessibleSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtDestInaccessibleSeconds.setDescription("Duration in seconds that this destination was in the inaccessible state.")
_CgrtDestRestrictedSeconds_Type = Counter32
_CgrtDestRestrictedSeconds_Object = MibTableColumn
cgrtDestRestrictedSeconds = _CgrtDestRestrictedSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 5),
    _CgrtDestRestrictedSeconds_Type()
)
cgrtDestRestrictedSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestRestrictedSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestRestrictedSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtDestRestrictedSeconds.setDescription("Duration in seconds that this destination was in the restricted state.")
_CgrtDestMSUsOut_Type = Counter32
_CgrtDestMSUsOut_Object = MibTableColumn
cgrtDestMSUsOut = _CgrtDestMSUsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 6),
    _CgrtDestMSUsOut_Type()
)
cgrtDestMSUsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestMSUsOut.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestMSUsOut.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestMSUsOut.setDescription("The number of MSUs that were queued to linkset for transmission to this destination. Management MSUs that originate from this signalling point are also counted. It is important to note that, in rare cases, MSU discards due to any abnormal system resource error conditions may be included in this count.")
_CgrtDestOctetsOut_Type = Counter64
_CgrtDestOctetsOut_Object = MibTableColumn
cgrtDestOctetsOut = _CgrtDestOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 7),
    _CgrtDestOctetsOut_Type()
)
cgrtDestOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestOctetsOut.setUnits("octets")
if mibBuilder.loadTexts:
    cgrtDestOctetsOut.setDescription("The number of Octets in MSUs that were queued to linkset for transmission to this destination. It is important to note that, in rare cases, octets discarded due to any abnormal system resource error conditions may be included in this count.")
_CgrtDestMSUsIn_Type = Counter32
_CgrtDestMSUsIn_Object = MibTableColumn
cgrtDestMSUsIn = _CgrtDestMSUsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 8),
    _CgrtDestMSUsIn_Type()
)
cgrtDestMSUsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestMSUsIn.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestMSUsIn.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestMSUsIn.setDescription("The number of MSUs that arrived to this signalling point bound for this destination. This includes the received as well as blocked MSUs.")
_CgrtDestOctetsIn_Type = Counter64
_CgrtDestOctetsIn_Object = MibTableColumn
cgrtDestOctetsIn = _CgrtDestOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 9),
    _CgrtDestOctetsIn_Type()
)
cgrtDestOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestOctetsIn.setUnits("octets")
if mibBuilder.loadTexts:
    cgrtDestOctetsIn.setDescription("The number of Octets in MSUs that arrived to this signalling point bound for this destination.")
_CgrtDestInaccessibleDrops_Type = Counter32
_CgrtDestInaccessibleDrops_Object = MibTableColumn
cgrtDestInaccessibleDrops = _CgrtDestInaccessibleDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 10),
    _CgrtDestInaccessibleDrops_Type()
)
cgrtDestInaccessibleDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestInaccessibleDrops.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestInaccessibleDrops.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestInaccessibleDrops.setDescription("The number of MSUs dropped for this destination due to inaccessible route state.")
_CgrtDestRestrictedMSUs_Type = Counter32
_CgrtDestRestrictedMSUs_Object = MibTableColumn
cgrtDestRestrictedMSUs = _CgrtDestRestrictedMSUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 11),
    _CgrtDestRestrictedMSUs_Type()
)
cgrtDestRestrictedMSUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestRestrictedMSUs.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestRestrictedMSUs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestRestrictedMSUs.setDescription("The number of MSUs transferred for this destination during a restricted route state.")
_CgrtDestCongestionDrops_Type = Counter32
_CgrtDestCongestionDrops_Object = MibTableColumn
cgrtDestCongestionDrops = _CgrtDestCongestionDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 12),
    _CgrtDestCongestionDrops_Type()
)
cgrtDestCongestionDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestCongestionDrops.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestCongestionDrops.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestCongestionDrops.setDescription("The number of MSUs dropped for this destination due to local and remote congestion.")
_CgrtDestDisplay_Type = CItpTcDisplayPC
_CgrtDestDisplay_Object = MibTableColumn
cgrtDestDisplay = _CgrtDestDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 2, 1, 13),
    _CgrtDestDisplay_Type()
)
cgrtDestDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestDisplay.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestDisplay.setDescription("The destination point code in display format.")
_CgrtRouteTable_Object = MibTable
cgrtRouteTable = _CgrtRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cgrtRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteTable.setDescription("The route table for determining the linkset that a packet must traverse to arrive at its destination given by the destination point code.")
_CgrtRouteEntry_Object = MibTableRow
cgrtRouteEntry = _CgrtRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1)
)
cgrtRouteEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteDpc"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteMask"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteDestLsCost"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteDestLinkset"),
)
if mibBuilder.loadTexts:
    cgrtRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteEntry.setDescription("Each table entry represents a configured route statement.")
_CgrtRouteDpc_Type = CItpTcPointCode
_CgrtRouteDpc_Object = MibTableColumn
cgrtRouteDpc = _CgrtRouteDpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 1),
    _CgrtRouteDpc_Type()
)
cgrtRouteDpc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgrtRouteDpc.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteDpc.setDescription("The destination point code.")


class _CgrtRouteMask_Type(Unsigned32):
    """Custom type cgrtRouteMask based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CgrtRouteMask_Type.__name__ = "Unsigned32"
_CgrtRouteMask_Object = MibTableColumn
cgrtRouteMask = _CgrtRouteMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 2),
    _CgrtRouteMask_Type()
)
cgrtRouteMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgrtRouteMask.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteMask.setDescription("The mask used to define which part of cgrtRouteDpc is significant when comparing the cgrtRouteDpc to the destination code point in the packet to be routed.")


class _CgrtRouteDestLsCost_Type(Unsigned32):
    """Custom type cgrtRouteDestLsCost based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 9),
    )


_CgrtRouteDestLsCost_Type.__name__ = "Unsigned32"
_CgrtRouteDestLsCost_Object = MibTableColumn
cgrtRouteDestLsCost = _CgrtRouteDestLsCost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 3),
    _CgrtRouteDestLsCost_Type()
)
cgrtRouteDestLsCost.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgrtRouteDestLsCost.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteDestLsCost.setDescription("The cost assigned to this linkset matching this route. Higher numbers represent higher cost.")
_CgrtRouteDestLinkset_Type = CItpTcLinksetId
_CgrtRouteDestLinkset_Object = MibTableColumn
cgrtRouteDestLinkset = _CgrtRouteDestLinkset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 4),
    _CgrtRouteDestLinkset_Type()
)
cgrtRouteDestLinkset.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgrtRouteDestLinkset.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteDestLinkset.setDescription("The linkset that the packet is to be forwarded to on matching this route.")
_CgrtRouteQos_Type = CItpTcQos
_CgrtRouteQos_Object = MibTableColumn
cgrtRouteQos = _CgrtRouteQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 5),
    _CgrtRouteQos_Type()
)
cgrtRouteQos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgrtRouteQos.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteQos.setDescription("The quality of service classification to be assigned to the IP packets used to transport the SS7 messages. The value to specify for packets when they will be transported on SCTP/IP based linkset.")


class _CgrtRouteStatus_Type(Integer32):
    """Custom type cgrtRouteStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("available", 2),
          ("restricted", 3),
          ("unavailable", 4),
          ("deleted", 5))
    )


_CgrtRouteStatus_Type.__name__ = "Integer32"
_CgrtRouteStatus_Object = MibTableColumn
cgrtRouteStatus = _CgrtRouteStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 6),
    _CgrtRouteStatus_Type()
)
cgrtRouteStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgrtRouteStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteStatus.setDescription("List of the possible route status values. These values are determine using the status of the linkset specified in this route and the route management status. 'unknown' : Status can not be determined. 'available' : Route is available. 'restricted' : Traffic is restricted on route. 'unavailable' : Route is unable to service traffic. 'deleted' : Route has been removed.")


class _CgrtRouteMgmtStatus_Type(Integer32):
    """Custom type cgrtRouteMgmtStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("allowed", 2),
          ("restricted", 3),
          ("prohibited", 4),
          ("deleted", 5))
    )


_CgrtRouteMgmtStatus_Type.__name__ = "Integer32"
_CgrtRouteMgmtStatus_Object = MibTableColumn
cgrtRouteMgmtStatus = _CgrtRouteMgmtStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 7),
    _CgrtRouteMgmtStatus_Type()
)
cgrtRouteMgmtStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgrtRouteMgmtStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteMgmtStatus.setDescription("List of the possible route management route status values. Route management status are received in transfer-allowed(TFA), transfer-prohibited(TFP), transfer-restricted(TFR), transfer-cluster-allowed(TCA), transfer-cluster-prohibited(TCP) and transfer-cluster-restricted(TFR) management messages. 'unknown' : Status can not be determined. 'allowed' : traffic is allowed. 'restricted' : Traffic is restricted on route. 'prohibited' : Route is prohibited from providing traffic. 'deleted' : Route has been removed.")
_CgrtRouteDynamic_Type = TruthValue
_CgrtRouteDynamic_Object = MibTableColumn
cgrtRouteDynamic = _CgrtRouteDynamic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 8),
    _CgrtRouteDynamic_Type()
)
cgrtRouteDynamic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtRouteDynamic.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteDynamic.setDescription("Routes are either static or dynamic. Static routes are created based on configuration information specified by an administrator. Dynamic routes are created as a by product of an network event in certain situations. Dynamic routes are only created when summary routing has been activated. This object indicates whether this route entry is dynamic or static. 'true' - dynamic route 'false' - static route")


class _CgrtRouteType_Type(Integer32):
    """Custom type cgrtRouteType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("static", 1),
          ("cluster", 2),
          ("summary", 3),
          ("xlist", 4),
          ("shadow", 5),
          ("management", 6),
          ("alias", 7))
    )


_CgrtRouteType_Type.__name__ = "Integer32"
_CgrtRouteType_Object = MibTableColumn
cgrtRouteType = _CgrtRouteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 9),
    _CgrtRouteType_Type()
)
cgrtRouteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtRouteType.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteType.setDescription(" When summary or cluster routes are specified this field will provide additional information about the fully qualified routes within the specified clusters. Since, summary or cluster routes represent a group of destinations it is necessary to collect and maintain status information on routes that are not available. Additional, route statements are created dynamically whenever a TFP or TFR is received on a fully qualified route represented by a defined summary route. There are three four types of dynamic route as follows. List of the possible route status values. 'unknown': Undefined type of route. 'static': A fully-qualified route configured by system administrator. 'cluster': An ANSI cluster route. A DPC and mask with length of 16 bits configured by system administrator. 'summary': An DPC and a mask with length 0-10 for ITU and 0-15,17-23 for ANSI. A summary route is configured by a system administrator. 'xlist': This route is dynamic and is create whenever TFP or TFR is received for a point-code represented by a ANSI cluster route. 'shadow': When a TFP or TFR is received for a point-code represented by a summary or cluster route all route statements specified for the summary or cluster destination are copied. These new routes appear under the specific fully-qualified destination. The route will be marked as a shadow when a TFP or TFR has not been received for that particular route. 'management' : When a TFP or TFR is received for a point-code represented by a summary route all route statements specified for the summary destination are copied. The new routes appear under the fully-qualified destination specified in the TFR or TFP. The route specified in the TFR or TFP will be marked as a dynamic to indicate that MTP3 route management information is available for this route. 'alias': Route statement is created in response to conversion statements defined to alias point-codes across networks.")


class _CgrtRouteAdminStatus_Type(Integer32):
    """Custom type cgrtRouteAdminStatus based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("unknown", 1),
          ("available", 2),
          ("restricted", 3),
          ("unavailable", 4),
          ("deleted", 5))
    )


_CgrtRouteAdminStatus_Type.__name__ = "Integer32"
_CgrtRouteAdminStatus_Object = MibTableColumn
cgrtRouteAdminStatus = _CgrtRouteAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 10),
    _CgrtRouteAdminStatus_Type()
)
cgrtRouteAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgrtRouteAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteAdminStatus.setDescription("List of the possible administration route status values. 'none' : none. 'unknown' : Status can not be determined. 'available' : Route is available. 'restricted' : Traffic is restricted on route. 'unavailable' : Route is unable to service traffic. 'deleted' : Route has been removed. When the cgrtRouteAdminStatus object is set to the none value the cgrtRouteStatus status will be based on the cgrtRouteMgmtStatus and linkset availability. Otherwise the cgrtRouteStatus will be set to the value specified in cgrtRouteAdminStatus object.")
_CgrtRouteRowStatus_Type = RowStatus
_CgrtRouteRowStatus_Object = MibTableColumn
cgrtRouteRowStatus = _CgrtRouteRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 11),
    _CgrtRouteRowStatus_Type()
)
cgrtRouteRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgrtRouteRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteRowStatus.setDescription("The object is used by a management station to create, modify or delete the row entry in cgspPointCodeTable following the RowStatus textual convention. The only object available for modification is the cgrtRouteAdminStatus object.")
_CgrtRouteAllowedSeconds_Type = Counter32
_CgrtRouteAllowedSeconds_Object = MibTableColumn
cgrtRouteAllowedSeconds = _CgrtRouteAllowedSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 12),
    _CgrtRouteAllowedSeconds_Type()
)
cgrtRouteAllowedSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtRouteAllowedSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteAllowedSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtRouteAllowedSeconds.setDescription("Duration in seconds during which forwarding was allowed for this route.")
_CgrtRouteRestrictedSeconds_Type = Counter32
_CgrtRouteRestrictedSeconds_Object = MibTableColumn
cgrtRouteRestrictedSeconds = _CgrtRouteRestrictedSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 13),
    _CgrtRouteRestrictedSeconds_Type()
)
cgrtRouteRestrictedSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtRouteRestrictedSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteRestrictedSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtRouteRestrictedSeconds.setDescription("Duration in seconds during which forwarding was restricted for this route.")
_CgrtRouteProhibitedSeconds_Type = Counter32
_CgrtRouteProhibitedSeconds_Object = MibTableColumn
cgrtRouteProhibitedSeconds = _CgrtRouteProhibitedSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 14),
    _CgrtRouteProhibitedSeconds_Type()
)
cgrtRouteProhibitedSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtRouteProhibitedSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteProhibitedSeconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtRouteProhibitedSeconds.setDescription("Duration in seconds during which forwarding was prohibited for this route.")
_CgrtRouteDisplay_Type = CItpTcDisplayPC
_CgrtRouteDisplay_Object = MibTableColumn
cgrtRouteDisplay = _CgrtRouteDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 3, 1, 15),
    _CgrtRouteDisplay_Type()
)
cgrtRouteDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtRouteDisplay.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteDisplay.setDescription("The destination point code associated with the route in display format.")
_CgrtNotificationsInfo_ObjectIdentity = ObjectIdentity
cgrtNotificationsInfo = _CgrtNotificationsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4)
)
_CgrtDestNotifSupFlag_Type = TruthValue
_CgrtDestNotifSupFlag_Object = MibScalar
cgrtDestNotifSupFlag = _CgrtDestNotifSupFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 1),
    _CgrtDestNotifSupFlag_Type()
)
cgrtDestNotifSupFlag.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtDestNotifSupFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtDestNotifSupFlag.setDescription("A flag to indicate whether destination notifications notifications have been suppressed in the current time interval specified by the cgrtDestNotifWindowTime object. 'true' Indicates that the device has suppressed the sending of ciscoGrtDestStateChange notifications for the remainder of the time interval. 'false' Indicates that the device has not suppressed the sending of ciscoGrtDestStateChange notifications in the current time interval.")


class _CgrtDestNotifChanges_Type(OctetString):
    """Custom type cgrtDestNotifChanges based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CgrtDestNotifChanges_Type.__name__ = "OctetString"
_CgrtDestNotifChanges_Object = MibScalar
cgrtDestNotifChanges = _CgrtDestNotifChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 2),
    _CgrtDestNotifChanges_Type()
)
cgrtDestNotifChanges.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtDestNotifChanges.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtDestNotifChanges.setReference("ITU Q752 Table 4 Item 9 - Unavailablity of routeset to particular destination and Telcordia GR-3053-CORE R5-127 SS7 Route Set Remote Congestion")
if mibBuilder.loadTexts:
    cgrtDestNotifChanges.setDescription("This object contains a list of destination state changes accumulated until the list is full or the time interval specified in cgrtDestNotifDelayTime has passed. It consists of one or more tuples packed together in the format of '<tuple1><tuple2>...<tuple15>'. Each tuple consist of 36 octets in the following format. '<cgspInstNetwork> 20 octets null padded <cgrtRouteDpc> 4 octets <cgrtRouteMask> 4 octets <cgrtDestStatus> 4 octets <cgrtDestCongestion> 4 octets The cgrtRouteDpc, cgrtRouteMask cgrtDestStatus, cgrtDestCongestion and cgrtDestAdminState are encoded in network byte order. The maximum number of tuples is 7.")
_CgrtMgmtNotifSupFlag_Type = TruthValue
_CgrtMgmtNotifSupFlag_Object = MibScalar
cgrtMgmtNotifSupFlag = _CgrtMgmtNotifSupFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 3),
    _CgrtMgmtNotifSupFlag_Type()
)
cgrtMgmtNotifSupFlag.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtMgmtNotifSupFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtMgmtNotifSupFlag.setDescription("A flag to indicate whether management route notifications have been suppressed in the current time interval specified by the cgrtMgmtNotifWindowTime object. 'true' Indicates that the device has suppressed the sending of ciscoGrtDestStateChange notifications for the remainder of the time interval. 'false' Indicates that the device has not suppressed the sending of ciscoGrtMgmtStateChange notifications in the current time interval.")


class _CgrtMgmtNotifChanges_Type(OctetString):
    """Custom type cgrtMgmtNotifChanges based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CgrtMgmtNotifChanges_Type.__name__ = "OctetString"
_CgrtMgmtNotifChanges_Object = MibScalar
cgrtMgmtNotifChanges = _CgrtMgmtNotifChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 4),
    _CgrtMgmtNotifChanges_Type()
)
cgrtMgmtNotifChanges.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtMgmtNotifChanges.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgrtMgmtNotifChanges.setDescription("This object contains a list of management route state changes accumulated until the list is full or the time interval specified in cgrtMgmtNotifDelayTime has passed. It consists of one or more tuples packed together in the format of '<tuple1><tuple2>...<tuple6>'. Each tuple consist of 68 octets in the following format. '<cgspInstNetwork> 20 octets null padded <cgrtRouteDpc> 4 octets <cgrtRouteMask> 4 octets <cgrtRouteDestLsCost> 4 octets <cgrtRouteDestLinkset> 20 octets null padded <cgrtRouteStatus> 4 octets <cgrtRouteMgmtStatus> 4 octets <cgrtRouteDynamic> 4 octets <cgrtRouteAdminStatus> 4 octets' The cgrtRouteDpc, cgrtRouteMask, cgrtRouteDestLsCost, cgrtRouteStatus, cgrtRouteMgmtStatus, cgrtRouteDynamic and cgrtRouteAdminStatus are encoded in network byte order. The maximum number of tuples is 3.")
_CgrtDestNotifSuppressed_Type = Counter32
_CgrtDestNotifSuppressed_Object = MibScalar
cgrtDestNotifSuppressed = _CgrtDestNotifSuppressed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 5),
    _CgrtDestNotifSuppressed_Type()
)
cgrtDestNotifSuppressed.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtDestNotifSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestNotifSuppressed.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgrtDestNotifSuppressed.setDescription("Number of ciscoGrtDestStateChangeRev1 notifications suppressed for the specific cgrtDestNotifWindowTimeRev1 duration.")
_CgrtRouteNotifSuppressed_Type = Counter32
_CgrtRouteNotifSuppressed_Object = MibScalar
cgrtRouteNotifSuppressed = _CgrtRouteNotifSuppressed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 6),
    _CgrtRouteNotifSuppressed_Type()
)
cgrtRouteNotifSuppressed.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtRouteNotifSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    cgrtRouteNotifSuppressed.setUnits("occurrences")
if mibBuilder.loadTexts:
    cgrtRouteNotifSuppressed.setDescription("Number of ciscoGrtMgmtStateChangeRev1 notifications suppressed for the specific cgrtRouteNotifWindowTimeRev1 duration.")
_CgrtNoRouteMSUsInterval_Type = Unsigned32
_CgrtNoRouteMSUsInterval_Object = MibScalar
cgrtNoRouteMSUsInterval = _CgrtNoRouteMSUsInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 7),
    _CgrtNoRouteMSUsInterval_Type()
)
cgrtNoRouteMSUsInterval.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cgrtNoRouteMSUsInterval.setDescription("Duration elapsed since the start of cgrtNoRouteMSUsNotifWindowTime interval. This duration value can range from 0 upto cgrtNoRouteMSUsNotifWindowTime. For the notifications generated at the end of the interval, this value will be equal to cgrtNoRouteMSUsNotifWindowTime.")
_CgrtIntervalNoRouteMSUs_Type = Unsigned32
_CgrtIntervalNoRouteMSUs_Object = MibScalar
cgrtIntervalNoRouteMSUs = _CgrtIntervalNoRouteMSUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 4, 8),
    _CgrtIntervalNoRouteMSUs_Type()
)
cgrtIntervalNoRouteMSUs.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgrtIntervalNoRouteMSUs.setStatus("current")
if mibBuilder.loadTexts:
    cgrtIntervalNoRouteMSUs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtIntervalNoRouteMSUs.setDescription("Number of MSUs discarded due to routing data error in this specific cgspNoRouteMSUsInterval interval.")
_CgrtOrigTable_Object = MibTable
cgrtOrigTable = _CgrtOrigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cgrtOrigTable.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigTable.setDescription("The origination table provides information on the incoming MTP packets from a particular origination point code.")
_CgrtOrigEntry_Object = MibTableRow
cgrtOrigEntry = _CgrtOrigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 5, 1)
)
cgrtOrigEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtOrigPC"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteMask"),
)
if mibBuilder.loadTexts:
    cgrtOrigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigEntry.setDescription("Each table entry represents a specific origination point code(OPC).")
_CgrtOrigPC_Type = CItpTcPointCode
_CgrtOrigPC_Object = MibTableColumn
cgrtOrigPC = _CgrtOrigPC_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 5, 1, 1),
    _CgrtOrigPC_Type()
)
cgrtOrigPC.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgrtOrigPC.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigPC.setDescription("The origination point code.")
_CgrtOrigMSUs_Type = Counter32
_CgrtOrigMSUs_Object = MibTableColumn
cgrtOrigMSUs = _CgrtOrigMSUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 5, 1, 2),
    _CgrtOrigMSUs_Type()
)
cgrtOrigMSUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtOrigMSUs.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigMSUs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtOrigMSUs.setDescription("The number of incoming MSUs from this origination.")
_CgrtOrigOctets_Type = Counter64
_CgrtOrigOctets_Object = MibTableColumn
cgrtOrigOctets = _CgrtOrigOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 5, 1, 3),
    _CgrtOrigOctets_Type()
)
cgrtOrigOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtOrigOctets.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cgrtOrigOctets.setDescription("The number of incoming octets from this origination.")
_CgrtOrigDisplay_Type = CItpTcDisplayPC
_CgrtOrigDisplay_Object = MibTableColumn
cgrtOrigDisplay = _CgrtOrigDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 5, 1, 4),
    _CgrtOrigDisplay_Type()
)
cgrtOrigDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtOrigDisplay.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigDisplay.setDescription("The origination point code associated with the table entry in display format.")
_CgrtDestSITable_Object = MibTable
cgrtDestSITable = _CgrtDestSITable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cgrtDestSITable.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSITable.setDescription("The Destination Service Indicator table contains information about the number of MSUs and octets at the MTP3 transport layer for a specific destination and service indicator. The information is collected from both directions. This provides the granularity of information required by Q752 table 6.")
_CgrtDestSIEntry_Object = MibTableRow
cgrtDestSIEntry = _CgrtDestSIEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1)
)
cgrtDestSIEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteDpc"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteMask"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtMtp3SI"),
)
if mibBuilder.loadTexts:
    cgrtDestSIEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSIEntry.setDescription("Each table entry represents a specific destination point code(DPC) and Service Indicator(SI).")
_CgrtMtp3SI_Type = CItpTcServiceIndicator
_CgrtMtp3SI_Object = MibTableColumn
cgrtMtp3SI = _CgrtMtp3SI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1, 1),
    _CgrtMtp3SI_Type()
)
cgrtMtp3SI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgrtMtp3SI.setStatus("current")
if mibBuilder.loadTexts:
    cgrtMtp3SI.setDescription("The service indicator.")
_CgrtDestSIMSUsOut_Type = Counter32
_CgrtDestSIMSUsOut_Object = MibTableColumn
cgrtDestSIMSUsOut = _CgrtDestSIMSUsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1, 2),
    _CgrtDestSIMSUsOut_Type()
)
cgrtDestSIMSUsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestSIMSUsOut.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSIMSUsOut.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestSIMSUsOut.setDescription("The number of outgoing MSUs that were queued to linkset for transmission to this specific destination and service indicator. Management MSUs that originate from this signalling point are also counted. It is important to note that, in rare cases, MSU discards due to any abnormal system resource error conditions may be included in this count.")
_CgrtDestSIOctetsOut_Type = Counter64
_CgrtDestSIOctetsOut_Object = MibTableColumn
cgrtDestSIOctetsOut = _CgrtDestSIOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1, 3),
    _CgrtDestSIOctetsOut_Type()
)
cgrtDestSIOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestSIOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSIOctetsOut.setUnits("octets")
if mibBuilder.loadTexts:
    cgrtDestSIOctetsOut.setDescription("The number of outgoing octets that were queued to linkset for transmission to this specific destination and service indicator. It is important to note that, in rare cases, octets discarded due to any abnormal system resource error conditions may be included in this count.")
_CgrtDestSIMSUsIn_Type = Counter32
_CgrtDestSIMSUsIn_Object = MibTableColumn
cgrtDestSIMSUsIn = _CgrtDestSIMSUsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1, 4),
    _CgrtDestSIMSUsIn_Type()
)
cgrtDestSIMSUsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestSIMSUsIn.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSIMSUsIn.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtDestSIMSUsIn.setDescription("The number of incoming MSUs for this specific destination and service indicator. This includes the received as well as blocked MSUs.")
_CgrtDestSIOctetsIn_Type = Counter64
_CgrtDestSIOctetsIn_Object = MibTableColumn
cgrtDestSIOctetsIn = _CgrtDestSIOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1, 5),
    _CgrtDestSIOctetsIn_Type()
)
cgrtDestSIOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestSIOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSIOctetsIn.setUnits("octets")
if mibBuilder.loadTexts:
    cgrtDestSIOctetsIn.setDescription("The number of incoming octets for this specific destination and service indicator.")
_CgrtDestSIDisplay_Type = CgrtDisplayPCSI
_CgrtDestSIDisplay_Object = MibTableColumn
cgrtDestSIDisplay = _CgrtDestSIDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 6, 1, 6),
    _CgrtDestSIDisplay_Type()
)
cgrtDestSIDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtDestSIDisplay.setStatus("current")
if mibBuilder.loadTexts:
    cgrtDestSIDisplay.setDescription("The destination point code and service indicator associated with the table entry in display format.")
_CgrtOrigSITable_Object = MibTable
cgrtOrigSITable = _CgrtOrigSITable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cgrtOrigSITable.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigSITable.setDescription("The Origination Service Indicator table contains information about the number of incoming MSUs and octets at the MTP3 transport layer from a specific origination and service indicator. This provides the granularity of information required by Q752 table 6.")
_CgrtOrigSIEntry_Object = MibTableRow
cgrtOrigSIEntry = _CgrtOrigSIEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 7, 1)
)
cgrtOrigSIEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtOrigPC"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtRouteMask"),
    (0, "CISCO-ITP-GRT-MIB", "cgrtMtp3SI"),
)
if mibBuilder.loadTexts:
    cgrtOrigSIEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigSIEntry.setDescription("Each table entry represents a specific origination point code(OPC) and Service Indicator(SI).")
_CgrtOrigSIMSUs_Type = Counter32
_CgrtOrigSIMSUs_Object = MibTableColumn
cgrtOrigSIMSUs = _CgrtOrigSIMSUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 7, 1, 1),
    _CgrtOrigSIMSUs_Type()
)
cgrtOrigSIMSUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtOrigSIMSUs.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigSIMSUs.setUnits("MSUs")
if mibBuilder.loadTexts:
    cgrtOrigSIMSUs.setDescription("The number of incoming MSUs for this specific origination and service indicator.")
_CgrtOrigSIOctets_Type = Counter64
_CgrtOrigSIOctets_Object = MibTableColumn
cgrtOrigSIOctets = _CgrtOrigSIOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 7, 1, 2),
    _CgrtOrigSIOctets_Type()
)
cgrtOrigSIOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtOrigSIOctets.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigSIOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cgrtOrigSIOctets.setDescription("The number of incoming MSUs for this specific origination and service indicator.")
_CgrtOrigSIDisplay_Type = CgrtDisplayPCSI
_CgrtOrigSIDisplay_Object = MibTableColumn
cgrtOrigSIDisplay = _CgrtOrigSIDisplay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 1, 2, 7, 1, 3),
    _CgrtOrigSIDisplay_Type()
)
cgrtOrigSIDisplay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgrtOrigSIDisplay.setStatus("current")
if mibBuilder.loadTexts:
    cgrtOrigSIDisplay.setDescription("The origination point code and service indicator associated with the table entry in display format.")
_CiscoGrtMIBConform_ObjectIdentity = ObjectIdentity
ciscoGrtMIBConform = _CiscoGrtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2)
)
_CiscoGrtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGrtMIBCompliances = _CiscoGrtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 1)
)
_CiscoGrtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGrtMIBGroups = _CiscoGrtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2)
)

# Managed Objects groups

ciscoGrtInstGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 1)
)
ciscoGrtInstGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtInstLastChanged"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstLastLoadTime"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstLoadStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstTableName"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstLastURL"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstNumberDestinations"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstNumberRoutes"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteTableLoadNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoGrtInstGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtInstGroup.setDescription("SS7 route instance group.")

ciscoGrtDestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 2)
)
ciscoGrtDestGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtDestNotifDelayTime"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifWindowTime"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifMaxPerWindow"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifEnabled"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifSupFlag"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifChanges"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestCongestion"))
)
if mibBuilder.loadTexts:
    ciscoGrtDestGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGrtDestGroup.setDescription("SS7 Destination group.")

ciscoGrtRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 3)
)
ciscoGrtRouteGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtRouteMaxDynamic"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifDelayTime"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifWindowTime"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifMaxPerWindow"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifEnabled"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifSupFlag"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifChanges"),
        ("CISCO-ITP-GRT-MIB", "cgrtDynamicRoutes"),
        ("CISCO-ITP-GRT-MIB", "cgrtDynamicRoutesDropped"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteQos"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteMgmtStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteDynamic"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteType"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteAdminStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGrtRouteGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGrtRouteGroup.setDescription("SS7 Route group.")

ciscoGrtScalarsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 5)
)
ciscoGrtScalarsGroup.setObjects(
    ("CISCO-ITP-GRT-MIB", "cgrtPCStatsInterval")
)
if mibBuilder.loadTexts:
    ciscoGrtScalarsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtScalarsGroup.setDescription("Scalars Group for Gateway Signalling Point Route Table.")

ciscoGrtDestGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 6)
)
ciscoGrtDestGroupRev1.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtDestNotifWindowTimeRev1"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifMaxPerWindowRev1"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifEnabledRev1"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifSuppressed"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestCongestion"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestAccessibleSeconds"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestInaccessibleSeconds"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestRestrictedSeconds"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestMSUsOut"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestOctetsOut"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestMSUsIn"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestOctetsIn"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestRestrictedMSUs"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestInaccessibleDrops"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestCongestionDrops"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestDisplay"))
)
if mibBuilder.loadTexts:
    ciscoGrtDestGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtDestGroupRev1.setDescription("SS7 Destination group.")

ciscoGrtRouteGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 7)
)
ciscoGrtRouteGroupRev1.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtRouteMaxDynamic"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifWindowTimeRev1"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifMaxPerWindowRev1"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifEnabledRev1"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteNotifSuppressed"),
        ("CISCO-ITP-GRT-MIB", "cgrtDynamicRoutes"),
        ("CISCO-ITP-GRT-MIB", "cgrtDynamicRoutesDropped"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteQos"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteMgmtStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteDynamic"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteType"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteAdminStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteRowStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteAllowedSeconds"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteRestrictedSeconds"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteProhibitedSeconds"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteDisplay"))
)
if mibBuilder.loadTexts:
    ciscoGrtRouteGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtRouteGroupRev1.setDescription("SS7 Route group.")

ciscoGrtOrigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 8)
)
ciscoGrtOrigGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtOrigTableEnabled"),
        ("CISCO-ITP-GRT-MIB", "cgrtOrigMSUs"),
        ("CISCO-ITP-GRT-MIB", "cgrtOrigOctets"),
        ("CISCO-ITP-GRT-MIB", "cgrtOrigDisplay"))
)
if mibBuilder.loadTexts:
    ciscoGrtOrigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtOrigGroup.setDescription("SS7 Origination group.")

ciscoGrtDestSIGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 9)
)
ciscoGrtDestSIGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtDestSIMSUsOut"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestSIOctetsOut"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestSIMSUsIn"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestSIOctetsIn"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestSIDisplay"))
)
if mibBuilder.loadTexts:
    ciscoGrtDestSIGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtDestSIGroup.setDescription("SS7 Destination and Service Indicator group.")

ciscoGrtOrigSIGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 10)
)
ciscoGrtOrigSIGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtOrigSIMSUs"),
        ("CISCO-ITP-GRT-MIB", "cgrtOrigSIOctets"),
        ("CISCO-ITP-GRT-MIB", "cgrtOrigSIDisplay"))
)
if mibBuilder.loadTexts:
    ciscoGrtOrigSIGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtOrigSIGroup.setDescription("SS7 Destination and Service Indicator group.")

ciscoGrtInstGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 12)
)
ciscoGrtInstGroupSup1.setObjects(
      *(("CISCO-ITP-GRT-MIB", "cgrtNoRouteMSUsNotifEnabled"),
        ("CISCO-ITP-GRT-MIB", "cgrtNoRouteMSUsNotifWindowTime"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstUnknownOrigPCs"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstNoRouteDrops"),
        ("CISCO-ITP-GRT-MIB", "cgrtNoRouteMSUsInterval"),
        ("CISCO-ITP-GRT-MIB", "cgrtIntervalNoRouteMSUs"))
)
if mibBuilder.loadTexts:
    ciscoGrtInstGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGrtInstGroupSup1.setDescription("Additional Inst table objects.")


# Notification objects

ciscoGrtDestStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0, 1)
)
ciscoGrtDestStateChange.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifSupFlag"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifChanges"))
)
if mibBuilder.loadTexts:
    ciscoGrtDestStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGrtDestStateChange.setDescription("This notification is generated whenever one or more destination changes states. This notification contains a list of destination state changes in the cgrtDestNotifChanges object. State changes are accumulated until the cgrtDestNotifChanges is full or the maximum delay time is reached. The delay time is specified by the cgrtDestNotifDelayTime object. It may be necessary to suppress the sending of notification when a large number destinations change state, due the failure of some common resource. The number of notifications can be controlled by specifying values for cgrtDestNotifWindowTime and cgrtDestNotifMaxPerWindow objects. When the number of destination state changes exceed the specified value the last notification will indicate that notifications are suppressed for the remainder of the window. This notification is deprecated by ciscoGrtDestStateChangeRev1.")

ciscoGrtMgmtStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0, 2)
)
ciscoGrtMgmtStateChange.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifSupFlag"),
        ("CISCO-ITP-GRT-MIB", "cgrtMgmtNotifChanges"))
)
if mibBuilder.loadTexts:
    ciscoGrtMgmtStateChange.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGrtMgmtStateChange.setDescription("This notification is generated whenever one or more management routes change state. This notification contains a list of management route state changes in the cgrtMgmtNotifChanges object. State changes are accumulated until the cgrtMgmtNotifChanges is full or the maximum delay time is reached. The delay time is specified by the cgrtMgmtNotifDelayTime object. It may be necessary to suppress the sending of notification when a large number of routes change state, due the failure of some common resource. The number of notifications can be controlled by specifying values for cgrtMgmtNotifWindowTime and cgrtMgmtNotifMaxPerWindow objects. When the number of route state changes exceed the specified value the last notification will indicate that notifications are suppressed for the remainder of the window. This notification is deprecated by ciscoGrtMgmtStateChangeRev1.")

ciscoGrtRouteTableLoad = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0, 3)
)
ciscoGrtRouteTableLoad.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstLoadStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstTableName"),
        ("CISCO-ITP-GRT-MIB", "cgrtInstLastURL"))
)
if mibBuilder.loadTexts:
    ciscoGrtRouteTableLoad.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGrtRouteTableLoad.setDescription("This notification is generated whenever a load operation is started or completed. Route table configurations can be loaded by CLI requests. In addition, route tables can loaded using configuration statements. This allows route tables to be reloaded whenever a device restarts.")

ciscoGrtDestStateChangeRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0, 4)
)
ciscoGrtDestStateChangeRev1.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestNotifSuppressed"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestDisplay"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtDestCongestion"))
)
if mibBuilder.loadTexts:
    ciscoGrtDestStateChangeRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGrtDestStateChangeRev1.setDescription("This notification is generated whenever one or more destination changes states within the cgrtDestNotifWindowTimeRev1 duration. Latest state information at the end of cgrtDestNotifWindowTimeRev1 is provided. It may be necessary to suppress the sending of notification when a large number destinations change state, due the failure of some common resource. The number of notifications can be controlled by specifying values for cgrtDestNotifWindowTimeRev1 and cgrtDestNotifMaxPerWindowRev1 objects. When the number of destination state changes exceed the specified value, the notification will provide a count of notifications that got suppressed for the remainder of the window. This notification deprecates ciscoGrtDestStateChange.")

ciscoGrtMgmtStateChangeRev1 = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0, 5)
)
ciscoGrtMgmtStateChangeRev1.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteMgmtStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteDynamic"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteAdminStatus"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteNotifSuppressed"),
        ("CISCO-ITP-GRT-MIB", "cgrtRouteDisplay"))
)
if mibBuilder.loadTexts:
    ciscoGrtMgmtStateChangeRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGrtMgmtStateChangeRev1.setDescription("This notification is generated whenever one or more management routes change states within the cgrtMgmtNotifWindowTimeRev1 duration. Latest state information at the end of cgrtMgmtNotifWindowTimeRev1 is provided. It may be necessary to suppress the sending of notification when a large number of routes change state, due the failure of some common resource. The number of notifications can be controlled by specifying values for cgrtMgmtNotifWindowTimeRev1 and cgrtMgmtNotifMaxPerWindowRev1 objects. When the number of route state changes exceed the specified value, the last notification will provide a count of notifications that got suppressed for the remainder of the window. This notification deprecates ciscoGrtMgmtStateChange.")

ciscoGrtNoRouteMSUDiscards = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 0, 6)
)
ciscoGrtNoRouteMSUDiscards.setObjects(
      *(("CISCO-ITP-GSP-MIB", "cgspEventSequenceNumber"),
        ("CISCO-ITP-GSP-MIB", "cgspCLLICode"),
        ("CISCO-ITP-GSP-MIB", "cgspInstDisplayName"),
        ("CISCO-ITP-GRT-MIB", "cgrtNoRouteMSUsInterval"),
        ("CISCO-ITP-GRT-MIB", "cgrtIntervalNoRouteMSUs"))
)
if mibBuilder.loadTexts:
    ciscoGrtNoRouteMSUDiscards.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGrtNoRouteMSUDiscards.setDescription("This notification is generated whenever one or more MSU discards happen due to route data error for a specific signalling point instance in the configured cgrtNoRouteMSUsNotifWindowTime. For cases when there is a non-zero number of MSUs discarded, this notification will be sent at the end of the cgrtNoRouteMSUsNotifWindowTime interval, with cgrtIntervalNoRouteMSUs indicating the total count of MSUs discarded for that specific signalling point instance during the entire cgrtNoRouteMSUsNotifWindowTime interval Q752/5.5.")


# Notifications groups

ciscoGrtNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 4)
)
ciscoGrtNotificationsGroup.setObjects(
      *(("CISCO-ITP-GRT-MIB", "ciscoGrtDestStateChange"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtMgmtStateChange"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtRouteTableLoad"))
)
if mibBuilder.loadTexts:
    ciscoGrtNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGrtNotificationsGroup.setDescription("Gateway route notification objects.")

ciscoGrtNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 2, 11)
)
ciscoGrtNotificationsGroupRev1.setObjects(
      *(("CISCO-ITP-GRT-MIB", "ciscoGrtRouteTableLoad"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtDestStateChangeRev1"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtMgmtStateChangeRev1"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtNoRouteMSUDiscards"))
)
if mibBuilder.loadTexts:
    ciscoGrtNotificationsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGrtNotificationsGroupRev1.setDescription("Gateway route notification objects.")


# Agent capabilities


# Module compliance

ciscoGrtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 1, 1)
)
ciscoGrtMIBCompliance.setObjects(
      *(("CISCO-ITP-GRT-MIB", "ciscoGrtInstGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtDestGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtRouteGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoGrtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGrtMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-GRT-MIB.my MIB")

ciscoGrtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 334, 2, 1, 2)
)
ciscoGrtMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-GRT-MIB", "ciscoGrtInstGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtScalarsGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtDestGroupRev1"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtRouteGroupRev1"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtOrigGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtDestSIGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtOrigSIGroup"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtNotificationsGroupRev1"),
        ("CISCO-ITP-GRT-MIB", "ciscoGrtInstGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoGrtMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGrtMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco CISCO-ITP-GRT-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-GRT-MIB",
    **{"CgrtDisplayPCSI": CgrtDisplayPCSI,
       "ciscoGrtMIB": ciscoGrtMIB,
       "ciscoGrtNotifications": ciscoGrtNotifications,
       "ciscoGrtDestStateChange": ciscoGrtDestStateChange,
       "ciscoGrtMgmtStateChange": ciscoGrtMgmtStateChange,
       "ciscoGrtRouteTableLoad": ciscoGrtRouteTableLoad,
       "ciscoGrtDestStateChangeRev1": ciscoGrtDestStateChangeRev1,
       "ciscoGrtMgmtStateChangeRev1": ciscoGrtMgmtStateChangeRev1,
       "ciscoGrtNoRouteMSUDiscards": ciscoGrtNoRouteMSUDiscards,
       "ciscoGrtMIBObjects": ciscoGrtMIBObjects,
       "cgrtScalars": cgrtScalars,
       "cgrtRouteMaxDynamic": cgrtRouteMaxDynamic,
       "cgrtDestNotifDelayTime": cgrtDestNotifDelayTime,
       "cgrtDestNotifWindowTime": cgrtDestNotifWindowTime,
       "cgrtDestNotifMaxPerWindow": cgrtDestNotifMaxPerWindow,
       "cgrtDestNotifEnabled": cgrtDestNotifEnabled,
       "cgrtMgmtNotifDelayTime": cgrtMgmtNotifDelayTime,
       "cgrtMgmtNotifWindowTime": cgrtMgmtNotifWindowTime,
       "cgrtMgmtNotifMaxPerWindow": cgrtMgmtNotifMaxPerWindow,
       "cgrtMgmtNotifEnabled": cgrtMgmtNotifEnabled,
       "cgrtRouteTableLoadNotifEnabled": cgrtRouteTableLoadNotifEnabled,
       "cgrtDynamicRoutes": cgrtDynamicRoutes,
       "cgrtDynamicRoutesDropped": cgrtDynamicRoutesDropped,
       "cgrtDestNotifWindowTimeRev1": cgrtDestNotifWindowTimeRev1,
       "cgrtDestNotifMaxPerWindowRev1": cgrtDestNotifMaxPerWindowRev1,
       "cgrtDestNotifEnabledRev1": cgrtDestNotifEnabledRev1,
       "cgrtMgmtNotifWindowTimeRev1": cgrtMgmtNotifWindowTimeRev1,
       "cgrtMgmtNotifMaxPerWindowRev1": cgrtMgmtNotifMaxPerWindowRev1,
       "cgrtMgmtNotifEnabledRev1": cgrtMgmtNotifEnabledRev1,
       "cgrtOrigTableEnabled": cgrtOrigTableEnabled,
       "cgrtPCStatsInterval": cgrtPCStatsInterval,
       "cgrtNoRouteMSUsNotifEnabled": cgrtNoRouteMSUsNotifEnabled,
       "cgrtNoRouteMSUsNotifWindowTime": cgrtNoRouteMSUsNotifWindowTime,
       "cgrtObjects": cgrtObjects,
       "cgrtInstTable": cgrtInstTable,
       "cgrtInstEntry": cgrtInstEntry,
       "cgrtInstLastChanged": cgrtInstLastChanged,
       "cgrtInstLastLoadTime": cgrtInstLastLoadTime,
       "cgrtInstLoadStatus": cgrtInstLoadStatus,
       "cgrtInstTableName": cgrtInstTableName,
       "cgrtInstLastURL": cgrtInstLastURL,
       "cgrtInstNumberDestinations": cgrtInstNumberDestinations,
       "cgrtInstNumberRoutes": cgrtInstNumberRoutes,
       "cgrtInstUnknownOrigPCs": cgrtInstUnknownOrigPCs,
       "cgrtInstNoRouteDrops": cgrtInstNoRouteDrops,
       "cgrtDestTable": cgrtDestTable,
       "cgrtDestEntry": cgrtDestEntry,
       "cgrtDestStatus": cgrtDestStatus,
       "cgrtDestCongestion": cgrtDestCongestion,
       "cgrtDestAccessibleSeconds": cgrtDestAccessibleSeconds,
       "cgrtDestInaccessibleSeconds": cgrtDestInaccessibleSeconds,
       "cgrtDestRestrictedSeconds": cgrtDestRestrictedSeconds,
       "cgrtDestMSUsOut": cgrtDestMSUsOut,
       "cgrtDestOctetsOut": cgrtDestOctetsOut,
       "cgrtDestMSUsIn": cgrtDestMSUsIn,
       "cgrtDestOctetsIn": cgrtDestOctetsIn,
       "cgrtDestInaccessibleDrops": cgrtDestInaccessibleDrops,
       "cgrtDestRestrictedMSUs": cgrtDestRestrictedMSUs,
       "cgrtDestCongestionDrops": cgrtDestCongestionDrops,
       "cgrtDestDisplay": cgrtDestDisplay,
       "cgrtRouteTable": cgrtRouteTable,
       "cgrtRouteEntry": cgrtRouteEntry,
       "cgrtRouteDpc": cgrtRouteDpc,
       "cgrtRouteMask": cgrtRouteMask,
       "cgrtRouteDestLsCost": cgrtRouteDestLsCost,
       "cgrtRouteDestLinkset": cgrtRouteDestLinkset,
       "cgrtRouteQos": cgrtRouteQos,
       "cgrtRouteStatus": cgrtRouteStatus,
       "cgrtRouteMgmtStatus": cgrtRouteMgmtStatus,
       "cgrtRouteDynamic": cgrtRouteDynamic,
       "cgrtRouteType": cgrtRouteType,
       "cgrtRouteAdminStatus": cgrtRouteAdminStatus,
       "cgrtRouteRowStatus": cgrtRouteRowStatus,
       "cgrtRouteAllowedSeconds": cgrtRouteAllowedSeconds,
       "cgrtRouteRestrictedSeconds": cgrtRouteRestrictedSeconds,
       "cgrtRouteProhibitedSeconds": cgrtRouteProhibitedSeconds,
       "cgrtRouteDisplay": cgrtRouteDisplay,
       "cgrtNotificationsInfo": cgrtNotificationsInfo,
       "cgrtDestNotifSupFlag": cgrtDestNotifSupFlag,
       "cgrtDestNotifChanges": cgrtDestNotifChanges,
       "cgrtMgmtNotifSupFlag": cgrtMgmtNotifSupFlag,
       "cgrtMgmtNotifChanges": cgrtMgmtNotifChanges,
       "cgrtDestNotifSuppressed": cgrtDestNotifSuppressed,
       "cgrtRouteNotifSuppressed": cgrtRouteNotifSuppressed,
       "cgrtNoRouteMSUsInterval": cgrtNoRouteMSUsInterval,
       "cgrtIntervalNoRouteMSUs": cgrtIntervalNoRouteMSUs,
       "cgrtOrigTable": cgrtOrigTable,
       "cgrtOrigEntry": cgrtOrigEntry,
       "cgrtOrigPC": cgrtOrigPC,
       "cgrtOrigMSUs": cgrtOrigMSUs,
       "cgrtOrigOctets": cgrtOrigOctets,
       "cgrtOrigDisplay": cgrtOrigDisplay,
       "cgrtDestSITable": cgrtDestSITable,
       "cgrtDestSIEntry": cgrtDestSIEntry,
       "cgrtMtp3SI": cgrtMtp3SI,
       "cgrtDestSIMSUsOut": cgrtDestSIMSUsOut,
       "cgrtDestSIOctetsOut": cgrtDestSIOctetsOut,
       "cgrtDestSIMSUsIn": cgrtDestSIMSUsIn,
       "cgrtDestSIOctetsIn": cgrtDestSIOctetsIn,
       "cgrtDestSIDisplay": cgrtDestSIDisplay,
       "cgrtOrigSITable": cgrtOrigSITable,
       "cgrtOrigSIEntry": cgrtOrigSIEntry,
       "cgrtOrigSIMSUs": cgrtOrigSIMSUs,
       "cgrtOrigSIOctets": cgrtOrigSIOctets,
       "cgrtOrigSIDisplay": cgrtOrigSIDisplay,
       "ciscoGrtMIBConform": ciscoGrtMIBConform,
       "ciscoGrtMIBCompliances": ciscoGrtMIBCompliances,
       "ciscoGrtMIBCompliance": ciscoGrtMIBCompliance,
       "ciscoGrtMIBComplianceRev1": ciscoGrtMIBComplianceRev1,
       "ciscoGrtMIBGroups": ciscoGrtMIBGroups,
       "ciscoGrtInstGroup": ciscoGrtInstGroup,
       "ciscoGrtDestGroup": ciscoGrtDestGroup,
       "ciscoGrtRouteGroup": ciscoGrtRouteGroup,
       "ciscoGrtNotificationsGroup": ciscoGrtNotificationsGroup,
       "ciscoGrtScalarsGroup": ciscoGrtScalarsGroup,
       "ciscoGrtDestGroupRev1": ciscoGrtDestGroupRev1,
       "ciscoGrtRouteGroupRev1": ciscoGrtRouteGroupRev1,
       "ciscoGrtOrigGroup": ciscoGrtOrigGroup,
       "ciscoGrtDestSIGroup": ciscoGrtDestSIGroup,
       "ciscoGrtOrigSIGroup": ciscoGrtOrigSIGroup,
       "ciscoGrtNotificationsGroupRev1": ciscoGrtNotificationsGroupRev1,
       "ciscoGrtInstGroupSup1": ciscoGrtInstGroupSup1}
)
