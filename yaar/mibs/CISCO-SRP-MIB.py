# SNMP MIB module (CISCO-SRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:13 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscosrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60)
)
if mibBuilder.loadTexts:
    ciscosrpMIB.setRevisions(
        ("2005-12-19 00:00",
         "2001-03-28 00:00",
         "2000-04-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscosrpMIB.setLastUpdated("200512190000Z")
if mibBuilder.loadTexts:
    ciscosrpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscosrpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dpt@cisco.com")
if mibBuilder.loadTexts:
    ciscosrpMIB.setDescription("The MIB module to describe objects for Spatial Reuse Protocol (SRP) interface layer.")


# Types definitions


# TEXTUAL-CONVENTIONS



class InterfaceSide(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sideA", 1),
          ("sideB", 2))
    )

    if mibBuilder.loadTexts:
        description = "An indication of the side of the interface. An SRP ring is composed of two fiber rings: Outer and Inner. Outer ring traffic flows clockwise. Inner ring traffic flows counter-clockwise. The side of a node with Outer ring receive fiber is identified as side A, the side of a node with Inner ring receive fiber is identified as B. Side A must be connected to side B. The SRP protocol operates by sending data traffic in one direction known as downstream and it's corresponding control information in the opposite direction known as upstream."


class IpsMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("noRequest", 1),
          ("waitToRestore", 2),
          ("manualSwitch", 3),
          ("signalDegrade", 4),
          ("signalFail", 5),
          ("forcedSwitch", 6))
    )

    if mibBuilder.loadTexts:
        description = "An Intelligent Protection Switching mode. An SRP ring provides redundancy and protection from a failed node or a link/fiber cut through the use of IPS modes that are automatic or operator/user-configured. Automatic IPS modes take effect when the ring detects an event, a fiber cut, or a node failure and remain in effect until the wait-to-restore value expires. As the protection requests travel around the ring, the protection hierarchy is applied. All modes are signalled on the IPS messaging channel. If an node or fiber facility failure is detected, traffic going toward or coming from the failure direction is wrapped (looped) back to go in opposite direction on the other ring. The wrap around takes place on the nodes adjacent to the failure. This way the traffic is re-routed from the failed span. The ISP modes starting from the highest to the lowest level in the IPS protection hierarchy are: 'forcedSwitch' - an operator-configured mode which causes a high-priority protection switch wrap on each end of a specified span. 'signalFail' - an automatically-detected mode which causes a protection switch wrap on a span when a media signal failure is detected. 'signalDegrade' - an automatically-detected mode which causes protection switch wraps on a span when a media signal degrade is detected due to excessive Bit Error Rate. 'manualSwitch' - an operator-configured mode which causes a low-prioority protection switch wrap on each end of a specified span. 'waitToRestore' - an automatically-invoked mode which results in a waiting period after the working channel meets the restoration criteria after a signal fail or signal degrade condition disappears to prevent protection switch oscilation. 'normal' - a mode which can be configured by an operator, and/or is in effect when no other mode has been automatically detected/invoked."


class PerfCurrentCount64(TextualConvention, Counter64):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A gauge associated with a performance measurement in a current 15 minute measurement interval. The value of an object with an HCPerfCurrentCount syntax starts from zero and is increased when associated events occur, until the end of the 15 minute interval. At that time the value of the gauge is stored in the first 15 minute history interval, and the gauge is restarted at zero. In the case where the agent has no valid data available for the current interval, the corresponding object instance is not available and upon a retrieval request a corresponding error message shall be returned to indicate that this instance does not exist. This count represents a non-negative integer, which may increase or decrease, but shall never exceed 2^64-1 (18446744073709551615 decimal), nor fall below 0. The value of an object with HCPerfCurrentCount syntax assumes its maximum value whenever the underlying count exceeds 2^64-1. If the underlying count subsequently decreases below 2^64-1 (due, e.g., to a retroactive adjustment as a result of entering or exiting unavailable time), then the object's value also decreases. Note that this TC is not strictly supported in SMIv2, because the 'always increasing' and 'counter wrap' semantics associated with the Counter64 base type are not preserved. It is possible that management applications which rely solely upon the (Counter64) ASN.1 tag to determine object semantics will mistakenly operate upon objects of this type as they would for Counter64 objects. This textual convention represents a limited and short- term solution, and may be deprecated as a long term solution is defined and deployed to replace it."


class PerfIntervalCount64(TextualConvention, Counter64):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A gauge associated with a performance measurement in a previous 15 minute measurement interval. In the case where the agent has no valid data available for a particular interval, the corresponding object instance is not available and upon a retrieval request a corresponding error message shall be returned to indicate that this instance does not exist. Let X be an object with HCPerfIntervalCount syntax Let Y be an object with HCPerfCurrentCount syntax. Let Z be an object with HCPerfTotalCount syntax. Then, in a system supporting a history of n intervals with X(1) and X(n) the most and least recent intervals respectively, the following applies at the end of a 15 minute interval: - discard the value of X(n) - the value of X(i) becomes that of X(i-1) for n >= i > 1 - the value of X(1) becomes that of Y. - the value of Z, if supported, is adjusted. This count represents a non-negative integer, which may increase or decrease, but shall never exceed 2^64-1 (18446744073709551615 decimal), nor fall below 0. The value of an object with HCPerfIntervalCount syntax assumes its maximum value whenever the underlying count exceeds 2^64-1. If the underlying count subsequently decreases below 2^64-1 (due, e.g., to a retroactive adjustment as a result of entering or exiting unavailable time), then the value of the object also decreases. Note that this TC is not strictly supported in SMIv2, because the 'always increasing' and 'counter wrap' semantics associated with the Counter64 base type are not preserved. It is possible that management applications which rely solely upon the (Counter64) ASN.1 tag to determine object semantics will mistakenly operate upon objects of this type as they would for Counter64 objects. This textual convention represents a limited and short- term solution, and may be deprecated as a long term solution is defined and deployed to replace it."


# MIB Managed Objects in the order of their OIDs

_SrpMAC_ObjectIdentity = ObjectIdentity
srpMAC = _SrpMAC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1)
)
_SrpIfTable_Object = MibTable
srpIfTable = _SrpIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1)
)
if mibBuilder.loadTexts:
    srpIfTable.setStatus("current")
if mibBuilder.loadTexts:
    srpIfTable.setDescription("The SRP interface table.")
_SrpIfEntry_Object = MibTableRow
srpIfEntry = _SrpIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1)
)
srpIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    srpIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpIfEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of SRP interface (151) Each of these entries are indexed by the value of ifIndex as defined in RFC2233.")
_SrpMACAddress_Type = MacAddress
_SrpMACAddress_Object = MibTableColumn
srpMACAddress = _SrpMACAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 1),
    _SrpMACAddress_Type()
)
srpMACAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACAddress.setStatus("current")
if mibBuilder.loadTexts:
    srpMACAddress.setDescription("The MAC's 48-bit individual MAC address.")


class _SrpPriorityThreshold_Type(Integer32):
    """Custom type srpPriorityThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_SrpPriorityThreshold_Type.__name__ = "Integer32"
_SrpPriorityThreshold_Object = MibTableColumn
srpPriorityThreshold = _SrpPriorityThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 2),
    _SrpPriorityThreshold_Type()
)
srpPriorityThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpPriorityThreshold.setStatus("current")
if mibBuilder.loadTexts:
    srpPriorityThreshold.setDescription("The priority threshold value to be compared against the 3 bits of priority contained in each packet's SRP header. If a packet's priority is greater or equal to this threshold, that packet should be placed in the high priority transmit or transit queue. If a packet's priority is less than this threshold, it should be placed in the low priority transmit or transit queue. Since there are only two types of priority queues (High Priority and Low Priority) a packet is treated as either low or high priority once it is on the ring. Each node determines the threshold value for classifying what is considered a high priority packet and what is considered a low priority packet.")


class _SrpNodesOnTheRing_Type(Integer32):
    """Custom type srpNodesOnTheRing based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_SrpNodesOnTheRing_Type.__name__ = "Integer32"
_SrpNodesOnTheRing_Object = MibTableColumn
srpNodesOnTheRing = _SrpNodesOnTheRing_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 3),
    _SrpNodesOnTheRing_Type()
)
srpNodesOnTheRing.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpNodesOnTheRing.setStatus("current")
if mibBuilder.loadTexts:
    srpNodesOnTheRing.setDescription("The number of nodes in the SRP ring. When interface is down the value is 0.")


class _SrpIpsState_Type(Integer32):
    """Custom type srpIpsState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("passThrough", 2),
          ("wrapped", 3))
    )


_SrpIpsState_Type.__name__ = "Integer32"
_SrpIpsState_Object = MibTableColumn
srpIpsState = _SrpIpsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 4),
    _SrpIpsState_Type()
)
srpIpsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpIpsState.setStatus("current")
if mibBuilder.loadTexts:
    srpIpsState.setDescription("Each node in the Intelligent Protection Switching (IPS) is one of the following states. Idle - In this mode the node is ready to perform protection and it sends to both neighboring nodes idle IPS messages, which include self in the source address field {0, SELF, 0, S}. PassThrough - Node participate in a protection switch by passing the wrapped traffic and long path signalling through itself. This state is entered based on received IPS messages. Wrapped - Node participate in a protection switch with a wrap present. This state is entered based on protection request issued locally or based on received IPS messages. When interface is down the value for IPS state is passThrough.")
_SrpIpsLockedOut_Type = TruthValue
_SrpIpsLockedOut_Object = MibTableColumn
srpIpsLockedOut = _SrpIpsLockedOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 5),
    _SrpIpsLockedOut_Type()
)
srpIpsLockedOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpIpsLockedOut.setStatus("current")
if mibBuilder.loadTexts:
    srpIpsLockedOut.setDescription("The boolean flag to indicate node LockedOut of protection state. If it's true than Intelligent Protection Swiching is disabled and the node will not wrap on either side of the interface.")


class _SrpIpsWaitToRestoreTimer_Type(Integer32):
    """Custom type srpIpsWaitToRestoreTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 600),
    )


_SrpIpsWaitToRestoreTimer_Type.__name__ = "Integer32"
_SrpIpsWaitToRestoreTimer_Object = MibTableColumn
srpIpsWaitToRestoreTimer = _SrpIpsWaitToRestoreTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 6),
    _SrpIpsWaitToRestoreTimer_Type()
)
srpIpsWaitToRestoreTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpIpsWaitToRestoreTimer.setStatus("current")
if mibBuilder.loadTexts:
    srpIpsWaitToRestoreTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    srpIpsWaitToRestoreTimer.setDescription("Indicates the length of time in seconds, to remain in the wrap state, after the cause of a wrap is removed. This mechanism prevents protection switch oscillations. Default value is 60 sec.")


class _SrpIfTimeElapsed_Type(Integer32):
    """Custom type srpIfTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 900),
    )


_SrpIfTimeElapsed_Type.__name__ = "Integer32"
_SrpIfTimeElapsed_Object = MibTableColumn
srpIfTimeElapsed = _SrpIfTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 7),
    _SrpIfTimeElapsed_Type()
)
srpIfTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpIfTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    srpIfTimeElapsed.setUnits("seconds")
if mibBuilder.loadTexts:
    srpIfTimeElapsed.setDescription("The number of seconds, including partial seconds, that have elapsed since the beginning of the current measurement interval as described in RFC 2493. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _SrpIfValidIntervals_Type(Integer32):
    """Custom type srpIfValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_SrpIfValidIntervals_Type.__name__ = "Integer32"
_SrpIfValidIntervals_Object = MibTableColumn
srpIfValidIntervals = _SrpIfValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 1, 1, 8),
    _SrpIfValidIntervals_Type()
)
srpIfValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpIfValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    srpIfValidIntervals.setDescription("The number of previous 15-minute measurement intervals for which data was collected. A SRP interface must be capable of supporting at least n intervals. The minimum value of n is 4. The default of n is 32. The maximum value of n is 96. The value will be unless the measurement was (re-)started within the last (*15) minutes, in which case the value will be the number of complete 15 minute intervals for which the agent has at least some data. In certain cases (e.g., in the case where the agent is a proxy) it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available. ")
_SrpMACSideTable_Object = MibTable
srpMACSideTable = _SrpMACSideTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2)
)
if mibBuilder.loadTexts:
    srpMACSideTable.setStatus("current")
if mibBuilder.loadTexts:
    srpMACSideTable.setDescription("A table of information about the sides of SRP interfaces.")
_SrpMACSideEntry_Object = MibTableRow
srpMACSideEntry = _SrpMACSideEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1)
)
srpMACSideEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpMACInterfaceSide"),
)
if mibBuilder.loadTexts:
    srpMACSideEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpMACSideEntry.setDescription("A list of information specific to a particular side of a particular SRP interface.")
_SrpMACInterfaceSide_Type = InterfaceSide
_SrpMACInterfaceSide_Object = MibTableColumn
srpMACInterfaceSide = _SrpMACInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 1),
    _SrpMACInterfaceSide_Type()
)
srpMACInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpMACInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpMACInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")
_SrpMACNeighborAddress_Type = MacAddress
_SrpMACNeighborAddress_Object = MibTableColumn
srpMACNeighborAddress = _SrpMACNeighborAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 2),
    _SrpMACNeighborAddress_Type()
)
srpMACNeighborAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACNeighborAddress.setStatus("current")
if mibBuilder.loadTexts:
    srpMACNeighborAddress.setDescription("The MAC's neighbor's 48-bit individual MAC address.")
_SrpMACSideWrapped_Type = TruthValue
_SrpMACSideWrapped_Object = MibTableColumn
srpMACSideWrapped = _SrpMACSideWrapped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 3),
    _SrpMACSideWrapped_Type()
)
srpMACSideWrapped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACSideWrapped.setStatus("current")
if mibBuilder.loadTexts:
    srpMACSideWrapped.setDescription("The boolean flag to indicate the node's wrapped state.")
_SrpMACIpsMgmtRequestedMode_Type = IpsMode
_SrpMACIpsMgmtRequestedMode_Object = MibTableColumn
srpMACIpsMgmtRequestedMode = _SrpMACIpsMgmtRequestedMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 4),
    _SrpMACIpsMgmtRequestedMode_Type()
)
srpMACIpsMgmtRequestedMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACIpsMgmtRequestedMode.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsMgmtRequestedMode.setDescription("The IPS mode requested by management for the local node that can affect the srpMACIpsActiveMode state of the SRP node, according to the set of rules describing IPS protocol. This variable value is one from the following subset (noRequest, manualSwitch, forcedSwitch).")
_SrpMACIpsAutoDetectMode_Type = IpsMode
_SrpMACIpsAutoDetectMode_Object = MibTableColumn
srpMACIpsAutoDetectMode = _SrpMACIpsAutoDetectMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 5),
    _SrpMACIpsAutoDetectMode_Type()
)
srpMACIpsAutoDetectMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsAutoDetectMode.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsAutoDetectMode.setDescription("The current IPS mode as automatically detected by the the local node that can affect the srpMACIpsActiveMode state of the SRP node, according to the set of rules describing IPS protocol. This variable value is one from the following subset (SignalFail, SignalDegrade, WaitToRestore).")
_SrpMACIpsRemoteMode_Type = IpsMode
_SrpMACIpsRemoteMode_Object = MibTableColumn
srpMACIpsRemoteMode = _SrpMACIpsRemoteMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 6),
    _SrpMACIpsRemoteMode_Type()
)
srpMACIpsRemoteMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsRemoteMode.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsRemoteMode.setDescription("The IPS mode indicated in IPS messages being received by the local node from other nodes on the ring, that can affect the srpMACIpsActiveMode state of the SRP node, according to the set of rules describing IPS protocol.")


class _SrpMACIpsRemoteType_Type(Integer32):
    """Custom type srpMACIpsRemoteType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("shortPath", 1),
          ("longPath", 2))
    )


_SrpMACIpsRemoteType_Type.__name__ = "Integer32"
_SrpMACIpsRemoteType_Object = MibTableColumn
srpMACIpsRemoteType = _SrpMACIpsRemoteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 7),
    _SrpMACIpsRemoteType_Type()
)
srpMACIpsRemoteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsRemoteType.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsRemoteType.setDescription("Indicates if srpMACIpsRemoteMode object value belongs to the adjacent node in the case of the shortPath or belongs to the non-adjacent node in the case of the longPath.")
_SrpMACIpsActiveMode_Type = IpsMode
_SrpMACIpsActiveMode_Object = MibTableColumn
srpMACIpsActiveMode = _SrpMACIpsActiveMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 8),
    _SrpMACIpsActiveMode_Type()
)
srpMACIpsActiveMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsActiveMode.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsActiveMode.setDescription("The currently active IPS mode for the local node, which can be changed based on combined effect of the following variables: srpMACIpsMgmtRequestedMode, srpMACIpsAutoDetectMode, srpMACIpsRemoteMode, and srpMACIpsRemoteType according to the set of rules describing IPS protocol.")
_SrpMACIpsWrapCounter_Type = Counter32
_SrpMACIpsWrapCounter_Object = MibTableColumn
srpMACIpsWrapCounter = _SrpMACIpsWrapCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 9),
    _SrpMACIpsWrapCounter_Type()
)
srpMACIpsWrapCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsWrapCounter.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsWrapCounter.setDescription("The number of transition from unwrap to wrap state.")
_SrpMACIpsLastWrapTimeStamp_Type = TimeStamp
_SrpMACIpsLastWrapTimeStamp_Object = MibTableColumn
srpMACIpsLastWrapTimeStamp = _SrpMACIpsLastWrapTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 10),
    _SrpMACIpsLastWrapTimeStamp_Type()
)
srpMACIpsLastWrapTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsLastWrapTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsLastWrapTimeStamp.setDescription("The value of sysUpTime for the last wrap.")
_SrpMACIpsLastUnWrapTimeStamp_Type = TimeStamp
_SrpMACIpsLastUnWrapTimeStamp_Object = MibTableColumn
srpMACIpsLastUnWrapTimeStamp = _SrpMACIpsLastUnWrapTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 11),
    _SrpMACIpsLastUnWrapTimeStamp_Type()
)
srpMACIpsLastUnWrapTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACIpsLastUnWrapTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    srpMACIpsLastUnWrapTimeStamp.setDescription("The value of sysUpTime for the last unwrap.")


class _SrpMACClockSourceMode_Type(Integer32):
    """Custom type srpMACClockSourceMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("line", 2))
    )


_SrpMACClockSourceMode_Type.__name__ = "Integer32"
_SrpMACClockSourceMode_Object = MibTableColumn
srpMACClockSourceMode = _SrpMACClockSourceMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 12),
    _SrpMACClockSourceMode_Type()
)
srpMACClockSourceMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACClockSourceMode.setStatus("current")
if mibBuilder.loadTexts:
    srpMACClockSourceMode.setDescription("Indicates the mode of the SRP interface clock source. Internal - mode specifies the clock source as internal, and is used when connecting between two routers over a dark fiber or over WDM system. The internal mode is used as a default value. Line - mode specifies the clock source as line, and is used when connecting a router to SONET/SDH ADM.")


class _SrpMACTopologyTimer_Type(Integer32):
    """Custom type srpMACTopologyTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_SrpMACTopologyTimer_Type.__name__ = "Integer32"
_SrpMACTopologyTimer_Object = MibTableColumn
srpMACTopologyTimer = _SrpMACTopologyTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 2, 1, 13),
    _SrpMACTopologyTimer_Type()
)
srpMACTopologyTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACTopologyTimer.setStatus("current")
if mibBuilder.loadTexts:
    srpMACTopologyTimer.setDescription("Indicates the topology-timer on a SRP ring, how frequently topology discovery messages are sent around ring to identify the nodes. Toplogy discovery is always on. The default value is 10 seconds.")
_SrpRingTopologyMapTable_Object = MibTable
srpRingTopologyMapTable = _SrpRingTopologyMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 3)
)
if mibBuilder.loadTexts:
    srpRingTopologyMapTable.setStatus("current")
if mibBuilder.loadTexts:
    srpRingTopologyMapTable.setDescription("A list of SRP ring topology map entries.")
_SrpRingTopologyMapEntry_Object = MibTableRow
srpRingTopologyMapEntry = _SrpRingTopologyMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 3, 1)
)
srpRingTopologyMapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpNodeHopsNumber"),
)
if mibBuilder.loadTexts:
    srpRingTopologyMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpRingTopologyMapEntry.setDescription("A MAC entry containing information specific to a particular node on the ring.")


class _SrpNodeHopsNumber_Type(Unsigned32):
    """Custom type srpNodeHopsNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_SrpNodeHopsNumber_Type.__name__ = "Unsigned32"
_SrpNodeHopsNumber_Object = MibTableColumn
srpNodeHopsNumber = _SrpNodeHopsNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 3, 1, 1),
    _SrpNodeHopsNumber_Type()
)
srpNodeHopsNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpNodeHopsNumber.setStatus("current")
if mibBuilder.loadTexts:
    srpNodeHopsNumber.setDescription("A value, between 0 and (srpNodesOnTheRing - 1), used to identify the particular node which is the number of hops around the ring (clock-wise) away from the local node.")
_SrpNodeMACAddress_Type = MacAddress
_SrpNodeMACAddress_Object = MibTableColumn
srpNodeMACAddress = _SrpNodeMACAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 3, 1, 2),
    _SrpNodeMACAddress_Type()
)
srpNodeMACAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpNodeMACAddress.setStatus("current")
if mibBuilder.loadTexts:
    srpNodeMACAddress.setDescription("The node MAC's 48-bit individual MAC address.")
_SrpNodeWrapped_Type = TruthValue
_SrpNodeWrapped_Object = MibTableColumn
srpNodeWrapped = _SrpNodeWrapped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 3, 1, 3),
    _SrpNodeWrapped_Type()
)
srpNodeWrapped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpNodeWrapped.setStatus("current")
if mibBuilder.loadTexts:
    srpNodeWrapped.setDescription("Indicates in general if the node is wrapped without specifying on which side.")


class _SrpNodeName_Type(DisplayString):
    """Custom type srpNodeName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_SrpNodeName_Type.__name__ = "DisplayString"
_SrpNodeName_Object = MibTableColumn
srpNodeName = _SrpNodeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 3, 1, 4),
    _SrpNodeName_Type()
)
srpNodeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpNodeName.setStatus("current")
if mibBuilder.loadTexts:
    srpNodeName.setDescription("The node name reported by the SRP protocol. If the name is not known then this field is left blank.")
_SrpMACCountersTable_Object = MibTable
srpMACCountersTable = _SrpMACCountersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6)
)
if mibBuilder.loadTexts:
    srpMACCountersTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountersTable.setDescription("The MAC layer traffic Counters table.")
_SrpMACCountersEntry_Object = MibTableRow
srpMACCountersEntry = _SrpMACCountersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1)
)
srpMACCountersEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    srpMACCountersEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountersEntry.setDescription("A packet counting and packet reject capability for a source and/or destination address on a particular SRP interface.")
_SrpMACCountPktsBySourceFlag_Type = TruthValue
_SrpMACCountPktsBySourceFlag_Object = MibTableColumn
srpMACCountPktsBySourceFlag = _SrpMACCountPktsBySourceFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 1),
    _SrpMACCountPktsBySourceFlag_Type()
)
srpMACCountPktsBySourceFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACCountPktsBySourceFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountPktsBySourceFlag.setDescription("Indicates that packets are to be counted for a particular source address.")
_SrpMACCountPktsBySourceAddress_Type = MacAddress
_SrpMACCountPktsBySourceAddress_Object = MibTableColumn
srpMACCountPktsBySourceAddress = _SrpMACCountPktsBySourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 2),
    _SrpMACCountPktsBySourceAddress_Type()
)
srpMACCountPktsBySourceAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACCountPktsBySourceAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountPktsBySourceAddress.setDescription("Indicates the particular source address for which packets are to be counted when the corresponding instance of srpMACCountPktsBySourceFlag has the value 'true'.")
_SrpMACSourceDiscontTimeStamp_Type = TimeStamp
_SrpMACSourceDiscontTimeStamp_Object = MibTableColumn
srpMACSourceDiscontTimeStamp = _SrpMACSourceDiscontTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 3),
    _SrpMACSourceDiscontTimeStamp_Type()
)
srpMACSourceDiscontTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACSourceDiscontTimeStamp.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACSourceDiscontTimeStamp.setDescription("The value of sysUpTime on the most recent occasion when there was a change in the value of the corresponding instances of either srpMACCountPktsBySourceAddress or srpMACCountPktsBySourceFlag.")
_SrpMACCountPktsBySource_Type = Counter64
_SrpMACCountPktsBySource_Object = MibTableColumn
srpMACCountPktsBySource = _SrpMACCountPktsBySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 4),
    _SrpMACCountPktsBySource_Type()
)
srpMACCountPktsBySource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACCountPktsBySource.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountPktsBySource.setDescription("Counter for the number of packets received from a particular source node's MAC address. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of srpMACSourceDiscontTimeStamp.")
_SrpMACCountPktsByDestinationFlag_Type = TruthValue
_SrpMACCountPktsByDestinationFlag_Object = MibTableColumn
srpMACCountPktsByDestinationFlag = _SrpMACCountPktsByDestinationFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 5),
    _SrpMACCountPktsByDestinationFlag_Type()
)
srpMACCountPktsByDestinationFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACCountPktsByDestinationFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountPktsByDestinationFlag.setDescription("Indicates that packets are to be counted for a particular destination address.")
_SrpMACCountPktsByDestAddress_Type = MacAddress
_SrpMACCountPktsByDestAddress_Object = MibTableColumn
srpMACCountPktsByDestAddress = _SrpMACCountPktsByDestAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 6),
    _SrpMACCountPktsByDestAddress_Type()
)
srpMACCountPktsByDestAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACCountPktsByDestAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountPktsByDestAddress.setDescription("Indicates the particular destination address for which packets are to be counted when the corresponding instance of srpMACCountPktsByDestinationFlag has the value 'true'.")
_SrpMACDestDiscontTimeStamp_Type = TimeStamp
_SrpMACDestDiscontTimeStamp_Object = MibTableColumn
srpMACDestDiscontTimeStamp = _SrpMACDestDiscontTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 7),
    _SrpMACDestDiscontTimeStamp_Type()
)
srpMACDestDiscontTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACDestDiscontTimeStamp.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACDestDiscontTimeStamp.setDescription("The value of sysUpTime on the most recent occasion when there was a change in the value of the corresponding instances of either srpMACCountPktsByDestAddress or srpMACCountPktsByDestinationFlag.")
_SrpMACCountPktsByDest_Type = Counter64
_SrpMACCountPktsByDest_Object = MibTableColumn
srpMACCountPktsByDest = _SrpMACCountPktsByDest_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 8),
    _SrpMACCountPktsByDest_Type()
)
srpMACCountPktsByDest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpMACCountPktsByDest.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountPktsByDest.setDescription("Counter for the number of packets send to a particular destination node's MAC address. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of srpMACDestDiscontTimeStamp.")
_SrpMACRejectPktsBySourceFlag_Type = TruthValue
_SrpMACRejectPktsBySourceFlag_Object = MibTableColumn
srpMACRejectPktsBySourceFlag = _SrpMACRejectPktsBySourceFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 9),
    _SrpMACRejectPktsBySourceFlag_Type()
)
srpMACRejectPktsBySourceFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACRejectPktsBySourceFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACRejectPktsBySourceFlag.setDescription("Indicates that packets are to be rejected for a particular source address.")
_SrpMACRejectPktsBySourceAddress_Type = MacAddress
_SrpMACRejectPktsBySourceAddress_Object = MibTableColumn
srpMACRejectPktsBySourceAddress = _SrpMACRejectPktsBySourceAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 10),
    _SrpMACRejectPktsBySourceAddress_Type()
)
srpMACRejectPktsBySourceAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACRejectPktsBySourceAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACRejectPktsBySourceAddress.setDescription("Indicates the particular source address for which packets are to rejected when the corresponding instance of srpMACRejectPktsBySourceFlag has the value 'true'.")
_SrpMACRejectPktsByDestFlag_Type = TruthValue
_SrpMACRejectPktsByDestFlag_Object = MibTableColumn
srpMACRejectPktsByDestFlag = _SrpMACRejectPktsByDestFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 11),
    _SrpMACRejectPktsByDestFlag_Type()
)
srpMACRejectPktsByDestFlag.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACRejectPktsByDestFlag.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACRejectPktsByDestFlag.setDescription("Indicates that packets are to be rejected for a particular destination address.")
_SrpMACRejectPktsByDestAddress_Type = MacAddress
_SrpMACRejectPktsByDestAddress_Object = MibTableColumn
srpMACRejectPktsByDestAddress = _SrpMACRejectPktsByDestAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 1, 6, 1, 12),
    _SrpMACRejectPktsByDestAddress_Type()
)
srpMACRejectPktsByDestAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    srpMACRejectPktsByDestAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACRejectPktsByDestAddress.setDescription("Indicates the particular destination address for which packets are to rejected when the corresponding instance of srpMACRejectPktsByDestFlag has the value 'true'.")
_SrpRingCounters_ObjectIdentity = ObjectIdentity
srpRingCounters = _SrpRingCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2)
)
_SrpRingCountersCurrentTable_Object = MibTable
srpRingCountersCurrentTable = _SrpRingCountersCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1)
)
if mibBuilder.loadTexts:
    srpRingCountersCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCountersCurrentTable.setDescription("The Physical medium dependent layer Current counters table.")
_SrpRingCountersCurrentEntry_Object = MibTableRow
srpRingCountersCurrentEntry = _SrpRingCountersCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1)
)
srpRingCountersCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpRingInterfaceSide"),
)
if mibBuilder.loadTexts:
    srpRingCountersCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCountersCurrentEntry.setDescription("Packets and octets statistics for the current interval for the Physical medium dependent layer of a particular side of a particular SRP interface. The corresponding instance of srpIfTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_SrpRingInterfaceSide_Type = InterfaceSide
_SrpRingInterfaceSide_Object = MibTableColumn
srpRingInterfaceSide = _SrpRingInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 1),
    _SrpRingInterfaceSide_Type()
)
srpRingInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpRingInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpRingInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")
_SrpRingCurUcastLowPriPktsIn_Type = PerfCurrentCount64
_SrpRingCurUcastLowPriPktsIn_Object = MibTableColumn
srpRingCurUcastLowPriPktsIn = _SrpRingCurUcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 2),
    _SrpRingCurUcastLowPriPktsIn_Type()
)
srpRingCurUcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriPktsIn.setDescription("The counter associated with the number of low priority unicast packets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastLowPriOctetsIn_Type = PerfCurrentCount64
_SrpRingCurUcastLowPriOctetsIn_Object = MibTableColumn
srpRingCurUcastLowPriOctetsIn = _SrpRingCurUcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 3),
    _SrpRingCurUcastLowPriOctetsIn_Type()
)
srpRingCurUcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriOctetsIn.setDescription("The counter associated with the number of low priority unicast octets received from the Physical medium dependent layer in the current 15minute interval.")
_SrpRingCurMcastLowPriPktsIn_Type = PerfCurrentCount64
_SrpRingCurMcastLowPriPktsIn_Object = MibTableColumn
srpRingCurMcastLowPriPktsIn = _SrpRingCurMcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 4),
    _SrpRingCurMcastLowPriPktsIn_Type()
)
srpRingCurMcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriPktsIn.setDescription("The counter associated with the number of low priority multicast packets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastLowPriOctetsIn_Type = PerfCurrentCount64
_SrpRingCurMcastLowPriOctetsIn_Object = MibTableColumn
srpRingCurMcastLowPriOctetsIn = _SrpRingCurMcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 5),
    _SrpRingCurMcastLowPriOctetsIn_Type()
)
srpRingCurMcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriOctetsIn.setDescription("The counter associated with the number of low priority multicast octets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastHighPriPktsIn_Type = PerfCurrentCount64
_SrpRingCurUcastHighPriPktsIn_Object = MibTableColumn
srpRingCurUcastHighPriPktsIn = _SrpRingCurUcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 6),
    _SrpRingCurUcastHighPriPktsIn_Type()
)
srpRingCurUcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriPktsIn.setDescription("The counter associated with the number of high priority unicast packets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastHighPriOctetsIn_Type = PerfCurrentCount64
_SrpRingCurUcastHighPriOctetsIn_Object = MibTableColumn
srpRingCurUcastHighPriOctetsIn = _SrpRingCurUcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 7),
    _SrpRingCurUcastHighPriOctetsIn_Type()
)
srpRingCurUcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority unicast octets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastHighPriPktsIn_Type = PerfCurrentCount64
_SrpRingCurMcastHighPriPktsIn_Object = MibTableColumn
srpRingCurMcastHighPriPktsIn = _SrpRingCurMcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 8),
    _SrpRingCurMcastHighPriPktsIn_Type()
)
srpRingCurMcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriPktsIn.setDescription("The counter associated with the number of high priority multicast packets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastHighPriOctetsIn_Type = PerfCurrentCount64
_SrpRingCurMcastHighPriOctetsIn_Object = MibTableColumn
srpRingCurMcastHighPriOctetsIn = _SrpRingCurMcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 9),
    _SrpRingCurMcastHighPriOctetsIn_Type()
)
srpRingCurMcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority multicast octets received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastLowPriPktsOut_Type = PerfCurrentCount64
_SrpRingCurUcastLowPriPktsOut_Object = MibTableColumn
srpRingCurUcastLowPriPktsOut = _SrpRingCurUcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 10),
    _SrpRingCurUcastLowPriPktsOut_Type()
)
srpRingCurUcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriPktsOut.setDescription("The counter associated with the number of low priority unicast packets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastLowPriOctetsOut_Type = PerfCurrentCount64
_SrpRingCurUcastLowPriOctetsOut_Object = MibTableColumn
srpRingCurUcastLowPriOctetsOut = _SrpRingCurUcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 11),
    _SrpRingCurUcastLowPriOctetsOut_Type()
)
srpRingCurUcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastLowPriOctetsOut.setDescription("The counter associated with the number of low priority unicast octets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastLowPriPktsOut_Type = PerfCurrentCount64
_SrpRingCurMcastLowPriPktsOut_Object = MibTableColumn
srpRingCurMcastLowPriPktsOut = _SrpRingCurMcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 12),
    _SrpRingCurMcastLowPriPktsOut_Type()
)
srpRingCurMcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriPktsOut.setDescription("The counter associated with the number of low priority multicast packets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastLowPriOctetsOut_Type = PerfCurrentCount64
_SrpRingCurMcastLowPriOctetsOut_Object = MibTableColumn
srpRingCurMcastLowPriOctetsOut = _SrpRingCurMcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 13),
    _SrpRingCurMcastLowPriOctetsOut_Type()
)
srpRingCurMcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastLowPriOctetsOut.setDescription("The counter associated with the number of low priority multicast octets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastHighPriPktsOut_Type = PerfCurrentCount64
_SrpRingCurUcastHighPriPktsOut_Object = MibTableColumn
srpRingCurUcastHighPriPktsOut = _SrpRingCurUcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 14),
    _SrpRingCurUcastHighPriPktsOut_Type()
)
srpRingCurUcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriPktsOut.setDescription("The counter associated with the number of high priority unicast packets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurUcastHighPriOctetsOut_Type = PerfCurrentCount64
_SrpRingCurUcastHighPriOctetsOut_Object = MibTableColumn
srpRingCurUcastHighPriOctetsOut = _SrpRingCurUcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 15),
    _SrpRingCurUcastHighPriOctetsOut_Type()
)
srpRingCurUcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurUcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority unicast octets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastHighPriPktsOut_Type = PerfCurrentCount64
_SrpRingCurMcastHighPriPktsOut_Object = MibTableColumn
srpRingCurMcastHighPriPktsOut = _SrpRingCurMcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 16),
    _SrpRingCurMcastHighPriPktsOut_Type()
)
srpRingCurMcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriPktsOut.setDescription("The counter associated with the number of high priority multicast packets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurMcastHighPriOctetsOut_Type = PerfCurrentCount64
_SrpRingCurMcastHighPriOctetsOut_Object = MibTableColumn
srpRingCurMcastHighPriOctetsOut = _SrpRingCurMcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 1, 1, 17),
    _SrpRingCurMcastHighPriOctetsOut_Type()
)
srpRingCurMcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCurMcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority multicast octets going to the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCountersIntervalTable_Object = MibTable
srpRingCountersIntervalTable = _SrpRingCountersIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2)
)
if mibBuilder.loadTexts:
    srpRingCountersIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCountersIntervalTable.setDescription("The Physical medium dependent layer Interval counters table.")
_SrpRingCountersIntervalEntry_Object = MibTableRow
srpRingCountersIntervalEntry = _SrpRingCountersIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1)
)
srpRingCountersIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpRingIntInterfaceSide"),
    (0, "CISCO-SRP-MIB", "srpRingIntNumber"),
)
if mibBuilder.loadTexts:
    srpRingCountersIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCountersIntervalEntry.setDescription("Packets and octets statistics collected for a particular interval for the Physical medium dependent layer of a particular side of a particular SRP interface. The number of 15-minute intervals is between 1 and 96, identifies the intervals for which the set of and statistics is available.")
_SrpRingIntInterfaceSide_Type = InterfaceSide
_SrpRingIntInterfaceSide_Object = MibTableColumn
srpRingIntInterfaceSide = _SrpRingIntInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 1),
    _SrpRingIntInterfaceSide_Type()
)
srpRingIntInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpRingIntInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")


class _SrpRingIntNumber_Type(Integer32):
    """Custom type srpRingIntNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SrpRingIntNumber_Type.__name__ = "Integer32"
_SrpRingIntNumber_Object = MibTableColumn
srpRingIntNumber = _SrpRingIntNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 2),
    _SrpRingIntNumber_Type()
)
srpRingIntNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpRingIntNumber.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntNumber.setDescription("A number between 1 and 96, which identifies the intervals for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_SrpRingIntWrapCounter_Type = Counter32
_SrpRingIntWrapCounter_Object = MibTableColumn
srpRingIntWrapCounter = _SrpRingIntWrapCounter_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 3),
    _SrpRingIntWrapCounter_Type()
)
srpRingIntWrapCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntWrapCounter.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntWrapCounter.setDescription("The counter counts the number of transition from unwrap to wrap state for the last intervals described by the srpRingIntNumber variable.")
_SrpRingIntUcastLowPriPktsIn_Type = PerfIntervalCount64
_SrpRingIntUcastLowPriPktsIn_Object = MibTableColumn
srpRingIntUcastLowPriPktsIn = _SrpRingIntUcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 4),
    _SrpRingIntUcastLowPriPktsIn_Type()
)
srpRingIntUcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriPktsIn.setDescription("The counter associated with the number of low priority unicast packets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastLowPriOctetsIn_Type = PerfIntervalCount64
_SrpRingIntUcastLowPriOctetsIn_Object = MibTableColumn
srpRingIntUcastLowPriOctetsIn = _SrpRingIntUcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 5),
    _SrpRingIntUcastLowPriOctetsIn_Type()
)
srpRingIntUcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriOctetsIn.setDescription("The counter associated with the number of low priority unicast octets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastLowPriPktsIn_Type = PerfIntervalCount64
_SrpRingIntMcastLowPriPktsIn_Object = MibTableColumn
srpRingIntMcastLowPriPktsIn = _SrpRingIntMcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 6),
    _SrpRingIntMcastLowPriPktsIn_Type()
)
srpRingIntMcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriPktsIn.setDescription("The counter associated with the number of low priority multicast packets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastLowPriOctetsIn_Type = PerfIntervalCount64
_SrpRingIntMcastLowPriOctetsIn_Object = MibTableColumn
srpRingIntMcastLowPriOctetsIn = _SrpRingIntMcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 7),
    _SrpRingIntMcastLowPriOctetsIn_Type()
)
srpRingIntMcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriOctetsIn.setDescription("The counter associated with the number of low priority multicast octets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastHighPriPktsIn_Type = PerfIntervalCount64
_SrpRingIntUcastHighPriPktsIn_Object = MibTableColumn
srpRingIntUcastHighPriPktsIn = _SrpRingIntUcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 8),
    _SrpRingIntUcastHighPriPktsIn_Type()
)
srpRingIntUcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriPktsIn.setDescription("The counter associated with the number of high priority unicast packets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastHighPriOctetsIn_Type = PerfIntervalCount64
_SrpRingIntUcastHighPriOctetsIn_Object = MibTableColumn
srpRingIntUcastHighPriOctetsIn = _SrpRingIntUcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 9),
    _SrpRingIntUcastHighPriOctetsIn_Type()
)
srpRingIntUcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority unicast octets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastHighPriPktsIn_Type = PerfIntervalCount64
_SrpRingIntMcastHighPriPktsIn_Object = MibTableColumn
srpRingIntMcastHighPriPktsIn = _SrpRingIntMcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 10),
    _SrpRingIntMcastHighPriPktsIn_Type()
)
srpRingIntMcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriPktsIn.setDescription("The counter associated with the number of high priority multicast packets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastHighPriOctetsIn_Type = PerfIntervalCount64
_SrpRingIntMcastHighPriOctetsIn_Object = MibTableColumn
srpRingIntMcastHighPriOctetsIn = _SrpRingIntMcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 11),
    _SrpRingIntMcastHighPriOctetsIn_Type()
)
srpRingIntMcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority multicast octets received from the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastLowPriPktsOut_Type = PerfIntervalCount64
_SrpRingIntUcastLowPriPktsOut_Object = MibTableColumn
srpRingIntUcastLowPriPktsOut = _SrpRingIntUcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 12),
    _SrpRingIntUcastLowPriPktsOut_Type()
)
srpRingIntUcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriPktsOut.setDescription("The counter associated with the number of low priority unicast packets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastLowPriOctetsOut_Type = PerfIntervalCount64
_SrpRingIntUcastLowPriOctetsOut_Object = MibTableColumn
srpRingIntUcastLowPriOctetsOut = _SrpRingIntUcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 13),
    _SrpRingIntUcastLowPriOctetsOut_Type()
)
srpRingIntUcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastLowPriOctetsOut.setDescription("The counter associated with the number of low priority unicast octets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastLowPriPktsOut_Type = PerfIntervalCount64
_SrpRingIntMcastLowPriPktsOut_Object = MibTableColumn
srpRingIntMcastLowPriPktsOut = _SrpRingIntMcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 14),
    _SrpRingIntMcastLowPriPktsOut_Type()
)
srpRingIntMcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriPktsOut.setDescription("The counter associated with the number of low priority multicast packets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastLowPriOctetsOut_Type = PerfIntervalCount64
_SrpRingIntMcastLowPriOctetsOut_Object = MibTableColumn
srpRingIntMcastLowPriOctetsOut = _SrpRingIntMcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 15),
    _SrpRingIntMcastLowPriOctetsOut_Type()
)
srpRingIntMcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastLowPriOctetsOut.setDescription("The counter associated with the number of low priority multicast octets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastHighPriPktsOut_Type = PerfIntervalCount64
_SrpRingIntUcastHighPriPktsOut_Object = MibTableColumn
srpRingIntUcastHighPriPktsOut = _SrpRingIntUcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 16),
    _SrpRingIntUcastHighPriPktsOut_Type()
)
srpRingIntUcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriPktsOut.setDescription("The counter associated with the number of high priority unicast packets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntUcastHighPriOctetsOut_Type = PerfIntervalCount64
_SrpRingIntUcastHighPriOctetsOut_Object = MibTableColumn
srpRingIntUcastHighPriOctetsOut = _SrpRingIntUcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 17),
    _SrpRingIntUcastHighPriOctetsOut_Type()
)
srpRingIntUcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntUcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority unicast octets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastHighPriPktsOut_Type = PerfIntervalCount64
_SrpRingIntMcastHighPriPktsOut_Object = MibTableColumn
srpRingIntMcastHighPriPktsOut = _SrpRingIntMcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 18),
    _SrpRingIntMcastHighPriPktsOut_Type()
)
srpRingIntMcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriPktsOut.setDescription("The counter associated with the number of high priority multicast packets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntMcastHighPriOctetsOut_Type = PerfIntervalCount64
_SrpRingIntMcastHighPriOctetsOut_Object = MibTableColumn
srpRingIntMcastHighPriOctetsOut = _SrpRingIntMcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 2, 2, 1, 19),
    _SrpRingIntMcastHighPriOctetsOut_Type()
)
srpRingIntMcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpRingIntMcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority multicast octets going to the Physical medium dependent layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostCounters_ObjectIdentity = ObjectIdentity
srpHostCounters = _SrpHostCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3)
)
_SrpHostCountersCurrentTable_Object = MibTable
srpHostCountersCurrentTable = _SrpHostCountersCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1)
)
if mibBuilder.loadTexts:
    srpHostCountersCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCountersCurrentTable.setDescription("The Higher Layer Current counters table.")
_SrpHostCountersCurrentEntry_Object = MibTableRow
srpHostCountersCurrentEntry = _SrpHostCountersCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1)
)
srpHostCountersCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpHostInterfaceSide"),
)
if mibBuilder.loadTexts:
    srpHostCountersCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCountersCurrentEntry.setDescription("Packets and octets statistics for the current interval for the Higher Layer of a particular side of a particular SRP interface. The corresponding instance of srpIfTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_SrpHostInterfaceSide_Type = InterfaceSide
_SrpHostInterfaceSide_Object = MibTableColumn
srpHostInterfaceSide = _SrpHostInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 1),
    _SrpHostInterfaceSide_Type()
)
srpHostInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpHostInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpHostInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")
_SrpHostCurUcastLowPriPktsIn_Type = PerfCurrentCount64
_SrpHostCurUcastLowPriPktsIn_Object = MibTableColumn
srpHostCurUcastLowPriPktsIn = _SrpHostCurUcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 2),
    _SrpHostCurUcastLowPriPktsIn_Type()
)
srpHostCurUcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriPktsIn.setDescription("The counter associated with the number of total unicast packets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastLowPriOctetsIn_Type = PerfCurrentCount64
_SrpHostCurUcastLowPriOctetsIn_Object = MibTableColumn
srpHostCurUcastLowPriOctetsIn = _SrpHostCurUcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 3),
    _SrpHostCurUcastLowPriOctetsIn_Type()
)
srpHostCurUcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriOctetsIn.setDescription("The counter associated with the number of total unicast octets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastLowPriPktsIn_Type = PerfCurrentCount64
_SrpHostCurMcastLowPriPktsIn_Object = MibTableColumn
srpHostCurMcastLowPriPktsIn = _SrpHostCurMcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 4),
    _SrpHostCurMcastLowPriPktsIn_Type()
)
srpHostCurMcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriPktsIn.setDescription("The counter associated with the number of total multicast packets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastLowPriOctetsIn_Type = PerfCurrentCount64
_SrpHostCurMcastLowPriOctetsIn_Object = MibTableColumn
srpHostCurMcastLowPriOctetsIn = _SrpHostCurMcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 5),
    _SrpHostCurMcastLowPriOctetsIn_Type()
)
srpHostCurMcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriOctetsIn.setDescription("The counter associated with the number of total multicast octets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastHighPriPktsIn_Type = PerfCurrentCount64
_SrpHostCurUcastHighPriPktsIn_Object = MibTableColumn
srpHostCurUcastHighPriPktsIn = _SrpHostCurUcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 6),
    _SrpHostCurUcastHighPriPktsIn_Type()
)
srpHostCurUcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriPktsIn.setDescription("The counter associated with the number of high priority unicast packets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastHighPriOctetsIn_Type = PerfCurrentCount64
_SrpHostCurUcastHighPriOctetsIn_Object = MibTableColumn
srpHostCurUcastHighPriOctetsIn = _SrpHostCurUcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 7),
    _SrpHostCurUcastHighPriOctetsIn_Type()
)
srpHostCurUcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority unicast octets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastHighPriPktsIn_Type = PerfCurrentCount64
_SrpHostCurMcastHighPriPktsIn_Object = MibTableColumn
srpHostCurMcastHighPriPktsIn = _SrpHostCurMcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 8),
    _SrpHostCurMcastHighPriPktsIn_Type()
)
srpHostCurMcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriPktsIn.setDescription("The counter associated with the number of high priority multicast packets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastHighPriOctetsIn_Type = PerfCurrentCount64
_SrpHostCurMcastHighPriOctetsIn_Object = MibTableColumn
srpHostCurMcastHighPriOctetsIn = _SrpHostCurMcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 9),
    _SrpHostCurMcastHighPriOctetsIn_Type()
)
srpHostCurMcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority multicast octets received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastLowPriPktsOut_Type = PerfCurrentCount64
_SrpHostCurUcastLowPriPktsOut_Object = MibTableColumn
srpHostCurUcastLowPriPktsOut = _SrpHostCurUcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 10),
    _SrpHostCurUcastLowPriPktsOut_Type()
)
srpHostCurUcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriPktsOut.setDescription("The counter associated with the number of total unicast packets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastLowPriOctetsOut_Type = PerfCurrentCount64
_SrpHostCurUcastLowPriOctetsOut_Object = MibTableColumn
srpHostCurUcastLowPriOctetsOut = _SrpHostCurUcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 11),
    _SrpHostCurUcastLowPriOctetsOut_Type()
)
srpHostCurUcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastLowPriOctetsOut.setDescription("The counter associated with the number of total unicast octets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastLowPriPktsOut_Type = PerfCurrentCount64
_SrpHostCurMcastLowPriPktsOut_Object = MibTableColumn
srpHostCurMcastLowPriPktsOut = _SrpHostCurMcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 12),
    _SrpHostCurMcastLowPriPktsOut_Type()
)
srpHostCurMcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriPktsOut.setDescription("The counter associated with the number of total multicast packets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastLowPriOctetsOut_Type = PerfCurrentCount64
_SrpHostCurMcastLowPriOctetsOut_Object = MibTableColumn
srpHostCurMcastLowPriOctetsOut = _SrpHostCurMcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 13),
    _SrpHostCurMcastLowPriOctetsOut_Type()
)
srpHostCurMcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastLowPriOctetsOut.setDescription("The counter associated with the number of total multicast octets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastHighPriPktsOut_Type = PerfCurrentCount64
_SrpHostCurUcastHighPriPktsOut_Object = MibTableColumn
srpHostCurUcastHighPriPktsOut = _SrpHostCurUcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 14),
    _SrpHostCurUcastHighPriPktsOut_Type()
)
srpHostCurUcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriPktsOut.setDescription("The counter associated with the number of high priority unicast packets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCurUcastHighPriOctetsOut_Type = PerfCurrentCount64
_SrpHostCurUcastHighPriOctetsOut_Object = MibTableColumn
srpHostCurUcastHighPriOctetsOut = _SrpHostCurUcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 15),
    _SrpHostCurUcastHighPriOctetsOut_Type()
)
srpHostCurUcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurUcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority unicast octets going to from the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastHighPriPktsOut_Type = PerfCurrentCount64
_SrpHostCurMcastHighPriPktsOut_Object = MibTableColumn
srpHostCurMcastHighPriPktsOut = _SrpHostCurMcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 16),
    _SrpHostCurMcastHighPriPktsOut_Type()
)
srpHostCurMcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriPktsOut.setDescription("The counter associated with the number of high priority multicast packets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCurMcastHighPriOctetsOut_Type = PerfCurrentCount64
_SrpHostCurMcastHighPriOctetsOut_Object = MibTableColumn
srpHostCurMcastHighPriOctetsOut = _SrpHostCurMcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 1, 1, 17),
    _SrpHostCurMcastHighPriOctetsOut_Type()
)
srpHostCurMcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCurMcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority multicast octets going to the Higher Layer in the current 15 minute interval.")
_SrpHostCountersIntervalTable_Object = MibTable
srpHostCountersIntervalTable = _SrpHostCountersIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2)
)
if mibBuilder.loadTexts:
    srpHostCountersIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCountersIntervalTable.setDescription("The Higher Layer Interval counters table.")
_SrpHostCountersIntervalEntry_Object = MibTableRow
srpHostCountersIntervalEntry = _SrpHostCountersIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1)
)
srpHostCountersIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpHostIntInterfaceSide"),
    (0, "CISCO-SRP-MIB", "srpHostIntNumber"),
)
if mibBuilder.loadTexts:
    srpHostCountersIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCountersIntervalEntry.setDescription("Packets and octets statistics collected for a particular interval for the Higher Layer of a particular side of a particular SRP interface. The number of 15-minute intervals is between 1 and 96, and identifies the intervals for which the set of statistics is available.")
_SrpHostIntInterfaceSide_Type = InterfaceSide
_SrpHostIntInterfaceSide_Object = MibTableColumn
srpHostIntInterfaceSide = _SrpHostIntInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 1),
    _SrpHostIntInterfaceSide_Type()
)
srpHostIntInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpHostIntInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")


class _SrpHostIntNumber_Type(Integer32):
    """Custom type srpHostIntNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SrpHostIntNumber_Type.__name__ = "Integer32"
_SrpHostIntNumber_Object = MibTableColumn
srpHostIntNumber = _SrpHostIntNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 2),
    _SrpHostIntNumber_Type()
)
srpHostIntNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpHostIntNumber.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set od statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_SrpHostIntUcastLowPriPktsIn_Type = PerfIntervalCount64
_SrpHostIntUcastLowPriPktsIn_Object = MibTableColumn
srpHostIntUcastLowPriPktsIn = _SrpHostIntUcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 3),
    _SrpHostIntUcastLowPriPktsIn_Type()
)
srpHostIntUcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriPktsIn.setDescription("The counter associated with the number of total unicast packets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastLowPriOctetsIn_Type = PerfIntervalCount64
_SrpHostIntUcastLowPriOctetsIn_Object = MibTableColumn
srpHostIntUcastLowPriOctetsIn = _SrpHostIntUcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 4),
    _SrpHostIntUcastLowPriOctetsIn_Type()
)
srpHostIntUcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriOctetsIn.setDescription("The counter associated with the number of total unicast octets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastLowPriPktsIn_Type = PerfIntervalCount64
_SrpHostIntMcastLowPriPktsIn_Object = MibTableColumn
srpHostIntMcastLowPriPktsIn = _SrpHostIntMcastLowPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 5),
    _SrpHostIntMcastLowPriPktsIn_Type()
)
srpHostIntMcastLowPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriPktsIn.setDescription("The counter associated with the number of total multicast packets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastLowPriOctetsIn_Type = PerfIntervalCount64
_SrpHostIntMcastLowPriOctetsIn_Object = MibTableColumn
srpHostIntMcastLowPriOctetsIn = _SrpHostIntMcastLowPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 6),
    _SrpHostIntMcastLowPriOctetsIn_Type()
)
srpHostIntMcastLowPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriOctetsIn.setDescription("The counter associated with the number of total multicast octets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastHighPriPktsIn_Type = PerfIntervalCount64
_SrpHostIntUcastHighPriPktsIn_Object = MibTableColumn
srpHostIntUcastHighPriPktsIn = _SrpHostIntUcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 7),
    _SrpHostIntUcastHighPriPktsIn_Type()
)
srpHostIntUcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriPktsIn.setDescription("The counter associated with the number of high priority unicast packets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastHighPriOctetsIn_Type = PerfIntervalCount64
_SrpHostIntUcastHighPriOctetsIn_Object = MibTableColumn
srpHostIntUcastHighPriOctetsIn = _SrpHostIntUcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 8),
    _SrpHostIntUcastHighPriOctetsIn_Type()
)
srpHostIntUcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority unicast octets received from from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastHighPriPktsIn_Type = PerfIntervalCount64
_SrpHostIntMcastHighPriPktsIn_Object = MibTableColumn
srpHostIntMcastHighPriPktsIn = _SrpHostIntMcastHighPriPktsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 9),
    _SrpHostIntMcastHighPriPktsIn_Type()
)
srpHostIntMcastHighPriPktsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriPktsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriPktsIn.setDescription("The counter associated with the number of high priority multicast packets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastHighPriOctetsIn_Type = PerfIntervalCount64
_SrpHostIntMcastHighPriOctetsIn_Object = MibTableColumn
srpHostIntMcastHighPriOctetsIn = _SrpHostIntMcastHighPriOctetsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 10),
    _SrpHostIntMcastHighPriOctetsIn_Type()
)
srpHostIntMcastHighPriOctetsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriOctetsIn.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriOctetsIn.setDescription("The counter associated with the number of high priority multicast octets received from the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastLowPriPktsOut_Type = PerfIntervalCount64
_SrpHostIntUcastLowPriPktsOut_Object = MibTableColumn
srpHostIntUcastLowPriPktsOut = _SrpHostIntUcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 11),
    _SrpHostIntUcastLowPriPktsOut_Type()
)
srpHostIntUcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriPktsOut.setDescription("The counter associated with the number of total unicast packets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastLowPriOctetsOut_Type = PerfIntervalCount64
_SrpHostIntUcastLowPriOctetsOut_Object = MibTableColumn
srpHostIntUcastLowPriOctetsOut = _SrpHostIntUcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 12),
    _SrpHostIntUcastLowPriOctetsOut_Type()
)
srpHostIntUcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastLowPriOctetsOut.setDescription("The counter associated with the number of total unicast octets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastLowPriPktsOut_Type = PerfIntervalCount64
_SrpHostIntMcastLowPriPktsOut_Object = MibTableColumn
srpHostIntMcastLowPriPktsOut = _SrpHostIntMcastLowPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 13),
    _SrpHostIntMcastLowPriPktsOut_Type()
)
srpHostIntMcastLowPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriPktsOut.setDescription("The counter associated with the number of total multicast packets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastLowPriOctetsOut_Type = PerfIntervalCount64
_SrpHostIntMcastLowPriOctetsOut_Object = MibTableColumn
srpHostIntMcastLowPriOctetsOut = _SrpHostIntMcastLowPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 14),
    _SrpHostIntMcastLowPriOctetsOut_Type()
)
srpHostIntMcastLowPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastLowPriOctetsOut.setDescription("The counter associated with the number of total multicast octets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastHighPriPktsOut_Type = PerfIntervalCount64
_SrpHostIntUcastHighPriPktsOut_Object = MibTableColumn
srpHostIntUcastHighPriPktsOut = _SrpHostIntUcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 15),
    _SrpHostIntUcastHighPriPktsOut_Type()
)
srpHostIntUcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriPktsOut.setDescription("The counter associated with the number of high priority unicast packets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntUcastHighPriOctetsOut_Type = PerfIntervalCount64
_SrpHostIntUcastHighPriOctetsOut_Object = MibTableColumn
srpHostIntUcastHighPriOctetsOut = _SrpHostIntUcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 16),
    _SrpHostIntUcastHighPriOctetsOut_Type()
)
srpHostIntUcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntUcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority unicast octets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastHighPriPktsOut_Type = PerfIntervalCount64
_SrpHostIntMcastHighPriPktsOut_Object = MibTableColumn
srpHostIntMcastHighPriPktsOut = _SrpHostIntMcastHighPriPktsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 17),
    _SrpHostIntMcastHighPriPktsOut_Type()
)
srpHostIntMcastHighPriPktsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriPktsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriPktsOut.setDescription("The counter associated with the number of high priority multicast packets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntMcastHighPriOctetsOut_Type = PerfIntervalCount64
_SrpHostIntMcastHighPriOctetsOut_Object = MibTableColumn
srpHostIntMcastHighPriOctetsOut = _SrpHostIntMcastHighPriOctetsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 3, 2, 1, 18),
    _SrpHostIntMcastHighPriOctetsOut_Type()
)
srpHostIntMcastHighPriOctetsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriOctetsOut.setStatus("current")
if mibBuilder.loadTexts:
    srpHostIntMcastHighPriOctetsOut.setDescription("The counter associated with the number of high priority multicast octets going to the Higher Layer in a particular 15-minute interval in the past 24 hours.")
_SrpErrorsCounters_ObjectIdentity = ObjectIdentity
srpErrorsCounters = _SrpErrorsCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4)
)
_SrpErrorsCountersCurrentTable_Object = MibTable
srpErrorsCountersCurrentTable = _SrpErrorsCountersCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1)
)
if mibBuilder.loadTexts:
    srpErrorsCountersCurrentTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsCountersCurrentTable.setDescription("The SRP Errors Current counters table.")
_SrpErrorsCountersCurrentEntry_Object = MibTableRow
srpErrorsCountersCurrentEntry = _SrpErrorsCountersCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1)
)
srpErrorsCountersCurrentEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpErrorsInterfaceSide"),
)
if mibBuilder.loadTexts:
    srpErrorsCountersCurrentEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsCountersCurrentEntry.setDescription("Errors statistics for the current interval of a particular side of a particular SRP interface. The corresponding instance of srpIfTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_SrpErrorsInterfaceSide_Type = InterfaceSide
_SrpErrorsInterfaceSide_Object = MibTableColumn
srpErrorsInterfaceSide = _SrpErrorsInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 1),
    _SrpErrorsInterfaceSide_Type()
)
srpErrorsInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpErrorsInterfaceSide.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")
_SrpRingCurRxErrorsDataParity_Type = PerfCurrentCount64
_SrpRingCurRxErrorsDataParity_Object = MibTableColumn
srpRingCurRxErrorsDataParity = _SrpRingCurRxErrorsDataParity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 2),
    _SrpRingCurRxErrorsDataParity_Type()
)
srpRingCurRxErrorsDataParity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsDataParity.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsDataParity.setDescription("The counter associated with the number of data parity errors, received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpRingCurRxErrorsShortPackets_Type = PerfCurrentCount64
_SrpRingCurRxErrorsShortPackets_Object = MibTableColumn
srpRingCurRxErrorsShortPackets = _SrpRingCurRxErrorsShortPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 3),
    _SrpRingCurRxErrorsShortPackets_Type()
)
srpRingCurRxErrorsShortPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsShortPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsShortPackets.setDescription("The counter associated with the number of short packets, received from the Physical medium dependent layer in the current 15 minute interval. A short packet is 16 octets or less.")
_SrpRingCurRxErrorsGiantPackets_Type = PerfCurrentCount64
_SrpRingCurRxErrorsGiantPackets_Object = MibTableColumn
srpRingCurRxErrorsGiantPackets = _SrpRingCurRxErrorsGiantPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 4),
    _SrpRingCurRxErrorsGiantPackets_Type()
)
srpRingCurRxErrorsGiantPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsGiantPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsGiantPackets.setDescription("The counter associated with the number of giant packets, received from the Physical medium dependent layer in the current 15 minute interval. A giant packet is larger than max size MTU, which is 9216 octets.")
_SrpRingCurRxErrorsSideBadPackets_Type = PerfCurrentCount64
_SrpRingCurRxErrorsSideBadPackets_Object = MibTableColumn
srpRingCurRxErrorsSideBadPackets = _SrpRingCurRxErrorsSideBadPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 5),
    _SrpRingCurRxErrorsSideBadPackets_Type()
)
srpRingCurRxErrorsSideBadPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsSideBadPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsSideBadPackets.setDescription("The counter associated with the current number of bad packets, received from the Physical medium dependent layer in the current 15 minute interval. A bad packet is an empty packet with a valid Start-Of-Packet signal causing an incorrect CRC.")
_SrpRingCurRxErrorsCRC_Type = PerfCurrentCount64
_SrpRingCurRxErrorsCRC_Object = MibTableColumn
srpRingCurRxErrorsCRC = _SrpRingCurRxErrorsCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 6),
    _SrpRingCurRxErrorsCRC_Type()
)
srpRingCurRxErrorsCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsCRC.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingCurRxErrorsCRC.setDescription("The counter associated with the current number of packets with CRC errors, received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpHostCurRxErrorsDataParity_Type = PerfCurrentCount64
_SrpHostCurRxErrorsDataParity_Object = MibTableColumn
srpHostCurRxErrorsDataParity = _SrpHostCurRxErrorsDataParity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 7),
    _SrpHostCurRxErrorsDataParity_Type()
)
srpHostCurRxErrorsDataParity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsDataParity.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsDataParity.setDescription("The counter associated with the current number of data parity errors, received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurRxErrorsShortPackets_Type = PerfCurrentCount64
_SrpHostCurRxErrorsShortPackets_Object = MibTableColumn
srpHostCurRxErrorsShortPackets = _SrpHostCurRxErrorsShortPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 8),
    _SrpHostCurRxErrorsShortPackets_Type()
)
srpHostCurRxErrorsShortPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsShortPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsShortPackets.setDescription("The counter associated with the current number of short packets, received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurRxErrorsGiantPackets_Type = PerfCurrentCount64
_SrpHostCurRxErrorsGiantPackets_Object = MibTableColumn
srpHostCurRxErrorsGiantPackets = _SrpHostCurRxErrorsGiantPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 9),
    _SrpHostCurRxErrorsGiantPackets_Type()
)
srpHostCurRxErrorsGiantPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsGiantPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsGiantPackets.setDescription("The counter associated with the current number of giant packets, received from the Higher Layer in the current 15 minute interval.")
_SrpHostCurRxErrorsSideBadPackets_Type = PerfCurrentCount64
_SrpHostCurRxErrorsSideBadPackets_Object = MibTableColumn
srpHostCurRxErrorsSideBadPackets = _SrpHostCurRxErrorsSideBadPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 1, 1, 10),
    _SrpHostCurRxErrorsSideBadPackets_Type()
)
srpHostCurRxErrorsSideBadPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsSideBadPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostCurRxErrorsSideBadPackets.setDescription("The counter associated with the current number of bad packets, received from the Higher Layer in the current 15 minute interval.")
_SrpErrorsCountersIntervalTable_Object = MibTable
srpErrorsCountersIntervalTable = _SrpErrorsCountersIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2)
)
if mibBuilder.loadTexts:
    srpErrorsCountersIntervalTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsCountersIntervalTable.setDescription("The SRP Errors Interval counters table.")
_SrpErrorsCountersIntervalEntry_Object = MibTableRow
srpErrorsCountersIntervalEntry = _SrpErrorsCountersIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1)
)
srpErrorsCountersIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpErrorsIntervalInterfaceSide"),
    (0, "CISCO-SRP-MIB", "srpErrorsIntervalNumber"),
)
if mibBuilder.loadTexts:
    srpErrorsCountersIntervalEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsCountersIntervalEntry.setDescription("Error statistics collected for a particular interval of a particular side of a particular SRP interface. The number of 15-minute intervals is between 1 and 96, and identifies the intervals for which the set of statistics is available.")
_SrpErrorsIntervalInterfaceSide_Type = InterfaceSide
_SrpErrorsIntervalInterfaceSide_Object = MibTableColumn
srpErrorsIntervalInterfaceSide = _SrpErrorsIntervalInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 1),
    _SrpErrorsIntervalInterfaceSide_Type()
)
srpErrorsIntervalInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpErrorsIntervalInterfaceSide.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsIntervalInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")


class _SrpErrorsIntervalNumber_Type(Integer32):
    """Custom type srpErrorsIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SrpErrorsIntervalNumber_Type.__name__ = "Integer32"
_SrpErrorsIntervalNumber_Object = MibTableColumn
srpErrorsIntervalNumber = _SrpErrorsIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 2),
    _SrpErrorsIntervalNumber_Type()
)
srpErrorsIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpErrorsIntervalNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsIntervalNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set od statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_SrpRingIntRxErrorsDataParity_Type = PerfIntervalCount64
_SrpRingIntRxErrorsDataParity_Object = MibTableColumn
srpRingIntRxErrorsDataParity = _SrpRingIntRxErrorsDataParity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 3),
    _SrpRingIntRxErrorsDataParity_Type()
)
srpRingIntRxErrorsDataParity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsDataParity.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsDataParity.setDescription("The counter associated with the interval number of data parity errors, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntRxErrorsShortPackets_Type = PerfIntervalCount64
_SrpRingIntRxErrorsShortPackets_Object = MibTableColumn
srpRingIntRxErrorsShortPackets = _SrpRingIntRxErrorsShortPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 4),
    _SrpRingIntRxErrorsShortPackets_Type()
)
srpRingIntRxErrorsShortPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsShortPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsShortPackets.setDescription("The counter associated with the interval number of short packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntRxErrorsGiantPackets_Type = PerfIntervalCount64
_SrpRingIntRxErrorsGiantPackets_Object = MibTableColumn
srpRingIntRxErrorsGiantPackets = _SrpRingIntRxErrorsGiantPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 5),
    _SrpRingIntRxErrorsGiantPackets_Type()
)
srpRingIntRxErrorsGiantPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsGiantPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsGiantPackets.setDescription("The counter associated with the interval number of giant packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntRxErrorsSideBadPackets_Type = PerfIntervalCount64
_SrpRingIntRxErrorsSideBadPackets_Object = MibTableColumn
srpRingIntRxErrorsSideBadPackets = _SrpRingIntRxErrorsSideBadPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 6),
    _SrpRingIntRxErrorsSideBadPackets_Type()
)
srpRingIntRxErrorsSideBadPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsSideBadPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsSideBadPackets.setDescription("The counter associated with the interval number of bad packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpRingIntRxErrorsCRC_Type = PerfIntervalCount64
_SrpRingIntRxErrorsCRC_Object = MibTableColumn
srpRingIntRxErrorsCRC = _SrpRingIntRxErrorsCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 7),
    _SrpRingIntRxErrorsCRC_Type()
)
srpRingIntRxErrorsCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsCRC.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpRingIntRxErrorsCRC.setDescription("The counter associated with the interval number of packets with CRC errors, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntRxErrorsDataParity_Type = PerfIntervalCount64
_SrpHostIntRxErrorsDataParity_Object = MibTableColumn
srpHostIntRxErrorsDataParity = _SrpHostIntRxErrorsDataParity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 8),
    _SrpHostIntRxErrorsDataParity_Type()
)
srpHostIntRxErrorsDataParity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsDataParity.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsDataParity.setDescription("The counter associated with the interval number of data parity errors, received from the higher layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntRxErrorsShortPackets_Type = PerfIntervalCount64
_SrpHostIntRxErrorsShortPackets_Object = MibTableColumn
srpHostIntRxErrorsShortPackets = _SrpHostIntRxErrorsShortPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 9),
    _SrpHostIntRxErrorsShortPackets_Type()
)
srpHostIntRxErrorsShortPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsShortPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsShortPackets.setDescription("The counter associated with the interval number of short packets, received from the higher layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntRxErrorsGiantPackets_Type = PerfIntervalCount64
_SrpHostIntRxErrorsGiantPackets_Object = MibTableColumn
srpHostIntRxErrorsGiantPackets = _SrpHostIntRxErrorsGiantPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 10),
    _SrpHostIntRxErrorsGiantPackets_Type()
)
srpHostIntRxErrorsGiantPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsGiantPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsGiantPackets.setDescription("The counter associated with the interval number of giant packets, received from the higher layer in a particular 15-minute interval in the past 24 hours.")
_SrpHostIntRxErrorsSideBadPackets_Type = PerfIntervalCount64
_SrpHostIntRxErrorsSideBadPackets_Object = MibTableColumn
srpHostIntRxErrorsSideBadPackets = _SrpHostIntRxErrorsSideBadPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 2, 1, 11),
    _SrpHostIntRxErrorsSideBadPackets_Type()
)
srpHostIntRxErrorsSideBadPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsSideBadPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpHostIntRxErrorsSideBadPackets.setDescription("The counter associated with the interval number of bad packets, received from the higher layer in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntCurrTable_Object = MibTable
srpErrCntCurrTable = _SrpErrCntCurrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3)
)
if mibBuilder.loadTexts:
    srpErrCntCurrTable.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrTable.setDescription("The SRP Errors Current counters table.")
_SrpErrCntCurrEntry_Object = MibTableRow
srpErrCntCurrEntry = _SrpErrCntCurrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1)
)
srpErrCntCurrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpErrCntCurrInterfaceSide"),
)
if mibBuilder.loadTexts:
    srpErrCntCurrEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrEntry.setDescription("Errors statistics for the current interval of a particular side of a particular SRP interface. The corresponding instance of srpIfTimeElapsed indicates the number of seconds which have elapsed so far in the current interval.")
_SrpErrCntCurrInterfaceSide_Type = InterfaceSide
_SrpErrCntCurrInterfaceSide_Object = MibTableColumn
srpErrCntCurrInterfaceSide = _SrpErrCntCurrInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 1),
    _SrpErrCntCurrInterfaceSide_Type()
)
srpErrCntCurrInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpErrCntCurrInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")
_SrpErrCntCurrRingRxTtlExpPkts_Type = PerfCurrentCount64
_SrpErrCntCurrRingRxTtlExpPkts_Object = MibTableColumn
srpErrCntCurrRingRxTtlExpPkts = _SrpErrCntCurrRingRxTtlExpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 2),
    _SrpErrCntCurrRingRxTtlExpPkts_Type()
)
srpErrCntCurrRingRxTtlExpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxTtlExpPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxTtlExpPkts.setDescription("The counter associated with the number of packets discarded due to TTL expiry, received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpErrCntCurrRingRxShortPkts_Type = PerfCurrentCount64
_SrpErrCntCurrRingRxShortPkts_Object = MibTableColumn
srpErrCntCurrRingRxShortPkts = _SrpErrCntCurrRingRxShortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 3),
    _SrpErrCntCurrRingRxShortPkts_Type()
)
srpErrCntCurrRingRxShortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxShortPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxShortPkts.setDescription("The counter associated with the number of short packets, received from the Physical medium dependent layer in the current 15 minute interval. A short packet is 16 octets or less.")
_SrpErrCntCurrRingRxGiantPkts_Type = PerfCurrentCount64
_SrpErrCntCurrRingRxGiantPkts_Object = MibTableColumn
srpErrCntCurrRingRxGiantPkts = _SrpErrCntCurrRingRxGiantPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 4),
    _SrpErrCntCurrRingRxGiantPkts_Type()
)
srpErrCntCurrRingRxGiantPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxGiantPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxGiantPkts.setDescription("The counter associated with the number of giant packets, received from the Physical medium dependent layer in the current 15 minute interval. A giant packet is larger than max size packet, which is 9216 octets.")
_SrpErrCntCurrRingRxAbortPkts_Type = PerfCurrentCount64
_SrpErrCntCurrRingRxAbortPkts_Object = MibTableColumn
srpErrCntCurrRingRxAbortPkts = _SrpErrCntCurrRingRxAbortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 5),
    _SrpErrCntCurrRingRxAbortPkts_Type()
)
srpErrCntCurrRingRxAbortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxAbortPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxAbortPkts.setDescription("The counter associated with the current number of aborted packets, received from the Physical medium dependent layer in the current 15 minute interval. Aborted packets are packets that have been aborted by an abort sequence code.")
_SrpErrCntCurrRingRxCRC_Type = PerfCurrentCount64
_SrpErrCntCurrRingRxCRC_Object = MibTableColumn
srpErrCntCurrRingRxCRC = _SrpErrCntCurrRingRxCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 6),
    _SrpErrCntCurrRingRxCRC_Type()
)
srpErrCntCurrRingRxCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxCRC.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrRingRxCRC.setDescription("The counter associated with the current number of packets with CRC errors, received from the Physical medium dependent layer in the current 15 minute interval.")
_SrpErrCntCurrHostRxDiscardPkts_Type = PerfCurrentCount64
_SrpErrCntCurrHostRxDiscardPkts_Object = MibTableColumn
srpErrCntCurrHostRxDiscardPkts = _SrpErrCntCurrHostRxDiscardPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 7),
    _SrpErrCntCurrHostRxDiscardPkts_Type()
)
srpErrCntCurrHostRxDiscardPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrHostRxDiscardPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrHostRxDiscardPkts.setDescription("The counter associated with the current number of packets which were prevented from being delivered to the Higher Layer because of a resource limitation, in the current 15 minute interval.")
_SrpErrCntCurrHostRxShortPkts_Type = PerfCurrentCount64
_SrpErrCntCurrHostRxShortPkts_Object = MibTableColumn
srpErrCntCurrHostRxShortPkts = _SrpErrCntCurrHostRxShortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 8),
    _SrpErrCntCurrHostRxShortPkts_Type()
)
srpErrCntCurrHostRxShortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrHostRxShortPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrHostRxShortPkts.setDescription("The counter associated with the current number of packets which were prevented from being delivered to the Higher Layer because of being too short, in the current 15 minute interval.")
_SrpErrCntCurrHostRxGiantPkts_Type = PerfCurrentCount64
_SrpErrCntCurrHostRxGiantPkts_Object = MibTableColumn
srpErrCntCurrHostRxGiantPkts = _SrpErrCntCurrHostRxGiantPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 3, 1, 9),
    _SrpErrCntCurrHostRxGiantPkts_Type()
)
srpErrCntCurrHostRxGiantPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntCurrHostRxGiantPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrHostRxGiantPkts.setDescription("The counter associated with the current number of packets discarded because of being too big for the higher layer, in the current 15 minute interval.")
_SrpErrCntIntTable_Object = MibTable
srpErrCntIntTable = _SrpErrCntIntTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4)
)
if mibBuilder.loadTexts:
    srpErrCntIntTable.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntTable.setDescription("The SRP Errors Interval counters table.")
_SrpErrCntIntEntry_Object = MibTableRow
srpErrCntIntEntry = _SrpErrCntIntEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1)
)
srpErrCntIntEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SRP-MIB", "srpErrCntIntInterfaceSide"),
    (0, "CISCO-SRP-MIB", "srpErrCntIntNumber"),
)
if mibBuilder.loadTexts:
    srpErrCntIntEntry.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntEntry.setDescription("Error statistics collected for a particular interval of a particular side of a particular SRP interface. The number of 15-minute intervals is between 1 and 96, and identifies the intervals for which the set of statistics is available. The value of srpIfValidIntervals indicates how many intervals are currently available.")
_SrpErrCntIntInterfaceSide_Type = InterfaceSide
_SrpErrCntIntInterfaceSide_Object = MibTableColumn
srpErrCntIntInterfaceSide = _SrpErrCntIntInterfaceSide_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 1),
    _SrpErrCntIntInterfaceSide_Type()
)
srpErrCntIntInterfaceSide.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpErrCntIntInterfaceSide.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntInterfaceSide.setDescription("An indication of the side of the interface for which this row contains information.")


class _SrpErrCntIntNumber_Type(Integer32):
    """Custom type srpErrCntIntNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_SrpErrCntIntNumber_Type.__name__ = "Integer32"
_SrpErrCntIntNumber_Object = MibTableColumn
srpErrCntIntNumber = _SrpErrCntIntNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 2),
    _SrpErrCntIntNumber_Type()
)
srpErrCntIntNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    srpErrCntIntNumber.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntNumber.setDescription("A number between 1 and 96, which identifies the interval for which the set od statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and interval identified by N is the interval immediately preceding the one identified by N-1.")
_SrpErrCntIntRingRxTtlExpPkts_Type = PerfIntervalCount64
_SrpErrCntIntRingRxTtlExpPkts_Object = MibTableColumn
srpErrCntIntRingRxTtlExpPkts = _SrpErrCntIntRingRxTtlExpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 3),
    _SrpErrCntIntRingRxTtlExpPkts_Type()
)
srpErrCntIntRingRxTtlExpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxTtlExpPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxTtlExpPkts.setDescription("The counter associated with the interval number of expired packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntRingRxShortPkts_Type = PerfIntervalCount64
_SrpErrCntIntRingRxShortPkts_Object = MibTableColumn
srpErrCntIntRingRxShortPkts = _SrpErrCntIntRingRxShortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 4),
    _SrpErrCntIntRingRxShortPkts_Type()
)
srpErrCntIntRingRxShortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxShortPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxShortPkts.setDescription("The counter associated with the interval number of short packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntRingRxGiantPkts_Type = PerfIntervalCount64
_SrpErrCntIntRingRxGiantPkts_Object = MibTableColumn
srpErrCntIntRingRxGiantPkts = _SrpErrCntIntRingRxGiantPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 5),
    _SrpErrCntIntRingRxGiantPkts_Type()
)
srpErrCntIntRingRxGiantPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxGiantPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxGiantPkts.setDescription("The counter associated with the interval number of giant packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntRingRxAbortPkts_Type = PerfIntervalCount64
_SrpErrCntIntRingRxAbortPkts_Object = MibTableColumn
srpErrCntIntRingRxAbortPkts = _SrpErrCntIntRingRxAbortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 6),
    _SrpErrCntIntRingRxAbortPkts_Type()
)
srpErrCntIntRingRxAbortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxAbortPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxAbortPkts.setDescription("The counter associated with the interval number of aborted packets, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntRingRxCRC_Type = PerfIntervalCount64
_SrpErrCntIntRingRxCRC_Object = MibTableColumn
srpErrCntIntRingRxCRC = _SrpErrCntIntRingRxCRC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 7),
    _SrpErrCntIntRingRxCRC_Type()
)
srpErrCntIntRingRxCRC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxCRC.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntRingRxCRC.setDescription("The counter associated with the interval number of packets with CRC errors, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntHostRxDiscardPkts_Type = PerfIntervalCount64
_SrpErrCntIntHostRxDiscardPkts_Object = MibTableColumn
srpErrCntIntHostRxDiscardPkts = _SrpErrCntIntHostRxDiscardPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 8),
    _SrpErrCntIntHostRxDiscardPkts_Type()
)
srpErrCntIntHostRxDiscardPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntHostRxDiscardPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntHostRxDiscardPkts.setDescription("The counter associated with the interval number of packets discarded due to resource limitations, received from the Layer 1 Physical medium in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntHostRxShortPkts_Type = PerfIntervalCount64
_SrpErrCntIntHostRxShortPkts_Object = MibTableColumn
srpErrCntIntHostRxShortPkts = _SrpErrCntIntHostRxShortPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 9),
    _SrpErrCntIntHostRxShortPkts_Type()
)
srpErrCntIntHostRxShortPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntHostRxShortPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntHostRxShortPkts.setDescription("The counter associated with the interval number of packets discarded because of being too short for the higher layer, in a particular 15-minute interval in the past 24 hours.")
_SrpErrCntIntHostRxGiantPkts_Type = PerfIntervalCount64
_SrpErrCntIntHostRxGiantPkts_Object = MibTableColumn
srpErrCntIntHostRxGiantPkts = _SrpErrCntIntHostRxGiantPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 4, 4, 1, 10),
    _SrpErrCntIntHostRxGiantPkts_Type()
)
srpErrCntIntHostRxGiantPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    srpErrCntIntHostRxGiantPkts.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntHostRxGiantPkts.setDescription("The counter associated with the interval number of packets discarded because of being too big for the higher layer, in a particular 15-minute interval in the past 24 hours.")
_SrpTrapsNotificationsPrefix_ObjectIdentity = ObjectIdentity
srpTrapsNotificationsPrefix = _SrpTrapsNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 5)
)
_SrpTrapsNotifications_ObjectIdentity = ObjectIdentity
srpTrapsNotifications = _SrpTrapsNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 5, 0)
)
_SrpConformance_ObjectIdentity = ObjectIdentity
srpConformance = _SrpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6)
)
_SrpGroups_ObjectIdentity = ObjectIdentity
srpGroups = _SrpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1)
)
_SrpCompliances_ObjectIdentity = ObjectIdentity
srpCompliances = _SrpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 2)
)

# Managed Objects groups

srpIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 1)
)
srpIfGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpMACAddress"),
        ("CISCO-SRP-MIB", "srpPriorityThreshold"),
        ("CISCO-SRP-MIB", "srpNodesOnTheRing"),
        ("CISCO-SRP-MIB", "srpIpsState"),
        ("CISCO-SRP-MIB", "srpIpsLockedOut"),
        ("CISCO-SRP-MIB", "srpIpsWaitToRestoreTimer"),
        ("CISCO-SRP-MIB", "srpIfTimeElapsed"),
        ("CISCO-SRP-MIB", "srpIfValidIntervals"))
)
if mibBuilder.loadTexts:
    srpIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpIfGroup.setDescription("A collection of objects providing information independent from a particular side A or B and is applicable to all SRP interfaces.")

srpMACSideGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 2)
)
srpMACSideGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpMACNeighborAddress"),
        ("CISCO-SRP-MIB", "srpMACSideWrapped"),
        ("CISCO-SRP-MIB", "srpMACIpsMgmtRequestedMode"),
        ("CISCO-SRP-MIB", "srpMACIpsAutoDetectMode"),
        ("CISCO-SRP-MIB", "srpMACIpsRemoteMode"),
        ("CISCO-SRP-MIB", "srpMACIpsRemoteType"),
        ("CISCO-SRP-MIB", "srpMACIpsActiveMode"),
        ("CISCO-SRP-MIB", "srpMACIpsWrapCounter"),
        ("CISCO-SRP-MIB", "srpMACIpsLastWrapTimeStamp"),
        ("CISCO-SRP-MIB", "srpMACIpsLastUnWrapTimeStamp"),
        ("CISCO-SRP-MIB", "srpMACClockSourceMode"),
        ("CISCO-SRP-MIB", "srpMACTopologyTimer"))
)
if mibBuilder.loadTexts:
    srpMACSideGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpMACSideGroup.setDescription("A collection of objects providing information dependent from a particular side A or B and is specific to MAC and IPS (Intelligent protection Switching).")

srpRingTopologyMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 3)
)
srpRingTopologyMapGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpNodeMACAddress"),
        ("CISCO-SRP-MIB", "srpNodeWrapped"),
        ("CISCO-SRP-MIB", "srpNodeName"))
)
if mibBuilder.loadTexts:
    srpRingTopologyMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpRingTopologyMapGroup.setDescription("A collection of objects providing information on the ring topology and nodes status.")

srpMACCountersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 4)
)
srpMACCountersGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpMACCountPktsBySourceFlag"),
        ("CISCO-SRP-MIB", "srpMACCountPktsBySourceAddress"),
        ("CISCO-SRP-MIB", "srpMACSourceDiscontTimeStamp"),
        ("CISCO-SRP-MIB", "srpMACCountPktsBySource"),
        ("CISCO-SRP-MIB", "srpMACCountPktsByDestinationFlag"),
        ("CISCO-SRP-MIB", "srpMACCountPktsByDestAddress"),
        ("CISCO-SRP-MIB", "srpMACDestDiscontTimeStamp"),
        ("CISCO-SRP-MIB", "srpMACCountPktsByDest"),
        ("CISCO-SRP-MIB", "srpMACRejectPktsBySourceFlag"),
        ("CISCO-SRP-MIB", "srpMACRejectPktsBySourceAddress"),
        ("CISCO-SRP-MIB", "srpMACRejectPktsByDestFlag"),
        ("CISCO-SRP-MIB", "srpMACRejectPktsByDestAddress"))
)
if mibBuilder.loadTexts:
    srpMACCountersGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpMACCountersGroup.setDescription("A collection of objects providing information about packets received or rejected by a particular source or destination address.")

srpRingCountersCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 5)
)
srpRingCountersCurrentGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpRingCurUcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingCurUcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingCurMcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingCurMcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingCurUcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingCurUcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingCurMcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingCurMcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingCurUcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingCurUcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpRingCurMcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingCurMcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpRingCurUcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingCurUcastHighPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpRingCurMcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingCurMcastHighPriOctetsOut"))
)
if mibBuilder.loadTexts:
    srpRingCountersCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCountersCurrentGroup.setDescription("A collection of objects providing information about unicast or multicast packets and octets coming from the ring to a particular node in the current 15 minute interval.")

srpRingCountersIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 6)
)
srpRingCountersIntervalGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpRingIntWrapCounter"),
        ("CISCO-SRP-MIB", "srpRingIntUcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingIntUcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingIntMcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingIntMcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingIntUcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingIntUcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingIntMcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpRingIntMcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpRingIntUcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingIntUcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpRingIntMcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingIntMcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpRingIntUcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingIntUcastHighPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpRingIntMcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpRingIntMcastHighPriOctetsOut"))
)
if mibBuilder.loadTexts:
    srpRingCountersIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpRingCountersIntervalGroup.setDescription("A collection of objects providing information about uni or multicast packets and octets coming from the ring to a particular node in a particular 15-minute interval in the past 24 hours.")

srpHostCountersCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 7)
)
srpHostCountersCurrentGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpHostCurUcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostCurUcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostCurMcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostCurMcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostCurUcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostCurUcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostCurMcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostCurMcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostCurUcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostCurUcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpHostCurMcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostCurMcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpHostCurUcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostCurUcastHighPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpHostCurMcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostCurMcastHighPriOctetsOut"))
)
if mibBuilder.loadTexts:
    srpHostCountersCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCountersCurrentGroup.setDescription("A collection of objects providing information about uni or multicast packets and octets coming from the host to a particular node in the current 15 minute interval.")

srpHostCountersIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 8)
)
srpHostCountersIntervalGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpHostIntUcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostIntUcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostIntMcastLowPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostIntMcastLowPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostIntUcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostIntUcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostIntMcastHighPriPktsIn"),
        ("CISCO-SRP-MIB", "srpHostIntMcastHighPriOctetsIn"),
        ("CISCO-SRP-MIB", "srpHostIntUcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostIntUcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpHostIntMcastLowPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostIntMcastLowPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpHostIntUcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostIntUcastHighPriOctetsOut"),
        ("CISCO-SRP-MIB", "srpHostIntMcastHighPriPktsOut"),
        ("CISCO-SRP-MIB", "srpHostIntMcastHighPriOctetsOut"))
)
if mibBuilder.loadTexts:
    srpHostCountersIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpHostCountersIntervalGroup.setDescription("A collection of objects providing information about uni or multicast packets and octets coming from the host to a particular node in a particular 15-minute interval in the past 24 hours.")

srpErrorsCountersCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 9)
)
srpErrorsCountersCurrentGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpRingCurRxErrorsDataParity"),
        ("CISCO-SRP-MIB", "srpRingCurRxErrorsShortPackets"),
        ("CISCO-SRP-MIB", "srpRingCurRxErrorsGiantPackets"),
        ("CISCO-SRP-MIB", "srpRingCurRxErrorsSideBadPackets"),
        ("CISCO-SRP-MIB", "srpRingCurRxErrorsCRC"),
        ("CISCO-SRP-MIB", "srpHostCurRxErrorsDataParity"),
        ("CISCO-SRP-MIB", "srpHostCurRxErrorsShortPackets"),
        ("CISCO-SRP-MIB", "srpHostCurRxErrorsGiantPackets"),
        ("CISCO-SRP-MIB", "srpHostCurRxErrorsSideBadPackets"))
)
if mibBuilder.loadTexts:
    srpErrorsCountersCurrentGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsCountersCurrentGroup.setDescription("A collection of objects providing information about errors coming from the ring to a particular node in the current 15 minute interval.")

srpErrorsCountersIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 10)
)
srpErrorsCountersIntervalGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpRingIntRxErrorsDataParity"),
        ("CISCO-SRP-MIB", "srpRingIntRxErrorsShortPackets"),
        ("CISCO-SRP-MIB", "srpRingIntRxErrorsGiantPackets"),
        ("CISCO-SRP-MIB", "srpRingIntRxErrorsSideBadPackets"),
        ("CISCO-SRP-MIB", "srpRingIntRxErrorsCRC"),
        ("CISCO-SRP-MIB", "srpHostIntRxErrorsDataParity"),
        ("CISCO-SRP-MIB", "srpHostIntRxErrorsShortPackets"),
        ("CISCO-SRP-MIB", "srpHostIntRxErrorsGiantPackets"),
        ("CISCO-SRP-MIB", "srpHostIntRxErrorsSideBadPackets"))
)
if mibBuilder.loadTexts:
    srpErrorsCountersIntervalGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    srpErrorsCountersIntervalGroup.setDescription("A collection of objects providing information about errors coming from the higher layer to a particular interface in the current 15 minute interval.")

srpErrCntCurrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 11)
)
srpErrCntCurrGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpErrCntCurrRingRxTtlExpPkts"),
        ("CISCO-SRP-MIB", "srpErrCntCurrRingRxShortPkts"),
        ("CISCO-SRP-MIB", "srpErrCntCurrRingRxGiantPkts"),
        ("CISCO-SRP-MIB", "srpErrCntCurrRingRxAbortPkts"),
        ("CISCO-SRP-MIB", "srpErrCntCurrRingRxCRC"),
        ("CISCO-SRP-MIB", "srpErrCntCurrHostRxDiscardPkts"),
        ("CISCO-SRP-MIB", "srpErrCntCurrHostRxShortPkts"),
        ("CISCO-SRP-MIB", "srpErrCntCurrHostRxGiantPkts"))
)
if mibBuilder.loadTexts:
    srpErrCntCurrGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntCurrGroup.setDescription("A collection of objects providing information about received errors, in the current 15 minute interval.")

srpErrCntIntGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 12)
)
srpErrCntIntGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpErrCntIntRingRxTtlExpPkts"),
        ("CISCO-SRP-MIB", "srpErrCntIntRingRxShortPkts"),
        ("CISCO-SRP-MIB", "srpErrCntIntRingRxGiantPkts"),
        ("CISCO-SRP-MIB", "srpErrCntIntRingRxAbortPkts"),
        ("CISCO-SRP-MIB", "srpErrCntIntRingRxCRC"),
        ("CISCO-SRP-MIB", "srpErrCntIntHostRxDiscardPkts"),
        ("CISCO-SRP-MIB", "srpErrCntIntHostRxShortPkts"),
        ("CISCO-SRP-MIB", "srpErrCntIntHostRxGiantPkts"))
)
if mibBuilder.loadTexts:
    srpErrCntIntGroup.setStatus("current")
if mibBuilder.loadTexts:
    srpErrCntIntGroup.setDescription("A collection of objects providing information about received errors, in a particular 15-minute interval in the past 24 hours.")


# Notification objects

srpTrapRingWrapped = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 5, 0, 1)
)
srpTrapRingWrapped.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-SRP-MIB", "srpIpsState"),
        ("CISCO-SRP-MIB", "srpMACIpsAutoDetectMode"),
        ("CISCO-SRP-MIB", "srpMACIpsRemoteMode"),
        ("CISCO-SRP-MIB", "srpMACIpsRemoteType"),
        ("CISCO-SRP-MIB", "srpMACIpsActiveMode"),
        ("CISCO-SRP-MIB", "srpMACIpsWrapCounter"),
        ("CISCO-SRP-MIB", "srpMACIpsLastWrapTimeStamp"),
        ("CISCO-SRP-MIB", "srpMACIpsLastUnWrapTimeStamp"))
)
if mibBuilder.loadTexts:
    srpTrapRingWrapped.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    srpTrapRingWrapped.setDescription("An srpTrapRingWrapped notification is sent when the value of an instance of srpMACIpsWrapCounter increments.")

srpTrapRingRestored = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 5, 0, 2)
)
srpTrapRingRestored.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-SRP-MIB", "srpIpsState"),
        ("CISCO-SRP-MIB", "srpMACIpsAutoDetectMode"),
        ("CISCO-SRP-MIB", "srpMACIpsRemoteMode"),
        ("CISCO-SRP-MIB", "srpMACIpsRemoteType"),
        ("CISCO-SRP-MIB", "srpMACIpsActiveMode"),
        ("CISCO-SRP-MIB", "srpMACIpsWrapCounter"),
        ("CISCO-SRP-MIB", "srpMACIpsLastWrapTimeStamp"),
        ("CISCO-SRP-MIB", "srpMACIpsLastUnWrapTimeStamp"))
)
if mibBuilder.loadTexts:
    srpTrapRingRestored.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    srpTrapRingRestored.setDescription("An srpTrapRingRestored notification is sent when the value of an instance of rpMACIpsLastUnWrapTimeStamp is changed.")


# Notifications groups

srpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 1, 13)
)
srpNotificationsGroup.setObjects(
      *(("CISCO-SRP-MIB", "srpTrapRingWrapped"),
        ("CISCO-SRP-MIB", "srpTrapRingRestored"))
)
if mibBuilder.loadTexts:
    srpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    srpNotificationsGroup.setDescription("The collection of notifications used to indicate wrapped and unwrapped node state information.")


# Agent capabilities


# Module compliance

srpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 2, 1)
)
srpCompliance.setObjects(
      *(("CISCO-SRP-MIB", "srpIfGroup"),
        ("CISCO-SRP-MIB", "srpMACSideGroup"),
        ("CISCO-SRP-MIB", "srpRingTopologyMapGroup"),
        ("CISCO-SRP-MIB", "srpRingCountersCurrentGroup"),
        ("CISCO-SRP-MIB", "srpRingCountersIntervalGroup"),
        ("CISCO-SRP-MIB", "srpHostCountersCurrentGroup"),
        ("CISCO-SRP-MIB", "srpHostCountersIntervalGroup"),
        ("CISCO-SRP-MIB", "srpErrCntCurrGroup"),
        ("CISCO-SRP-MIB", "srpErrCntIntGroup"),
        ("CISCO-SRP-MIB", "srpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    srpCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    srpCompliance.setDescription("The compliance statement for this MIB.")

srpComplianceOld = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 60, 6, 2, 2)
)
srpComplianceOld.setObjects(
      *(("CISCO-SRP-MIB", "srpMACCountersGroup"),
        ("CISCO-SRP-MIB", "srpErrorsCountersCurrentGroup"),
        ("CISCO-SRP-MIB", "srpErrorsCountersIntervalGroup"))
)
if mibBuilder.loadTexts:
    srpComplianceOld.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    srpComplianceOld.setDescription("A compliance statement whose only purpose is to list explicitly the deprecated groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SRP-MIB",
    **{"InterfaceSide": InterfaceSide,
       "IpsMode": IpsMode,
       "PerfCurrentCount64": PerfCurrentCount64,
       "PerfIntervalCount64": PerfIntervalCount64,
       "ciscosrpMIB": ciscosrpMIB,
       "srpMAC": srpMAC,
       "srpIfTable": srpIfTable,
       "srpIfEntry": srpIfEntry,
       "srpMACAddress": srpMACAddress,
       "srpPriorityThreshold": srpPriorityThreshold,
       "srpNodesOnTheRing": srpNodesOnTheRing,
       "srpIpsState": srpIpsState,
       "srpIpsLockedOut": srpIpsLockedOut,
       "srpIpsWaitToRestoreTimer": srpIpsWaitToRestoreTimer,
       "srpIfTimeElapsed": srpIfTimeElapsed,
       "srpIfValidIntervals": srpIfValidIntervals,
       "srpMACSideTable": srpMACSideTable,
       "srpMACSideEntry": srpMACSideEntry,
       "srpMACInterfaceSide": srpMACInterfaceSide,
       "srpMACNeighborAddress": srpMACNeighborAddress,
       "srpMACSideWrapped": srpMACSideWrapped,
       "srpMACIpsMgmtRequestedMode": srpMACIpsMgmtRequestedMode,
       "srpMACIpsAutoDetectMode": srpMACIpsAutoDetectMode,
       "srpMACIpsRemoteMode": srpMACIpsRemoteMode,
       "srpMACIpsRemoteType": srpMACIpsRemoteType,
       "srpMACIpsActiveMode": srpMACIpsActiveMode,
       "srpMACIpsWrapCounter": srpMACIpsWrapCounter,
       "srpMACIpsLastWrapTimeStamp": srpMACIpsLastWrapTimeStamp,
       "srpMACIpsLastUnWrapTimeStamp": srpMACIpsLastUnWrapTimeStamp,
       "srpMACClockSourceMode": srpMACClockSourceMode,
       "srpMACTopologyTimer": srpMACTopologyTimer,
       "srpRingTopologyMapTable": srpRingTopologyMapTable,
       "srpRingTopologyMapEntry": srpRingTopologyMapEntry,
       "srpNodeHopsNumber": srpNodeHopsNumber,
       "srpNodeMACAddress": srpNodeMACAddress,
       "srpNodeWrapped": srpNodeWrapped,
       "srpNodeName": srpNodeName,
       "srpMACCountersTable": srpMACCountersTable,
       "srpMACCountersEntry": srpMACCountersEntry,
       "srpMACCountPktsBySourceFlag": srpMACCountPktsBySourceFlag,
       "srpMACCountPktsBySourceAddress": srpMACCountPktsBySourceAddress,
       "srpMACSourceDiscontTimeStamp": srpMACSourceDiscontTimeStamp,
       "srpMACCountPktsBySource": srpMACCountPktsBySource,
       "srpMACCountPktsByDestinationFlag": srpMACCountPktsByDestinationFlag,
       "srpMACCountPktsByDestAddress": srpMACCountPktsByDestAddress,
       "srpMACDestDiscontTimeStamp": srpMACDestDiscontTimeStamp,
       "srpMACCountPktsByDest": srpMACCountPktsByDest,
       "srpMACRejectPktsBySourceFlag": srpMACRejectPktsBySourceFlag,
       "srpMACRejectPktsBySourceAddress": srpMACRejectPktsBySourceAddress,
       "srpMACRejectPktsByDestFlag": srpMACRejectPktsByDestFlag,
       "srpMACRejectPktsByDestAddress": srpMACRejectPktsByDestAddress,
       "srpRingCounters": srpRingCounters,
       "srpRingCountersCurrentTable": srpRingCountersCurrentTable,
       "srpRingCountersCurrentEntry": srpRingCountersCurrentEntry,
       "srpRingInterfaceSide": srpRingInterfaceSide,
       "srpRingCurUcastLowPriPktsIn": srpRingCurUcastLowPriPktsIn,
       "srpRingCurUcastLowPriOctetsIn": srpRingCurUcastLowPriOctetsIn,
       "srpRingCurMcastLowPriPktsIn": srpRingCurMcastLowPriPktsIn,
       "srpRingCurMcastLowPriOctetsIn": srpRingCurMcastLowPriOctetsIn,
       "srpRingCurUcastHighPriPktsIn": srpRingCurUcastHighPriPktsIn,
       "srpRingCurUcastHighPriOctetsIn": srpRingCurUcastHighPriOctetsIn,
       "srpRingCurMcastHighPriPktsIn": srpRingCurMcastHighPriPktsIn,
       "srpRingCurMcastHighPriOctetsIn": srpRingCurMcastHighPriOctetsIn,
       "srpRingCurUcastLowPriPktsOut": srpRingCurUcastLowPriPktsOut,
       "srpRingCurUcastLowPriOctetsOut": srpRingCurUcastLowPriOctetsOut,
       "srpRingCurMcastLowPriPktsOut": srpRingCurMcastLowPriPktsOut,
       "srpRingCurMcastLowPriOctetsOut": srpRingCurMcastLowPriOctetsOut,
       "srpRingCurUcastHighPriPktsOut": srpRingCurUcastHighPriPktsOut,
       "srpRingCurUcastHighPriOctetsOut": srpRingCurUcastHighPriOctetsOut,
       "srpRingCurMcastHighPriPktsOut": srpRingCurMcastHighPriPktsOut,
       "srpRingCurMcastHighPriOctetsOut": srpRingCurMcastHighPriOctetsOut,
       "srpRingCountersIntervalTable": srpRingCountersIntervalTable,
       "srpRingCountersIntervalEntry": srpRingCountersIntervalEntry,
       "srpRingIntInterfaceSide": srpRingIntInterfaceSide,
       "srpRingIntNumber": srpRingIntNumber,
       "srpRingIntWrapCounter": srpRingIntWrapCounter,
       "srpRingIntUcastLowPriPktsIn": srpRingIntUcastLowPriPktsIn,
       "srpRingIntUcastLowPriOctetsIn": srpRingIntUcastLowPriOctetsIn,
       "srpRingIntMcastLowPriPktsIn": srpRingIntMcastLowPriPktsIn,
       "srpRingIntMcastLowPriOctetsIn": srpRingIntMcastLowPriOctetsIn,
       "srpRingIntUcastHighPriPktsIn": srpRingIntUcastHighPriPktsIn,
       "srpRingIntUcastHighPriOctetsIn": srpRingIntUcastHighPriOctetsIn,
       "srpRingIntMcastHighPriPktsIn": srpRingIntMcastHighPriPktsIn,
       "srpRingIntMcastHighPriOctetsIn": srpRingIntMcastHighPriOctetsIn,
       "srpRingIntUcastLowPriPktsOut": srpRingIntUcastLowPriPktsOut,
       "srpRingIntUcastLowPriOctetsOut": srpRingIntUcastLowPriOctetsOut,
       "srpRingIntMcastLowPriPktsOut": srpRingIntMcastLowPriPktsOut,
       "srpRingIntMcastLowPriOctetsOut": srpRingIntMcastLowPriOctetsOut,
       "srpRingIntUcastHighPriPktsOut": srpRingIntUcastHighPriPktsOut,
       "srpRingIntUcastHighPriOctetsOut": srpRingIntUcastHighPriOctetsOut,
       "srpRingIntMcastHighPriPktsOut": srpRingIntMcastHighPriPktsOut,
       "srpRingIntMcastHighPriOctetsOut": srpRingIntMcastHighPriOctetsOut,
       "srpHostCounters": srpHostCounters,
       "srpHostCountersCurrentTable": srpHostCountersCurrentTable,
       "srpHostCountersCurrentEntry": srpHostCountersCurrentEntry,
       "srpHostInterfaceSide": srpHostInterfaceSide,
       "srpHostCurUcastLowPriPktsIn": srpHostCurUcastLowPriPktsIn,
       "srpHostCurUcastLowPriOctetsIn": srpHostCurUcastLowPriOctetsIn,
       "srpHostCurMcastLowPriPktsIn": srpHostCurMcastLowPriPktsIn,
       "srpHostCurMcastLowPriOctetsIn": srpHostCurMcastLowPriOctetsIn,
       "srpHostCurUcastHighPriPktsIn": srpHostCurUcastHighPriPktsIn,
       "srpHostCurUcastHighPriOctetsIn": srpHostCurUcastHighPriOctetsIn,
       "srpHostCurMcastHighPriPktsIn": srpHostCurMcastHighPriPktsIn,
       "srpHostCurMcastHighPriOctetsIn": srpHostCurMcastHighPriOctetsIn,
       "srpHostCurUcastLowPriPktsOut": srpHostCurUcastLowPriPktsOut,
       "srpHostCurUcastLowPriOctetsOut": srpHostCurUcastLowPriOctetsOut,
       "srpHostCurMcastLowPriPktsOut": srpHostCurMcastLowPriPktsOut,
       "srpHostCurMcastLowPriOctetsOut": srpHostCurMcastLowPriOctetsOut,
       "srpHostCurUcastHighPriPktsOut": srpHostCurUcastHighPriPktsOut,
       "srpHostCurUcastHighPriOctetsOut": srpHostCurUcastHighPriOctetsOut,
       "srpHostCurMcastHighPriPktsOut": srpHostCurMcastHighPriPktsOut,
       "srpHostCurMcastHighPriOctetsOut": srpHostCurMcastHighPriOctetsOut,
       "srpHostCountersIntervalTable": srpHostCountersIntervalTable,
       "srpHostCountersIntervalEntry": srpHostCountersIntervalEntry,
       "srpHostIntInterfaceSide": srpHostIntInterfaceSide,
       "srpHostIntNumber": srpHostIntNumber,
       "srpHostIntUcastLowPriPktsIn": srpHostIntUcastLowPriPktsIn,
       "srpHostIntUcastLowPriOctetsIn": srpHostIntUcastLowPriOctetsIn,
       "srpHostIntMcastLowPriPktsIn": srpHostIntMcastLowPriPktsIn,
       "srpHostIntMcastLowPriOctetsIn": srpHostIntMcastLowPriOctetsIn,
       "srpHostIntUcastHighPriPktsIn": srpHostIntUcastHighPriPktsIn,
       "srpHostIntUcastHighPriOctetsIn": srpHostIntUcastHighPriOctetsIn,
       "srpHostIntMcastHighPriPktsIn": srpHostIntMcastHighPriPktsIn,
       "srpHostIntMcastHighPriOctetsIn": srpHostIntMcastHighPriOctetsIn,
       "srpHostIntUcastLowPriPktsOut": srpHostIntUcastLowPriPktsOut,
       "srpHostIntUcastLowPriOctetsOut": srpHostIntUcastLowPriOctetsOut,
       "srpHostIntMcastLowPriPktsOut": srpHostIntMcastLowPriPktsOut,
       "srpHostIntMcastLowPriOctetsOut": srpHostIntMcastLowPriOctetsOut,
       "srpHostIntUcastHighPriPktsOut": srpHostIntUcastHighPriPktsOut,
       "srpHostIntUcastHighPriOctetsOut": srpHostIntUcastHighPriOctetsOut,
       "srpHostIntMcastHighPriPktsOut": srpHostIntMcastHighPriPktsOut,
       "srpHostIntMcastHighPriOctetsOut": srpHostIntMcastHighPriOctetsOut,
       "srpErrorsCounters": srpErrorsCounters,
       "srpErrorsCountersCurrentTable": srpErrorsCountersCurrentTable,
       "srpErrorsCountersCurrentEntry": srpErrorsCountersCurrentEntry,
       "srpErrorsInterfaceSide": srpErrorsInterfaceSide,
       "srpRingCurRxErrorsDataParity": srpRingCurRxErrorsDataParity,
       "srpRingCurRxErrorsShortPackets": srpRingCurRxErrorsShortPackets,
       "srpRingCurRxErrorsGiantPackets": srpRingCurRxErrorsGiantPackets,
       "srpRingCurRxErrorsSideBadPackets": srpRingCurRxErrorsSideBadPackets,
       "srpRingCurRxErrorsCRC": srpRingCurRxErrorsCRC,
       "srpHostCurRxErrorsDataParity": srpHostCurRxErrorsDataParity,
       "srpHostCurRxErrorsShortPackets": srpHostCurRxErrorsShortPackets,
       "srpHostCurRxErrorsGiantPackets": srpHostCurRxErrorsGiantPackets,
       "srpHostCurRxErrorsSideBadPackets": srpHostCurRxErrorsSideBadPackets,
       "srpErrorsCountersIntervalTable": srpErrorsCountersIntervalTable,
       "srpErrorsCountersIntervalEntry": srpErrorsCountersIntervalEntry,
       "srpErrorsIntervalInterfaceSide": srpErrorsIntervalInterfaceSide,
       "srpErrorsIntervalNumber": srpErrorsIntervalNumber,
       "srpRingIntRxErrorsDataParity": srpRingIntRxErrorsDataParity,
       "srpRingIntRxErrorsShortPackets": srpRingIntRxErrorsShortPackets,
       "srpRingIntRxErrorsGiantPackets": srpRingIntRxErrorsGiantPackets,
       "srpRingIntRxErrorsSideBadPackets": srpRingIntRxErrorsSideBadPackets,
       "srpRingIntRxErrorsCRC": srpRingIntRxErrorsCRC,
       "srpHostIntRxErrorsDataParity": srpHostIntRxErrorsDataParity,
       "srpHostIntRxErrorsShortPackets": srpHostIntRxErrorsShortPackets,
       "srpHostIntRxErrorsGiantPackets": srpHostIntRxErrorsGiantPackets,
       "srpHostIntRxErrorsSideBadPackets": srpHostIntRxErrorsSideBadPackets,
       "srpErrCntCurrTable": srpErrCntCurrTable,
       "srpErrCntCurrEntry": srpErrCntCurrEntry,
       "srpErrCntCurrInterfaceSide": srpErrCntCurrInterfaceSide,
       "srpErrCntCurrRingRxTtlExpPkts": srpErrCntCurrRingRxTtlExpPkts,
       "srpErrCntCurrRingRxShortPkts": srpErrCntCurrRingRxShortPkts,
       "srpErrCntCurrRingRxGiantPkts": srpErrCntCurrRingRxGiantPkts,
       "srpErrCntCurrRingRxAbortPkts": srpErrCntCurrRingRxAbortPkts,
       "srpErrCntCurrRingRxCRC": srpErrCntCurrRingRxCRC,
       "srpErrCntCurrHostRxDiscardPkts": srpErrCntCurrHostRxDiscardPkts,
       "srpErrCntCurrHostRxShortPkts": srpErrCntCurrHostRxShortPkts,
       "srpErrCntCurrHostRxGiantPkts": srpErrCntCurrHostRxGiantPkts,
       "srpErrCntIntTable": srpErrCntIntTable,
       "srpErrCntIntEntry": srpErrCntIntEntry,
       "srpErrCntIntInterfaceSide": srpErrCntIntInterfaceSide,
       "srpErrCntIntNumber": srpErrCntIntNumber,
       "srpErrCntIntRingRxTtlExpPkts": srpErrCntIntRingRxTtlExpPkts,
       "srpErrCntIntRingRxShortPkts": srpErrCntIntRingRxShortPkts,
       "srpErrCntIntRingRxGiantPkts": srpErrCntIntRingRxGiantPkts,
       "srpErrCntIntRingRxAbortPkts": srpErrCntIntRingRxAbortPkts,
       "srpErrCntIntRingRxCRC": srpErrCntIntRingRxCRC,
       "srpErrCntIntHostRxDiscardPkts": srpErrCntIntHostRxDiscardPkts,
       "srpErrCntIntHostRxShortPkts": srpErrCntIntHostRxShortPkts,
       "srpErrCntIntHostRxGiantPkts": srpErrCntIntHostRxGiantPkts,
       "srpTrapsNotificationsPrefix": srpTrapsNotificationsPrefix,
       "srpTrapsNotifications": srpTrapsNotifications,
       "srpTrapRingWrapped": srpTrapRingWrapped,
       "srpTrapRingRestored": srpTrapRingRestored,
       "srpConformance": srpConformance,
       "srpGroups": srpGroups,
       "srpIfGroup": srpIfGroup,
       "srpMACSideGroup": srpMACSideGroup,
       "srpRingTopologyMapGroup": srpRingTopologyMapGroup,
       "srpMACCountersGroup": srpMACCountersGroup,
       "srpRingCountersCurrentGroup": srpRingCountersCurrentGroup,
       "srpRingCountersIntervalGroup": srpRingCountersIntervalGroup,
       "srpHostCountersCurrentGroup": srpHostCountersCurrentGroup,
       "srpHostCountersIntervalGroup": srpHostCountersIntervalGroup,
       "srpErrorsCountersCurrentGroup": srpErrorsCountersCurrentGroup,
       "srpErrorsCountersIntervalGroup": srpErrorsCountersIntervalGroup,
       "srpErrCntCurrGroup": srpErrCntCurrGroup,
       "srpErrCntIntGroup": srpErrCntIntGroup,
       "srpNotificationsGroup": srpNotificationsGroup,
       "srpCompliances": srpCompliances,
       "srpCompliance": srpCompliance,
       "srpComplianceOld": srpComplianceOld}
)
