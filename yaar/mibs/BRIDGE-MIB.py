# SNMP MIB module (BRIDGE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\BRIDGE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:50 2026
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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 MacAddress,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

dot1dBridge = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 17)
)
if mibBuilder.loadTexts:
    dot1dBridge.setRevisions(
        ("2005-09-19 00:00",
         "1993-07-31 00:00",
         "1991-12-31 00:00")
    )
if mibBuilder.loadTexts:
    dot1dBridge.setLastUpdated("200509190000Z")
if mibBuilder.loadTexts:
    dot1dBridge.setOrganization("IETF Bridge MIB Working Group")
if mibBuilder.loadTexts:
    dot1dBridge.setContactInfo("Email: bridge-mib@ietf.org K.C. Norseth (Editor) L-3 Communications Tel: +1 801-594-2809 Email: kenyon.c.norseth@L-3com.com Postal: 640 N. 2200 West. Salt Lake City, Utah 84116-0850 Les Bell (Editor) 3Com Europe Limited Phone: +44 1442 438025 Email: elbell@ntlworld.com Postal: 3Com Centre, Boundary Way Hemel Hempstead Herts. HP2 7YU UK Send comments to <bridge-mib@ietf.org>")
if mibBuilder.loadTexts:
    dot1dBridge.setDescription("The Bridge MIB module for managing devices that support IEEE 802.1D. Copyright (C) The Internet Society (2005). This version of this MIB module is part of RFC 4188; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class BridgeId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8

    if mibBuilder.loadTexts:
        description = "The Bridge-Identifier, as used in the Spanning Tree Protocol, to uniquely identify a bridge. Its first two octets (in network byte order) contain a priority value, and its last 6 octets contain the MAC address used to refer to a bridge in a unique fashion (typically, the numerically smallest MAC address of all ports on the bridge)."


class Timeout(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "A Spanning Tree Protocol (STP) timer in units of 1/100 seconds. Several objects in this MIB module represent values of timers used by the Spanning Tree Protocol. In this MIB, these timers have values in units of hundredths of a second (i.e., 1/100 secs). These timers, when stored in a Spanning Tree Protocol's BPDU, are in units of 1/256 seconds. Note, however, that 802.1D-1998 specifies a settable granularity of no more than one second for these timers. To avoid ambiguity, a conversion algorithm is defined below for converting between the different units, which ensures a timer's value is not distorted by multiple conversions. To convert a Timeout value into a value in units of 1/256 seconds, the following algorithm should be used: b = floor( (n * 256) / 100) where: floor = quotient [ignore remainder] n is the value in 1/100 second units b is the value in 1/256 second units To convert the value from 1/256 second units back to 1/100 seconds, the following algorithm should be used: n = ceiling( (b * 100) / 256) where: ceiling = quotient [if remainder is 0], or quotient + 1 [if remainder is nonzero] n is the value in 1/100 second units b is the value in 1/256 second units Note: it is important that the arithmetic operations are done in the order specified (i.e., multiply first, divide second)."


# MIB Managed Objects in the order of their OIDs

_Dot1dNotifications_ObjectIdentity = ObjectIdentity
dot1dNotifications = _Dot1dNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 0)
)
_Dot1dBase_ObjectIdentity = ObjectIdentity
dot1dBase = _Dot1dBase_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 1)
)
_Dot1dBaseBridgeAddress_Type = MacAddress
_Dot1dBaseBridgeAddress_Object = MibScalar
dot1dBaseBridgeAddress = _Dot1dBaseBridgeAddress_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 1),
    _Dot1dBaseBridgeAddress_Type()
)
dot1dBaseBridgeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBaseBridgeAddress.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBaseBridgeAddress.setReference("IEEE 802.1D-1998: clauses 14.4.1.1.3 and 7.12.5")
if mibBuilder.loadTexts:
    dot1dBaseBridgeAddress.setDescription("The MAC address used by this bridge when it must be referred to in a unique fashion. It is recommended that this be the numerically smallest MAC address of all ports that belong to this bridge. However, it is only required to be unique. When concatenated with dot1dStpPriority, a unique BridgeIdentifier is formed, which is used in the Spanning Tree Protocol.")
_Dot1dBaseNumPorts_Type = Integer32
_Dot1dBaseNumPorts_Object = MibScalar
dot1dBaseNumPorts = _Dot1dBaseNumPorts_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 2),
    _Dot1dBaseNumPorts_Type()
)
dot1dBaseNumPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBaseNumPorts.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBaseNumPorts.setUnits("ports")
if mibBuilder.loadTexts:
    dot1dBaseNumPorts.setReference("IEEE 802.1D-1998: clause 14.4.1.1.3")
if mibBuilder.loadTexts:
    dot1dBaseNumPorts.setDescription("The number of ports controlled by this bridging entity.")


class _Dot1dBaseType_Type(Integer32):
    """Custom type dot1dBaseType based on Integer32"""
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
          ("transparent-only", 2),
          ("sourceroute-only", 3),
          ("srt", 4))
    )


_Dot1dBaseType_Type.__name__ = "Integer32"
_Dot1dBaseType_Object = MibScalar
dot1dBaseType = _Dot1dBaseType_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 3),
    _Dot1dBaseType_Type()
)
dot1dBaseType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBaseType.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBaseType.setDescription("Indicates what type of bridging this bridge can perform. If a bridge is actually performing a certain type of bridging, this will be indicated by entries in the port table for the given type.")
_Dot1dBasePortTable_Object = MibTable
dot1dBasePortTable = _Dot1dBasePortTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4)
)
if mibBuilder.loadTexts:
    dot1dBasePortTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortTable.setDescription("A table that contains generic information about every port that is associated with this bridge. Transparent, source-route, and srt ports are included.")
_Dot1dBasePortEntry_Object = MibTableRow
dot1dBasePortEntry = _Dot1dBasePortEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4, 1)
)
dot1dBasePortEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dBasePort"),
)
if mibBuilder.loadTexts:
    dot1dBasePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortEntry.setReference("IEEE 802.1D-1998: clause 14.4.2, 14.6.1")
if mibBuilder.loadTexts:
    dot1dBasePortEntry.setDescription("A list of information for each port of the bridge.")


class _Dot1dBasePort_Type(Integer32):
    """Custom type dot1dBasePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_Dot1dBasePort_Type.__name__ = "Integer32"
_Dot1dBasePort_Object = MibTableColumn
dot1dBasePort = _Dot1dBasePort_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4, 1, 1),
    _Dot1dBasePort_Type()
)
dot1dBasePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBasePort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePort.setDescription("The port number of the port for which this entry contains bridge management information.")
_Dot1dBasePortIfIndex_Type = InterfaceIndex
_Dot1dBasePortIfIndex_Object = MibTableColumn
dot1dBasePortIfIndex = _Dot1dBasePortIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4, 1, 2),
    _Dot1dBasePortIfIndex_Type()
)
dot1dBasePortIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBasePortIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortIfIndex.setDescription("The value of the instance of the ifIndex object, defined in IF-MIB, for the interface corresponding to this port.")
_Dot1dBasePortCircuit_Type = ObjectIdentifier
_Dot1dBasePortCircuit_Object = MibTableColumn
dot1dBasePortCircuit = _Dot1dBasePortCircuit_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4, 1, 3),
    _Dot1dBasePortCircuit_Type()
)
dot1dBasePortCircuit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBasePortCircuit.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortCircuit.setDescription("For a port that (potentially) has the same value of dot1dBasePortIfIndex as another port on the same bridge. This object contains the name of an object instance unique to this port. For example, in the case where multiple ports correspond one-to-one with multiple X.25 virtual circuits, this value might identify an (e.g., the first) object instance associated with the X.25 virtual circuit corresponding to this port. For a port which has a unique value of dot1dBasePortIfIndex, this object can have the value { 0 0 }.")
_Dot1dBasePortDelayExceededDiscards_Type = Counter32
_Dot1dBasePortDelayExceededDiscards_Object = MibTableColumn
dot1dBasePortDelayExceededDiscards = _Dot1dBasePortDelayExceededDiscards_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4, 1, 4),
    _Dot1dBasePortDelayExceededDiscards_Type()
)
dot1dBasePortDelayExceededDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBasePortDelayExceededDiscards.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortDelayExceededDiscards.setReference("IEEE 802.1D-1998: clause 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dBasePortDelayExceededDiscards.setDescription("The number of frames discarded by this port due to excessive transit delay through the bridge. It is incremented by both transparent and source route bridges.")
_Dot1dBasePortMtuExceededDiscards_Type = Counter32
_Dot1dBasePortMtuExceededDiscards_Object = MibTableColumn
dot1dBasePortMtuExceededDiscards = _Dot1dBasePortMtuExceededDiscards_Object(
    (1, 3, 6, 1, 2, 1, 17, 1, 4, 1, 5),
    _Dot1dBasePortMtuExceededDiscards_Type()
)
dot1dBasePortMtuExceededDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dBasePortMtuExceededDiscards.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortMtuExceededDiscards.setReference("IEEE 802.1D-1998: clause 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dBasePortMtuExceededDiscards.setDescription("The number of frames discarded by this port due to an excessive size. It is incremented by both transparent and source route bridges.")
_Dot1dStp_ObjectIdentity = ObjectIdentity
dot1dStp = _Dot1dStp_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 2)
)


class _Dot1dStpProtocolSpecification_Type(Integer32):
    """Custom type dot1dStpProtocolSpecification based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("decLb100", 2),
          ("ieee8021d", 3))
    )


_Dot1dStpProtocolSpecification_Type.__name__ = "Integer32"
_Dot1dStpProtocolSpecification_Object = MibScalar
dot1dStpProtocolSpecification = _Dot1dStpProtocolSpecification_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 1),
    _Dot1dStpProtocolSpecification_Type()
)
dot1dStpProtocolSpecification.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpProtocolSpecification.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpProtocolSpecification.setDescription("An indication of what version of the Spanning Tree Protocol is being run. The value 'decLb100(2)' indicates the DEC LANbridge 100 Spanning Tree protocol. IEEE 802.1D implementations will return 'ieee8021d(3)'. If future versions of the IEEE Spanning Tree Protocol that are incompatible with the current version are released a new value will be defined.")


class _Dot1dStpPriority_Type(Integer32):
    """Custom type dot1dStpPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Dot1dStpPriority_Type.__name__ = "Integer32"
_Dot1dStpPriority_Object = MibScalar
dot1dStpPriority = _Dot1dStpPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 2),
    _Dot1dStpPriority_Type()
)
dot1dStpPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPriority.setReference("IEEE 802.1D-1998 clause 8.10.2, Table 8-4, IEEE 802.1t clause 8.10.2, Table 8-4, clause 14.3.")
if mibBuilder.loadTexts:
    dot1dStpPriority.setDescription("The value of the write-able portion of the Bridge ID (i.e., the first two octets of the (8 octet long) Bridge ID). The other (last) 6 octets of the Bridge ID are given by the value of dot1dBaseBridgeAddress. On bridges supporting IEEE 802.1t or IEEE 802.1w, permissible values are 0-61440, in steps of 4096.")
_Dot1dStpTimeSinceTopologyChange_Type = TimeTicks
_Dot1dStpTimeSinceTopologyChange_Object = MibScalar
dot1dStpTimeSinceTopologyChange = _Dot1dStpTimeSinceTopologyChange_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 3),
    _Dot1dStpTimeSinceTopologyChange_Type()
)
dot1dStpTimeSinceTopologyChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpTimeSinceTopologyChange.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpTimeSinceTopologyChange.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpTimeSinceTopologyChange.setReference("IEEE 802.1D-1998 clause 14.8.1.1., IEEE 802.1w clause 14.8.1.1.")
if mibBuilder.loadTexts:
    dot1dStpTimeSinceTopologyChange.setDescription("The time (in hundredths of a second) since the last time a topology change was detected by the bridge entity. For RSTP, this reports the time since the tcWhile timer for any port on this Bridge was nonzero.")
_Dot1dStpTopChanges_Type = Counter32
_Dot1dStpTopChanges_Object = MibScalar
dot1dStpTopChanges = _Dot1dStpTopChanges_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 4),
    _Dot1dStpTopChanges_Type()
)
dot1dStpTopChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpTopChanges.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpTopChanges.setReference("IEEE 802.1D-1998 clause 14.8.1.1.")
if mibBuilder.loadTexts:
    dot1dStpTopChanges.setDescription("The total number of topology changes detected by this bridge since the management entity was last reset or initialized.")
_Dot1dStpDesignatedRoot_Type = BridgeId
_Dot1dStpDesignatedRoot_Object = MibScalar
dot1dStpDesignatedRoot = _Dot1dStpDesignatedRoot_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 5),
    _Dot1dStpDesignatedRoot_Type()
)
dot1dStpDesignatedRoot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpDesignatedRoot.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpDesignatedRoot.setReference("IEEE 802.1D-1998: clause 8.5.3.1")
if mibBuilder.loadTexts:
    dot1dStpDesignatedRoot.setDescription("The bridge identifier of the root of the spanning tree, as determined by the Spanning Tree Protocol, as executed by this node. This value is used as the Root Identifier parameter in all Configuration Bridge PDUs originated by this node.")
_Dot1dStpRootCost_Type = Integer32
_Dot1dStpRootCost_Object = MibScalar
dot1dStpRootCost = _Dot1dStpRootCost_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 6),
    _Dot1dStpRootCost_Type()
)
dot1dStpRootCost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpRootCost.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpRootCost.setReference("IEEE 802.1D-1998: clause 8.5.3.2")
if mibBuilder.loadTexts:
    dot1dStpRootCost.setDescription("The cost of the path to the root as seen from this bridge.")
_Dot1dStpRootPort_Type = Integer32
_Dot1dStpRootPort_Object = MibScalar
dot1dStpRootPort = _Dot1dStpRootPort_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 7),
    _Dot1dStpRootPort_Type()
)
dot1dStpRootPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpRootPort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpRootPort.setReference("IEEE 802.1D-1998: clause 8.5.3.3")
if mibBuilder.loadTexts:
    dot1dStpRootPort.setDescription("The port number of the port that offers the lowest cost path from this bridge to the root bridge.")
_Dot1dStpMaxAge_Type = Timeout
_Dot1dStpMaxAge_Object = MibScalar
dot1dStpMaxAge = _Dot1dStpMaxAge_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 8),
    _Dot1dStpMaxAge_Type()
)
dot1dStpMaxAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpMaxAge.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpMaxAge.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpMaxAge.setReference("IEEE 802.1D-1998: clause 8.5.3.4")
if mibBuilder.loadTexts:
    dot1dStpMaxAge.setDescription("The maximum age of Spanning Tree Protocol information learned from the network on any port before it is discarded, in units of hundredths of a second. This is the actual value that this bridge is currently using.")
_Dot1dStpHelloTime_Type = Timeout
_Dot1dStpHelloTime_Object = MibScalar
dot1dStpHelloTime = _Dot1dStpHelloTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 9),
    _Dot1dStpHelloTime_Type()
)
dot1dStpHelloTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpHelloTime.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpHelloTime.setReference("IEEE 802.1D-1998: clause 8.5.3.5")
if mibBuilder.loadTexts:
    dot1dStpHelloTime.setDescription("The amount of time between the transmission of Configuration bridge PDUs by this node on any port when it is the root of the spanning tree, or trying to become so, in units of hundredths of a second. This is the actual value that this bridge is currently using.")
_Dot1dStpHoldTime_Type = Integer32
_Dot1dStpHoldTime_Object = MibScalar
dot1dStpHoldTime = _Dot1dStpHoldTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 10),
    _Dot1dStpHoldTime_Type()
)
dot1dStpHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpHoldTime.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpHoldTime.setReference("IEEE 802.1D-1998: clause 8.5.3.14")
if mibBuilder.loadTexts:
    dot1dStpHoldTime.setDescription("This time value determines the interval length during which no more than two Configuration bridge PDUs shall be transmitted by this node, in units of hundredths of a second.")
_Dot1dStpForwardDelay_Type = Timeout
_Dot1dStpForwardDelay_Object = MibScalar
dot1dStpForwardDelay = _Dot1dStpForwardDelay_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 11),
    _Dot1dStpForwardDelay_Type()
)
dot1dStpForwardDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpForwardDelay.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpForwardDelay.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpForwardDelay.setReference("IEEE 802.1D-1998: clause 8.5.3.6")
if mibBuilder.loadTexts:
    dot1dStpForwardDelay.setDescription("This time value, measured in units of hundredths of a second, controls how fast a port changes its spanning state when moving towards the Forwarding state. The value determines how long the port stays in each of the Listening and Learning states, which precede the Forwarding state. This value is also used when a topology change has been detected and is underway, to age all dynamic entries in the Forwarding Database. [Note that this value is the one that this bridge is currently using, in contrast to dot1dStpBridgeForwardDelay, which is the value that this bridge and all others would start using if/when this bridge were to become the root.]")


class _Dot1dStpBridgeMaxAge_Type(Timeout):
    """Custom type dot1dStpBridgeMaxAge based on Timeout"""
    subtypeSpec = Timeout.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(600, 4000),
    )


_Dot1dStpBridgeMaxAge_Type.__name__ = "Timeout"
_Dot1dStpBridgeMaxAge_Object = MibScalar
dot1dStpBridgeMaxAge = _Dot1dStpBridgeMaxAge_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 12),
    _Dot1dStpBridgeMaxAge_Type()
)
dot1dStpBridgeMaxAge.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpBridgeMaxAge.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpBridgeMaxAge.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpBridgeMaxAge.setReference("IEEE 802.1D-1998: clause 8.5.3.8")
if mibBuilder.loadTexts:
    dot1dStpBridgeMaxAge.setDescription("The value that all bridges use for MaxAge when this bridge is acting as the root. Note that 802.1D-1998 specifies that the range for this parameter is related to the value of dot1dStpBridgeHelloTime. The granularity of this timer is specified by 802.1D-1998 to be 1 second. An agent may return a badValue error if a set is attempted to a value that is not a whole number of seconds.")


class _Dot1dStpBridgeHelloTime_Type(Timeout):
    """Custom type dot1dStpBridgeHelloTime based on Timeout"""
    subtypeSpec = Timeout.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000),
    )


_Dot1dStpBridgeHelloTime_Type.__name__ = "Timeout"
_Dot1dStpBridgeHelloTime_Object = MibScalar
dot1dStpBridgeHelloTime = _Dot1dStpBridgeHelloTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 13),
    _Dot1dStpBridgeHelloTime_Type()
)
dot1dStpBridgeHelloTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpBridgeHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpBridgeHelloTime.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpBridgeHelloTime.setReference("IEEE 802.1D-1998: clause 8.5.3.9")
if mibBuilder.loadTexts:
    dot1dStpBridgeHelloTime.setDescription("The value that all bridges use for HelloTime when this bridge is acting as the root. The granularity of this timer is specified by 802.1D-1998 to be 1 second. An agent may return a badValue error if a set is attempted to a value that is not a whole number of seconds.")


class _Dot1dStpBridgeForwardDelay_Type(Timeout):
    """Custom type dot1dStpBridgeForwardDelay based on Timeout"""
    subtypeSpec = Timeout.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(400, 3000),
    )


_Dot1dStpBridgeForwardDelay_Type.__name__ = "Timeout"
_Dot1dStpBridgeForwardDelay_Object = MibScalar
dot1dStpBridgeForwardDelay = _Dot1dStpBridgeForwardDelay_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 14),
    _Dot1dStpBridgeForwardDelay_Type()
)
dot1dStpBridgeForwardDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpBridgeForwardDelay.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpBridgeForwardDelay.setUnits("centi-seconds")
if mibBuilder.loadTexts:
    dot1dStpBridgeForwardDelay.setReference("IEEE 802.1D-1998: clause 8.5.3.10")
if mibBuilder.loadTexts:
    dot1dStpBridgeForwardDelay.setDescription("The value that all bridges use for ForwardDelay when this bridge is acting as the root. Note that 802.1D-1998 specifies that the range for this parameter is related to the value of dot1dStpBridgeMaxAge. The granularity of this timer is specified by 802.1D-1998 to be 1 second. An agent may return a badValue error if a set is attempted to a value that is not a whole number of seconds.")
_Dot1dStpPortTable_Object = MibTable
dot1dStpPortTable = _Dot1dStpPortTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15)
)
if mibBuilder.loadTexts:
    dot1dStpPortTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortTable.setDescription("A table that contains port-specific information for the Spanning Tree Protocol.")
_Dot1dStpPortEntry_Object = MibTableRow
dot1dStpPortEntry = _Dot1dStpPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1)
)
dot1dStpPortEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dStpPort"),
)
if mibBuilder.loadTexts:
    dot1dStpPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortEntry.setDescription("A list of information maintained by every port about the Spanning Tree Protocol state for that port.")


class _Dot1dStpPort_Type(Integer32):
    """Custom type dot1dStpPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_Dot1dStpPort_Type.__name__ = "Integer32"
_Dot1dStpPort_Object = MibTableColumn
dot1dStpPort = _Dot1dStpPort_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 1),
    _Dot1dStpPort_Type()
)
dot1dStpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPort.setReference("IEEE 802.1D-1998: clause 14.8.2.1.2")
if mibBuilder.loadTexts:
    dot1dStpPort.setDescription("The port number of the port for which this entry contains Spanning Tree Protocol management information.")


class _Dot1dStpPortPriority_Type(Integer32):
    """Custom type dot1dStpPortPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_Dot1dStpPortPriority_Type.__name__ = "Integer32"
_Dot1dStpPortPriority_Object = MibTableColumn
dot1dStpPortPriority = _Dot1dStpPortPriority_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 2),
    _Dot1dStpPortPriority_Type()
)
dot1dStpPortPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpPortPriority.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortPriority.setReference("IEEE 802.1D-1998 clause 8.10.2, Table 8-4, IEEE 802.1t clause 8.10.2, Table 8-4, clause 14.3.")
if mibBuilder.loadTexts:
    dot1dStpPortPriority.setDescription("The value of the priority field that is contained in the first (in network byte order) octet of the (2 octet long) Port ID. The other octet of the Port ID is given by the value of dot1dStpPort. On bridges supporting IEEE 802.1t or IEEE 802.1w, permissible values are 0-240, in steps of 16.")


class _Dot1dStpPortState_Type(Integer32):
    """Custom type dot1dStpPortState based on Integer32"""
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
        *(("disabled", 1),
          ("blocking", 2),
          ("listening", 3),
          ("learning", 4),
          ("forwarding", 5),
          ("broken", 6))
    )


_Dot1dStpPortState_Type.__name__ = "Integer32"
_Dot1dStpPortState_Object = MibTableColumn
dot1dStpPortState = _Dot1dStpPortState_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 3),
    _Dot1dStpPortState_Type()
)
dot1dStpPortState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPortState.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortState.setReference("IEEE 802.1D-1998: clause 8.5.5.2")
if mibBuilder.loadTexts:
    dot1dStpPortState.setDescription("The port's current state, as defined by application of the Spanning Tree Protocol. This state controls what action a port takes on reception of a frame. If the bridge has detected a port that is malfunctioning, it will place that port into the broken(6) state. For ports that are disabled (see dot1dStpPortEnable), this object will have a value of disabled(1).")


class _Dot1dStpPortEnable_Type(Integer32):
    """Custom type dot1dStpPortEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_Dot1dStpPortEnable_Type.__name__ = "Integer32"
_Dot1dStpPortEnable_Object = MibTableColumn
dot1dStpPortEnable = _Dot1dStpPortEnable_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 4),
    _Dot1dStpPortEnable_Type()
)
dot1dStpPortEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpPortEnable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortEnable.setReference("IEEE 802.1D-1998: clause 8.5.5.2")
if mibBuilder.loadTexts:
    dot1dStpPortEnable.setDescription("The enabled/disabled status of the port.")


class _Dot1dStpPortPathCost_Type(Integer32):
    """Custom type dot1dStpPortPathCost based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_Dot1dStpPortPathCost_Type.__name__ = "Integer32"
_Dot1dStpPortPathCost_Object = MibTableColumn
dot1dStpPortPathCost = _Dot1dStpPortPathCost_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 5),
    _Dot1dStpPortPathCost_Type()
)
dot1dStpPortPathCost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpPortPathCost.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortPathCost.setReference("IEEE 802.1D-1998: clause 8.5.5.3")
if mibBuilder.loadTexts:
    dot1dStpPortPathCost.setDescription("The contribution of this port to the path cost of paths towards the spanning tree root which include this port. 802.1D-1998 recommends that the default value of this parameter be in inverse proportion to the speed of the attached LAN. New implementations should support dot1dStpPortPathCost32. If the port path costs exceeds the maximum value of this object then this object should report the maximum value, namely 65535. Applications should try to read the dot1dStpPortPathCost32 object if this object reports the maximum value.")
_Dot1dStpPortDesignatedRoot_Type = BridgeId
_Dot1dStpPortDesignatedRoot_Object = MibTableColumn
dot1dStpPortDesignatedRoot = _Dot1dStpPortDesignatedRoot_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 6),
    _Dot1dStpPortDesignatedRoot_Type()
)
dot1dStpPortDesignatedRoot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedRoot.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedRoot.setReference("IEEE 802.1D-1998: clause 8.5.5.4")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedRoot.setDescription("The unique Bridge Identifier of the Bridge recorded as the Root in the Configuration BPDUs transmitted by the Designated Bridge for the segment to which the port is attached.")
_Dot1dStpPortDesignatedCost_Type = Integer32
_Dot1dStpPortDesignatedCost_Object = MibTableColumn
dot1dStpPortDesignatedCost = _Dot1dStpPortDesignatedCost_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 7),
    _Dot1dStpPortDesignatedCost_Type()
)
dot1dStpPortDesignatedCost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedCost.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedCost.setReference("IEEE 802.1D-1998: clause 8.5.5.5")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedCost.setDescription("The path cost of the Designated Port of the segment connected to this port. This value is compared to the Root Path Cost field in received bridge PDUs.")
_Dot1dStpPortDesignatedBridge_Type = BridgeId
_Dot1dStpPortDesignatedBridge_Object = MibTableColumn
dot1dStpPortDesignatedBridge = _Dot1dStpPortDesignatedBridge_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 8),
    _Dot1dStpPortDesignatedBridge_Type()
)
dot1dStpPortDesignatedBridge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedBridge.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedBridge.setReference("IEEE 802.1D-1998: clause 8.5.5.6")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedBridge.setDescription("The Bridge Identifier of the bridge that this port considers to be the Designated Bridge for this port's segment.")


class _Dot1dStpPortDesignatedPort_Type(OctetString):
    """Custom type dot1dStpPortDesignatedPort based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_Dot1dStpPortDesignatedPort_Type.__name__ = "OctetString"
_Dot1dStpPortDesignatedPort_Object = MibTableColumn
dot1dStpPortDesignatedPort = _Dot1dStpPortDesignatedPort_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 9),
    _Dot1dStpPortDesignatedPort_Type()
)
dot1dStpPortDesignatedPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedPort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedPort.setReference("IEEE 802.1D-1998: clause 8.5.5.7")
if mibBuilder.loadTexts:
    dot1dStpPortDesignatedPort.setDescription("The Port Identifier of the port on the Designated Bridge for this port's segment.")
_Dot1dStpPortForwardTransitions_Type = Counter32
_Dot1dStpPortForwardTransitions_Object = MibTableColumn
dot1dStpPortForwardTransitions = _Dot1dStpPortForwardTransitions_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 10),
    _Dot1dStpPortForwardTransitions_Type()
)
dot1dStpPortForwardTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dStpPortForwardTransitions.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortForwardTransitions.setDescription("The number of times this port has transitioned from the Learning state to the Forwarding state.")


class _Dot1dStpPortPathCost32_Type(Integer32):
    """Custom type dot1dStpPortPathCost32 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 200000000),
    )


_Dot1dStpPortPathCost32_Type.__name__ = "Integer32"
_Dot1dStpPortPathCost32_Object = MibTableColumn
dot1dStpPortPathCost32 = _Dot1dStpPortPathCost32_Object(
    (1, 3, 6, 1, 2, 1, 17, 2, 15, 1, 11),
    _Dot1dStpPortPathCost32_Type()
)
dot1dStpPortPathCost32.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dStpPortPathCost32.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortPathCost32.setReference("IEEE 802.1t clause 8.10.2, Table 8-5.")
if mibBuilder.loadTexts:
    dot1dStpPortPathCost32.setDescription("The contribution of this port to the path cost of paths towards the spanning tree root which include this port. 802.1D-1998 recommends that the default value of this parameter be in inverse proportion to the speed of the attached LAN. This object replaces dot1dStpPortPathCost to support IEEE 802.1t.")
_Dot1dSr_ObjectIdentity = ObjectIdentity
dot1dSr = _Dot1dSr_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 3)
)
_Dot1dTp_ObjectIdentity = ObjectIdentity
dot1dTp = _Dot1dTp_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 4)
)
_Dot1dTpLearnedEntryDiscards_Type = Counter32
_Dot1dTpLearnedEntryDiscards_Object = MibScalar
dot1dTpLearnedEntryDiscards = _Dot1dTpLearnedEntryDiscards_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 1),
    _Dot1dTpLearnedEntryDiscards_Type()
)
dot1dTpLearnedEntryDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpLearnedEntryDiscards.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpLearnedEntryDiscards.setReference("IEEE 802.1D-1998: clause 14.7.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpLearnedEntryDiscards.setDescription("The total number of Forwarding Database entries that have been or would have been learned, but have been discarded due to a lack of storage space in the Forwarding Database. If this counter is increasing, it indicates that the Forwarding Database is regularly becoming full (a condition that has unpleasant performance effects on the subnetwork). If this counter has a significant value but is not presently increasing, it indicates that the problem has been occurring but is not persistent.")


class _Dot1dTpAgingTime_Type(Integer32):
    """Custom type dot1dTpAgingTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 1000000),
    )


_Dot1dTpAgingTime_Type.__name__ = "Integer32"
_Dot1dTpAgingTime_Object = MibScalar
dot1dTpAgingTime = _Dot1dTpAgingTime_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 2),
    _Dot1dTpAgingTime_Type()
)
dot1dTpAgingTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot1dTpAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    dot1dTpAgingTime.setReference("IEEE 802.1D-1998: clause 14.7.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpAgingTime.setDescription("The timeout period in seconds for aging out dynamically-learned forwarding information. 802.1D-1998 recommends a default of 300 seconds.")
_Dot1dTpFdbTable_Object = MibTable
dot1dTpFdbTable = _Dot1dTpFdbTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 3)
)
if mibBuilder.loadTexts:
    dot1dTpFdbTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpFdbTable.setDescription("A table that contains information about unicast entries for which the bridge has forwarding and/or filtering information. This information is used by the transparent bridging function in determining how to propagate a received frame.")
_Dot1dTpFdbEntry_Object = MibTableRow
dot1dTpFdbEntry = _Dot1dTpFdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 3, 1)
)
dot1dTpFdbEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dTpFdbAddress"),
)
if mibBuilder.loadTexts:
    dot1dTpFdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpFdbEntry.setDescription("Information about a specific unicast MAC address for which the bridge has some forwarding and/or filtering information.")
_Dot1dTpFdbAddress_Type = MacAddress
_Dot1dTpFdbAddress_Object = MibTableColumn
dot1dTpFdbAddress = _Dot1dTpFdbAddress_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 3, 1, 1),
    _Dot1dTpFdbAddress_Type()
)
dot1dTpFdbAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpFdbAddress.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpFdbAddress.setReference("IEEE 802.1D-1998: clause 7.9.1, 7.9.2")
if mibBuilder.loadTexts:
    dot1dTpFdbAddress.setDescription("A unicast MAC address for which the bridge has forwarding and/or filtering information.")
_Dot1dTpFdbPort_Type = Integer32
_Dot1dTpFdbPort_Object = MibTableColumn
dot1dTpFdbPort = _Dot1dTpFdbPort_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 3, 1, 2),
    _Dot1dTpFdbPort_Type()
)
dot1dTpFdbPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpFdbPort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpFdbPort.setDescription("Either the value '0', or the port number of the port on which a frame having a source address equal to the value of the corresponding instance of dot1dTpFdbAddress has been seen. A value of '0' indicates that the port number has not been learned, but that the bridge does have some forwarding/filtering information about this address (e.g., in the dot1dStaticTable). Implementors are encouraged to assign the port value to this object whenever it is learned, even for addresses for which the corresponding value of dot1dTpFdbStatus is not learned(3).")


class _Dot1dTpFdbStatus_Type(Integer32):
    """Custom type dot1dTpFdbStatus based on Integer32"""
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
        *(("other", 1),
          ("invalid", 2),
          ("learned", 3),
          ("self", 4),
          ("mgmt", 5))
    )


_Dot1dTpFdbStatus_Type.__name__ = "Integer32"
_Dot1dTpFdbStatus_Object = MibTableColumn
dot1dTpFdbStatus = _Dot1dTpFdbStatus_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 3, 1, 3),
    _Dot1dTpFdbStatus_Type()
)
dot1dTpFdbStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpFdbStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpFdbStatus.setDescription("The status of this entry. The meanings of the values are: other(1) - none of the following. This would include the case where some other MIB object (not the corresponding instance of dot1dTpFdbPort, nor an entry in the dot1dStaticTable) is being used to determine if and how frames addressed to the value of the corresponding instance of dot1dTpFdbAddress are being forwarded. invalid(2) - this entry is no longer valid (e.g., it was learned but has since aged out), but has not yet been flushed from the table. learned(3) - the value of the corresponding instance of dot1dTpFdbPort was learned, and is being used. self(4) - the value of the corresponding instance of dot1dTpFdbAddress represents one of the bridge's addresses. The corresponding instance of dot1dTpFdbPort indicates which of the bridge's ports has this address. mgmt(5) - the value of the corresponding instance of dot1dTpFdbAddress is also the value of an existing instance of dot1dStaticAddress.")
_Dot1dTpPortTable_Object = MibTable
dot1dTpPortTable = _Dot1dTpPortTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4)
)
if mibBuilder.loadTexts:
    dot1dTpPortTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortTable.setDescription("A table that contains information about every port that is associated with this transparent bridge.")
_Dot1dTpPortEntry_Object = MibTableRow
dot1dTpPortEntry = _Dot1dTpPortEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4, 1)
)
dot1dTpPortEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dTpPort"),
)
if mibBuilder.loadTexts:
    dot1dTpPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortEntry.setDescription("A list of information for each port of a transparent bridge.")


class _Dot1dTpPort_Type(Integer32):
    """Custom type dot1dTpPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_Dot1dTpPort_Type.__name__ = "Integer32"
_Dot1dTpPort_Object = MibTableColumn
dot1dTpPort = _Dot1dTpPort_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4, 1, 1),
    _Dot1dTpPort_Type()
)
dot1dTpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPort.setDescription("The port number of the port for which this entry contains Transparent bridging management information.")
_Dot1dTpPortMaxInfo_Type = Integer32
_Dot1dTpPortMaxInfo_Object = MibTableColumn
dot1dTpPortMaxInfo = _Dot1dTpPortMaxInfo_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4, 1, 2),
    _Dot1dTpPortMaxInfo_Type()
)
dot1dTpPortMaxInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortMaxInfo.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortMaxInfo.setUnits("bytes")
if mibBuilder.loadTexts:
    dot1dTpPortMaxInfo.setDescription("The maximum size of the INFO (non-MAC) field that this port will receive or transmit.")
_Dot1dTpPortInFrames_Type = Counter32
_Dot1dTpPortInFrames_Object = MibTableColumn
dot1dTpPortInFrames = _Dot1dTpPortInFrames_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4, 1, 3),
    _Dot1dTpPortInFrames_Type()
)
dot1dTpPortInFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortInFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortInFrames.setUnits("frames")
if mibBuilder.loadTexts:
    dot1dTpPortInFrames.setReference("IEEE 802.1D-1998: clause 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpPortInFrames.setDescription("The number of frames that have been received by this port from its segment. Note that a frame received on the interface corresponding to this port is only counted by this object if and only if it is for a protocol being processed by the local bridging function, including bridge management frames.")
_Dot1dTpPortOutFrames_Type = Counter32
_Dot1dTpPortOutFrames_Object = MibTableColumn
dot1dTpPortOutFrames = _Dot1dTpPortOutFrames_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4, 1, 4),
    _Dot1dTpPortOutFrames_Type()
)
dot1dTpPortOutFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortOutFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortOutFrames.setUnits("frames")
if mibBuilder.loadTexts:
    dot1dTpPortOutFrames.setReference("IEEE 802.1D-1998: clause 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpPortOutFrames.setDescription("The number of frames that have been transmitted by this port to its segment. Note that a frame transmitted on the interface corresponding to this port is only counted by this object if and only if it is for a protocol being processed by the local bridging function, including bridge management frames.")
_Dot1dTpPortInDiscards_Type = Counter32
_Dot1dTpPortInDiscards_Object = MibTableColumn
dot1dTpPortInDiscards = _Dot1dTpPortInDiscards_Object(
    (1, 3, 6, 1, 2, 1, 17, 4, 4, 1, 5),
    _Dot1dTpPortInDiscards_Type()
)
dot1dTpPortInDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot1dTpPortInDiscards.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpPortInDiscards.setUnits("frames")
if mibBuilder.loadTexts:
    dot1dTpPortInDiscards.setReference("IEEE 802.1D-1998: clause 14.6.1.1.3")
if mibBuilder.loadTexts:
    dot1dTpPortInDiscards.setDescription("Count of received valid frames that were discarded (i.e., filtered) by the Forwarding Process.")
_Dot1dStatic_ObjectIdentity = ObjectIdentity
dot1dStatic = _Dot1dStatic_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 5)
)
_Dot1dStaticTable_Object = MibTable
dot1dStaticTable = _Dot1dStaticTable_Object(
    (1, 3, 6, 1, 2, 1, 17, 5, 1)
)
if mibBuilder.loadTexts:
    dot1dStaticTable.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticTable.setReference("IEEE 802.1D-1998: clause 14.7.2")
if mibBuilder.loadTexts:
    dot1dStaticTable.setDescription("A table containing filtering information configured into the bridge by (local or network) management specifying the set of ports to which frames received from specific ports and containing specific destination addresses are allowed to be forwarded. The value of zero in this table, as the port number from which frames with a specific destination address are received, is used to specify all ports for which there is no specific entry in this table for that particular destination address. Entries are valid for unicast and for group/broadcast addresses.")
_Dot1dStaticEntry_Object = MibTableRow
dot1dStaticEntry = _Dot1dStaticEntry_Object(
    (1, 3, 6, 1, 2, 1, 17, 5, 1, 1)
)
dot1dStaticEntry.setIndexNames(
    (0, "BRIDGE-MIB", "dot1dStaticAddress"),
    (0, "BRIDGE-MIB", "dot1dStaticReceivePort"),
)
if mibBuilder.loadTexts:
    dot1dStaticEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticEntry.setReference("IEEE 802.1D-1998: clause 14.7.2")
if mibBuilder.loadTexts:
    dot1dStaticEntry.setDescription("Filtering information configured into the bridge by (local or network) management specifying the set of ports to which frames received from a specific port and containing a specific destination address are allowed to be forwarded.")
_Dot1dStaticAddress_Type = MacAddress
_Dot1dStaticAddress_Object = MibTableColumn
dot1dStaticAddress = _Dot1dStaticAddress_Object(
    (1, 3, 6, 1, 2, 1, 17, 5, 1, 1, 1),
    _Dot1dStaticAddress_Type()
)
dot1dStaticAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dot1dStaticAddress.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticAddress.setReference("IEEE 802.1D-1998: clause 7.9.1, 7.9.2")
if mibBuilder.loadTexts:
    dot1dStaticAddress.setDescription("The destination MAC address in a frame to which this entry's filtering information applies. This object can take the value of a unicast address, a group address, or the broadcast address.")


class _Dot1dStaticReceivePort_Type(Integer32):
    """Custom type dot1dStaticReceivePort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Dot1dStaticReceivePort_Type.__name__ = "Integer32"
_Dot1dStaticReceivePort_Object = MibTableColumn
dot1dStaticReceivePort = _Dot1dStaticReceivePort_Object(
    (1, 3, 6, 1, 2, 1, 17, 5, 1, 1, 2),
    _Dot1dStaticReceivePort_Type()
)
dot1dStaticReceivePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dot1dStaticReceivePort.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticReceivePort.setDescription("Either the value '0', or the port number of the port from which a frame must be received in order for this entry's filtering information to apply. A value of zero indicates that this entry applies on all ports of the bridge for which there is no other applicable entry.")


class _Dot1dStaticAllowedToGoTo_Type(OctetString):
    """Custom type dot1dStaticAllowedToGoTo based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 512),
    )


_Dot1dStaticAllowedToGoTo_Type.__name__ = "OctetString"
_Dot1dStaticAllowedToGoTo_Object = MibTableColumn
dot1dStaticAllowedToGoTo = _Dot1dStaticAllowedToGoTo_Object(
    (1, 3, 6, 1, 2, 1, 17, 5, 1, 1, 3),
    _Dot1dStaticAllowedToGoTo_Type()
)
dot1dStaticAllowedToGoTo.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dot1dStaticAllowedToGoTo.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticAllowedToGoTo.setDescription("The set of ports to which frames received from a specific port and destined for a specific MAC address, are allowed to be forwarded. Each octet within the value of this object specifies a set of eight ports, with the first octet specifying ports 1 through 8, the second octet specifying ports 9 through 16, etc. Within each octet, the most significant bit represents the lowest numbered port, and the least significant bit represents the highest numbered port. Thus, each port of the bridge is represented by a single bit within the value of this object. If that bit has a value of '1', then that port is included in the set of ports; the port is not included if its bit has a value of '0'. (Note that the setting of the bit corresponding to the port from which a frame is received is irrelevant.) The default value of this object is a string of ones of appropriate length. The value of this object may exceed the required minimum maximum message size of some SNMP transport (484 bytes, in the case of SNMP over UDP, see RFC 3417, section 3.2). SNMP engines on bridges supporting a large number of ports must support appropriate maximum message sizes.")


class _Dot1dStaticStatus_Type(Integer32):
    """Custom type dot1dStaticStatus based on Integer32"""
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
        *(("other", 1),
          ("invalid", 2),
          ("permanent", 3),
          ("deleteOnReset", 4),
          ("deleteOnTimeout", 5))
    )


_Dot1dStaticStatus_Type.__name__ = "Integer32"
_Dot1dStaticStatus_Object = MibTableColumn
dot1dStaticStatus = _Dot1dStaticStatus_Object(
    (1, 3, 6, 1, 2, 1, 17, 5, 1, 1, 4),
    _Dot1dStaticStatus_Type()
)
dot1dStaticStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dot1dStaticStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticStatus.setDescription("This object indicates the status of this entry. The default value is permanent(3). other(1) - this entry is currently in use but the conditions under which it will remain so are different from each of the following values. invalid(2) - writing this value to the object removes the corresponding entry. permanent(3) - this entry is currently in use and will remain so after the next reset of the bridge. deleteOnReset(4) - this entry is currently in use and will remain so until the next reset of the bridge. deleteOnTimeout(5) - this entry is currently in use and will remain so until it is aged out.")
_Dot1dConformance_ObjectIdentity = ObjectIdentity
dot1dConformance = _Dot1dConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 8)
)
_Dot1dGroups_ObjectIdentity = ObjectIdentity
dot1dGroups = _Dot1dGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 8, 1)
)
_Dot1dCompliances_ObjectIdentity = ObjectIdentity
dot1dCompliances = _Dot1dCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 17, 8, 2)
)

# Managed Objects groups

dot1dBaseBridgeGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 1)
)
dot1dBaseBridgeGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dBaseBridgeAddress"),
        ("BRIDGE-MIB", "dot1dBaseNumPorts"),
        ("BRIDGE-MIB", "dot1dBaseType"))
)
if mibBuilder.loadTexts:
    dot1dBaseBridgeGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBaseBridgeGroup.setDescription("Bridge level information for this device.")

dot1dBasePortGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 2)
)
dot1dBasePortGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dBasePort"),
        ("BRIDGE-MIB", "dot1dBasePortIfIndex"),
        ("BRIDGE-MIB", "dot1dBasePortCircuit"),
        ("BRIDGE-MIB", "dot1dBasePortDelayExceededDiscards"),
        ("BRIDGE-MIB", "dot1dBasePortMtuExceededDiscards"))
)
if mibBuilder.loadTexts:
    dot1dBasePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dBasePortGroup.setDescription("Information for each port on this device.")

dot1dStpBridgeGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 3)
)
dot1dStpBridgeGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dStpProtocolSpecification"),
        ("BRIDGE-MIB", "dot1dStpPriority"),
        ("BRIDGE-MIB", "dot1dStpTimeSinceTopologyChange"),
        ("BRIDGE-MIB", "dot1dStpTopChanges"),
        ("BRIDGE-MIB", "dot1dStpDesignatedRoot"),
        ("BRIDGE-MIB", "dot1dStpRootCost"),
        ("BRIDGE-MIB", "dot1dStpRootPort"),
        ("BRIDGE-MIB", "dot1dStpMaxAge"),
        ("BRIDGE-MIB", "dot1dStpHelloTime"),
        ("BRIDGE-MIB", "dot1dStpHoldTime"),
        ("BRIDGE-MIB", "dot1dStpForwardDelay"),
        ("BRIDGE-MIB", "dot1dStpBridgeMaxAge"),
        ("BRIDGE-MIB", "dot1dStpBridgeHelloTime"),
        ("BRIDGE-MIB", "dot1dStpBridgeForwardDelay"))
)
if mibBuilder.loadTexts:
    dot1dStpBridgeGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpBridgeGroup.setDescription("Bridge level Spanning Tree data for this device.")

dot1dStpPortGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 4)
)
dot1dStpPortGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dStpPort"),
        ("BRIDGE-MIB", "dot1dStpPortPriority"),
        ("BRIDGE-MIB", "dot1dStpPortState"),
        ("BRIDGE-MIB", "dot1dStpPortEnable"),
        ("BRIDGE-MIB", "dot1dStpPortPathCost"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedRoot"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedCost"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedBridge"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedPort"),
        ("BRIDGE-MIB", "dot1dStpPortForwardTransitions"))
)
if mibBuilder.loadTexts:
    dot1dStpPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortGroup.setDescription("Spanning Tree data for each port on this device.")

dot1dStpPortGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 5)
)
dot1dStpPortGroup2.setObjects(
      *(("BRIDGE-MIB", "dot1dStpPort"),
        ("BRIDGE-MIB", "dot1dStpPortPriority"),
        ("BRIDGE-MIB", "dot1dStpPortState"),
        ("BRIDGE-MIB", "dot1dStpPortEnable"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedRoot"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedCost"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedBridge"),
        ("BRIDGE-MIB", "dot1dStpPortDesignatedPort"),
        ("BRIDGE-MIB", "dot1dStpPortForwardTransitions"),
        ("BRIDGE-MIB", "dot1dStpPortPathCost32"))
)
if mibBuilder.loadTexts:
    dot1dStpPortGroup2.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortGroup2.setDescription("Spanning Tree data for each port on this device.")

dot1dStpPortGroup3 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 6)
)
dot1dStpPortGroup3.setObjects(
    ("BRIDGE-MIB", "dot1dStpPortPathCost32")
)
if mibBuilder.loadTexts:
    dot1dStpPortGroup3.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStpPortGroup3.setDescription("Spanning Tree data for devices supporting 32-bit path costs.")

dot1dTpBridgeGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 7)
)
dot1dTpBridgeGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dTpLearnedEntryDiscards"),
        ("BRIDGE-MIB", "dot1dTpAgingTime"))
)
if mibBuilder.loadTexts:
    dot1dTpBridgeGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpBridgeGroup.setDescription("Bridge level Transparent Bridging data.")

dot1dTpFdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 8)
)
dot1dTpFdbGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dTpFdbAddress"),
        ("BRIDGE-MIB", "dot1dTpFdbPort"),
        ("BRIDGE-MIB", "dot1dTpFdbStatus"))
)
if mibBuilder.loadTexts:
    dot1dTpFdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpFdbGroup.setDescription("Filtering Database information for the Bridge.")

dot1dTpGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 9)
)
dot1dTpGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dTpPort"),
        ("BRIDGE-MIB", "dot1dTpPortMaxInfo"),
        ("BRIDGE-MIB", "dot1dTpPortInFrames"),
        ("BRIDGE-MIB", "dot1dTpPortOutFrames"),
        ("BRIDGE-MIB", "dot1dTpPortInDiscards"))
)
if mibBuilder.loadTexts:
    dot1dTpGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dTpGroup.setDescription("Dynamic Filtering Database information for each port of the Bridge.")

dot1dStaticGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 10)
)
dot1dStaticGroup.setObjects(
      *(("BRIDGE-MIB", "dot1dStaticAddress"),
        ("BRIDGE-MIB", "dot1dStaticReceivePort"),
        ("BRIDGE-MIB", "dot1dStaticAllowedToGoTo"),
        ("BRIDGE-MIB", "dot1dStaticStatus"))
)
if mibBuilder.loadTexts:
    dot1dStaticGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot1dStaticGroup.setDescription("Static Filtering Database information for each port of the Bridge.")


# Notification objects

newRoot = NotificationType(
    (1, 3, 6, 1, 2, 1, 17, 0, 1)
)
if mibBuilder.loadTexts:
    newRoot.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    newRoot.setDescription("The newRoot trap indicates that the sending agent has become the new root of the Spanning Tree; the trap is sent by a bridge soon after its election as the new root, e.g., upon expiration of the Topology Change Timer, immediately subsequent to its election. Implementation of this trap is optional.")

topologyChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 17, 0, 2)
)
if mibBuilder.loadTexts:
    topologyChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    topologyChange.setDescription("A topologyChange trap is sent by a bridge when any of its configured ports transitions from the Learning state to the Forwarding state, or from the Forwarding state to the Blocking state. The trap is not sent if a newRoot trap is sent for the same transition. Implementation of this trap is optional.")


# Notifications groups

dot1dNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 17, 8, 1, 11)
)
dot1dNotificationGroup.setObjects(
      *(("BRIDGE-MIB", "newRoot"),
        ("BRIDGE-MIB", "topologyChange"))
)
if mibBuilder.loadTexts:
    dot1dNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dot1dNotificationGroup.setDescription("Group of objects describing notifications (traps).")


# Agent capabilities


# Module compliance

bridgeCompliance1493 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 17, 8, 2, 1)
)
bridgeCompliance1493.setObjects(
      *(("BRIDGE-MIB", "dot1dBaseBridgeGroup"),
        ("BRIDGE-MIB", "dot1dBasePortGroup"),
        ("BRIDGE-MIB", "dot1dStpBridgeGroup"),
        ("BRIDGE-MIB", "dot1dStpPortGroup"),
        ("BRIDGE-MIB", "dot1dTpBridgeGroup"),
        ("BRIDGE-MIB", "dot1dTpFdbGroup"),
        ("BRIDGE-MIB", "dot1dTpGroup"),
        ("BRIDGE-MIB", "dot1dStaticGroup"),
        ("BRIDGE-MIB", "dot1dNotificationGroup"))
)
if mibBuilder.loadTexts:
    bridgeCompliance1493.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bridgeCompliance1493.setDescription("The compliance statement for device support of bridging services, as per RFC1493.")

bridgeCompliance4188 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 17, 8, 2, 2)
)
bridgeCompliance4188.setObjects(
      *(("BRIDGE-MIB", "dot1dBaseBridgeGroup"),
        ("BRIDGE-MIB", "dot1dBasePortGroup"),
        ("BRIDGE-MIB", "dot1dStpBridgeGroup"),
        ("BRIDGE-MIB", "dot1dStpPortGroup2"),
        ("BRIDGE-MIB", "dot1dStpPortGroup3"),
        ("BRIDGE-MIB", "dot1dTpBridgeGroup"),
        ("BRIDGE-MIB", "dot1dTpFdbGroup"),
        ("BRIDGE-MIB", "dot1dTpGroup"),
        ("BRIDGE-MIB", "dot1dStaticGroup"),
        ("BRIDGE-MIB", "dot1dNotificationGroup"))
)
if mibBuilder.loadTexts:
    bridgeCompliance4188.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bridgeCompliance4188.setDescription("The compliance statement for device support of bridging services. This supports 32-bit Path Cost values and the more restricted bridge and port priorities, as per IEEE 802.1t. Full support for the 802.1D management objects requires that the SNMPv2-MIB [RFC3418] objects sysDescr, and sysUpTime, as well as the IF-MIB [RFC2863] objects ifIndex, ifType, ifDescr, ifPhysAddress, and ifLastChange are implemented.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "BRIDGE-MIB",
    **{"BridgeId": BridgeId,
       "Timeout": Timeout,
       "dot1dBridge": dot1dBridge,
       "dot1dNotifications": dot1dNotifications,
       "newRoot": newRoot,
       "topologyChange": topologyChange,
       "dot1dBase": dot1dBase,
       "dot1dBaseBridgeAddress": dot1dBaseBridgeAddress,
       "dot1dBaseNumPorts": dot1dBaseNumPorts,
       "dot1dBaseType": dot1dBaseType,
       "dot1dBasePortTable": dot1dBasePortTable,
       "dot1dBasePortEntry": dot1dBasePortEntry,
       "dot1dBasePort": dot1dBasePort,
       "dot1dBasePortIfIndex": dot1dBasePortIfIndex,
       "dot1dBasePortCircuit": dot1dBasePortCircuit,
       "dot1dBasePortDelayExceededDiscards": dot1dBasePortDelayExceededDiscards,
       "dot1dBasePortMtuExceededDiscards": dot1dBasePortMtuExceededDiscards,
       "dot1dStp": dot1dStp,
       "dot1dStpProtocolSpecification": dot1dStpProtocolSpecification,
       "dot1dStpPriority": dot1dStpPriority,
       "dot1dStpTimeSinceTopologyChange": dot1dStpTimeSinceTopologyChange,
       "dot1dStpTopChanges": dot1dStpTopChanges,
       "dot1dStpDesignatedRoot": dot1dStpDesignatedRoot,
       "dot1dStpRootCost": dot1dStpRootCost,
       "dot1dStpRootPort": dot1dStpRootPort,
       "dot1dStpMaxAge": dot1dStpMaxAge,
       "dot1dStpHelloTime": dot1dStpHelloTime,
       "dot1dStpHoldTime": dot1dStpHoldTime,
       "dot1dStpForwardDelay": dot1dStpForwardDelay,
       "dot1dStpBridgeMaxAge": dot1dStpBridgeMaxAge,
       "dot1dStpBridgeHelloTime": dot1dStpBridgeHelloTime,
       "dot1dStpBridgeForwardDelay": dot1dStpBridgeForwardDelay,
       "dot1dStpPortTable": dot1dStpPortTable,
       "dot1dStpPortEntry": dot1dStpPortEntry,
       "dot1dStpPort": dot1dStpPort,
       "dot1dStpPortPriority": dot1dStpPortPriority,
       "dot1dStpPortState": dot1dStpPortState,
       "dot1dStpPortEnable": dot1dStpPortEnable,
       "dot1dStpPortPathCost": dot1dStpPortPathCost,
       "dot1dStpPortDesignatedRoot": dot1dStpPortDesignatedRoot,
       "dot1dStpPortDesignatedCost": dot1dStpPortDesignatedCost,
       "dot1dStpPortDesignatedBridge": dot1dStpPortDesignatedBridge,
       "dot1dStpPortDesignatedPort": dot1dStpPortDesignatedPort,
       "dot1dStpPortForwardTransitions": dot1dStpPortForwardTransitions,
       "dot1dStpPortPathCost32": dot1dStpPortPathCost32,
       "dot1dSr": dot1dSr,
       "dot1dTp": dot1dTp,
       "dot1dTpLearnedEntryDiscards": dot1dTpLearnedEntryDiscards,
       "dot1dTpAgingTime": dot1dTpAgingTime,
       "dot1dTpFdbTable": dot1dTpFdbTable,
       "dot1dTpFdbEntry": dot1dTpFdbEntry,
       "dot1dTpFdbAddress": dot1dTpFdbAddress,
       "dot1dTpFdbPort": dot1dTpFdbPort,
       "dot1dTpFdbStatus": dot1dTpFdbStatus,
       "dot1dTpPortTable": dot1dTpPortTable,
       "dot1dTpPortEntry": dot1dTpPortEntry,
       "dot1dTpPort": dot1dTpPort,
       "dot1dTpPortMaxInfo": dot1dTpPortMaxInfo,
       "dot1dTpPortInFrames": dot1dTpPortInFrames,
       "dot1dTpPortOutFrames": dot1dTpPortOutFrames,
       "dot1dTpPortInDiscards": dot1dTpPortInDiscards,
       "dot1dStatic": dot1dStatic,
       "dot1dStaticTable": dot1dStaticTable,
       "dot1dStaticEntry": dot1dStaticEntry,
       "dot1dStaticAddress": dot1dStaticAddress,
       "dot1dStaticReceivePort": dot1dStaticReceivePort,
       "dot1dStaticAllowedToGoTo": dot1dStaticAllowedToGoTo,
       "dot1dStaticStatus": dot1dStaticStatus,
       "dot1dConformance": dot1dConformance,
       "dot1dGroups": dot1dGroups,
       "dot1dBaseBridgeGroup": dot1dBaseBridgeGroup,
       "dot1dBasePortGroup": dot1dBasePortGroup,
       "dot1dStpBridgeGroup": dot1dStpBridgeGroup,
       "dot1dStpPortGroup": dot1dStpPortGroup,
       "dot1dStpPortGroup2": dot1dStpPortGroup2,
       "dot1dStpPortGroup3": dot1dStpPortGroup3,
       "dot1dTpBridgeGroup": dot1dTpBridgeGroup,
       "dot1dTpFdbGroup": dot1dTpFdbGroup,
       "dot1dTpGroup": dot1dTpGroup,
       "dot1dStaticGroup": dot1dStaticGroup,
       "dot1dNotificationGroup": dot1dNotificationGroup,
       "dot1dCompliances": dot1dCompliances,
       "bridgeCompliance1493": bridgeCompliance1493,
       "bridgeCompliance4188": bridgeCompliance4188}
)
