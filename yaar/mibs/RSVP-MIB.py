# SNMP MIB module (RSVP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\RSVP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:38:15 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex")

(BitRate,
 BurstSize,
 MessageSize,
 Port,
 Protocol,
 QosService,
 SessionNumber,
 SessionType,
 intSrvFlowStatus) = mibBuilder.importSymbols(
    "INTEGRATED-SERVICES-MIB",
    "BitRate",
    "BurstSize",
    "MessageSize",
    "Port",
    "Protocol",
    "QosService",
    "SessionNumber",
    "SessionType",
    "intSrvFlowStatus")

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
 PhysAddress,
 RowStatus,
 TextualConvention,
 TestAndIncr,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

rsvp = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 51)
)
if mibBuilder.loadTexts:
    rsvp.setLastUpdated("9808251820Z")
if mibBuilder.loadTexts:
    rsvp.setOrganization("IETF RSVP Working Group")
if mibBuilder.loadTexts:
    rsvp.setContactInfo(" Fred Baker Postal: Cisco Systems 519 Lado Drive Santa Barbara, California 93111 Tel: +1 805 681 0115 E-Mail: fred@cisco.com John Krawczyk Postal: ArrowPoint Communications 235 Littleton Road Westford, Massachusetts 01886 Tel: +1 508 692 5875 E-Mail: jjk@tiac.net Arun Sastry Postal: Cisco Systems 3 The Square Stockley Park, Uxbridge Middlesex, UB11 1BN UK Tel: +44 181 756 8693 E-Mail: arun@cisco.com")
if mibBuilder.loadTexts:
    rsvp.setDescription("The MIB module to describe the RSVP Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



class RsvpEncapsulation(TextualConvention, Integer32):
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
        *(("ip", 1),
          ("udp", 2),
          ("both", 3))
    )

    if mibBuilder.loadTexts:
        description = "This indicates the encapsulation that an RSVP Neighbor is perceived to be using."


class RefreshInterval(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The number of milliseconds that are expected to elapse between refreshes of path or reservation state. Unrefreshed Path or reservation state is removed after a small multiple of this period."


# MIB Managed Objects in the order of their OIDs

_RsvpObjects_ObjectIdentity = ObjectIdentity
rsvpObjects = _RsvpObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 1)
)
_RsvpSessionTable_Object = MibTable
rsvpSessionTable = _RsvpSessionTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1)
)
if mibBuilder.loadTexts:
    rsvpSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionTable.setDescription("A table of all sessions seen by a given system.")
_RsvpSessionEntry_Object = MibTableRow
rsvpSessionEntry = _RsvpSessionEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1)
)
rsvpSessionEntry.setIndexNames(
    (0, "RSVP-MIB", "rsvpSessionNumber"),
)
if mibBuilder.loadTexts:
    rsvpSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionEntry.setDescription("A single session seen by a given system.")
_RsvpSessionNumber_Type = SessionNumber
_RsvpSessionNumber_Object = MibTableColumn
rsvpSessionNumber = _RsvpSessionNumber_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 1),
    _RsvpSessionNumber_Type()
)
rsvpSessionNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsvpSessionNumber.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionNumber.setDescription("The number of this session. This is for SNMP Indexing purposes only and has no relation to any protocol value.")
_RsvpSessionType_Type = SessionType
_RsvpSessionType_Object = MibTableColumn
rsvpSessionType = _RsvpSessionType_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 2),
    _RsvpSessionType_Type()
)
rsvpSessionType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionType.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionType.setDescription("The type of session (IP4, IP6, IP6 with flow information, etc).")


class _RsvpSessionDestAddr_Type(OctetString):
    """Custom type rsvpSessionDestAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpSessionDestAddr_Type.__name__ = "OctetString"
_RsvpSessionDestAddr_Object = MibTableColumn
rsvpSessionDestAddr = _RsvpSessionDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 3),
    _RsvpSessionDestAddr_Type()
)
rsvpSessionDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionDestAddr.setDescription("The destination address used by all senders in this session. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpSessionDestAddrLength_Type(Integer32):
    """Custom type rsvpSessionDestAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpSessionDestAddrLength_Type.__name__ = "Integer32"
_RsvpSessionDestAddrLength_Object = MibTableColumn
rsvpSessionDestAddrLength = _RsvpSessionDestAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 4),
    _RsvpSessionDestAddrLength_Type()
)
rsvpSessionDestAddrLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionDestAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionDestAddrLength.setDescription("The CIDR prefix length of the session address, which is 32 for IP4 host and multicast addresses, and 128 for IP6 addresses. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpSessionProtocol_Type = Protocol
_RsvpSessionProtocol_Object = MibTableColumn
rsvpSessionProtocol = _RsvpSessionProtocol_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 5),
    _RsvpSessionProtocol_Type()
)
rsvpSessionProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionProtocol.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionProtocol.setDescription("The IP Protocol used by this session. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpSessionPort_Type = Port
_RsvpSessionPort_Object = MibTableColumn
rsvpSessionPort = _RsvpSessionPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 6),
    _RsvpSessionPort_Type()
)
rsvpSessionPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionPort.setDescription("The UDP or TCP port number used as a destination port for all senders in this session. If the IP protocol in use, specified by rsvpSenderProtocol, is 50 (ESP) or 51 (AH), this represents a virtual destination port number. A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpSessionSenders_Type = Gauge32
_RsvpSessionSenders_Object = MibTableColumn
rsvpSessionSenders = _RsvpSessionSenders_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 7),
    _RsvpSessionSenders_Type()
)
rsvpSessionSenders.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionSenders.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionSenders.setDescription("The number of distinct senders currently known to be part of this session.")
_RsvpSessionReceivers_Type = Gauge32
_RsvpSessionReceivers_Object = MibTableColumn
rsvpSessionReceivers = _RsvpSessionReceivers_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 8),
    _RsvpSessionReceivers_Type()
)
rsvpSessionReceivers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionReceivers.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionReceivers.setDescription("The number of reservations being requested of this system for this session.")
_RsvpSessionRequests_Type = Gauge32
_RsvpSessionRequests_Object = MibTableColumn
rsvpSessionRequests = _RsvpSessionRequests_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 1, 1, 9),
    _RsvpSessionRequests_Type()
)
rsvpSessionRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSessionRequests.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionRequests.setDescription("The number of reservation requests this system is sending upstream for this session.")
_RsvpSenderTable_Object = MibTable
rsvpSenderTable = _RsvpSenderTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2)
)
if mibBuilder.loadTexts:
    rsvpSenderTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTable.setDescription("Information describing the state information displayed by senders in PATH messages.")
_RsvpSenderEntry_Object = MibTableRow
rsvpSenderEntry = _RsvpSenderEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1)
)
rsvpSenderEntry.setIndexNames(
    (0, "RSVP-MIB", "rsvpSessionNumber"),
    (0, "RSVP-MIB", "rsvpSenderNumber"),
)
if mibBuilder.loadTexts:
    rsvpSenderEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderEntry.setDescription("Information describing the state information displayed by a single sender's PATH message.")
_RsvpSenderNumber_Type = SessionNumber
_RsvpSenderNumber_Object = MibTableColumn
rsvpSenderNumber = _RsvpSenderNumber_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 1),
    _RsvpSenderNumber_Type()
)
rsvpSenderNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsvpSenderNumber.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderNumber.setDescription("The number of this sender. This is for SNMP Indexing purposes only and has no relation to any protocol value.")
_RsvpSenderType_Type = SessionType
_RsvpSenderType_Object = MibTableColumn
rsvpSenderType = _RsvpSenderType_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 2),
    _RsvpSenderType_Type()
)
rsvpSenderType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderType.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderType.setDescription("The type of session (IP4, IP6, IP6 with flow information, etc).")


class _RsvpSenderDestAddr_Type(OctetString):
    """Custom type rsvpSenderDestAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpSenderDestAddr_Type.__name__ = "OctetString"
_RsvpSenderDestAddr_Object = MibTableColumn
rsvpSenderDestAddr = _RsvpSenderDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 3),
    _RsvpSenderDestAddr_Type()
)
rsvpSenderDestAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderDestAddr.setDescription("The destination address used by all senders in this session. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpSenderAddr_Type(OctetString):
    """Custom type rsvpSenderAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpSenderAddr_Type.__name__ = "OctetString"
_RsvpSenderAddr_Object = MibTableColumn
rsvpSenderAddr = _RsvpSenderAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 4),
    _RsvpSenderAddr_Type()
)
rsvpSenderAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAddr.setDescription("The source address used by this sender in this session. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpSenderDestAddrLength_Type(Integer32):
    """Custom type rsvpSenderDestAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpSenderDestAddrLength_Type.__name__ = "Integer32"
_RsvpSenderDestAddrLength_Object = MibTableColumn
rsvpSenderDestAddrLength = _RsvpSenderDestAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 5),
    _RsvpSenderDestAddrLength_Type()
)
rsvpSenderDestAddrLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderDestAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderDestAddrLength.setDescription("The length of the destination address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpSenderAddrLength_Type(Integer32):
    """Custom type rsvpSenderAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpSenderAddrLength_Type.__name__ = "Integer32"
_RsvpSenderAddrLength_Object = MibTableColumn
rsvpSenderAddrLength = _RsvpSenderAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 6),
    _RsvpSenderAddrLength_Type()
)
rsvpSenderAddrLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAddrLength.setDescription("The length of the sender's address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpSenderProtocol_Type = Protocol
_RsvpSenderProtocol_Object = MibTableColumn
rsvpSenderProtocol = _RsvpSenderProtocol_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 7),
    _RsvpSenderProtocol_Type()
)
rsvpSenderProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderProtocol.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderProtocol.setDescription("The IP Protocol used by this session. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpSenderDestPort_Type = Port
_RsvpSenderDestPort_Object = MibTableColumn
rsvpSenderDestPort = _RsvpSenderDestPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 8),
    _RsvpSenderDestPort_Type()
)
rsvpSenderDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderDestPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderDestPort.setDescription("The UDP or TCP port number used as a destination port for all senders in this session. If the IP protocol in use, specified by rsvpSenderProtocol, is 50 (ESP) or 51 (AH), this represents a virtual destination port number. A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpSenderPort_Type = Port
_RsvpSenderPort_Object = MibTableColumn
rsvpSenderPort = _RsvpSenderPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 9),
    _RsvpSenderPort_Type()
)
rsvpSenderPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderPort.setDescription("The UDP or TCP port number used as a source port for this sender in this session. If the IP protocol in use, specified by rsvpSenderProtocol is 50 (ESP) or 51 (AH), this represents a generalized port identifier (GPI). A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpSenderFlowId_Type(Integer32):
    """Custom type rsvpSenderFlowId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_RsvpSenderFlowId_Type.__name__ = "Integer32"
_RsvpSenderFlowId_Object = MibTableColumn
rsvpSenderFlowId = _RsvpSenderFlowId_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 10),
    _RsvpSenderFlowId_Type()
)
rsvpSenderFlowId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSenderFlowId.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderFlowId.setDescription("The flow ID that this sender is using, if this is an IPv6 session.")


class _RsvpSenderHopAddr_Type(OctetString):
    """Custom type rsvpSenderHopAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpSenderHopAddr_Type.__name__ = "OctetString"
_RsvpSenderHopAddr_Object = MibTableColumn
rsvpSenderHopAddr = _RsvpSenderHopAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 11),
    _RsvpSenderHopAddr_Type()
)
rsvpSenderHopAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderHopAddr.setDescription("The address used by the previous RSVP hop (which may be the original sender).")
_RsvpSenderHopLih_Type = Integer32
_RsvpSenderHopLih_Object = MibTableColumn
rsvpSenderHopLih = _RsvpSenderHopLih_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 12),
    _RsvpSenderHopLih_Type()
)
rsvpSenderHopLih.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderHopLih.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderHopLih.setDescription("The Logical Interface Handle used by the previous RSVP hop (which may be the original sender).")
_RsvpSenderInterface_Type = InterfaceIndex
_RsvpSenderInterface_Object = MibTableColumn
rsvpSenderInterface = _RsvpSenderInterface_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 13),
    _RsvpSenderInterface_Type()
)
rsvpSenderInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderInterface.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderInterface.setDescription("The ifIndex value of the interface on which this PATH message was most recently received.")
_RsvpSenderTSpecRate_Type = BitRate
_RsvpSenderTSpecRate_Object = MibTableColumn
rsvpSenderTSpecRate = _RsvpSenderTSpecRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 14),
    _RsvpSenderTSpecRate_Type()
)
rsvpSenderTSpecRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderTSpecRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTSpecRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpSenderTSpecRate.setDescription("The Average Bit Rate of the sender's data stream. Within a transmission burst, the arrival rate may be as fast as rsvpSenderTSpecPeakRate (if supported by the service model); however, averaged across two or more burst intervals, the rate should not exceed rsvpSenderTSpecRate. Note that this is a prediction, often based on the general capability of a type of codec or particular encoding; the measured average rate may be significantly lower.")
_RsvpSenderTSpecPeakRate_Type = BitRate
_RsvpSenderTSpecPeakRate_Object = MibTableColumn
rsvpSenderTSpecPeakRate = _RsvpSenderTSpecPeakRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 15),
    _RsvpSenderTSpecPeakRate_Type()
)
rsvpSenderTSpecPeakRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderTSpecPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTSpecPeakRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpSenderTSpecPeakRate.setDescription("The Peak Bit Rate of the sender's data stream. Traffic arrival is not expected to exceed this rate at any time, apart from the effects of jitter in the network. If not specified in the TSpec, this returns zero or noSuchValue.")
_RsvpSenderTSpecBurst_Type = BurstSize
_RsvpSenderTSpecBurst_Object = MibTableColumn
rsvpSenderTSpecBurst = _RsvpSenderTSpecBurst_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 16),
    _RsvpSenderTSpecBurst_Type()
)
rsvpSenderTSpecBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderTSpecBurst.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTSpecBurst.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpSenderTSpecBurst.setDescription("The size of the largest burst expected from the sender at a time.")
_RsvpSenderTSpecMinTU_Type = MessageSize
_RsvpSenderTSpecMinTU_Object = MibTableColumn
rsvpSenderTSpecMinTU = _RsvpSenderTSpecMinTU_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 17),
    _RsvpSenderTSpecMinTU_Type()
)
rsvpSenderTSpecMinTU.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderTSpecMinTU.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTSpecMinTU.setDescription("The minimum message size for this flow. The policing algorithm will treat smaller messages as though they are this size.")
_RsvpSenderTSpecMaxTU_Type = MessageSize
_RsvpSenderTSpecMaxTU_Object = MibTableColumn
rsvpSenderTSpecMaxTU = _RsvpSenderTSpecMaxTU_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 18),
    _RsvpSenderTSpecMaxTU_Type()
)
rsvpSenderTSpecMaxTU.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderTSpecMaxTU.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTSpecMaxTU.setDescription("The maximum message size for this flow. The admission algorithm will reject TSpecs whose Maximum Transmission Unit, plus the interface headers, exceed the interface MTU.")
_RsvpSenderInterval_Type = RefreshInterval
_RsvpSenderInterval_Object = MibTableColumn
rsvpSenderInterval = _RsvpSenderInterval_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 19),
    _RsvpSenderInterval_Type()
)
rsvpSenderInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderInterval.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderInterval.setDescription("The interval between refresh messages as advertised by the Previous Hop.")
_RsvpSenderRSVPHop_Type = TruthValue
_RsvpSenderRSVPHop_Object = MibTableColumn
rsvpSenderRSVPHop = _RsvpSenderRSVPHop_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 20),
    _RsvpSenderRSVPHop_Type()
)
rsvpSenderRSVPHop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderRSVPHop.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderRSVPHop.setDescription("If TRUE, the node believes that the previous IP hop is an RSVP hop. If FALSE, the node believes that the previous IP hop may not be an RSVP hop.")
_RsvpSenderLastChange_Type = TimeStamp
_RsvpSenderLastChange_Object = MibTableColumn
rsvpSenderLastChange = _RsvpSenderLastChange_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 21),
    _RsvpSenderLastChange_Type()
)
rsvpSenderLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSenderLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderLastChange.setDescription("The time of the last change in this PATH message; This is either the first time it was received or the time of the most recent change in parameters.")


class _RsvpSenderPolicy_Type(OctetString):
    """Custom type rsvpSenderPolicy based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 65536),
    )


_RsvpSenderPolicy_Type.__name__ = "OctetString"
_RsvpSenderPolicy_Object = MibTableColumn
rsvpSenderPolicy = _RsvpSenderPolicy_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 22),
    _RsvpSenderPolicy_Type()
)
rsvpSenderPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderPolicy.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderPolicy.setDescription("The contents of the policy object, displayed as an uninterpreted string of octets, including the object header. In the absence of such an object, this should be of zero length.")
_RsvpSenderAdspecBreak_Type = TruthValue
_RsvpSenderAdspecBreak_Object = MibTableColumn
rsvpSenderAdspecBreak = _RsvpSenderAdspecBreak_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 23),
    _RsvpSenderAdspecBreak_Type()
)
rsvpSenderAdspecBreak.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecBreak.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecBreak.setDescription("The global break bit general characterization parameter from the ADSPEC. If TRUE, at least one non-IS hop was detected in the path. If FALSE, no non-IS hops were detected.")


class _RsvpSenderAdspecHopCount_Type(Integer32):
    """Custom type rsvpSenderAdspecHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RsvpSenderAdspecHopCount_Type.__name__ = "Integer32"
_RsvpSenderAdspecHopCount_Object = MibTableColumn
rsvpSenderAdspecHopCount = _RsvpSenderAdspecHopCount_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 24),
    _RsvpSenderAdspecHopCount_Type()
)
rsvpSenderAdspecHopCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecHopCount.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecHopCount.setDescription("The hop count general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present")
_RsvpSenderAdspecPathBw_Type = BitRate
_RsvpSenderAdspecPathBw_Object = MibTableColumn
rsvpSenderAdspecPathBw = _RsvpSenderAdspecPathBw_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 25),
    _RsvpSenderAdspecPathBw_Type()
)
rsvpSenderAdspecPathBw.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecPathBw.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecPathBw.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpSenderAdspecPathBw.setDescription("The path bandwidth estimate general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present")
_RsvpSenderAdspecMinLatency_Type = Integer32
_RsvpSenderAdspecMinLatency_Object = MibTableColumn
rsvpSenderAdspecMinLatency = _RsvpSenderAdspecMinLatency_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 26),
    _RsvpSenderAdspecMinLatency_Type()
)
rsvpSenderAdspecMinLatency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecMinLatency.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecMinLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpSenderAdspecMinLatency.setDescription("The minimum path latency general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present")


class _RsvpSenderAdspecMtu_Type(Integer32):
    """Custom type rsvpSenderAdspecMtu based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RsvpSenderAdspecMtu_Type.__name__ = "Integer32"
_RsvpSenderAdspecMtu_Object = MibTableColumn
rsvpSenderAdspecMtu = _RsvpSenderAdspecMtu_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 27),
    _RsvpSenderAdspecMtu_Type()
)
rsvpSenderAdspecMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecMtu.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecMtu.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpSenderAdspecMtu.setDescription("The composed Maximum Transmission Unit general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present")
_RsvpSenderAdspecGuaranteedSvc_Type = TruthValue
_RsvpSenderAdspecGuaranteedSvc_Object = MibTableColumn
rsvpSenderAdspecGuaranteedSvc = _RsvpSenderAdspecGuaranteedSvc_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 28),
    _RsvpSenderAdspecGuaranteedSvc_Type()
)
rsvpSenderAdspecGuaranteedSvc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedSvc.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedSvc.setDescription("If TRUE, the ADSPEC contains a Guaranteed Service fragment. If FALSE, the ADSPEC does not contain a Guaranteed Service fragment.")
_RsvpSenderAdspecGuaranteedBreak_Type = TruthValue
_RsvpSenderAdspecGuaranteedBreak_Object = MibTableColumn
rsvpSenderAdspecGuaranteedBreak = _RsvpSenderAdspecGuaranteedBreak_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 29),
    _RsvpSenderAdspecGuaranteedBreak_Type()
)
rsvpSenderAdspecGuaranteedBreak.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedBreak.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedBreak.setDescription("If TRUE, the Guaranteed Service fragment has its 'break' bit set, indicating that one or more nodes along the path do not support the guaranteed service. If FALSE, and rsvpSenderAdspecGuaranteedSvc is TRUE, the 'break' bit is not set. If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns FALSE or noSuchValue.")
_RsvpSenderAdspecGuaranteedCtot_Type = Integer32
_RsvpSenderAdspecGuaranteedCtot_Object = MibTableColumn
rsvpSenderAdspecGuaranteedCtot = _RsvpSenderAdspecGuaranteedCtot_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 30),
    _RsvpSenderAdspecGuaranteedCtot_Type()
)
rsvpSenderAdspecGuaranteedCtot.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedCtot.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedCtot.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedCtot.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the end-to-end composed value for the guaranteed service 'C' parameter. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecGuaranteedDtot_Type = Integer32
_RsvpSenderAdspecGuaranteedDtot_Object = MibTableColumn
rsvpSenderAdspecGuaranteedDtot = _RsvpSenderAdspecGuaranteedDtot_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 31),
    _RsvpSenderAdspecGuaranteedDtot_Type()
)
rsvpSenderAdspecGuaranteedDtot.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedDtot.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedDtot.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedDtot.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the end-to-end composed value for the guaranteed service 'D' parameter. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecGuaranteedCsum_Type = Integer32
_RsvpSenderAdspecGuaranteedCsum_Object = MibTableColumn
rsvpSenderAdspecGuaranteedCsum = _RsvpSenderAdspecGuaranteedCsum_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 32),
    _RsvpSenderAdspecGuaranteedCsum_Type()
)
rsvpSenderAdspecGuaranteedCsum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedCsum.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedCsum.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedCsum.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the composed value for the guaranteed service 'C' parameter since the last reshaping point. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecGuaranteedDsum_Type = Integer32
_RsvpSenderAdspecGuaranteedDsum_Object = MibTableColumn
rsvpSenderAdspecGuaranteedDsum = _RsvpSenderAdspecGuaranteedDsum_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 33),
    _RsvpSenderAdspecGuaranteedDsum_Type()
)
rsvpSenderAdspecGuaranteedDsum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedDsum.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedDsum.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedDsum.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the composed value for the guaranteed service 'D' parameter since the last reshaping point. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")


class _RsvpSenderAdspecGuaranteedHopCount_Type(Integer32):
    """Custom type rsvpSenderAdspecGuaranteedHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RsvpSenderAdspecGuaranteedHopCount_Type.__name__ = "Integer32"
_RsvpSenderAdspecGuaranteedHopCount_Object = MibTableColumn
rsvpSenderAdspecGuaranteedHopCount = _RsvpSenderAdspecGuaranteedHopCount_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 34),
    _RsvpSenderAdspecGuaranteedHopCount_Type()
)
rsvpSenderAdspecGuaranteedHopCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedHopCount.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedHopCount.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the service-specific override of the hop count general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecGuaranteedPathBw_Type = BitRate
_RsvpSenderAdspecGuaranteedPathBw_Object = MibTableColumn
rsvpSenderAdspecGuaranteedPathBw = _RsvpSenderAdspecGuaranteedPathBw_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 35),
    _RsvpSenderAdspecGuaranteedPathBw_Type()
)
rsvpSenderAdspecGuaranteedPathBw.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedPathBw.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedPathBw.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedPathBw.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the service-specific override of the path bandwidth estimate general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecGuaranteedMinLatency_Type = Integer32
_RsvpSenderAdspecGuaranteedMinLatency_Object = MibTableColumn
rsvpSenderAdspecGuaranteedMinLatency = _RsvpSenderAdspecGuaranteedMinLatency_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 36),
    _RsvpSenderAdspecGuaranteedMinLatency_Type()
)
rsvpSenderAdspecGuaranteedMinLatency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedMinLatency.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedMinLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedMinLatency.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the service-specific override of the minimum path latency general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")


class _RsvpSenderAdspecGuaranteedMtu_Type(Integer32):
    """Custom type rsvpSenderAdspecGuaranteedMtu based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RsvpSenderAdspecGuaranteedMtu_Type.__name__ = "Integer32"
_RsvpSenderAdspecGuaranteedMtu_Object = MibTableColumn
rsvpSenderAdspecGuaranteedMtu = _RsvpSenderAdspecGuaranteedMtu_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 37),
    _RsvpSenderAdspecGuaranteedMtu_Type()
)
rsvpSenderAdspecGuaranteedMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedMtu.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedMtu.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpSenderAdspecGuaranteedMtu.setDescription("If rsvpSenderAdspecGuaranteedSvc is TRUE, this is the service-specific override of the composed Maximum Transmission Unit general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecGuaranteedSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecCtrlLoadSvc_Type = TruthValue
_RsvpSenderAdspecCtrlLoadSvc_Object = MibTableColumn
rsvpSenderAdspecCtrlLoadSvc = _RsvpSenderAdspecCtrlLoadSvc_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 38),
    _RsvpSenderAdspecCtrlLoadSvc_Type()
)
rsvpSenderAdspecCtrlLoadSvc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadSvc.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadSvc.setDescription("If TRUE, the ADSPEC contains a Controlled Load Service fragment. If FALSE, the ADSPEC does not contain a Controlled Load Service fragment.")
_RsvpSenderAdspecCtrlLoadBreak_Type = TruthValue
_RsvpSenderAdspecCtrlLoadBreak_Object = MibTableColumn
rsvpSenderAdspecCtrlLoadBreak = _RsvpSenderAdspecCtrlLoadBreak_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 39),
    _RsvpSenderAdspecCtrlLoadBreak_Type()
)
rsvpSenderAdspecCtrlLoadBreak.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadBreak.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadBreak.setDescription("If TRUE, the Controlled Load Service fragment has its 'break' bit set, indicating that one or more nodes along the path do not support the controlled load service. If FALSE, and rsvpSenderAdspecCtrlLoadSvc is TRUE, the 'break' bit is not set. If rsvpSenderAdspecCtrlLoadSvc is FALSE, this returns FALSE or noSuchValue.")


class _RsvpSenderAdspecCtrlLoadHopCount_Type(Integer32):
    """Custom type rsvpSenderAdspecCtrlLoadHopCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RsvpSenderAdspecCtrlLoadHopCount_Type.__name__ = "Integer32"
_RsvpSenderAdspecCtrlLoadHopCount_Object = MibTableColumn
rsvpSenderAdspecCtrlLoadHopCount = _RsvpSenderAdspecCtrlLoadHopCount_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 40),
    _RsvpSenderAdspecCtrlLoadHopCount_Type()
)
rsvpSenderAdspecCtrlLoadHopCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadHopCount.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadHopCount.setDescription("If rsvpSenderAdspecCtrlLoadSvc is TRUE, this is the service-specific override of the hop count general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecCtrlLoadSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecCtrlLoadPathBw_Type = BitRate
_RsvpSenderAdspecCtrlLoadPathBw_Object = MibTableColumn
rsvpSenderAdspecCtrlLoadPathBw = _RsvpSenderAdspecCtrlLoadPathBw_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 41),
    _RsvpSenderAdspecCtrlLoadPathBw_Type()
)
rsvpSenderAdspecCtrlLoadPathBw.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadPathBw.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadPathBw.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadPathBw.setDescription("If rsvpSenderAdspecCtrlLoadSvc is TRUE, this is the service-specific override of the path bandwidth estimate general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecCtrlLoadSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderAdspecCtrlLoadMinLatency_Type = Integer32
_RsvpSenderAdspecCtrlLoadMinLatency_Object = MibTableColumn
rsvpSenderAdspecCtrlLoadMinLatency = _RsvpSenderAdspecCtrlLoadMinLatency_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 42),
    _RsvpSenderAdspecCtrlLoadMinLatency_Type()
)
rsvpSenderAdspecCtrlLoadMinLatency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadMinLatency.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadMinLatency.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadMinLatency.setDescription("If rsvpSenderAdspecCtrlLoadSvc is TRUE, this is the service-specific override of the minimum path latency general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecCtrlLoadSvc is FALSE, this returns zero or noSuchValue.")


class _RsvpSenderAdspecCtrlLoadMtu_Type(Integer32):
    """Custom type rsvpSenderAdspecCtrlLoadMtu based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_RsvpSenderAdspecCtrlLoadMtu_Type.__name__ = "Integer32"
_RsvpSenderAdspecCtrlLoadMtu_Object = MibTableColumn
rsvpSenderAdspecCtrlLoadMtu = _RsvpSenderAdspecCtrlLoadMtu_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 43),
    _RsvpSenderAdspecCtrlLoadMtu_Type()
)
rsvpSenderAdspecCtrlLoadMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadMtu.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadMtu.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpSenderAdspecCtrlLoadMtu.setDescription("If rsvpSenderAdspecCtrlLoadSvc is TRUE, this is the service-specific override of the composed Maximum Transmission Unit general characterization parameter from the ADSPEC. A return of zero or noSuchValue indicates one of the following conditions: the invalid bit was set the parameter was not present If rsvpSenderAdspecCtrlLoadSvc is FALSE, this returns zero or noSuchValue.")
_RsvpSenderStatus_Type = RowStatus
_RsvpSenderStatus_Object = MibTableColumn
rsvpSenderStatus = _RsvpSenderStatus_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 44),
    _RsvpSenderStatus_Type()
)
rsvpSenderStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpSenderStatus.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderStatus.setDescription("'active' for all active PATH messages. This object may be used to install static PATH information or delete PATH information.")


class _RsvpSenderTTL_Type(Integer32):
    """Custom type rsvpSenderTTL based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RsvpSenderTTL_Type.__name__ = "Integer32"
_RsvpSenderTTL_Object = MibTableColumn
rsvpSenderTTL = _RsvpSenderTTL_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 2, 1, 45),
    _RsvpSenderTTL_Type()
)
rsvpSenderTTL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSenderTTL.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderTTL.setDescription("The TTL value in the RSVP header that was last received.")
_RsvpSenderOutInterfaceTable_Object = MibTable
rsvpSenderOutInterfaceTable = _RsvpSenderOutInterfaceTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 3)
)
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceTable.setDescription("List of outgoing interfaces that PATH messages use. The ifIndex is the ifIndex value of the egress interface.")
_RsvpSenderOutInterfaceEntry_Object = MibTableRow
rsvpSenderOutInterfaceEntry = _RsvpSenderOutInterfaceEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 3, 1)
)
rsvpSenderOutInterfaceEntry.setIndexNames(
    (0, "RSVP-MIB", "rsvpSessionNumber"),
    (0, "RSVP-MIB", "rsvpSenderNumber"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceEntry.setDescription("List of outgoing interfaces that a particular PATH message has.")
_RsvpSenderOutInterfaceStatus_Type = RowStatus
_RsvpSenderOutInterfaceStatus_Object = MibTableColumn
rsvpSenderOutInterfaceStatus = _RsvpSenderOutInterfaceStatus_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 3, 1, 1),
    _RsvpSenderOutInterfaceStatus_Type()
)
rsvpSenderOutInterfaceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceStatus.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceStatus.setDescription("'active' for all active PATH messages.")
_RsvpResvTable_Object = MibTable
rsvpResvTable = _RsvpResvTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4)
)
if mibBuilder.loadTexts:
    rsvpResvTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTable.setDescription("Information describing the state information displayed by receivers in RESV messages.")
_RsvpResvEntry_Object = MibTableRow
rsvpResvEntry = _RsvpResvEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1)
)
rsvpResvEntry.setIndexNames(
    (0, "RSVP-MIB", "rsvpSessionNumber"),
    (0, "RSVP-MIB", "rsvpResvNumber"),
)
if mibBuilder.loadTexts:
    rsvpResvEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvEntry.setDescription("Information describing the state information displayed by a single receiver's RESV message concerning a single sender.")
_RsvpResvNumber_Type = SessionNumber
_RsvpResvNumber_Object = MibTableColumn
rsvpResvNumber = _RsvpResvNumber_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 1),
    _RsvpResvNumber_Type()
)
rsvpResvNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsvpResvNumber.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvNumber.setDescription("The number of this reservation request. This is for SNMP Indexing purposes only and has no relation to any protocol value.")
_RsvpResvType_Type = SessionType
_RsvpResvType_Object = MibTableColumn
rsvpResvType = _RsvpResvType_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 2),
    _RsvpResvType_Type()
)
rsvpResvType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvType.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvType.setDescription("The type of session (IP4, IP6, IP6 with flow information, etc).")


class _RsvpResvDestAddr_Type(OctetString):
    """Custom type rsvpResvDestAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpResvDestAddr_Type.__name__ = "OctetString"
_RsvpResvDestAddr_Object = MibTableColumn
rsvpResvDestAddr = _RsvpResvDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 3),
    _RsvpResvDestAddr_Type()
)
rsvpResvDestAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvDestAddr.setDescription("The destination address used by all senders in this session. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvSenderAddr_Type(OctetString):
    """Custom type rsvpResvSenderAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpResvSenderAddr_Type.__name__ = "OctetString"
_RsvpResvSenderAddr_Object = MibTableColumn
rsvpResvSenderAddr = _RsvpResvSenderAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 4),
    _RsvpResvSenderAddr_Type()
)
rsvpResvSenderAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvSenderAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvSenderAddr.setDescription("The source address of the sender selected by this reservation. The value of all zeroes indicates 'all senders'. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvDestAddrLength_Type(Integer32):
    """Custom type rsvpResvDestAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpResvDestAddrLength_Type.__name__ = "Integer32"
_RsvpResvDestAddrLength_Object = MibTableColumn
rsvpResvDestAddrLength = _RsvpResvDestAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 5),
    _RsvpResvDestAddrLength_Type()
)
rsvpResvDestAddrLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvDestAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvDestAddrLength.setDescription("The length of the destination address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvSenderAddrLength_Type(Integer32):
    """Custom type rsvpResvSenderAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpResvSenderAddrLength_Type.__name__ = "Integer32"
_RsvpResvSenderAddrLength_Object = MibTableColumn
rsvpResvSenderAddrLength = _RsvpResvSenderAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 6),
    _RsvpResvSenderAddrLength_Type()
)
rsvpResvSenderAddrLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvSenderAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvSenderAddrLength.setDescription("The length of the sender's address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpResvProtocol_Type = Protocol
_RsvpResvProtocol_Object = MibTableColumn
rsvpResvProtocol = _RsvpResvProtocol_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 7),
    _RsvpResvProtocol_Type()
)
rsvpResvProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvProtocol.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvProtocol.setDescription("The IP Protocol used by this session. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpResvDestPort_Type = Port
_RsvpResvDestPort_Object = MibTableColumn
rsvpResvDestPort = _RsvpResvDestPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 8),
    _RsvpResvDestPort_Type()
)
rsvpResvDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvDestPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvDestPort.setDescription("The UDP or TCP port number used as a destination port for all senders in this session. If the IP protocol in use, specified by rsvpResvProtocol, is 50 (ESP) or 51 (AH), this represents a virtual destination port number. A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpResvPort_Type = Port
_RsvpResvPort_Object = MibTableColumn
rsvpResvPort = _RsvpResvPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 9),
    _RsvpResvPort_Type()
)
rsvpResvPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvPort.setDescription("The UDP or TCP port number used as a source port for this sender in this session. If the IP protocol in use, specified by rsvpResvProtocol is 50 (ESP) or 51 (AH), this represents a generalized port identifier (GPI). A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvHopAddr_Type(OctetString):
    """Custom type rsvpResvHopAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpResvHopAddr_Type.__name__ = "OctetString"
_RsvpResvHopAddr_Object = MibTableColumn
rsvpResvHopAddr = _RsvpResvHopAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 10),
    _RsvpResvHopAddr_Type()
)
rsvpResvHopAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvHopAddr.setDescription("The address used by the next RSVP hop (which may be the ultimate receiver).")
_RsvpResvHopLih_Type = Integer32
_RsvpResvHopLih_Object = MibTableColumn
rsvpResvHopLih = _RsvpResvHopLih_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 11),
    _RsvpResvHopLih_Type()
)
rsvpResvHopLih.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvHopLih.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvHopLih.setDescription("The Logical Interface Handle received from the previous RSVP hop (which may be the ultimate receiver).")
_RsvpResvInterface_Type = InterfaceIndex
_RsvpResvInterface_Object = MibTableColumn
rsvpResvInterface = _RsvpResvInterface_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 12),
    _RsvpResvInterface_Type()
)
rsvpResvInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvInterface.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvInterface.setDescription("The ifIndex value of the interface on which this RESV message was most recently received.")
_RsvpResvService_Type = QosService
_RsvpResvService_Object = MibTableColumn
rsvpResvService = _RsvpResvService_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 13),
    _RsvpResvService_Type()
)
rsvpResvService.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvService.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvService.setDescription("The QoS Service classification requested by the receiver.")
_RsvpResvTSpecRate_Type = BitRate
_RsvpResvTSpecRate_Object = MibTableColumn
rsvpResvTSpecRate = _RsvpResvTSpecRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 14),
    _RsvpResvTSpecRate_Type()
)
rsvpResvTSpecRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvTSpecRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTSpecRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpResvTSpecRate.setDescription("The Average Bit Rate of the sender's data stream. Within a transmission burst, the arrival rate may be as fast as rsvpResvTSpecPeakRate (if supported by the service model); however, averaged across two or more burst intervals, the rate should not exceed rsvpResvTSpecRate. Note that this is a prediction, often based on the general capability of a type of codec or particular encoding; the measured average rate may be significantly lower.")
_RsvpResvTSpecPeakRate_Type = BitRate
_RsvpResvTSpecPeakRate_Object = MibTableColumn
rsvpResvTSpecPeakRate = _RsvpResvTSpecPeakRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 15),
    _RsvpResvTSpecPeakRate_Type()
)
rsvpResvTSpecPeakRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvTSpecPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTSpecPeakRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpResvTSpecPeakRate.setDescription("The Peak Bit Rate of the sender's data stream. Traffic arrival is not expected to exceed this rate at any time, apart from the effects of jitter in the network. If not specified in the TSpec, this returns zero or noSuchValue.")
_RsvpResvTSpecBurst_Type = BurstSize
_RsvpResvTSpecBurst_Object = MibTableColumn
rsvpResvTSpecBurst = _RsvpResvTSpecBurst_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 16),
    _RsvpResvTSpecBurst_Type()
)
rsvpResvTSpecBurst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvTSpecBurst.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTSpecBurst.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpResvTSpecBurst.setDescription("The size of the largest burst expected from the sender at a time. If this is less than the sender's advertised burst size, the receiver is asking the network to provide flow pacing beyond what would be provided under normal circumstances. Such pacing is at the network's option.")
_RsvpResvTSpecMinTU_Type = MessageSize
_RsvpResvTSpecMinTU_Object = MibTableColumn
rsvpResvTSpecMinTU = _RsvpResvTSpecMinTU_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 17),
    _RsvpResvTSpecMinTU_Type()
)
rsvpResvTSpecMinTU.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvTSpecMinTU.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTSpecMinTU.setDescription("The minimum message size for this flow. The policing algorithm will treat smaller messages as though they are this size.")
_RsvpResvTSpecMaxTU_Type = MessageSize
_RsvpResvTSpecMaxTU_Object = MibTableColumn
rsvpResvTSpecMaxTU = _RsvpResvTSpecMaxTU_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 18),
    _RsvpResvTSpecMaxTU_Type()
)
rsvpResvTSpecMaxTU.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvTSpecMaxTU.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTSpecMaxTU.setDescription("The maximum message size for this flow. The admission algorithm will reject TSpecs whose Maximum Transmission Unit, plus the interface headers, exceed the interface MTU.")
_RsvpResvRSpecRate_Type = BitRate
_RsvpResvRSpecRate_Object = MibTableColumn
rsvpResvRSpecRate = _RsvpResvRSpecRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 19),
    _RsvpResvRSpecRate_Type()
)
rsvpResvRSpecRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvRSpecRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvRSpecRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpResvRSpecRate.setDescription("If the requested service is Guaranteed, as specified by rsvpResvService, this is the clearing rate that is being requested. Otherwise, it is zero, or the agent may return noSuchValue.")
_RsvpResvRSpecSlack_Type = Integer32
_RsvpResvRSpecSlack_Object = MibTableColumn
rsvpResvRSpecSlack = _RsvpResvRSpecSlack_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 20),
    _RsvpResvRSpecSlack_Type()
)
rsvpResvRSpecSlack.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvRSpecSlack.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvRSpecSlack.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpResvRSpecSlack.setDescription("If the requested service is Guaranteed, as specified by rsvpResvService, this is the delay slack. Otherwise, it is zero, or the agent may return noSuchValue.")
_RsvpResvInterval_Type = RefreshInterval
_RsvpResvInterval_Object = MibTableColumn
rsvpResvInterval = _RsvpResvInterval_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 21),
    _RsvpResvInterval_Type()
)
rsvpResvInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvInterval.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvInterval.setDescription("The interval between refresh messages as advertised by the Next Hop.")


class _RsvpResvScope_Type(OctetString):
    """Custom type rsvpResvScope based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 65536),
    )


_RsvpResvScope_Type.__name__ = "OctetString"
_RsvpResvScope_Object = MibTableColumn
rsvpResvScope = _RsvpResvScope_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 22),
    _RsvpResvScope_Type()
)
rsvpResvScope.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvScope.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvScope.setDescription("The contents of the scope object, displayed as an uninterpreted string of octets, including the object header. In the absence of such an object, this should be of zero length. If the length is non-zero, this contains a series of IP4 or IP6 addresses.")
_RsvpResvShared_Type = TruthValue
_RsvpResvShared_Object = MibTableColumn
rsvpResvShared = _RsvpResvShared_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 23),
    _RsvpResvShared_Type()
)
rsvpResvShared.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvShared.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvShared.setDescription("If TRUE, a reservation shared among senders is requested. If FALSE, a reservation specific to this sender is requested.")
_RsvpResvExplicit_Type = TruthValue
_RsvpResvExplicit_Object = MibTableColumn
rsvpResvExplicit = _RsvpResvExplicit_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 24),
    _RsvpResvExplicit_Type()
)
rsvpResvExplicit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvExplicit.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvExplicit.setDescription("If TRUE, individual senders are listed using Filter Specifications. If FALSE, all senders are implicitly selected. The Scope Object will contain a list of senders that need to receive this reservation request for the purpose of routing the RESV message.")
_RsvpResvRSVPHop_Type = TruthValue
_RsvpResvRSVPHop_Object = MibTableColumn
rsvpResvRSVPHop = _RsvpResvRSVPHop_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 25),
    _RsvpResvRSVPHop_Type()
)
rsvpResvRSVPHop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvRSVPHop.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvRSVPHop.setDescription("If TRUE, the node believes that the previous IP hop is an RSVP hop. If FALSE, the node believes that the previous IP hop may not be an RSVP hop.")
_RsvpResvLastChange_Type = TimeStamp
_RsvpResvLastChange_Object = MibTableColumn
rsvpResvLastChange = _RsvpResvLastChange_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 26),
    _RsvpResvLastChange_Type()
)
rsvpResvLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvLastChange.setDescription("The time of the last change in this reservation request; This is either the first time it was received or the time of the most recent change in parameters.")


class _RsvpResvPolicy_Type(OctetString):
    """Custom type rsvpResvPolicy based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 65536),
    )


_RsvpResvPolicy_Type.__name__ = "OctetString"
_RsvpResvPolicy_Object = MibTableColumn
rsvpResvPolicy = _RsvpResvPolicy_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 27),
    _RsvpResvPolicy_Type()
)
rsvpResvPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvPolicy.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvPolicy.setDescription("The contents of the policy object, displayed as an uninterpreted string of octets, including the object header. In the absence of such an object, this should be of zero length.")
_RsvpResvStatus_Type = RowStatus
_RsvpResvStatus_Object = MibTableColumn
rsvpResvStatus = _RsvpResvStatus_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 28),
    _RsvpResvStatus_Type()
)
rsvpResvStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpResvStatus.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvStatus.setDescription("'active' for all active RESV messages. This object may be used to install static RESV information or delete RESV information.")


class _RsvpResvTTL_Type(Integer32):
    """Custom type rsvpResvTTL based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RsvpResvTTL_Type.__name__ = "Integer32"
_RsvpResvTTL_Object = MibTableColumn
rsvpResvTTL = _RsvpResvTTL_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 29),
    _RsvpResvTTL_Type()
)
rsvpResvTTL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvTTL.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvTTL.setDescription("The TTL value in the RSVP header that was last received.")


class _RsvpResvFlowId_Type(Integer32):
    """Custom type rsvpResvFlowId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_RsvpResvFlowId_Type.__name__ = "Integer32"
_RsvpResvFlowId_Object = MibTableColumn
rsvpResvFlowId = _RsvpResvFlowId_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 4, 1, 30),
    _RsvpResvFlowId_Type()
)
rsvpResvFlowId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFlowId.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFlowId.setDescription("The flow ID that this receiver is using, if this is an IPv6 session.")
_RsvpResvFwdTable_Object = MibTable
rsvpResvFwdTable = _RsvpResvFwdTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5)
)
if mibBuilder.loadTexts:
    rsvpResvFwdTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTable.setDescription("Information describing the state information displayed upstream in RESV messages.")
_RsvpResvFwdEntry_Object = MibTableRow
rsvpResvFwdEntry = _RsvpResvFwdEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1)
)
rsvpResvFwdEntry.setIndexNames(
    (0, "RSVP-MIB", "rsvpSessionNumber"),
    (0, "RSVP-MIB", "rsvpResvFwdNumber"),
)
if mibBuilder.loadTexts:
    rsvpResvFwdEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdEntry.setDescription("Information describing the state information displayed upstream in an RESV message concerning a single sender.")
_RsvpResvFwdNumber_Type = SessionNumber
_RsvpResvFwdNumber_Object = MibTableColumn
rsvpResvFwdNumber = _RsvpResvFwdNumber_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 1),
    _RsvpResvFwdNumber_Type()
)
rsvpResvFwdNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsvpResvFwdNumber.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdNumber.setDescription("The number of this reservation request. This is for SNMP Indexing purposes only and has no relation to any protocol value.")
_RsvpResvFwdType_Type = SessionType
_RsvpResvFwdType_Object = MibTableColumn
rsvpResvFwdType = _RsvpResvFwdType_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 2),
    _RsvpResvFwdType_Type()
)
rsvpResvFwdType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdType.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdType.setDescription("The type of session (IP4, IP6, IP6 with flow information, etc).")


class _RsvpResvFwdDestAddr_Type(OctetString):
    """Custom type rsvpResvFwdDestAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpResvFwdDestAddr_Type.__name__ = "OctetString"
_RsvpResvFwdDestAddr_Object = MibTableColumn
rsvpResvFwdDestAddr = _RsvpResvFwdDestAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 3),
    _RsvpResvFwdDestAddr_Type()
)
rsvpResvFwdDestAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdDestAddr.setDescription("The destination address used by all senders in this session. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvFwdSenderAddr_Type(OctetString):
    """Custom type rsvpResvFwdSenderAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpResvFwdSenderAddr_Type.__name__ = "OctetString"
_RsvpResvFwdSenderAddr_Object = MibTableColumn
rsvpResvFwdSenderAddr = _RsvpResvFwdSenderAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 4),
    _RsvpResvFwdSenderAddr_Type()
)
rsvpResvFwdSenderAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdSenderAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdSenderAddr.setDescription("The source address of the sender selected by this reservation. The value of all zeroes indicates 'all senders'. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvFwdDestAddrLength_Type(Integer32):
    """Custom type rsvpResvFwdDestAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpResvFwdDestAddrLength_Type.__name__ = "Integer32"
_RsvpResvFwdDestAddrLength_Object = MibTableColumn
rsvpResvFwdDestAddrLength = _RsvpResvFwdDestAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 5),
    _RsvpResvFwdDestAddrLength_Type()
)
rsvpResvFwdDestAddrLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdDestAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdDestAddrLength.setDescription("The length of the destination address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvFwdSenderAddrLength_Type(Integer32):
    """Custom type rsvpResvFwdSenderAddrLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_RsvpResvFwdSenderAddrLength_Type.__name__ = "Integer32"
_RsvpResvFwdSenderAddrLength_Object = MibTableColumn
rsvpResvFwdSenderAddrLength = _RsvpResvFwdSenderAddrLength_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 6),
    _RsvpResvFwdSenderAddrLength_Type()
)
rsvpResvFwdSenderAddrLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdSenderAddrLength.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdSenderAddrLength.setDescription("The length of the sender's address in bits. This is the CIDR Prefix Length, which for IP4 hosts and multicast addresses is 32 bits. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpResvFwdProtocol_Type = Protocol
_RsvpResvFwdProtocol_Object = MibTableColumn
rsvpResvFwdProtocol = _RsvpResvFwdProtocol_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 7),
    _RsvpResvFwdProtocol_Type()
)
rsvpResvFwdProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdProtocol.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdProtocol.setDescription("The IP Protocol used by a session. for secure sessions, this indicates IP Security. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpResvFwdDestPort_Type = Port
_RsvpResvFwdDestPort_Object = MibTableColumn
rsvpResvFwdDestPort = _RsvpResvFwdDestPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 8),
    _RsvpResvFwdDestPort_Type()
)
rsvpResvFwdDestPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdDestPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdDestPort.setDescription("The UDP or TCP port number used as a destination port for all senders in this session. If the IP protocol in use, specified by rsvpResvFwdProtocol, is 50 (ESP) or 51 (AH), this represents a virtual destination port number. A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpResvFwdPort_Type = Port
_RsvpResvFwdPort_Object = MibTableColumn
rsvpResvFwdPort = _RsvpResvFwdPort_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 9),
    _RsvpResvFwdPort_Type()
)
rsvpResvFwdPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdPort.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdPort.setDescription("The UDP or TCP port number used as a source port for this sender in this session. If the IP protocol in use, specified by rsvpResvFwdProtocol is 50 (ESP) or 51 (AH), this represents a generalized port identifier (GPI). A value of zero indicates that the IP protocol in use does not have ports. This object may not be changed when the value of the RowStatus object is 'active'.")


class _RsvpResvFwdHopAddr_Type(OctetString):
    """Custom type rsvpResvFwdHopAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpResvFwdHopAddr_Type.__name__ = "OctetString"
_RsvpResvFwdHopAddr_Object = MibTableColumn
rsvpResvFwdHopAddr = _RsvpResvFwdHopAddr_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 10),
    _RsvpResvFwdHopAddr_Type()
)
rsvpResvFwdHopAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdHopAddr.setDescription("The address of the (previous) RSVP that will receive this message.")
_RsvpResvFwdHopLih_Type = Integer32
_RsvpResvFwdHopLih_Object = MibTableColumn
rsvpResvFwdHopLih = _RsvpResvFwdHopLih_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 11),
    _RsvpResvFwdHopLih_Type()
)
rsvpResvFwdHopLih.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdHopLih.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdHopLih.setDescription("The Logical Interface Handle sent to the (previous) RSVP that will receive this message.")
_RsvpResvFwdInterface_Type = InterfaceIndex
_RsvpResvFwdInterface_Object = MibTableColumn
rsvpResvFwdInterface = _RsvpResvFwdInterface_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 12),
    _RsvpResvFwdInterface_Type()
)
rsvpResvFwdInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdInterface.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdInterface.setDescription("The ifIndex value of the interface on which this RESV message was most recently sent.")
_RsvpResvFwdService_Type = QosService
_RsvpResvFwdService_Object = MibTableColumn
rsvpResvFwdService = _RsvpResvFwdService_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 13),
    _RsvpResvFwdService_Type()
)
rsvpResvFwdService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdService.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdService.setDescription("The QoS Service classification requested.")
_RsvpResvFwdTSpecRate_Type = BitRate
_RsvpResvFwdTSpecRate_Object = MibTableColumn
rsvpResvFwdTSpecRate = _RsvpResvFwdTSpecRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 14),
    _RsvpResvFwdTSpecRate_Type()
)
rsvpResvFwdTSpecRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecRate.setDescription("The Average Bit Rate of the sender's data stream. Within a transmission burst, the arrival rate may be as fast as rsvpResvFwdTSpecPeakRate (if supported by the service model); however, averaged across two or more burst intervals, the rate should not exceed rsvpResvFwdTSpecRate. Note that this is a prediction, often based on the general capability of a type of codec or particular encoding; the measured average rate may be significantly lower.")
_RsvpResvFwdTSpecPeakRate_Type = BitRate
_RsvpResvFwdTSpecPeakRate_Object = MibTableColumn
rsvpResvFwdTSpecPeakRate = _RsvpResvFwdTSpecPeakRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 15),
    _RsvpResvFwdTSpecPeakRate_Type()
)
rsvpResvFwdTSpecPeakRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecPeakRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecPeakRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecPeakRate.setDescription("The Peak Bit Rate of the sender's data stream Traffic arrival is not expected to exceed this rate at any time, apart from the effects of jitter in the network. If not specified in the TSpec, this returns zero or noSuchValue.")
_RsvpResvFwdTSpecBurst_Type = BurstSize
_RsvpResvFwdTSpecBurst_Object = MibTableColumn
rsvpResvFwdTSpecBurst = _RsvpResvFwdTSpecBurst_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 16),
    _RsvpResvFwdTSpecBurst_Type()
)
rsvpResvFwdTSpecBurst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecBurst.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecBurst.setUnits("bytes")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecBurst.setDescription("The size of the largest burst expected from the sender at a time. If this is less than the sender's advertised burst size, the receiver is asking the network to provide flow pacing beyond what would be provided under normal circumstances. Such pacing is at the network's option.")
_RsvpResvFwdTSpecMinTU_Type = MessageSize
_RsvpResvFwdTSpecMinTU_Object = MibTableColumn
rsvpResvFwdTSpecMinTU = _RsvpResvFwdTSpecMinTU_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 17),
    _RsvpResvFwdTSpecMinTU_Type()
)
rsvpResvFwdTSpecMinTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecMinTU.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecMinTU.setDescription("The minimum message size for this flow. The policing algorithm will treat smaller messages as though they are this size.")
_RsvpResvFwdTSpecMaxTU_Type = MessageSize
_RsvpResvFwdTSpecMaxTU_Object = MibTableColumn
rsvpResvFwdTSpecMaxTU = _RsvpResvFwdTSpecMaxTU_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 18),
    _RsvpResvFwdTSpecMaxTU_Type()
)
rsvpResvFwdTSpecMaxTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecMaxTU.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTSpecMaxTU.setDescription("The maximum message size for this flow. The admission algorithm will reject TSpecs whose Maximum Transmission Unit, plus the interface headers, exceed the interface MTU.")
_RsvpResvFwdRSpecRate_Type = BitRate
_RsvpResvFwdRSpecRate_Object = MibTableColumn
rsvpResvFwdRSpecRate = _RsvpResvFwdRSpecRate_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 19),
    _RsvpResvFwdRSpecRate_Type()
)
rsvpResvFwdRSpecRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdRSpecRate.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdRSpecRate.setUnits("bytes per second")
if mibBuilder.loadTexts:
    rsvpResvFwdRSpecRate.setDescription("If the requested service is Guaranteed, as specified by rsvpResvService, this is the clearing rate that is being requested. Otherwise, it is zero, or the agent may return noSuchValue.")
_RsvpResvFwdRSpecSlack_Type = Integer32
_RsvpResvFwdRSpecSlack_Object = MibTableColumn
rsvpResvFwdRSpecSlack = _RsvpResvFwdRSpecSlack_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 20),
    _RsvpResvFwdRSpecSlack_Type()
)
rsvpResvFwdRSpecSlack.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdRSpecSlack.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdRSpecSlack.setUnits("microseconds")
if mibBuilder.loadTexts:
    rsvpResvFwdRSpecSlack.setDescription("If the requested service is Guaranteed, as specified by rsvpResvService, this is the delay slack. Otherwise, it is zero, or the agent may return noSuchValue.")
_RsvpResvFwdInterval_Type = RefreshInterval
_RsvpResvFwdInterval_Object = MibTableColumn
rsvpResvFwdInterval = _RsvpResvFwdInterval_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 21),
    _RsvpResvFwdInterval_Type()
)
rsvpResvFwdInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdInterval.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdInterval.setDescription("The interval between refresh messages advertised to the Previous Hop.")


class _RsvpResvFwdScope_Type(OctetString):
    """Custom type rsvpResvFwdScope based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 65536),
    )


_RsvpResvFwdScope_Type.__name__ = "OctetString"
_RsvpResvFwdScope_Object = MibTableColumn
rsvpResvFwdScope = _RsvpResvFwdScope_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 22),
    _RsvpResvFwdScope_Type()
)
rsvpResvFwdScope.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdScope.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdScope.setDescription("The contents of the scope object, displayed as an uninterpreted string of octets, including the object header. In the absence of such an object, this should be of zero length.")
_RsvpResvFwdShared_Type = TruthValue
_RsvpResvFwdShared_Object = MibTableColumn
rsvpResvFwdShared = _RsvpResvFwdShared_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 23),
    _RsvpResvFwdShared_Type()
)
rsvpResvFwdShared.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdShared.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdShared.setDescription("If TRUE, a reservation shared among senders is requested. If FALSE, a reservation specific to this sender is requested.")
_RsvpResvFwdExplicit_Type = TruthValue
_RsvpResvFwdExplicit_Object = MibTableColumn
rsvpResvFwdExplicit = _RsvpResvFwdExplicit_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 24),
    _RsvpResvFwdExplicit_Type()
)
rsvpResvFwdExplicit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdExplicit.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdExplicit.setDescription("If TRUE, individual senders are listed using Filter Specifications. If FALSE, all senders are implicitly selected. The Scope Object will contain a list of senders that need to receive this reservation request for the purpose of routing the RESV message.")
_RsvpResvFwdRSVPHop_Type = TruthValue
_RsvpResvFwdRSVPHop_Object = MibTableColumn
rsvpResvFwdRSVPHop = _RsvpResvFwdRSVPHop_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 25),
    _RsvpResvFwdRSVPHop_Type()
)
rsvpResvFwdRSVPHop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdRSVPHop.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdRSVPHop.setDescription("If TRUE, the node believes that the next IP hop is an RSVP hop. If FALSE, the node believes that the next IP hop may not be an RSVP hop.")
_RsvpResvFwdLastChange_Type = TimeStamp
_RsvpResvFwdLastChange_Object = MibTableColumn
rsvpResvFwdLastChange = _RsvpResvFwdLastChange_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 26),
    _RsvpResvFwdLastChange_Type()
)
rsvpResvFwdLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdLastChange.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdLastChange.setDescription("The time of the last change in this request; This is either the first time it was sent or the time of the most recent change in parameters.")


class _RsvpResvFwdPolicy_Type(OctetString):
    """Custom type rsvpResvFwdPolicy based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 65536),
    )


_RsvpResvFwdPolicy_Type.__name__ = "OctetString"
_RsvpResvFwdPolicy_Object = MibTableColumn
rsvpResvFwdPolicy = _RsvpResvFwdPolicy_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 27),
    _RsvpResvFwdPolicy_Type()
)
rsvpResvFwdPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdPolicy.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdPolicy.setDescription("The contents of the policy object, displayed as an uninterpreted string of octets, including the object header. In the absence of such an object, this should be of zero length.")
_RsvpResvFwdStatus_Type = RowStatus
_RsvpResvFwdStatus_Object = MibTableColumn
rsvpResvFwdStatus = _RsvpResvFwdStatus_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 28),
    _RsvpResvFwdStatus_Type()
)
rsvpResvFwdStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rsvpResvFwdStatus.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdStatus.setDescription("'active' for all active RESV messages. This object may be used to delete RESV information.")


class _RsvpResvFwdTTL_Type(Integer32):
    """Custom type rsvpResvFwdTTL based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RsvpResvFwdTTL_Type.__name__ = "Integer32"
_RsvpResvFwdTTL_Object = MibTableColumn
rsvpResvFwdTTL = _RsvpResvFwdTTL_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 29),
    _RsvpResvFwdTTL_Type()
)
rsvpResvFwdTTL.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdTTL.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdTTL.setDescription("The TTL value in the RSVP header that was last received.")


class _RsvpResvFwdFlowId_Type(Integer32):
    """Custom type rsvpResvFwdFlowId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_RsvpResvFwdFlowId_Type.__name__ = "Integer32"
_RsvpResvFwdFlowId_Object = MibTableColumn
rsvpResvFwdFlowId = _RsvpResvFwdFlowId_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 5, 1, 30),
    _RsvpResvFwdFlowId_Type()
)
rsvpResvFwdFlowId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpResvFwdFlowId.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdFlowId.setDescription("The flow ID that this receiver is using, if this is an IPv6 session.")
_RsvpIfTable_Object = MibTable
rsvpIfTable = _RsvpIfTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6)
)
if mibBuilder.loadTexts:
    rsvpIfTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfTable.setDescription("The RSVP-specific attributes of the system's interfaces.")
_RsvpIfEntry_Object = MibTableRow
rsvpIfEntry = _RsvpIfEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1)
)
rsvpIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    rsvpIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfEntry.setDescription("The RSVP-specific attributes of the a given interface.")
_RsvpIfUdpNbrs_Type = Gauge32
_RsvpIfUdpNbrs_Object = MibTableColumn
rsvpIfUdpNbrs = _RsvpIfUdpNbrs_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 1),
    _RsvpIfUdpNbrs_Type()
)
rsvpIfUdpNbrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpIfUdpNbrs.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfUdpNbrs.setDescription("The number of neighbors perceived to be using only the RSVP UDP Encapsulation.")
_RsvpIfIpNbrs_Type = Gauge32
_RsvpIfIpNbrs_Object = MibTableColumn
rsvpIfIpNbrs = _RsvpIfIpNbrs_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 2),
    _RsvpIfIpNbrs_Type()
)
rsvpIfIpNbrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpIfIpNbrs.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfIpNbrs.setDescription("The number of neighbors perceived to be using only the RSVP IP Encapsulation.")
_RsvpIfNbrs_Type = Gauge32
_RsvpIfNbrs_Object = MibTableColumn
rsvpIfNbrs = _RsvpIfNbrs_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 3),
    _RsvpIfNbrs_Type()
)
rsvpIfNbrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpIfNbrs.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfNbrs.setDescription("The number of neighbors currently perceived; this will exceed rsvpIfIpNbrs + rsvpIfUdpNbrs by the number of neighbors using both encapsulations.")


class _RsvpIfRefreshBlockadeMultiple_Type(Integer32):
    """Custom type rsvpIfRefreshBlockadeMultiple based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_RsvpIfRefreshBlockadeMultiple_Type.__name__ = "Integer32"
_RsvpIfRefreshBlockadeMultiple_Object = MibTableColumn
rsvpIfRefreshBlockadeMultiple = _RsvpIfRefreshBlockadeMultiple_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 4),
    _RsvpIfRefreshBlockadeMultiple_Type()
)
rsvpIfRefreshBlockadeMultiple.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfRefreshBlockadeMultiple.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfRefreshBlockadeMultiple.setDescription("The value of the RSVP value 'Kb', Which is the minimum number of refresh intervals that blockade state will last once entered.")


class _RsvpIfRefreshMultiple_Type(Integer32):
    """Custom type rsvpIfRefreshMultiple based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65536),
    )


_RsvpIfRefreshMultiple_Type.__name__ = "Integer32"
_RsvpIfRefreshMultiple_Object = MibTableColumn
rsvpIfRefreshMultiple = _RsvpIfRefreshMultiple_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 5),
    _RsvpIfRefreshMultiple_Type()
)
rsvpIfRefreshMultiple.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfRefreshMultiple.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfRefreshMultiple.setDescription("The value of the RSVP value 'K', which is the number of refresh intervals which must elapse (minimum) before a PATH or RESV message which is not being refreshed will be aged out.")


class _RsvpIfTTL_Type(Integer32):
    """Custom type rsvpIfTTL based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_RsvpIfTTL_Type.__name__ = "Integer32"
_RsvpIfTTL_Object = MibTableColumn
rsvpIfTTL = _RsvpIfTTL_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 6),
    _RsvpIfTTL_Type()
)
rsvpIfTTL.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfTTL.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfTTL.setDescription("The value of SEND_TTL used on this interface for messages this node originates. If set to zero, the node determines the TTL via other means.")


class _RsvpIfRefreshInterval_Type(TimeInterval):
    """Custom type rsvpIfRefreshInterval based on TimeInterval"""
    defaultValue = 3000


_RsvpIfRefreshInterval_Type.__name__ = "TimeInterval"
_RsvpIfRefreshInterval_Object = MibTableColumn
rsvpIfRefreshInterval = _RsvpIfRefreshInterval_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 7),
    _RsvpIfRefreshInterval_Type()
)
rsvpIfRefreshInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfRefreshInterval.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfRefreshInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    rsvpIfRefreshInterval.setDescription("The value of the RSVP value 'R', which is the minimum period between refresh transmissions of a given PATH or RESV message on an interface.")


class _RsvpIfRouteDelay_Type(TimeInterval):
    """Custom type rsvpIfRouteDelay based on TimeInterval"""
    defaultValue = 200


_RsvpIfRouteDelay_Type.__name__ = "TimeInterval"
_RsvpIfRouteDelay_Object = MibTableColumn
rsvpIfRouteDelay = _RsvpIfRouteDelay_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 8),
    _RsvpIfRouteDelay_Type()
)
rsvpIfRouteDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfRouteDelay.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfRouteDelay.setUnits("hundredths of a second")
if mibBuilder.loadTexts:
    rsvpIfRouteDelay.setDescription("The approximate period from the time a route is changed to the time a resulting message appears on the interface.")
_RsvpIfEnabled_Type = TruthValue
_RsvpIfEnabled_Object = MibTableColumn
rsvpIfEnabled = _RsvpIfEnabled_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 9),
    _RsvpIfEnabled_Type()
)
rsvpIfEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfEnabled.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfEnabled.setDescription("If TRUE, RSVP is enabled on this Interface. If FALSE, RSVP is not enabled on this interface.")
_RsvpIfUdpRequired_Type = TruthValue
_RsvpIfUdpRequired_Object = MibTableColumn
rsvpIfUdpRequired = _RsvpIfUdpRequired_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 10),
    _RsvpIfUdpRequired_Type()
)
rsvpIfUdpRequired.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfUdpRequired.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfUdpRequired.setDescription("If TRUE, manual configuration forces the use of UDP encapsulation on the interface. If FALSE, UDP encapsulation is only used if rsvpIfUdpNbrs is not zero.")
_RsvpIfStatus_Type = RowStatus
_RsvpIfStatus_Object = MibTableColumn
rsvpIfStatus = _RsvpIfStatus_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 6, 1, 11),
    _RsvpIfStatus_Type()
)
rsvpIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfStatus.setDescription("'active' on interfaces that are configured for RSVP.")
_RsvpNbrTable_Object = MibTable
rsvpNbrTable = _RsvpNbrTable_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 7)
)
if mibBuilder.loadTexts:
    rsvpNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    rsvpNbrTable.setDescription("Information describing the Neighbors of an RSVP system.")
_RsvpNbrEntry_Object = MibTableRow
rsvpNbrEntry = _RsvpNbrEntry_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 7, 1)
)
rsvpNbrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "RSVP-MIB", "rsvpNbrAddress"),
)
if mibBuilder.loadTexts:
    rsvpNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    rsvpNbrEntry.setDescription("Information describing a single RSVP Neighbor.")


class _RsvpNbrAddress_Type(OctetString):
    """Custom type rsvpNbrAddress based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_RsvpNbrAddress_Type.__name__ = "OctetString"
_RsvpNbrAddress_Object = MibTableColumn
rsvpNbrAddress = _RsvpNbrAddress_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 7, 1, 1),
    _RsvpNbrAddress_Type()
)
rsvpNbrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    rsvpNbrAddress.setStatus("current")
if mibBuilder.loadTexts:
    rsvpNbrAddress.setDescription("The IP4 or IP6 Address used by this neighbor. This object may not be changed when the value of the RowStatus object is 'active'.")
_RsvpNbrProtocol_Type = RsvpEncapsulation
_RsvpNbrProtocol_Object = MibTableColumn
rsvpNbrProtocol = _RsvpNbrProtocol_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 7, 1, 2),
    _RsvpNbrProtocol_Type()
)
rsvpNbrProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpNbrProtocol.setStatus("current")
if mibBuilder.loadTexts:
    rsvpNbrProtocol.setDescription("The encapsulation being used by this neighbor.")
_RsvpNbrStatus_Type = RowStatus
_RsvpNbrStatus_Object = MibTableColumn
rsvpNbrStatus = _RsvpNbrStatus_Object(
    (1, 3, 6, 1, 2, 1, 51, 1, 7, 1, 3),
    _RsvpNbrStatus_Type()
)
rsvpNbrStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    rsvpNbrStatus.setStatus("current")
if mibBuilder.loadTexts:
    rsvpNbrStatus.setDescription("'active' for all neighbors. This object may be used to configure neighbors. In the presence of configured neighbors, the implementation may (but is not required to) limit the set of valid neighbors to those configured.")
_RsvpGenObjects_ObjectIdentity = ObjectIdentity
rsvpGenObjects = _RsvpGenObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 2)
)
_RsvpBadPackets_Type = Gauge32
_RsvpBadPackets_Object = MibScalar
rsvpBadPackets = _RsvpBadPackets_Object(
    (1, 3, 6, 1, 2, 1, 51, 2, 1),
    _RsvpBadPackets_Type()
)
rsvpBadPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    rsvpBadPackets.setStatus("current")
if mibBuilder.loadTexts:
    rsvpBadPackets.setDescription("This object keeps a count of the number of bad RSVP packets received.")
_RsvpSenderNewIndex_Type = TestAndIncr
_RsvpSenderNewIndex_Object = MibScalar
rsvpSenderNewIndex = _RsvpSenderNewIndex_Object(
    (1, 3, 6, 1, 2, 1, 51, 2, 2),
    _RsvpSenderNewIndex_Type()
)
rsvpSenderNewIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rsvpSenderNewIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderNewIndex.setDescription("This object is used to assign values to rsvpSenderNumber as described in 'Textual Conventions for SNMPv2'. The network manager reads the object, and then writes the value back in the SET that creates a new instance of rsvpSenderEntry. If the SET fails with the code 'inconsistentValue', then the process must be repeated; If the SET succeeds, then the object is incremented, and the new instance is created according to the manager's directions.")
_RsvpResvNewIndex_Type = TestAndIncr
_RsvpResvNewIndex_Object = MibScalar
rsvpResvNewIndex = _RsvpResvNewIndex_Object(
    (1, 3, 6, 1, 2, 1, 51, 2, 3),
    _RsvpResvNewIndex_Type()
)
rsvpResvNewIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rsvpResvNewIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvNewIndex.setDescription("This object is used to assign values to rsvpResvNumber as described in 'Textual Conventions for SNMPv2'. The network manager reads the object, and then writes the value back in the SET that creates a new instance of rsvpResvEntry. If the SET fails with the code 'inconsistentValue', then the process must be repeated; If the SET succeeds, then the object is incremented, and the new instance is created according to the manager's directions.")
_RsvpResvFwdNewIndex_Type = TestAndIncr
_RsvpResvFwdNewIndex_Object = MibScalar
rsvpResvFwdNewIndex = _RsvpResvFwdNewIndex_Object(
    (1, 3, 6, 1, 2, 1, 51, 2, 4),
    _RsvpResvFwdNewIndex_Type()
)
rsvpResvFwdNewIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rsvpResvFwdNewIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdNewIndex.setDescription("This object is used to assign values to rsvpResvFwdNumber as described in 'Textual Conventions for SNMPv2'. The network manager reads the object, and then writes the value back in the SET that creates a new instance of rsvpResvFwdEntry. If the SET fails with the code 'inconsistentValue', then the process must be repeated; If the SET succeeds, then the object is incremented, and the new instance is created according to the manager's directions.")
_RsvpSessionNewIndex_Type = TestAndIncr
_RsvpSessionNewIndex_Object = MibScalar
rsvpSessionNewIndex = _RsvpSessionNewIndex_Object(
    (1, 3, 6, 1, 2, 1, 51, 2, 5),
    _RsvpSessionNewIndex_Type()
)
rsvpSessionNewIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    rsvpSessionNewIndex.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionNewIndex.setDescription("This object is used to assign values to rsvpSessionNumber as described in 'Textual Conventions for SNMPv2'. The network manager reads the object, and then writes the value back in the SET that creates a new instance of rsvpSessionEntry. If the SET fails with the code 'inconsistentValue', then the process must be repeated; If the SET succeeds, then the object is incremented, and the new instance is created according to the manager's directions.")
_RsvpNotificationsPrefix_ObjectIdentity = ObjectIdentity
rsvpNotificationsPrefix = _RsvpNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 3)
)
_RsvpNotifications_ObjectIdentity = ObjectIdentity
rsvpNotifications = _RsvpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 3, 0)
)
_RsvpConformance_ObjectIdentity = ObjectIdentity
rsvpConformance = _RsvpConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 4)
)
_RsvpGroups_ObjectIdentity = ObjectIdentity
rsvpGroups = _RsvpGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 4, 1)
)
_RsvpCompliances_ObjectIdentity = ObjectIdentity
rsvpCompliances = _RsvpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 51, 4, 2)
)

# Managed Objects groups

rsvpSessionGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 1)
)
rsvpSessionGroup.setObjects(
      *(("RSVP-MIB", "rsvpSessionType"),
        ("RSVP-MIB", "rsvpSessionDestAddr"),
        ("RSVP-MIB", "rsvpSessionDestAddrLength"),
        ("RSVP-MIB", "rsvpSessionProtocol"),
        ("RSVP-MIB", "rsvpSessionPort"),
        ("RSVP-MIB", "rsvpSessionSenders"),
        ("RSVP-MIB", "rsvpSessionReceivers"),
        ("RSVP-MIB", "rsvpSessionRequests"),
        ("RSVP-MIB", "rsvpSessionNewIndex"))
)
if mibBuilder.loadTexts:
    rsvpSessionGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSessionGroup.setDescription("These objects are required for RSVP Systems.")

rsvpSenderGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 2)
)
rsvpSenderGroup.setObjects(
      *(("RSVP-MIB", "rsvpSenderType"),
        ("RSVP-MIB", "rsvpSenderDestAddr"),
        ("RSVP-MIB", "rsvpSenderAddr"),
        ("RSVP-MIB", "rsvpSenderDestAddrLength"),
        ("RSVP-MIB", "rsvpSenderAddrLength"),
        ("RSVP-MIB", "rsvpSenderProtocol"),
        ("RSVP-MIB", "rsvpSenderDestPort"),
        ("RSVP-MIB", "rsvpSenderPort"),
        ("RSVP-MIB", "rsvpSenderFlowId"),
        ("RSVP-MIB", "rsvpSenderTTL"),
        ("RSVP-MIB", "rsvpSenderHopAddr"),
        ("RSVP-MIB", "rsvpSenderHopLih"),
        ("RSVP-MIB", "rsvpSenderInterface"),
        ("RSVP-MIB", "rsvpSenderTSpecRate"),
        ("RSVP-MIB", "rsvpSenderTSpecPeakRate"),
        ("RSVP-MIB", "rsvpSenderTSpecBurst"),
        ("RSVP-MIB", "rsvpSenderTSpecMinTU"),
        ("RSVP-MIB", "rsvpSenderTSpecMaxTU"),
        ("RSVP-MIB", "rsvpSenderInterval"),
        ("RSVP-MIB", "rsvpSenderLastChange"),
        ("RSVP-MIB", "rsvpSenderStatus"),
        ("RSVP-MIB", "rsvpSenderRSVPHop"),
        ("RSVP-MIB", "rsvpSenderPolicy"),
        ("RSVP-MIB", "rsvpSenderAdspecBreak"),
        ("RSVP-MIB", "rsvpSenderAdspecHopCount"),
        ("RSVP-MIB", "rsvpSenderAdspecPathBw"),
        ("RSVP-MIB", "rsvpSenderAdspecMinLatency"),
        ("RSVP-MIB", "rsvpSenderAdspecMtu"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedSvc"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedBreak"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedCtot"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedDtot"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedCsum"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedDsum"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedHopCount"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedPathBw"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedMinLatency"),
        ("RSVP-MIB", "rsvpSenderAdspecGuaranteedMtu"),
        ("RSVP-MIB", "rsvpSenderAdspecCtrlLoadSvc"),
        ("RSVP-MIB", "rsvpSenderAdspecCtrlLoadBreak"),
        ("RSVP-MIB", "rsvpSenderAdspecCtrlLoadHopCount"),
        ("RSVP-MIB", "rsvpSenderAdspecCtrlLoadPathBw"),
        ("RSVP-MIB", "rsvpSenderAdspecCtrlLoadMinLatency"),
        ("RSVP-MIB", "rsvpSenderAdspecCtrlLoadMtu"),
        ("RSVP-MIB", "rsvpSenderNewIndex"))
)
if mibBuilder.loadTexts:
    rsvpSenderGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderGroup.setDescription("These objects are required for RSVP Systems.")

rsvpResvGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 3)
)
rsvpResvGroup.setObjects(
      *(("RSVP-MIB", "rsvpResvType"),
        ("RSVP-MIB", "rsvpResvDestAddr"),
        ("RSVP-MIB", "rsvpResvSenderAddr"),
        ("RSVP-MIB", "rsvpResvDestAddrLength"),
        ("RSVP-MIB", "rsvpResvSenderAddrLength"),
        ("RSVP-MIB", "rsvpResvProtocol"),
        ("RSVP-MIB", "rsvpResvDestPort"),
        ("RSVP-MIB", "rsvpResvPort"),
        ("RSVP-MIB", "rsvpResvHopAddr"),
        ("RSVP-MIB", "rsvpResvHopLih"),
        ("RSVP-MIB", "rsvpResvInterface"),
        ("RSVP-MIB", "rsvpResvService"),
        ("RSVP-MIB", "rsvpResvTSpecRate"),
        ("RSVP-MIB", "rsvpResvTSpecBurst"),
        ("RSVP-MIB", "rsvpResvTSpecPeakRate"),
        ("RSVP-MIB", "rsvpResvTSpecMinTU"),
        ("RSVP-MIB", "rsvpResvTSpecMaxTU"),
        ("RSVP-MIB", "rsvpResvRSpecRate"),
        ("RSVP-MIB", "rsvpResvRSpecSlack"),
        ("RSVP-MIB", "rsvpResvInterval"),
        ("RSVP-MIB", "rsvpResvScope"),
        ("RSVP-MIB", "rsvpResvShared"),
        ("RSVP-MIB", "rsvpResvExplicit"),
        ("RSVP-MIB", "rsvpResvRSVPHop"),
        ("RSVP-MIB", "rsvpResvLastChange"),
        ("RSVP-MIB", "rsvpResvPolicy"),
        ("RSVP-MIB", "rsvpResvStatus"),
        ("RSVP-MIB", "rsvpResvNewIndex"),
        ("RSVP-MIB", "rsvpResvTTL"),
        ("RSVP-MIB", "rsvpResvFlowId"))
)
if mibBuilder.loadTexts:
    rsvpResvGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvGroup.setDescription("These objects are required for RSVP Systems.")

rsvpResvFwdGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 4)
)
rsvpResvFwdGroup.setObjects(
      *(("RSVP-MIB", "rsvpResvFwdType"),
        ("RSVP-MIB", "rsvpResvFwdDestAddr"),
        ("RSVP-MIB", "rsvpResvFwdSenderAddr"),
        ("RSVP-MIB", "rsvpResvFwdDestAddrLength"),
        ("RSVP-MIB", "rsvpResvFwdSenderAddrLength"),
        ("RSVP-MIB", "rsvpResvFwdProtocol"),
        ("RSVP-MIB", "rsvpResvFwdDestPort"),
        ("RSVP-MIB", "rsvpResvFwdPort"),
        ("RSVP-MIB", "rsvpResvFwdHopAddr"),
        ("RSVP-MIB", "rsvpResvFwdHopLih"),
        ("RSVP-MIB", "rsvpResvFwdInterface"),
        ("RSVP-MIB", "rsvpResvFwdNewIndex"),
        ("RSVP-MIB", "rsvpResvFwdService"),
        ("RSVP-MIB", "rsvpResvFwdTSpecPeakRate"),
        ("RSVP-MIB", "rsvpResvFwdTSpecMinTU"),
        ("RSVP-MIB", "rsvpResvFwdTSpecMaxTU"),
        ("RSVP-MIB", "rsvpResvFwdTSpecRate"),
        ("RSVP-MIB", "rsvpResvFwdTSpecBurst"),
        ("RSVP-MIB", "rsvpResvFwdRSpecRate"),
        ("RSVP-MIB", "rsvpResvFwdRSpecSlack"),
        ("RSVP-MIB", "rsvpResvFwdInterval"),
        ("RSVP-MIB", "rsvpResvFwdScope"),
        ("RSVP-MIB", "rsvpResvFwdShared"),
        ("RSVP-MIB", "rsvpResvFwdExplicit"),
        ("RSVP-MIB", "rsvpResvFwdRSVPHop"),
        ("RSVP-MIB", "rsvpResvFwdLastChange"),
        ("RSVP-MIB", "rsvpResvFwdPolicy"),
        ("RSVP-MIB", "rsvpResvFwdStatus"),
        ("RSVP-MIB", "rsvpResvFwdTTL"),
        ("RSVP-MIB", "rsvpResvFwdFlowId"))
)
if mibBuilder.loadTexts:
    rsvpResvFwdGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpResvFwdGroup.setDescription("These objects are optional, used for some RSVP Systems.")

rsvpIfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 5)
)
rsvpIfGroup.setObjects(
      *(("RSVP-MIB", "rsvpIfUdpNbrs"),
        ("RSVP-MIB", "rsvpIfIpNbrs"),
        ("RSVP-MIB", "rsvpIfNbrs"),
        ("RSVP-MIB", "rsvpIfEnabled"),
        ("RSVP-MIB", "rsvpIfUdpRequired"),
        ("RSVP-MIB", "rsvpIfRefreshBlockadeMultiple"),
        ("RSVP-MIB", "rsvpIfRefreshMultiple"),
        ("RSVP-MIB", "rsvpIfRefreshInterval"),
        ("RSVP-MIB", "rsvpIfTTL"),
        ("RSVP-MIB", "rsvpIfRouteDelay"),
        ("RSVP-MIB", "rsvpIfStatus"))
)
if mibBuilder.loadTexts:
    rsvpIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpIfGroup.setDescription("These objects are required for RSVP Systems.")

rsvpNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 6)
)
rsvpNbrGroup.setObjects(
      *(("RSVP-MIB", "rsvpNbrProtocol"),
        ("RSVP-MIB", "rsvpNbrStatus"))
)
if mibBuilder.loadTexts:
    rsvpNbrGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpNbrGroup.setDescription("These objects are required for RSVP Systems.")

rsvpGenObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 7)
)
rsvpGenObjectsGroup.setObjects(
    ("RSVP-MIB", "rsvpBadPackets")
)
if mibBuilder.loadTexts:
    rsvpGenObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpGenObjectsGroup.setDescription("This objects are required for RSVP Systems.")

rsvpSenderOutInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 8)
)
rsvpSenderOutInterfaceGroup.setObjects(
    ("RSVP-MIB", "rsvpSenderOutInterfaceStatus")
)
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    rsvpSenderOutInterfaceGroup.setDescription("These objects are required for RSVP Systems.")


# Notification objects

newFlow = NotificationType(
    (1, 3, 6, 1, 2, 1, 51, 3, 0, 1)
)
newFlow.setObjects(
      *(("INTEGRATED-SERVICES-MIB", "intSrvFlowStatus"),
        ("RSVP-MIB", "rsvpSessionDestAddr"),
        ("RSVP-MIB", "rsvpResvFwdStatus"),
        ("RSVP-MIB", "rsvpResvStatus"),
        ("RSVP-MIB", "rsvpSenderStatus"))
)
if mibBuilder.loadTexts:
    newFlow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    newFlow.setDescription("The newFlow trap indicates that the originating system has installed a new flow in its classifier, or (when reservation authorization is in view) is prepared to install such a flow in the classifier and is requesting authorization. The objects included with the Notification may be used to read further information using the Integrated Services and RSVP MIBs. Authorization or non- authorization may be enacted by a write to the variable intSrvFlowStatus.")

lostFlow = NotificationType(
    (1, 3, 6, 1, 2, 1, 51, 3, 0, 2)
)
lostFlow.setObjects(
      *(("INTEGRATED-SERVICES-MIB", "intSrvFlowStatus"),
        ("RSVP-MIB", "rsvpSessionDestAddr"),
        ("RSVP-MIB", "rsvpResvFwdStatus"),
        ("RSVP-MIB", "rsvpResvStatus"),
        ("RSVP-MIB", "rsvpSenderStatus"))
)
if mibBuilder.loadTexts:
    lostFlow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lostFlow.setDescription("The lostFlow trap indicates that the originating system has removed a flow from its classifier.")


# Notifications groups

rsvpNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 51, 4, 1, 9)
)
rsvpNotificationGroup.setObjects(
      *(("RSVP-MIB", "newFlow"),
        ("RSVP-MIB", "lostFlow"))
)
if mibBuilder.loadTexts:
    rsvpNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rsvpNotificationGroup.setDescription("This notification is required for Systems supporting the RSVP Policy Module using an SNMP interface to the Policy Manager.")


# Agent capabilities


# Module compliance

rsvpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 51, 4, 2, 1)
)
rsvpCompliance.setObjects(
      *(("RSVP-MIB", "rsvpSessionGroup"),
        ("RSVP-MIB", "rsvpSenderGroup"),
        ("RSVP-MIB", "rsvpResvGroup"),
        ("RSVP-MIB", "rsvpIfGroup"),
        ("RSVP-MIB", "rsvpNbrGroup"),
        ("RSVP-MIB", "rsvpGenObjectsGroup"),
        ("RSVP-MIB", "rsvpSenderOutInterfaceGroup"),
        ("RSVP-MIB", "rsvpResvFwdGroup"),
        ("RSVP-MIB", "rsvpNotificationGroup"))
)
if mibBuilder.loadTexts:
    rsvpCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    rsvpCompliance.setDescription("The compliance statement. Note that the implementation of this module requires implementation of the Integrated Services MIB as well.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "RSVP-MIB",
    **{"RsvpEncapsulation": RsvpEncapsulation,
       "RefreshInterval": RefreshInterval,
       "rsvp": rsvp,
       "rsvpObjects": rsvpObjects,
       "rsvpSessionTable": rsvpSessionTable,
       "rsvpSessionEntry": rsvpSessionEntry,
       "rsvpSessionNumber": rsvpSessionNumber,
       "rsvpSessionType": rsvpSessionType,
       "rsvpSessionDestAddr": rsvpSessionDestAddr,
       "rsvpSessionDestAddrLength": rsvpSessionDestAddrLength,
       "rsvpSessionProtocol": rsvpSessionProtocol,
       "rsvpSessionPort": rsvpSessionPort,
       "rsvpSessionSenders": rsvpSessionSenders,
       "rsvpSessionReceivers": rsvpSessionReceivers,
       "rsvpSessionRequests": rsvpSessionRequests,
       "rsvpSenderTable": rsvpSenderTable,
       "rsvpSenderEntry": rsvpSenderEntry,
       "rsvpSenderNumber": rsvpSenderNumber,
       "rsvpSenderType": rsvpSenderType,
       "rsvpSenderDestAddr": rsvpSenderDestAddr,
       "rsvpSenderAddr": rsvpSenderAddr,
       "rsvpSenderDestAddrLength": rsvpSenderDestAddrLength,
       "rsvpSenderAddrLength": rsvpSenderAddrLength,
       "rsvpSenderProtocol": rsvpSenderProtocol,
       "rsvpSenderDestPort": rsvpSenderDestPort,
       "rsvpSenderPort": rsvpSenderPort,
       "rsvpSenderFlowId": rsvpSenderFlowId,
       "rsvpSenderHopAddr": rsvpSenderHopAddr,
       "rsvpSenderHopLih": rsvpSenderHopLih,
       "rsvpSenderInterface": rsvpSenderInterface,
       "rsvpSenderTSpecRate": rsvpSenderTSpecRate,
       "rsvpSenderTSpecPeakRate": rsvpSenderTSpecPeakRate,
       "rsvpSenderTSpecBurst": rsvpSenderTSpecBurst,
       "rsvpSenderTSpecMinTU": rsvpSenderTSpecMinTU,
       "rsvpSenderTSpecMaxTU": rsvpSenderTSpecMaxTU,
       "rsvpSenderInterval": rsvpSenderInterval,
       "rsvpSenderRSVPHop": rsvpSenderRSVPHop,
       "rsvpSenderLastChange": rsvpSenderLastChange,
       "rsvpSenderPolicy": rsvpSenderPolicy,
       "rsvpSenderAdspecBreak": rsvpSenderAdspecBreak,
       "rsvpSenderAdspecHopCount": rsvpSenderAdspecHopCount,
       "rsvpSenderAdspecPathBw": rsvpSenderAdspecPathBw,
       "rsvpSenderAdspecMinLatency": rsvpSenderAdspecMinLatency,
       "rsvpSenderAdspecMtu": rsvpSenderAdspecMtu,
       "rsvpSenderAdspecGuaranteedSvc": rsvpSenderAdspecGuaranteedSvc,
       "rsvpSenderAdspecGuaranteedBreak": rsvpSenderAdspecGuaranteedBreak,
       "rsvpSenderAdspecGuaranteedCtot": rsvpSenderAdspecGuaranteedCtot,
       "rsvpSenderAdspecGuaranteedDtot": rsvpSenderAdspecGuaranteedDtot,
       "rsvpSenderAdspecGuaranteedCsum": rsvpSenderAdspecGuaranteedCsum,
       "rsvpSenderAdspecGuaranteedDsum": rsvpSenderAdspecGuaranteedDsum,
       "rsvpSenderAdspecGuaranteedHopCount": rsvpSenderAdspecGuaranteedHopCount,
       "rsvpSenderAdspecGuaranteedPathBw": rsvpSenderAdspecGuaranteedPathBw,
       "rsvpSenderAdspecGuaranteedMinLatency": rsvpSenderAdspecGuaranteedMinLatency,
       "rsvpSenderAdspecGuaranteedMtu": rsvpSenderAdspecGuaranteedMtu,
       "rsvpSenderAdspecCtrlLoadSvc": rsvpSenderAdspecCtrlLoadSvc,
       "rsvpSenderAdspecCtrlLoadBreak": rsvpSenderAdspecCtrlLoadBreak,
       "rsvpSenderAdspecCtrlLoadHopCount": rsvpSenderAdspecCtrlLoadHopCount,
       "rsvpSenderAdspecCtrlLoadPathBw": rsvpSenderAdspecCtrlLoadPathBw,
       "rsvpSenderAdspecCtrlLoadMinLatency": rsvpSenderAdspecCtrlLoadMinLatency,
       "rsvpSenderAdspecCtrlLoadMtu": rsvpSenderAdspecCtrlLoadMtu,
       "rsvpSenderStatus": rsvpSenderStatus,
       "rsvpSenderTTL": rsvpSenderTTL,
       "rsvpSenderOutInterfaceTable": rsvpSenderOutInterfaceTable,
       "rsvpSenderOutInterfaceEntry": rsvpSenderOutInterfaceEntry,
       "rsvpSenderOutInterfaceStatus": rsvpSenderOutInterfaceStatus,
       "rsvpResvTable": rsvpResvTable,
       "rsvpResvEntry": rsvpResvEntry,
       "rsvpResvNumber": rsvpResvNumber,
       "rsvpResvType": rsvpResvType,
       "rsvpResvDestAddr": rsvpResvDestAddr,
       "rsvpResvSenderAddr": rsvpResvSenderAddr,
       "rsvpResvDestAddrLength": rsvpResvDestAddrLength,
       "rsvpResvSenderAddrLength": rsvpResvSenderAddrLength,
       "rsvpResvProtocol": rsvpResvProtocol,
       "rsvpResvDestPort": rsvpResvDestPort,
       "rsvpResvPort": rsvpResvPort,
       "rsvpResvHopAddr": rsvpResvHopAddr,
       "rsvpResvHopLih": rsvpResvHopLih,
       "rsvpResvInterface": rsvpResvInterface,
       "rsvpResvService": rsvpResvService,
       "rsvpResvTSpecRate": rsvpResvTSpecRate,
       "rsvpResvTSpecPeakRate": rsvpResvTSpecPeakRate,
       "rsvpResvTSpecBurst": rsvpResvTSpecBurst,
       "rsvpResvTSpecMinTU": rsvpResvTSpecMinTU,
       "rsvpResvTSpecMaxTU": rsvpResvTSpecMaxTU,
       "rsvpResvRSpecRate": rsvpResvRSpecRate,
       "rsvpResvRSpecSlack": rsvpResvRSpecSlack,
       "rsvpResvInterval": rsvpResvInterval,
       "rsvpResvScope": rsvpResvScope,
       "rsvpResvShared": rsvpResvShared,
       "rsvpResvExplicit": rsvpResvExplicit,
       "rsvpResvRSVPHop": rsvpResvRSVPHop,
       "rsvpResvLastChange": rsvpResvLastChange,
       "rsvpResvPolicy": rsvpResvPolicy,
       "rsvpResvStatus": rsvpResvStatus,
       "rsvpResvTTL": rsvpResvTTL,
       "rsvpResvFlowId": rsvpResvFlowId,
       "rsvpResvFwdTable": rsvpResvFwdTable,
       "rsvpResvFwdEntry": rsvpResvFwdEntry,
       "rsvpResvFwdNumber": rsvpResvFwdNumber,
       "rsvpResvFwdType": rsvpResvFwdType,
       "rsvpResvFwdDestAddr": rsvpResvFwdDestAddr,
       "rsvpResvFwdSenderAddr": rsvpResvFwdSenderAddr,
       "rsvpResvFwdDestAddrLength": rsvpResvFwdDestAddrLength,
       "rsvpResvFwdSenderAddrLength": rsvpResvFwdSenderAddrLength,
       "rsvpResvFwdProtocol": rsvpResvFwdProtocol,
       "rsvpResvFwdDestPort": rsvpResvFwdDestPort,
       "rsvpResvFwdPort": rsvpResvFwdPort,
       "rsvpResvFwdHopAddr": rsvpResvFwdHopAddr,
       "rsvpResvFwdHopLih": rsvpResvFwdHopLih,
       "rsvpResvFwdInterface": rsvpResvFwdInterface,
       "rsvpResvFwdService": rsvpResvFwdService,
       "rsvpResvFwdTSpecRate": rsvpResvFwdTSpecRate,
       "rsvpResvFwdTSpecPeakRate": rsvpResvFwdTSpecPeakRate,
       "rsvpResvFwdTSpecBurst": rsvpResvFwdTSpecBurst,
       "rsvpResvFwdTSpecMinTU": rsvpResvFwdTSpecMinTU,
       "rsvpResvFwdTSpecMaxTU": rsvpResvFwdTSpecMaxTU,
       "rsvpResvFwdRSpecRate": rsvpResvFwdRSpecRate,
       "rsvpResvFwdRSpecSlack": rsvpResvFwdRSpecSlack,
       "rsvpResvFwdInterval": rsvpResvFwdInterval,
       "rsvpResvFwdScope": rsvpResvFwdScope,
       "rsvpResvFwdShared": rsvpResvFwdShared,
       "rsvpResvFwdExplicit": rsvpResvFwdExplicit,
       "rsvpResvFwdRSVPHop": rsvpResvFwdRSVPHop,
       "rsvpResvFwdLastChange": rsvpResvFwdLastChange,
       "rsvpResvFwdPolicy": rsvpResvFwdPolicy,
       "rsvpResvFwdStatus": rsvpResvFwdStatus,
       "rsvpResvFwdTTL": rsvpResvFwdTTL,
       "rsvpResvFwdFlowId": rsvpResvFwdFlowId,
       "rsvpIfTable": rsvpIfTable,
       "rsvpIfEntry": rsvpIfEntry,
       "rsvpIfUdpNbrs": rsvpIfUdpNbrs,
       "rsvpIfIpNbrs": rsvpIfIpNbrs,
       "rsvpIfNbrs": rsvpIfNbrs,
       "rsvpIfRefreshBlockadeMultiple": rsvpIfRefreshBlockadeMultiple,
       "rsvpIfRefreshMultiple": rsvpIfRefreshMultiple,
       "rsvpIfTTL": rsvpIfTTL,
       "rsvpIfRefreshInterval": rsvpIfRefreshInterval,
       "rsvpIfRouteDelay": rsvpIfRouteDelay,
       "rsvpIfEnabled": rsvpIfEnabled,
       "rsvpIfUdpRequired": rsvpIfUdpRequired,
       "rsvpIfStatus": rsvpIfStatus,
       "rsvpNbrTable": rsvpNbrTable,
       "rsvpNbrEntry": rsvpNbrEntry,
       "rsvpNbrAddress": rsvpNbrAddress,
       "rsvpNbrProtocol": rsvpNbrProtocol,
       "rsvpNbrStatus": rsvpNbrStatus,
       "rsvpGenObjects": rsvpGenObjects,
       "rsvpBadPackets": rsvpBadPackets,
       "rsvpSenderNewIndex": rsvpSenderNewIndex,
       "rsvpResvNewIndex": rsvpResvNewIndex,
       "rsvpResvFwdNewIndex": rsvpResvFwdNewIndex,
       "rsvpSessionNewIndex": rsvpSessionNewIndex,
       "rsvpNotificationsPrefix": rsvpNotificationsPrefix,
       "rsvpNotifications": rsvpNotifications,
       "newFlow": newFlow,
       "lostFlow": lostFlow,
       "rsvpConformance": rsvpConformance,
       "rsvpGroups": rsvpGroups,
       "rsvpSessionGroup": rsvpSessionGroup,
       "rsvpSenderGroup": rsvpSenderGroup,
       "rsvpResvGroup": rsvpResvGroup,
       "rsvpResvFwdGroup": rsvpResvFwdGroup,
       "rsvpIfGroup": rsvpIfGroup,
       "rsvpNbrGroup": rsvpNbrGroup,
       "rsvpGenObjectsGroup": rsvpGenObjectsGroup,
       "rsvpSenderOutInterfaceGroup": rsvpSenderOutInterfaceGroup,
       "rsvpNotificationGroup": rsvpNotificationGroup,
       "rsvpCompliances": rsvpCompliances,
       "rsvpCompliance": rsvpCompliance}
)
