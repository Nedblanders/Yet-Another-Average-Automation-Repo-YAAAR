# SNMP MIB module (MPLS-LDP-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-LDP-STD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:03 2026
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

(IndexInteger,
 IndexIntegerNextFree) = mibBuilder.importSymbols(
    "DIFFSERV-MIB",
    "IndexInteger",
    "IndexIntegerNextFree")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetPortNumber")

(MplsIndexType,) = mibBuilder.importSymbols(
    "MPLS-LSR-STD-MIB",
    "MplsIndexType")

(MplsLabelDistributionMethod,
 MplsLdpIdentifier,
 MplsLdpLabelType,
 MplsLspType,
 MplsLsrIdentifier,
 MplsRetentionMode,
 mplsStdMIB) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "MplsLabelDistributionMethod",
    "MplsLdpIdentifier",
    "MplsLdpLabelType",
    "MplsLspType",
    "MplsLsrIdentifier",
    "MplsRetentionMode",
    "mplsStdMIB")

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
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

mplsLdpStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4)
)
if mibBuilder.loadTexts:
    mplsLdpStdMIB.setRevisions(
        ("2004-06-03 00:00",)
    )
if mibBuilder.loadTexts:
    mplsLdpStdMIB.setLastUpdated("200406030000Z")
if mibBuilder.loadTexts:
    mplsLdpStdMIB.setOrganization("Multiprotocol Label Switching (mpls) Working Group")
if mibBuilder.loadTexts:
    mplsLdpStdMIB.setContactInfo("Joan Cucchiara (jcucchiara@mindspring.com) Marconi Communications, Inc. Hans Sjostrand (hans@ipunplugged.com) ipUnplugged James V. Luciani (james_luciani@mindspring.com) Marconi Communications, Inc. Working Group Chairs: George Swallow, email: swallow@cisco.com Loa Andersson, email: loa@pi.se MPLS Working Group, email: mpls@uu.net")
if mibBuilder.loadTexts:
    mplsLdpStdMIB.setDescription("Copyright (C) The Internet Society (2004). The initial version of this MIB module was published in RFC 3815. For full legal notices see the RFC itself or see: http://www.ietf.org/copyrights/ianamib.html This MIB contains managed object definitions for the 'Multiprotocol Label Switching, Label Distribution Protocol, LDP' document.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MplsLdpNotifications_ObjectIdentity = ObjectIdentity
mplsLdpNotifications = _MplsLdpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 0)
)
_MplsLdpObjects_ObjectIdentity = ObjectIdentity
mplsLdpObjects = _MplsLdpObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1)
)
_MplsLdpLsrObjects_ObjectIdentity = ObjectIdentity
mplsLdpLsrObjects = _MplsLdpLsrObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 1)
)
_MplsLdpLsrId_Type = MplsLsrIdentifier
_MplsLdpLsrId_Object = MibScalar
mplsLdpLsrId = _MplsLdpLsrId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 1, 1),
    _MplsLdpLsrId_Type()
)
mplsLdpLsrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLsrId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLsrId.setDescription("The Label Switching Router's Identifier.")


class _MplsLdpLsrLoopDetectionCapable_Type(Integer32):
    """Custom type mplsLdpLsrLoopDetectionCapable based on Integer32"""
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
        *(("none", 1),
          ("other", 2),
          ("hopCount", 3),
          ("pathVector", 4),
          ("hopCountAndPathVector", 5))
    )


_MplsLdpLsrLoopDetectionCapable_Type.__name__ = "Integer32"
_MplsLdpLsrLoopDetectionCapable_Object = MibScalar
mplsLdpLsrLoopDetectionCapable = _MplsLdpLsrLoopDetectionCapable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 1, 2),
    _MplsLdpLsrLoopDetectionCapable_Type()
)
mplsLdpLsrLoopDetectionCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLsrLoopDetectionCapable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLsrLoopDetectionCapable.setDescription("A indication of whether this Label Switching Router supports loop detection. none(1) -- Loop Detection is not supported on this LSR. other(2) -- Loop Detection is supported but by a method other than those listed below. hopCount(3) -- Loop Detection is supported by Hop Count only. pathVector(4) -- Loop Detection is supported by Path Vector only. hopCountAndPathVector(5) -- Loop Detection is supported by both Hop Count And Path Vector. Since Loop Detection is determined during Session Initialization, an individual session may not be running with loop detection. This object simply gives an indication of whether or not the LSR has the ability to support Loop Detection and which types.")
_MplsLdpEntityObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityObjects = _MplsLdpEntityObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2)
)
_MplsLdpEntityLastChange_Type = TimeStamp
_MplsLdpEntityLastChange_Object = MibScalar
mplsLdpEntityLastChange = _MplsLdpEntityLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 1),
    _MplsLdpEntityLastChange_Type()
)
mplsLdpEntityLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityLastChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLastChange.setDescription("The value of sysUpTime at the time of the most recent addition or deletion of an entry to/from the mplsLdpEntityTable/mplsLdpEntityStatsTable, or the most recent change in value of any objects in the mplsLdpEntityTable. If no such changes have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_MplsLdpEntityIndexNext_Type = IndexIntegerNextFree
_MplsLdpEntityIndexNext_Object = MibScalar
mplsLdpEntityIndexNext = _MplsLdpEntityIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 2),
    _MplsLdpEntityIndexNext_Type()
)
mplsLdpEntityIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityIndexNext.setDescription("This object contains an appropriate value to be used for mplsLdpEntityIndex when creating entries in the mplsLdpEntityTable. The value 0 indicates that no unassigned entries are available.")
_MplsLdpEntityTable_Object = MibTable
mplsLdpEntityTable = _MplsLdpEntityTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3)
)
if mibBuilder.loadTexts:
    mplsLdpEntityTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTable.setDescription("This table contains information about the MPLS Label Distribution Protocol Entities which exist on this Label Switching Router (LSR) or Label Edge Router (LER).")
_MplsLdpEntityEntry_Object = MibTableRow
mplsLdpEntityEntry = _MplsLdpEntityEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1)
)
mplsLdpEntityEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityEntry.setDescription("An entry in this table represents an LDP entity. An entry can be created by a network administrator or by an SNMP agent as instructed by LDP.")
_MplsLdpEntityLdpId_Type = MplsLdpIdentifier
_MplsLdpEntityLdpId_Object = MibTableColumn
mplsLdpEntityLdpId = _MplsLdpEntityLdpId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 1),
    _MplsLdpEntityLdpId_Type()
)
mplsLdpEntityLdpId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityLdpId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLdpId.setReference("RFC3036, LDP Specification, Section on LDP Identifiers.")
if mibBuilder.loadTexts:
    mplsLdpEntityLdpId.setDescription("The LDP identifier.")
_MplsLdpEntityIndex_Type = IndexInteger
_MplsLdpEntityIndex_Object = MibTableColumn
mplsLdpEntityIndex = _MplsLdpEntityIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 2),
    _MplsLdpEntityIndex_Type()
)
mplsLdpEntityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityIndex.setDescription("This index is used as a secondary index to uniquely identify this row. Before creating a row in this table, the 'mplsLdpEntityIndexNext' object should be retrieved. That value should be used for the value of this index when creating a row in this table. NOTE: if a value of zero (0) is retrieved, that indicates that no rows can be created in this table at this time. A secondary index (this object) is meaningful to some but not all, LDP implementations. For example an LDP implementation which uses PPP would use this index to differentiate PPP sub-links. Another way to use this index is to give this the value of ifIndex. However, this is dependant on the implementation.")


class _MplsLdpEntityProtocolVersion_Type(Unsigned32):
    """Custom type mplsLdpEntityProtocolVersion based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpEntityProtocolVersion_Type.__name__ = "Unsigned32"
_MplsLdpEntityProtocolVersion_Object = MibTableColumn
mplsLdpEntityProtocolVersion = _MplsLdpEntityProtocolVersion_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 3),
    _MplsLdpEntityProtocolVersion_Type()
)
mplsLdpEntityProtocolVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityProtocolVersion.setReference("RFC3036, LDP Specification, Section 3.5.3 Initialization Message.")
if mibBuilder.loadTexts:
    mplsLdpEntityProtocolVersion.setDescription("The version number of the LDP protocol which will be used in the session initialization message. Section 3.5.3 in the LDP Specification specifies that the version of the LDP protocol is negotiated during session establishment. The value of this object represents the value that is sent in the initialization message.")


class _MplsLdpEntityAdminStatus_Type(Integer32):
    """Custom type mplsLdpEntityAdminStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enable", 1),
          ("disable", 2))
    )


_MplsLdpEntityAdminStatus_Type.__name__ = "Integer32"
_MplsLdpEntityAdminStatus_Object = MibTableColumn
mplsLdpEntityAdminStatus = _MplsLdpEntityAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 4),
    _MplsLdpEntityAdminStatus_Type()
)
mplsLdpEntityAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAdminStatus.setDescription("The administrative status of this LDP Entity. If this object is changed from 'enable' to 'disable' and this entity has already attempted to establish contact with a Peer, then all contact with that Peer is lost and all information from that Peer needs to be removed from the MIB. (This implies that the network management subsystem should clean up any related entry in the mplsLdpPeerTable. This further implies that a 'tear-down' for that session is issued and the session and all information related to that session cease to exist). At this point the operator is able to change values which are related to this entity. When the admin status is set back to 'enable', then this Entity will attempt to establish a new session with the Peer.")


class _MplsLdpEntityOperStatus_Type(Integer32):
    """Custom type mplsLdpEntityOperStatus based on Integer32"""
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
          ("enabled", 2),
          ("disabled", 3))
    )


_MplsLdpEntityOperStatus_Type.__name__ = "Integer32"
_MplsLdpEntityOperStatus_Object = MibTableColumn
mplsLdpEntityOperStatus = _MplsLdpEntityOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 5),
    _MplsLdpEntityOperStatus_Type()
)
mplsLdpEntityOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityOperStatus.setDescription("The operational status of this LDP Entity. The value of unknown(1) indicates that the operational status cannot be determined at this time. The value of unknown should be a transient condition before changing to enabled(2) or disabled(3).")


class _MplsLdpEntityTcpPort_Type(InetPortNumber):
    """Custom type mplsLdpEntityTcpPort based on InetPortNumber"""
    defaultValue = 646


_MplsLdpEntityTcpPort_Type.__name__ = "InetPortNumber"
_MplsLdpEntityTcpPort_Object = MibTableColumn
mplsLdpEntityTcpPort = _MplsLdpEntityTcpPort_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 6),
    _MplsLdpEntityTcpPort_Type()
)
mplsLdpEntityTcpPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTcpPort.setReference("RFC3036, LDP Specification, Section 3.10, Well-known Numbers, and Section 3.10.1. UDP and TCP Ports.")
if mibBuilder.loadTexts:
    mplsLdpEntityTcpPort.setDescription("The TCP Port for LDP. The default value is the well-known value of this port.")


class _MplsLdpEntityUdpDscPort_Type(InetPortNumber):
    """Custom type mplsLdpEntityUdpDscPort based on InetPortNumber"""
    defaultValue = 646


_MplsLdpEntityUdpDscPort_Type.__name__ = "InetPortNumber"
_MplsLdpEntityUdpDscPort_Object = MibTableColumn
mplsLdpEntityUdpDscPort = _MplsLdpEntityUdpDscPort_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 7),
    _MplsLdpEntityUdpDscPort_Type()
)
mplsLdpEntityUdpDscPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityUdpDscPort.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityUdpDscPort.setReference("RFC3036, LDP Specification, Section 2.4.1, Basic Discovery Mechanism, Section 2.4.2, Extended Discovery Mechanism, Section 3.10, Well-known Numbers, and Section 3.10.1. UDP and TCP Ports.")
if mibBuilder.loadTexts:
    mplsLdpEntityUdpDscPort.setDescription("The UDP Discovery Port for LDP. The default value is the well-known value for this port.")


class _MplsLdpEntityMaxPduLength_Type(Unsigned32):
    """Custom type mplsLdpEntityMaxPduLength based on Unsigned32"""
    defaultValue = 4096

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(256, 65535),
    )


_MplsLdpEntityMaxPduLength_Type.__name__ = "Unsigned32"
_MplsLdpEntityMaxPduLength_Object = MibTableColumn
mplsLdpEntityMaxPduLength = _MplsLdpEntityMaxPduLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 8),
    _MplsLdpEntityMaxPduLength_Type()
)
mplsLdpEntityMaxPduLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setUnits("octets")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setReference("RFC3036, LDP Specification, Section 3.5.3. Initialization Message.")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setDescription("The maximum PDU Length that is sent in the Common Session Parameters of an Initialization Message. According to the LDP Specification [RFC3036] a value of 255 or less specifies the default maximum length of 4096 octets, this is why the value of this object starts at 256. The operator should explicitly choose the default value (i.e., 4096), or some other value. The receiving LSR MUST calculate the maximum PDU length for the session by using the smaller of its and its peer's proposals for Max PDU Length.")


class _MplsLdpEntityKeepAliveHoldTimer_Type(Unsigned32):
    """Custom type mplsLdpEntityKeepAliveHoldTimer based on Unsigned32"""
    defaultValue = 40

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpEntityKeepAliveHoldTimer_Type.__name__ = "Unsigned32"
_MplsLdpEntityKeepAliveHoldTimer_Object = MibTableColumn
mplsLdpEntityKeepAliveHoldTimer = _MplsLdpEntityKeepAliveHoldTimer_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 9),
    _MplsLdpEntityKeepAliveHoldTimer_Type()
)
mplsLdpEntityKeepAliveHoldTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityKeepAliveHoldTimer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityKeepAliveHoldTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    mplsLdpEntityKeepAliveHoldTimer.setDescription("The 16-bit integer value which is the proposed keep alive hold timer for this LDP Entity.")


class _MplsLdpEntityHelloHoldTimer_Type(Unsigned32):
    """Custom type mplsLdpEntityHelloHoldTimer based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsLdpEntityHelloHoldTimer_Type.__name__ = "Unsigned32"
_MplsLdpEntityHelloHoldTimer_Object = MibTableColumn
mplsLdpEntityHelloHoldTimer = _MplsLdpEntityHelloHoldTimer_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 10),
    _MplsLdpEntityHelloHoldTimer_Type()
)
mplsLdpEntityHelloHoldTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setReference("RFC3036, LDP Specification, Section 3.5.2., Hello Message.")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setDescription("The 16-bit integer value which is the proposed Hello hold timer for this LDP Entity. The Hello Hold time in seconds. An LSR maintains a record of Hellos received from potential peers. This object represents the Hold Time in the Common Hello Parameters TLV of the Hello Message. A value of 0 is a default value and should be interpretted in conjunction with the mplsLdpEntityTargetPeer object. If the value of this object is 0: if the value of the mplsLdpEntityTargetPeer object is false(2), then this specifies that the Hold Time's actual default value is 15 seconds (i.e., the default Hold time for Link Hellos is 15 seconds). Otherwise if the value of the mplsLdpEntityTargetPeer object is true(1), then this specifies that the Hold Time's actual default value is 45 seconds (i.e., the default Hold time for Targeted Hellos is 45 seconds). A value of 65535 means infinite (i.e., wait forever). All other values represent the amount of time in seconds to wait for a Hello Message. Setting the hold time to a value smaller than 15 is not recommended, although not forbidden according to RFC3036.")


class _MplsLdpEntityInitSessionThreshold_Type(Integer32):
    """Custom type mplsLdpEntityInitSessionThreshold based on Integer32"""
    defaultValue = 8

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_MplsLdpEntityInitSessionThreshold_Type.__name__ = "Integer32"
_MplsLdpEntityInitSessionThreshold_Object = MibTableColumn
mplsLdpEntityInitSessionThreshold = _MplsLdpEntityInitSessionThreshold_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 11),
    _MplsLdpEntityInitSessionThreshold_Type()
)
mplsLdpEntityInitSessionThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityInitSessionThreshold.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityInitSessionThreshold.setReference("RFC3036, LDP Specification, Section 2.5.3 Session Initialization.")
if mibBuilder.loadTexts:
    mplsLdpEntityInitSessionThreshold.setDescription("When attempting to establish a session with a given Peer, the given LDP Entity should send out the SNMP notification, 'mplsLdpInitSessionThresholdExceeded', when the number of Session Initialization messages sent exceeds this threshold. The notification is used to notify an operator when this Entity and its Peer are possibly engaged in an endless sequence of messages as each NAKs the other's Initialization messages with Error Notification messages. Setting this threshold which triggers the notification is one way to notify the operator. The notification should be generated each time this threshold is exceeded and for every subsequent Initialization message which is NAK'd with an Error Notification message after this threshold is exceeded. A value of 0 (zero) for this object indicates that the threshold is infinity, thus the SNMP notification will never be generated.")
_MplsLdpEntityLabelDistMethod_Type = MplsLabelDistributionMethod
_MplsLdpEntityLabelDistMethod_Object = MibTableColumn
mplsLdpEntityLabelDistMethod = _MplsLdpEntityLabelDistMethod_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 12),
    _MplsLdpEntityLabelDistMethod_Type()
)
mplsLdpEntityLabelDistMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelDistMethod.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelDistMethod.setDescription("For any given LDP session, the method of label distribution must be specified.")
_MplsLdpEntityLabelRetentionMode_Type = MplsRetentionMode
_MplsLdpEntityLabelRetentionMode_Object = MibTableColumn
mplsLdpEntityLabelRetentionMode = _MplsLdpEntityLabelRetentionMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 13),
    _MplsLdpEntityLabelRetentionMode_Type()
)
mplsLdpEntityLabelRetentionMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelRetentionMode.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelRetentionMode.setDescription("The LDP Entity can be configured to use either conservative or liberal label retention mode. If the value of this object is conservative(1) then advertized label mappings are retained only if they will be used to forward packets, i.e., if label came from a valid next hop. If the value of this object is liberal(2) then all advertized label mappings are retained whether they are from a valid next hop or not.")


class _MplsLdpEntityPathVectorLimit_Type(Integer32):
    """Custom type mplsLdpEntityPathVectorLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpEntityPathVectorLimit_Type.__name__ = "Integer32"
_MplsLdpEntityPathVectorLimit_Object = MibTableColumn
mplsLdpEntityPathVectorLimit = _MplsLdpEntityPathVectorLimit_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 14),
    _MplsLdpEntityPathVectorLimit_Type()
)
mplsLdpEntityPathVectorLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityPathVectorLimit.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityPathVectorLimit.setReference("RFC3036, LDP Specification, Section 2.8 Loop Dection, Section 3.4.5 Path Vector TLV.")
if mibBuilder.loadTexts:
    mplsLdpEntityPathVectorLimit.setDescription("If the value of this object is 0 (zero) then Loop Detection for Path Vectors is disabled. Otherwise, if this object has a value greater than zero, then Loop Dection for Path Vectors is enabled, and the Path Vector Limit is this value. Also, the value of the object, 'mplsLdpLsrLoopDetectionCapable', must be set to either 'pathVector(4)' or 'hopCountAndPathVector(5)', if this object has a value greater than 0 (zero), otherwise it is ignored.")


class _MplsLdpEntityHopCountLimit_Type(Integer32):
    """Custom type mplsLdpEntityHopCountLimit based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpEntityHopCountLimit_Type.__name__ = "Integer32"
_MplsLdpEntityHopCountLimit_Object = MibTableColumn
mplsLdpEntityHopCountLimit = _MplsLdpEntityHopCountLimit_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 15),
    _MplsLdpEntityHopCountLimit_Type()
)
mplsLdpEntityHopCountLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityHopCountLimit.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityHopCountLimit.setDescription("If the value of this object is 0 (zero), then Loop Detection using Hop Counters is disabled. If the value of this object is greater than 0 (zero) then Loop Detection using Hop Counters is enabled, and this object specifies this Entity's maximum allowable value for the Hop Count. Also, the value of the object mplsLdpLsrLoopDetectionCapable must be set to either 'hopCount(3)' or 'hopCountAndPathVector(5)' if this object has a value greater than 0 (zero), otherwise it is ignored.")


class _MplsLdpEntityTransportAddrKind_Type(Integer32):
    """Custom type mplsLdpEntityTransportAddrKind based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("interface", 1),
          ("loopback", 2))
    )


_MplsLdpEntityTransportAddrKind_Type.__name__ = "Integer32"
_MplsLdpEntityTransportAddrKind_Object = MibTableColumn
mplsLdpEntityTransportAddrKind = _MplsLdpEntityTransportAddrKind_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 16),
    _MplsLdpEntityTransportAddrKind_Type()
)
mplsLdpEntityTransportAddrKind.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTransportAddrKind.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTransportAddrKind.setDescription("This specifies whether the loopback or interface address is to be used as the transport address in the transport address TLV of the hello message. If the value is interface(1), then the IP address of the interface from which hello messages are sent is used as the transport address in the hello message. Otherwise, if the value is loopback(2), then the IP address of the loopback interface is used as the transport address in the hello message.")


class _MplsLdpEntityTargetPeer_Type(TruthValue):
    """Custom type mplsLdpEntityTargetPeer based on TruthValue"""
    defaultValue = 2


_MplsLdpEntityTargetPeer_Type.__name__ = "TruthValue"
_MplsLdpEntityTargetPeer_Object = MibTableColumn
mplsLdpEntityTargetPeer = _MplsLdpEntityTargetPeer_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 17),
    _MplsLdpEntityTargetPeer_Type()
)
mplsLdpEntityTargetPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetPeer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetPeer.setDescription("If this LDP entity uses targeted peer then set this to true.")
_MplsLdpEntityTargetPeerAddrType_Type = InetAddressType
_MplsLdpEntityTargetPeerAddrType_Object = MibTableColumn
mplsLdpEntityTargetPeerAddrType = _MplsLdpEntityTargetPeerAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 18),
    _MplsLdpEntityTargetPeerAddrType_Type()
)
mplsLdpEntityTargetPeerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetPeerAddrType.setDescription("The type of the internetwork layer address used for the Extended Discovery. This object indicates how the value of mplsLdpEntityTargetPeerAddr is to be interpreted.")
_MplsLdpEntityTargetPeerAddr_Type = InetAddress
_MplsLdpEntityTargetPeerAddr_Object = MibTableColumn
mplsLdpEntityTargetPeerAddr = _MplsLdpEntityTargetPeerAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 19),
    _MplsLdpEntityTargetPeerAddr_Type()
)
mplsLdpEntityTargetPeerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetPeerAddr.setDescription("The value of the internetwork layer address used for the Extended Discovery. The value of mplsLdpEntityTargetPeerAddrType specifies how this address is to be interpreted.")
_MplsLdpEntityLabelType_Type = MplsLdpLabelType
_MplsLdpEntityLabelType_Object = MibTableColumn
mplsLdpEntityLabelType = _MplsLdpEntityLabelType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 20),
    _MplsLdpEntityLabelType_Type()
)
mplsLdpEntityLabelType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelType.setReference("RFC3036, LDP Specification, Section 3.5.3., Initialization Message.")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelType.setDescription("Specifies the optional parameters for the LDP Initialization Message. If the value is generic(1) then no optional parameters will be sent in the LDP Initialization message associated with this Entity. If the value is atmParameters(2) then a row must be created in the mplsLdpEntityAtmTable, which corresponds to this entry. If the value is frameRelayParameters(3) then a row must be created in the mplsLdpEntityFrameRelayTable, which corresponds to this entry.")
_MplsLdpEntityDiscontinuityTime_Type = TimeStamp
_MplsLdpEntityDiscontinuityTime_Object = MibTableColumn
mplsLdpEntityDiscontinuityTime = _MplsLdpEntityDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 21),
    _MplsLdpEntityDiscontinuityTime_Type()
)
mplsLdpEntityDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this entity's counters suffered a discontinuity. The relevant counters are the specific instances associated with this entity of any Counter32 object contained in the 'mplsLdpEntityStatsTable'. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")


class _MplsLdpEntityStorageType_Type(StorageType):
    """Custom type mplsLdpEntityStorageType based on StorageType"""
    defaultValue = 3


_MplsLdpEntityStorageType_Type.__name__ = "StorageType"
_MplsLdpEntityStorageType_Object = MibTableColumn
mplsLdpEntityStorageType = _MplsLdpEntityStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 22),
    _MplsLdpEntityStorageType_Type()
)
mplsLdpEntityStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent(4)' need not allow write-access to any columnar objects in the row.")
_MplsLdpEntityRowStatus_Type = RowStatus
_MplsLdpEntityRowStatus_Object = MibTableColumn
mplsLdpEntityRowStatus = _MplsLdpEntityRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 3, 1, 23),
    _MplsLdpEntityRowStatus_Type()
)
mplsLdpEntityRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time, however, as described in detail in the section entitled, 'Changing Values After Session Establishment', and again described in the DESCRIPTION clause of the mplsLdpEntityAdminStatus object, if a session has been initiated with a Peer, changing objects in this table will wreak havoc with the session and interrupt traffic. To repeat again: the recommended procedure is to set the mplsLdpEntityAdminStatus to down, thereby explicitly causing a session to be torn down. Then, change objects in this entry, then set the mplsLdpEntityAdminStatus to enable, which enables a new session to be initiated.")
_MplsLdpEntityStatsTable_Object = MibTable
mplsLdpEntityStatsTable = _MplsLdpEntityStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4)
)
if mibBuilder.loadTexts:
    mplsLdpEntityStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsTable.setDescription("This table is a read-only table which augments the mplsLdpEntityTable. The purpose of this table is to keep statistical information about the LDP Entities on the LSR.")
_MplsLdpEntityStatsEntry_Object = MibTableRow
mplsLdpEntityStatsEntry = _MplsLdpEntityStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsEntry.setDescription("A row in this table contains statistical information about an LDP Entity. Some counters contained in a row are for fatal errors received during a former LDP Session associated with this entry. For example, an LDP PDU received on a TCP connection during an LDP Session contains a fatal error. That error is counted here, because the session is terminated. If the error is NOT fatal (i.e., the Session remains), then the error is counted in the mplsLdpSessionStatsEntry.")
_MplsLdpEntityStatsSessionAttempts_Type = Counter32
_MplsLdpEntityStatsSessionAttempts_Object = MibTableColumn
mplsLdpEntityStatsSessionAttempts = _MplsLdpEntityStatsSessionAttempts_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 1),
    _MplsLdpEntityStatsSessionAttempts_Type()
)
mplsLdpEntityStatsSessionAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionAttempts.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionAttempts.setDescription("A count of the Session Initialization messages which were sent or received by this LDP Entity and were NAK'd. In other words, this counter counts the number of session initializations that failed. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsSessionRejectedNoHelloErrors_Type = Counter32
_MplsLdpEntityStatsSessionRejectedNoHelloErrors_Object = MibTableColumn
mplsLdpEntityStatsSessionRejectedNoHelloErrors = _MplsLdpEntityStatsSessionRejectedNoHelloErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 2),
    _MplsLdpEntityStatsSessionRejectedNoHelloErrors_Type()
)
mplsLdpEntityStatsSessionRejectedNoHelloErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedNoHelloErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedNoHelloErrors.setDescription("A count of the Session Rejected/No Hello Error Notification Messages sent or received by this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsSessionRejectedAdErrors_Type = Counter32
_MplsLdpEntityStatsSessionRejectedAdErrors_Object = MibTableColumn
mplsLdpEntityStatsSessionRejectedAdErrors = _MplsLdpEntityStatsSessionRejectedAdErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 3),
    _MplsLdpEntityStatsSessionRejectedAdErrors_Type()
)
mplsLdpEntityStatsSessionRejectedAdErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedAdErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedAdErrors.setDescription("A count of the Session Rejected/Parameters Advertisement Mode Error Notification Messages sent or received by this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsSessionRejectedMaxPduErrors_Type = Counter32
_MplsLdpEntityStatsSessionRejectedMaxPduErrors_Object = MibTableColumn
mplsLdpEntityStatsSessionRejectedMaxPduErrors = _MplsLdpEntityStatsSessionRejectedMaxPduErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 4),
    _MplsLdpEntityStatsSessionRejectedMaxPduErrors_Type()
)
mplsLdpEntityStatsSessionRejectedMaxPduErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedMaxPduErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedMaxPduErrors.setDescription("A count of the Session Rejected/Parameters Max Pdu Length Error Notification Messages sent or received by this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsSessionRejectedLRErrors_Type = Counter32
_MplsLdpEntityStatsSessionRejectedLRErrors_Object = MibTableColumn
mplsLdpEntityStatsSessionRejectedLRErrors = _MplsLdpEntityStatsSessionRejectedLRErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 5),
    _MplsLdpEntityStatsSessionRejectedLRErrors_Type()
)
mplsLdpEntityStatsSessionRejectedLRErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedLRErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsSessionRejectedLRErrors.setDescription("A count of the Session Rejected/Parameters Label Range Notification Messages sent or received by this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsBadLdpIdentifierErrors_Type = Counter32
_MplsLdpEntityStatsBadLdpIdentifierErrors_Object = MibTableColumn
mplsLdpEntityStatsBadLdpIdentifierErrors = _MplsLdpEntityStatsBadLdpIdentifierErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 6),
    _MplsLdpEntityStatsBadLdpIdentifierErrors_Type()
)
mplsLdpEntityStatsBadLdpIdentifierErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadLdpIdentifierErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadLdpIdentifierErrors.setReference("RFC3036, LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadLdpIdentifierErrors.setDescription("This object counts the number of Bad LDP Identifier Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsBadPduLengthErrors_Type = Counter32
_MplsLdpEntityStatsBadPduLengthErrors_Object = MibTableColumn
mplsLdpEntityStatsBadPduLengthErrors = _MplsLdpEntityStatsBadPduLengthErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 7),
    _MplsLdpEntityStatsBadPduLengthErrors_Type()
)
mplsLdpEntityStatsBadPduLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadPduLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadPduLengthErrors.setReference("RFC3036, LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadPduLengthErrors.setDescription("This object counts the number of Bad PDU Length Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsBadMessageLengthErrors_Type = Counter32
_MplsLdpEntityStatsBadMessageLengthErrors_Object = MibTableColumn
mplsLdpEntityStatsBadMessageLengthErrors = _MplsLdpEntityStatsBadMessageLengthErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 8),
    _MplsLdpEntityStatsBadMessageLengthErrors_Type()
)
mplsLdpEntityStatsBadMessageLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadMessageLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadMessageLengthErrors.setReference("RFC3036, LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadMessageLengthErrors.setDescription("This object counts the number of Bad Message Length Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsBadTlvLengthErrors_Type = Counter32
_MplsLdpEntityStatsBadTlvLengthErrors_Object = MibTableColumn
mplsLdpEntityStatsBadTlvLengthErrors = _MplsLdpEntityStatsBadTlvLengthErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 9),
    _MplsLdpEntityStatsBadTlvLengthErrors_Type()
)
mplsLdpEntityStatsBadTlvLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadTlvLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadTlvLengthErrors.setReference("RFC3036, LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsBadTlvLengthErrors.setDescription("This object counts the number of Bad TLV Length Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsMalformedTlvValueErrors_Type = Counter32
_MplsLdpEntityStatsMalformedTlvValueErrors_Object = MibTableColumn
mplsLdpEntityStatsMalformedTlvValueErrors = _MplsLdpEntityStatsMalformedTlvValueErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 10),
    _MplsLdpEntityStatsMalformedTlvValueErrors_Type()
)
mplsLdpEntityStatsMalformedTlvValueErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsMalformedTlvValueErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsMalformedTlvValueErrors.setReference("RFC3036, LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsMalformedTlvValueErrors.setDescription("This object counts the number of Malformed TLV Value Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsKeepAliveTimerExpErrors_Type = Counter32
_MplsLdpEntityStatsKeepAliveTimerExpErrors_Object = MibTableColumn
mplsLdpEntityStatsKeepAliveTimerExpErrors = _MplsLdpEntityStatsKeepAliveTimerExpErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 11),
    _MplsLdpEntityStatsKeepAliveTimerExpErrors_Type()
)
mplsLdpEntityStatsKeepAliveTimerExpErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsKeepAliveTimerExpErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsKeepAliveTimerExpErrors.setReference("RFC3036, LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsKeepAliveTimerExpErrors.setDescription("This object counts the number of Session Keep Alive Timer Expired Errors detected by the session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsShutdownReceivedNotifications_Type = Counter32
_MplsLdpEntityStatsShutdownReceivedNotifications_Object = MibTableColumn
mplsLdpEntityStatsShutdownReceivedNotifications = _MplsLdpEntityStatsShutdownReceivedNotifications_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 12),
    _MplsLdpEntityStatsShutdownReceivedNotifications_Type()
)
mplsLdpEntityStatsShutdownReceivedNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsShutdownReceivedNotifications.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsShutdownReceivedNotifications.setDescription("This object counts the number of Shutdown Notifications received related to session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpEntityStatsShutdownSentNotifications_Type = Counter32
_MplsLdpEntityStatsShutdownSentNotifications_Object = MibTableColumn
mplsLdpEntityStatsShutdownSentNotifications = _MplsLdpEntityStatsShutdownSentNotifications_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 2, 4, 1, 13),
    _MplsLdpEntityStatsShutdownSentNotifications_Type()
)
mplsLdpEntityStatsShutdownSentNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsShutdownSentNotifications.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsShutdownSentNotifications.setDescription("This object counts the number of Shutdown Notfications sent related to session(s) (past and present) associated with this LDP Entity. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpEntityDiscontinuityTime.")
_MplsLdpSessionObjects_ObjectIdentity = ObjectIdentity
mplsLdpSessionObjects = _MplsLdpSessionObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3)
)
_MplsLdpPeerLastChange_Type = TimeStamp
_MplsLdpPeerLastChange_Object = MibScalar
mplsLdpPeerLastChange = _MplsLdpPeerLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 1),
    _MplsLdpPeerLastChange_Type()
)
mplsLdpPeerLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerLastChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerLastChange.setDescription("The value of sysUpTime at the time of the most recent addition or deletion to/from the mplsLdpPeerTable/mplsLdpSessionTable.")
_MplsLdpPeerTable_Object = MibTable
mplsLdpPeerTable = _MplsLdpPeerTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2)
)
if mibBuilder.loadTexts:
    mplsLdpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerTable.setDescription("Information about LDP peers known by Entities in the mplsLdpEntityTable. The information in this table is based on information from the Entity-Peer interaction during session initialization but is not appropriate for the mplsLdpSessionTable, because objects in this table may or may not be used in session establishment.")
_MplsLdpPeerEntry_Object = MibTableRow
mplsLdpPeerEntry = _MplsLdpPeerEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2, 1)
)
mplsLdpPeerEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpPeerLdpId"),
)
if mibBuilder.loadTexts:
    mplsLdpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerEntry.setDescription("Information about a single Peer which is related to a Session. This table is augmented by the mplsLdpSessionTable.")
_MplsLdpPeerLdpId_Type = MplsLdpIdentifier
_MplsLdpPeerLdpId_Object = MibTableColumn
mplsLdpPeerLdpId = _MplsLdpPeerLdpId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2, 1, 1),
    _MplsLdpPeerLdpId_Type()
)
mplsLdpPeerLdpId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpPeerLdpId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerLdpId.setDescription("The LDP identifier of this LDP Peer.")
_MplsLdpPeerLabelDistMethod_Type = MplsLabelDistributionMethod
_MplsLdpPeerLabelDistMethod_Object = MibTableColumn
mplsLdpPeerLabelDistMethod = _MplsLdpPeerLabelDistMethod_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2, 1, 2),
    _MplsLdpPeerLabelDistMethod_Type()
)
mplsLdpPeerLabelDistMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerLabelDistMethod.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerLabelDistMethod.setDescription("For any given LDP session, the method of label distribution must be specified.")


class _MplsLdpPeerPathVectorLimit_Type(Integer32):
    """Custom type mplsLdpPeerPathVectorLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpPeerPathVectorLimit_Type.__name__ = "Integer32"
_MplsLdpPeerPathVectorLimit_Object = MibTableColumn
mplsLdpPeerPathVectorLimit = _MplsLdpPeerPathVectorLimit_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2, 1, 3),
    _MplsLdpPeerPathVectorLimit_Type()
)
mplsLdpPeerPathVectorLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerPathVectorLimit.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerPathVectorLimit.setReference("RFC3036, LDP Specification, Section 2.8 Loop Dection, Section 3.4.5 Path Vector TLV.")
if mibBuilder.loadTexts:
    mplsLdpPeerPathVectorLimit.setDescription("If the value of this object is 0 (zero) then Loop Dection for Path Vectors for this Peer is disabled. Otherwise, if this object has a value greater than zero, then Loop Dection for Path Vectors for this Peer is enabled and the Path Vector Limit is this value.")
_MplsLdpPeerTransportAddrType_Type = InetAddressType
_MplsLdpPeerTransportAddrType_Object = MibTableColumn
mplsLdpPeerTransportAddrType = _MplsLdpPeerTransportAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2, 1, 4),
    _MplsLdpPeerTransportAddrType_Type()
)
mplsLdpPeerTransportAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerTransportAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerTransportAddrType.setReference("RFC3036, LDP Specification, Section 2.5.2 Transport Connection Establishment and Section 3.5.2.1 Hello Message Procedures.")
if mibBuilder.loadTexts:
    mplsLdpPeerTransportAddrType.setDescription("The type of the Internet address for the mplsLdpPeerTransportAddr object. The LDP specification describes this as being either an IPv4 Transport Address or IPv6 Transport Address which is used in opening the LDP session's TCP connection, or if the optional TLV is not present, then this is the IPv4/IPv6 source address for the UPD packet carrying the Hellos. This object specifies how the value of the mplsLdpPeerTransportAddr object should be interpreted.")
_MplsLdpPeerTransportAddr_Type = InetAddress
_MplsLdpPeerTransportAddr_Object = MibTableColumn
mplsLdpPeerTransportAddr = _MplsLdpPeerTransportAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 2, 1, 5),
    _MplsLdpPeerTransportAddr_Type()
)
mplsLdpPeerTransportAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerTransportAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerTransportAddr.setReference("RFC3036, LDP Specification, Section 2.5.2 Transport Connection Establishment and Section 3.5.2.1 Hello Message Procedures.")
if mibBuilder.loadTexts:
    mplsLdpPeerTransportAddr.setDescription("The Internet address advertised by the peer in the Hello Message or the Hello source address. The type of this address is specified by the value of the mplsLdpPeerTransportAddrType object.")
_MplsLdpSessionTable_Object = MibTable
mplsLdpSessionTable = _MplsLdpSessionTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3)
)
if mibBuilder.loadTexts:
    mplsLdpSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionTable.setDescription("A table of Sessions between the LDP Entities and LDP Peers. This table AUGMENTS the mplsLdpPeerTable. Each row in this table represents a single session.")
_MplsLdpSessionEntry_Object = MibTableRow
mplsLdpSessionEntry = _MplsLdpSessionEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1)
)
if mibBuilder.loadTexts:
    mplsLdpSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionEntry.setDescription("An entry in this table represents information on a single session between an LDP Entity and LDP Peer. The information contained in a row is read-only. Please note: the Path Vector Limit for the Session is the value which is configured in the corresponding mplsLdpEntityEntry. The Peer's Path Vector Limit is in the mplsLdpPeerPathVectorLimit object in the mplsLdpPeerTable. Values which may differ from those configured are noted in the objects of this table, the mplsLdpAtmSessionTable and the mplsLdpFrameRelaySessionTable. A value will differ if it was negotiated between the Entity and the Peer. Values may or may not be negotiated. For example, if the values are the same then no negotiation takes place. If they are negotiated, then they may differ.")
_MplsLdpSessionStateLastChange_Type = TimeStamp
_MplsLdpSessionStateLastChange_Object = MibTableColumn
mplsLdpSessionStateLastChange = _MplsLdpSessionStateLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 1),
    _MplsLdpSessionStateLastChange_Type()
)
mplsLdpSessionStateLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionStateLastChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStateLastChange.setDescription("The value of sysUpTime at the time this Session entered its current state as denoted by the mplsLdpSessionState object.")


class _MplsLdpSessionState_Type(Integer32):
    """Custom type mplsLdpSessionState based on Integer32"""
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
        *(("nonexistent", 1),
          ("initialized", 2),
          ("openrec", 3),
          ("opensent", 4),
          ("operational", 5))
    )


_MplsLdpSessionState_Type.__name__ = "Integer32"
_MplsLdpSessionState_Object = MibTableColumn
mplsLdpSessionState = _MplsLdpSessionState_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 2),
    _MplsLdpSessionState_Type()
)
mplsLdpSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionState.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionState.setReference("RFC3036, LDP Specification, Section 2.5.4, Initialization State Machine.")
if mibBuilder.loadTexts:
    mplsLdpSessionState.setDescription("The current state of the session, all of the states 1 to 5 are based on the state machine for session negotiation behavior.")


class _MplsLdpSessionRole_Type(Integer32):
    """Custom type mplsLdpSessionRole based on Integer32"""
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
          ("active", 2),
          ("passive", 3))
    )


_MplsLdpSessionRole_Type.__name__ = "Integer32"
_MplsLdpSessionRole_Object = MibTableColumn
mplsLdpSessionRole = _MplsLdpSessionRole_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 3),
    _MplsLdpSessionRole_Type()
)
mplsLdpSessionRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionRole.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionRole.setReference("RFC3036, LDP Specification, Section 2.5.3., Session Initialization")
if mibBuilder.loadTexts:
    mplsLdpSessionRole.setDescription("During session establishment the LSR/LER takes either the active role or the passive role based on address comparisons. This object indicates whether this LSR/LER was behaving in an active role or passive role during this session's establishment. The value of unknown(1), indicates that the role is not able to be determined at the present time.")


class _MplsLdpSessionProtocolVersion_Type(Unsigned32):
    """Custom type mplsLdpSessionProtocolVersion based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpSessionProtocolVersion_Type.__name__ = "Unsigned32"
_MplsLdpSessionProtocolVersion_Object = MibTableColumn
mplsLdpSessionProtocolVersion = _MplsLdpSessionProtocolVersion_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 4),
    _MplsLdpSessionProtocolVersion_Type()
)
mplsLdpSessionProtocolVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionProtocolVersion.setReference("RFC3036, LDP Specification, Section 3.5.3, Initialization Message.")
if mibBuilder.loadTexts:
    mplsLdpSessionProtocolVersion.setDescription("The version of the LDP Protocol which this session is using. This is the version of the LDP protocol which has been negotiated during session initialization.")
_MplsLdpSessionKeepAliveHoldTimeRem_Type = TimeInterval
_MplsLdpSessionKeepAliveHoldTimeRem_Object = MibTableColumn
mplsLdpSessionKeepAliveHoldTimeRem = _MplsLdpSessionKeepAliveHoldTimeRem_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 5),
    _MplsLdpSessionKeepAliveHoldTimeRem_Type()
)
mplsLdpSessionKeepAliveHoldTimeRem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveHoldTimeRem.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveHoldTimeRem.setDescription("The keep alive hold time remaining for this session.")


class _MplsLdpSessionKeepAliveTime_Type(Unsigned32):
    """Custom type mplsLdpSessionKeepAliveTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpSessionKeepAliveTime_Type.__name__ = "Unsigned32"
_MplsLdpSessionKeepAliveTime_Object = MibTableColumn
mplsLdpSessionKeepAliveTime = _MplsLdpSessionKeepAliveTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 6),
    _MplsLdpSessionKeepAliveTime_Type()
)
mplsLdpSessionKeepAliveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveTime.setUnits("seconds")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveTime.setReference("RFC3036, LDP Specification, Section 3.5.3, Initialization Message.")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveTime.setDescription("The negotiated KeepAlive Time which represents the amount of seconds between keep alive messages. The mplsLdpEntityKeepAliveHoldTimer related to this Session is the value that was proposed as the KeepAlive Time for this session. This value is negotiated during session initialization between the entity's proposed value (i.e., the value configured in mplsLdpEntityKeepAliveHoldTimer) and the peer's proposed KeepAlive Hold Timer value. This value is the smaller of the two proposed values.")


class _MplsLdpSessionMaxPduLength_Type(Unsigned32):
    """Custom type mplsLdpSessionMaxPduLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpSessionMaxPduLength_Type.__name__ = "Unsigned32"
_MplsLdpSessionMaxPduLength_Object = MibTableColumn
mplsLdpSessionMaxPduLength = _MplsLdpSessionMaxPduLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 7),
    _MplsLdpSessionMaxPduLength_Type()
)
mplsLdpSessionMaxPduLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionMaxPduLength.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionMaxPduLength.setUnits("octets")
if mibBuilder.loadTexts:
    mplsLdpSessionMaxPduLength.setReference("RFC3036, LDP Specification, Section 3.5.3, Initialization Message.")
if mibBuilder.loadTexts:
    mplsLdpSessionMaxPduLength.setDescription("The value of maximum allowable length for LDP PDUs for this session. This value may have been negotiated during the Session Initialization. This object is related to the mplsLdpEntityMaxPduLength object. The mplsLdpEntityMaxPduLength object specifies the requested LDP PDU length, and this object reflects the negotiated LDP PDU length between the Entity and the Peer.")
_MplsLdpSessionDiscontinuityTime_Type = TimeStamp
_MplsLdpSessionDiscontinuityTime_Object = MibTableColumn
mplsLdpSessionDiscontinuityTime = _MplsLdpSessionDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 3, 1, 8),
    _MplsLdpSessionDiscontinuityTime_Type()
)
mplsLdpSessionDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this session's counters suffered a discontinuity. The relevant counters are the specific instances associated with this session of any Counter32 object contained in the mplsLdpSessionStatsTable. The initial value of this object is the value of sysUpTime when the entry was created in this table. Also, a command generator can distinguish when a session between a given Entity and Peer goes away and a new session is established. This value would change and thus indicate to the command generator that this is a different session.")
_MplsLdpSessionStatsTable_Object = MibTable
mplsLdpSessionStatsTable = _MplsLdpSessionStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 4)
)
if mibBuilder.loadTexts:
    mplsLdpSessionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsTable.setDescription("A table of statistics for Sessions between LDP Entities and LDP Peers. This table AUGMENTS the mplsLdpPeerTable.")
_MplsLdpSessionStatsEntry_Object = MibTableRow
mplsLdpSessionStatsEntry = _MplsLdpSessionStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 4, 1)
)
if mibBuilder.loadTexts:
    mplsLdpSessionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsEntry.setDescription("An entry in this table represents statistical information on a single session between an LDP Entity and LDP Peer.")
_MplsLdpSessionStatsUnknownMesTypeErrors_Type = Counter32
_MplsLdpSessionStatsUnknownMesTypeErrors_Object = MibTableColumn
mplsLdpSessionStatsUnknownMesTypeErrors = _MplsLdpSessionStatsUnknownMesTypeErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 4, 1, 1),
    _MplsLdpSessionStatsUnknownMesTypeErrors_Type()
)
mplsLdpSessionStatsUnknownMesTypeErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownMesTypeErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownMesTypeErrors.setDescription("This object counts the number of Unknown Message Type Errors detected by this LSR/LER during this session. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpSessionDiscontinuityTime.")
_MplsLdpSessionStatsUnknownTlvErrors_Type = Counter32
_MplsLdpSessionStatsUnknownTlvErrors_Object = MibTableColumn
mplsLdpSessionStatsUnknownTlvErrors = _MplsLdpSessionStatsUnknownTlvErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 4, 1, 2),
    _MplsLdpSessionStatsUnknownTlvErrors_Type()
)
mplsLdpSessionStatsUnknownTlvErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownTlvErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownTlvErrors.setDescription("This object counts the number of Unknown TLV Errors detected by this LSR/LER during this session. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpSessionDiscontinuityTime.")
_MplsLdpHelloAdjacencyObjects_ObjectIdentity = ObjectIdentity
mplsLdpHelloAdjacencyObjects = _MplsLdpHelloAdjacencyObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5)
)
_MplsLdpHelloAdjacencyTable_Object = MibTable
mplsLdpHelloAdjacencyTable = _MplsLdpHelloAdjacencyTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5, 1)
)
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyTable.setDescription("A table of Hello Adjacencies for Sessions.")
_MplsLdpHelloAdjacencyEntry_Object = MibTableRow
mplsLdpHelloAdjacencyEntry = _MplsLdpHelloAdjacencyEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5, 1, 1)
)
mplsLdpHelloAdjacencyEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpHelloAdjacencyIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyEntry.setDescription("Each row represents a single LDP Hello Adjacency. An LDP Session can have one or more Hello Adjacencies.")


class _MplsLdpHelloAdjacencyIndex_Type(Unsigned32):
    """Custom type mplsLdpHelloAdjacencyIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpHelloAdjacencyIndex_Type.__name__ = "Unsigned32"
_MplsLdpHelloAdjacencyIndex_Object = MibTableColumn
mplsLdpHelloAdjacencyIndex = _MplsLdpHelloAdjacencyIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5, 1, 1, 1),
    _MplsLdpHelloAdjacencyIndex_Type()
)
mplsLdpHelloAdjacencyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyIndex.setDescription("An identifier for this specific adjacency.")
_MplsLdpHelloAdjacencyHoldTimeRem_Type = TimeInterval
_MplsLdpHelloAdjacencyHoldTimeRem_Object = MibTableColumn
mplsLdpHelloAdjacencyHoldTimeRem = _MplsLdpHelloAdjacencyHoldTimeRem_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5, 1, 1, 2),
    _MplsLdpHelloAdjacencyHoldTimeRem_Type()
)
mplsLdpHelloAdjacencyHoldTimeRem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTimeRem.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTimeRem.setUnits("seconds")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTimeRem.setDescription("If the value of this object is 65535, this means that the hold time is infinite (i.e., wait forever). Otherwise, the time remaining for this Hello Adjacency to receive its next Hello Message. This interval will change when the 'next' Hello Message which corresponds to this Hello Adjacency is received unless it is infinite.")


class _MplsLdpHelloAdjacencyHoldTime_Type(Unsigned32):
    """Custom type mplsLdpHelloAdjacencyHoldTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsLdpHelloAdjacencyHoldTime_Type.__name__ = "Unsigned32"
_MplsLdpHelloAdjacencyHoldTime_Object = MibTableColumn
mplsLdpHelloAdjacencyHoldTime = _MplsLdpHelloAdjacencyHoldTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5, 1, 1, 3),
    _MplsLdpHelloAdjacencyHoldTime_Type()
)
mplsLdpHelloAdjacencyHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTime.setReference("RFC3036, LDP Specification, Section 3.5.2 Hello Message")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTime.setDescription("The Hello hold time which is negotiated between the Entity and the Peer. The entity associated with this Hello Adjacency issues a proposed Hello Hold Time value in the mplsLdpEntityHelloHoldTimer object. The peer also proposes a value and this object represents the negotiated value. A value of 0 means the default, which is 15 seconds for Link Hellos and 45 seconds for Targeted Hellos. A value of 65535 indicates an infinite hold time.")


class _MplsLdpHelloAdjacencyType_Type(Integer32):
    """Custom type mplsLdpHelloAdjacencyType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("link", 1),
          ("targeted", 2))
    )


_MplsLdpHelloAdjacencyType_Type.__name__ = "Integer32"
_MplsLdpHelloAdjacencyType_Object = MibTableColumn
mplsLdpHelloAdjacencyType = _MplsLdpHelloAdjacencyType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 5, 1, 1, 4),
    _MplsLdpHelloAdjacencyType_Type()
)
mplsLdpHelloAdjacencyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyType.setDescription("This adjacency is the result of a 'link' hello if the value of this object is link(1). Otherwise, it is a result of a 'targeted' hello, targeted(2).")
_MplsInSegmentLdpLspTable_Object = MibTable
mplsInSegmentLdpLspTable = _MplsInSegmentLdpLspTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 6)
)
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspTable.setDescription("A table of LDP LSP's which map to the mplsInSegmentTable in the MPLS-LSR-STD-MIB module.")
_MplsInSegmentLdpLspEntry_Object = MibTableRow
mplsInSegmentLdpLspEntry = _MplsInSegmentLdpLspEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 6, 1)
)
mplsInSegmentLdpLspEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsInSegmentLdpLspIndex"),
)
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspEntry.setDescription("An entry in this table represents information on a single LDP LSP which is represented by a session's index triple (mplsLdpEntityLdpId, mplsLdpEntityIndex, mplsLdpPeerLdpId) AND the index for the mplsInSegmentTable (mplsInSegmentLdpLspLabelIndex) from the MPLS-LSR-STD-MIB. The information contained in a row is read-only.")
_MplsInSegmentLdpLspIndex_Type = MplsIndexType
_MplsInSegmentLdpLspIndex_Object = MibTableColumn
mplsInSegmentLdpLspIndex = _MplsInSegmentLdpLspIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 6, 1, 1),
    _MplsInSegmentLdpLspIndex_Type()
)
mplsInSegmentLdpLspIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspIndex.setDescription("This contains the same value as the mplsInSegmentIndex in the MPLS-LSR-STD-MIB's mplsInSegmentTable.")
_MplsInSegmentLdpLspLabelType_Type = MplsLdpLabelType
_MplsInSegmentLdpLspLabelType_Object = MibTableColumn
mplsInSegmentLdpLspLabelType = _MplsInSegmentLdpLspLabelType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 6, 1, 2),
    _MplsInSegmentLdpLspLabelType_Type()
)
mplsInSegmentLdpLspLabelType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspLabelType.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspLabelType.setDescription("The Layer 2 Label Type.")
_MplsInSegmentLdpLspType_Type = MplsLspType
_MplsInSegmentLdpLspType_Object = MibTableColumn
mplsInSegmentLdpLspType = _MplsInSegmentLdpLspType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 6, 1, 3),
    _MplsInSegmentLdpLspType_Type()
)
mplsInSegmentLdpLspType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspType.setStatus("current")
if mibBuilder.loadTexts:
    mplsInSegmentLdpLspType.setDescription("The type of LSP connection.")
_MplsOutSegmentLdpLspTable_Object = MibTable
mplsOutSegmentLdpLspTable = _MplsOutSegmentLdpLspTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 7)
)
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspTable.setDescription("A table of LDP LSP's which map to the mplsOutSegmentTable in the MPLS-LSR-STD-MIB.")
_MplsOutSegmentLdpLspEntry_Object = MibTableRow
mplsOutSegmentLdpLspEntry = _MplsOutSegmentLdpLspEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 7, 1)
)
mplsOutSegmentLdpLspEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsOutSegmentLdpLspIndex"),
)
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspEntry.setDescription("An entry in this table represents information on a single LDP LSP which is represented by a session's index triple (mplsLdpEntityLdpId, mplsLdpEntityIndex, mplsLdpPeerLdpId) AND the index (mplsOutSegmentLdpLspIndex) for the mplsOutSegmentTable. The information contained in a row is read-only.")
_MplsOutSegmentLdpLspIndex_Type = MplsIndexType
_MplsOutSegmentLdpLspIndex_Object = MibTableColumn
mplsOutSegmentLdpLspIndex = _MplsOutSegmentLdpLspIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 7, 1, 1),
    _MplsOutSegmentLdpLspIndex_Type()
)
mplsOutSegmentLdpLspIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspIndex.setDescription("This contains the same value as the mplsOutSegmentIndex in the MPLS-LSR-STD-MIB's mplsOutSegmentTable.")
_MplsOutSegmentLdpLspLabelType_Type = MplsLdpLabelType
_MplsOutSegmentLdpLspLabelType_Object = MibTableColumn
mplsOutSegmentLdpLspLabelType = _MplsOutSegmentLdpLspLabelType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 7, 1, 2),
    _MplsOutSegmentLdpLspLabelType_Type()
)
mplsOutSegmentLdpLspLabelType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspLabelType.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspLabelType.setDescription("The Layer 2 Label Type.")
_MplsOutSegmentLdpLspType_Type = MplsLspType
_MplsOutSegmentLdpLspType_Object = MibTableColumn
mplsOutSegmentLdpLspType = _MplsOutSegmentLdpLspType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 7, 1, 3),
    _MplsOutSegmentLdpLspType_Type()
)
mplsOutSegmentLdpLspType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspType.setStatus("current")
if mibBuilder.loadTexts:
    mplsOutSegmentLdpLspType.setDescription("The type of LSP connection.")
_MplsFecObjects_ObjectIdentity = ObjectIdentity
mplsFecObjects = _MplsFecObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8)
)
_MplsFecLastChange_Type = TimeStamp
_MplsFecLastChange_Object = MibScalar
mplsFecLastChange = _MplsFecLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 1),
    _MplsFecLastChange_Type()
)
mplsFecLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsFecLastChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecLastChange.setDescription("The value of sysUpTime at the time of the most recent addition/deletion of an entry to/from the mplsLdpFectTable or the most recent change in values to any objects in the mplsLdpFecTable. If no such changes have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_MplsFecIndexNext_Type = IndexIntegerNextFree
_MplsFecIndexNext_Object = MibScalar
mplsFecIndexNext = _MplsFecIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 2),
    _MplsFecIndexNext_Type()
)
mplsFecIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsFecIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecIndexNext.setDescription("This object contains an appropriate value to be used for mplsFecIndex when creating entries in the mplsFecTable. The value 0 indicates that no unassigned entries are available.")
_MplsFecTable_Object = MibTable
mplsFecTable = _MplsFecTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3)
)
if mibBuilder.loadTexts:
    mplsFecTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecTable.setDescription("This table represents the FEC (Forwarding Equivalence Class) Information associated with an LSP.")
_MplsFecEntry_Object = MibTableRow
mplsFecEntry = _MplsFecEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1)
)
mplsFecEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsFecIndex"),
)
if mibBuilder.loadTexts:
    mplsFecEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecEntry.setDescription("Each row represents a single FEC Element.")
_MplsFecIndex_Type = IndexInteger
_MplsFecIndex_Object = MibTableColumn
mplsFecIndex = _MplsFecIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 1),
    _MplsFecIndex_Type()
)
mplsFecIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsFecIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecIndex.setDescription("The index which uniquely identifies this entry.")


class _MplsFecType_Type(Integer32):
    """Custom type mplsFecType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("prefix", 1),
          ("hostAddress", 2))
    )


_MplsFecType_Type.__name__ = "Integer32"
_MplsFecType_Object = MibTableColumn
mplsFecType = _MplsFecType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 2),
    _MplsFecType_Type()
)
mplsFecType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsFecType.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecType.setReference("RFC3036, Section 3.4.1. FEC TLV.")
if mibBuilder.loadTexts:
    mplsFecType.setDescription("The type of the FEC. If the value of this object is 'prefix(1)' then the FEC type described by this row is an address prefix. If the value of this object is 'hostAddress(2)' then the FEC type described by this row is a host address.")


class _MplsFecAddrPrefixLength_Type(InetAddressPrefixLength):
    """Custom type mplsFecAddrPrefixLength based on InetAddressPrefixLength"""
    defaultValue = 0


_MplsFecAddrPrefixLength_Type.__name__ = "InetAddressPrefixLength"
_MplsFecAddrPrefixLength_Object = MibTableColumn
mplsFecAddrPrefixLength = _MplsFecAddrPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 3),
    _MplsFecAddrPrefixLength_Type()
)
mplsFecAddrPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsFecAddrPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecAddrPrefixLength.setReference("RFC3036, Section 3.4.1. FEC TLV.")
if mibBuilder.loadTexts:
    mplsFecAddrPrefixLength.setDescription("If the value of the 'mplsFecType' is 'hostAddress(2)' then this object is undefined. If the value of 'mplsFecType' is 'prefix(1)' then the value of this object is the length in bits of the address prefix represented by 'mplsFecAddr', or zero. If the value of this object is zero, this indicates that the prefix matches all addresses. In this case the address prefix MUST also be zero (i.e., 'mplsFecAddr' should have the value of zero.)")
_MplsFecAddrType_Type = InetAddressType
_MplsFecAddrType_Object = MibTableColumn
mplsFecAddrType = _MplsFecAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 4),
    _MplsFecAddrType_Type()
)
mplsFecAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsFecAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecAddrType.setReference("RFC3036, Section 3.4.1. FEC TLV.")
if mibBuilder.loadTexts:
    mplsFecAddrType.setDescription("The value of this object is the type of the Internet address. The value of this object, decides how the value of the mplsFecAddr object is interpreted.")
_MplsFecAddr_Type = InetAddress
_MplsFecAddr_Object = MibTableColumn
mplsFecAddr = _MplsFecAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 5),
    _MplsFecAddr_Type()
)
mplsFecAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsFecAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecAddr.setReference("RFC3036, Section 3.4.1 FEC TLV.")
if mibBuilder.loadTexts:
    mplsFecAddr.setDescription("The value of this object is interpreted based on the value of the 'mplsFecAddrType' object. This address is then further interpretted as an being used with the address prefix, or as the host address. This further interpretation is indicated by the 'mplsFecType' object. In other words, the FEC element is populated according to the Prefix FEC Element value encoding, or the Host Address FEC Element encoding.")


class _MplsFecStorageType_Type(StorageType):
    """Custom type mplsFecStorageType based on StorageType"""
    defaultValue = 3


_MplsFecStorageType_Type.__name__ = "StorageType"
_MplsFecStorageType_Object = MibTableColumn
mplsFecStorageType = _MplsFecStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 6),
    _MplsFecStorageType_Type()
)
mplsFecStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsFecStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent(4)' need not allow write-access to any columnar objects in the row.")
_MplsFecRowStatus_Type = RowStatus
_MplsFecRowStatus_Object = MibTableColumn
mplsFecRowStatus = _MplsFecRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 8, 3, 1, 7),
    _MplsFecRowStatus_Type()
)
mplsFecRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsFecRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsFecRowStatus.setDescription("The status of this conceptual row. If the value of this object is 'active(1)', then none of the writable objects of this entry can be modified, except to set this object to 'destroy(6)'. NOTE: if this row is being referenced by any entry in the mplsLdpLspFecTable, then a request to destroy this row, will result in an inconsistentValue error.")
_MplsLdpLspFecLastChange_Type = TimeStamp
_MplsLdpLspFecLastChange_Object = MibScalar
mplsLdpLspFecLastChange = _MplsLdpLspFecLastChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 9),
    _MplsLdpLspFecLastChange_Type()
)
mplsLdpLspFecLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLspFecLastChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecLastChange.setDescription("The value of sysUpTime at the time of the most recent addition/deletion of an entry to/from the mplsLdpLspFecTable or the most recent change in values to any objects in the mplsLdpLspFecTable. If no such changes have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_MplsLdpLspFecTable_Object = MibTable
mplsLdpLspFecTable = _MplsLdpLspFecTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10)
)
if mibBuilder.loadTexts:
    mplsLdpLspFecTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecTable.setDescription("A table which shows the relationship between LDP LSPs and FECs. Each row represents a single LDP LSP to FEC association.")
_MplsLdpLspFecEntry_Object = MibTableRow
mplsLdpLspFecEntry = _MplsLdpLspFecEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10, 1)
)
mplsLdpLspFecEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpLspFecSegment"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpLspFecSegmentIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpLspFecIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpLspFecEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecEntry.setDescription("An entry represents a LDP LSP to FEC association.")


class _MplsLdpLspFecSegment_Type(Integer32):
    """Custom type mplsLdpLspFecSegment based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inSegment", 1),
          ("outSegment", 2))
    )


_MplsLdpLspFecSegment_Type.__name__ = "Integer32"
_MplsLdpLspFecSegment_Object = MibTableColumn
mplsLdpLspFecSegment = _MplsLdpLspFecSegment_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10, 1, 1),
    _MplsLdpLspFecSegment_Type()
)
mplsLdpLspFecSegment.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpLspFecSegment.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecSegment.setDescription("If the value is inSegment(1), then this indicates that the following index, mplsLdpLspFecSegmentIndex, contains the same value as the mplsInSegmentLdpLspIndex. Otherwise, if the value of this object is outSegment(2), then this indicates that following index, mplsLdpLspFecSegmentIndex, contains the same value as the mplsOutSegmentLdpLspIndex.")
_MplsLdpLspFecSegmentIndex_Type = MplsIndexType
_MplsLdpLspFecSegmentIndex_Object = MibTableColumn
mplsLdpLspFecSegmentIndex = _MplsLdpLspFecSegmentIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10, 1, 2),
    _MplsLdpLspFecSegmentIndex_Type()
)
mplsLdpLspFecSegmentIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpLspFecSegmentIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecSegmentIndex.setDescription("This index is interpretted by using the value of the mplsLdpLspFecSegment. If the mplsLdpLspFecSegment is inSegment(1), then this index has the same value as mplsInSegmentLdpLspIndex. If the mplsLdpLspFecSegment is outSegment(2), then this index has the same value as mplsOutSegmentLdpLspIndex.")
_MplsLdpLspFecIndex_Type = IndexInteger
_MplsLdpLspFecIndex_Object = MibTableColumn
mplsLdpLspFecIndex = _MplsLdpLspFecIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10, 1, 3),
    _MplsLdpLspFecIndex_Type()
)
mplsLdpLspFecIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpLspFecIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecIndex.setDescription("This index identifies the FEC entry in the mplsFecTable associated with this session. In other words, the value of this index is the same as the value of the mplsFecIndex that denotes the FEC associated with this Session.")


class _MplsLdpLspFecStorageType_Type(StorageType):
    """Custom type mplsLdpLspFecStorageType based on StorageType"""
    defaultValue = 3


_MplsLdpLspFecStorageType_Type.__name__ = "StorageType"
_MplsLdpLspFecStorageType_Object = MibTableColumn
mplsLdpLspFecStorageType = _MplsLdpLspFecStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10, 1, 4),
    _MplsLdpLspFecStorageType_Type()
)
mplsLdpLspFecStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpLspFecStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent(4)' need not allow write-access to any columnar objects in the row.")
_MplsLdpLspFecRowStatus_Type = RowStatus
_MplsLdpLspFecRowStatus_Object = MibTableColumn
mplsLdpLspFecRowStatus = _MplsLdpLspFecRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 10, 1, 5),
    _MplsLdpLspFecRowStatus_Type()
)
mplsLdpLspFecRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpLspFecRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspFecRowStatus.setDescription("The status of this conceptual row. If the value of this object is 'active(1)', then none of the writable objects of this entry can be modified. The Agent should delete this row when the session ceases to exist. If an operator wants to associate the session with a different FEC, the recommended procedure is (as described in detail in the section entitled, 'Changing Values After Session Establishment', and again described in the DESCRIPTION clause of the mplsLdpEntityAdminStatus object) is to set the mplsLdpEntityAdminStatus to down, thereby explicitly causing a session to be torn down. This will also cause this entry to be deleted. Then, set the mplsLdpEntityAdminStatus to enable which enables a new session to be initiated. Once the session is initiated, an entry may be added to this table to associate the new session with a FEC.")
_MplsLdpSessionPeerAddrTable_Object = MibTable
mplsLdpSessionPeerAddrTable = _MplsLdpSessionPeerAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 11)
)
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddrTable.setDescription("This table 'extends' the mplsLdpSessionTable. This table is used to store Label Address Information from Label Address Messages received by this LSR from Peers. This table is read-only and should be updated when Label Withdraw Address Messages are received, i.e., Rows should be deleted as appropriate. NOTE: since more than one address may be contained in a Label Address Message, this table 'sparse augments', the mplsLdpSessionTable's information.")
_MplsLdpSessionPeerAddrEntry_Object = MibTableRow
mplsLdpSessionPeerAddrEntry = _MplsLdpSessionPeerAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 11, 1)
)
mplsLdpSessionPeerAddrEntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpSessionPeerAddrIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddrEntry.setDescription("An entry in this table represents information on a session's single next hop address which was advertised in an Address Message from the LDP peer. The information contained in a row is read-only.")


class _MplsLdpSessionPeerAddrIndex_Type(Unsigned32):
    """Custom type mplsLdpSessionPeerAddrIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpSessionPeerAddrIndex_Type.__name__ = "Unsigned32"
_MplsLdpSessionPeerAddrIndex_Object = MibTableColumn
mplsLdpSessionPeerAddrIndex = _MplsLdpSessionPeerAddrIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 11, 1, 1),
    _MplsLdpSessionPeerAddrIndex_Type()
)
mplsLdpSessionPeerAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddrIndex.setDescription("An index which uniquely identifies this entry within a given session.")
_MplsLdpSessionPeerNextHopAddrType_Type = InetAddressType
_MplsLdpSessionPeerNextHopAddrType_Object = MibTableColumn
mplsLdpSessionPeerNextHopAddrType = _MplsLdpSessionPeerNextHopAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 11, 1, 2),
    _MplsLdpSessionPeerNextHopAddrType_Type()
)
mplsLdpSessionPeerNextHopAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddrType.setDescription("The internetwork layer address type of this Next Hop Address as specified in the Label Address Message associated with this Session. The value of this object indicates how to interpret the value of mplsLdpSessionPeerNextHopAddr.")
_MplsLdpSessionPeerNextHopAddr_Type = InetAddress
_MplsLdpSessionPeerNextHopAddr_Object = MibTableColumn
mplsLdpSessionPeerNextHopAddr = _MplsLdpSessionPeerNextHopAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 1, 3, 11, 1, 3),
    _MplsLdpSessionPeerNextHopAddr_Type()
)
mplsLdpSessionPeerNextHopAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddr.setReference("RFC3036, Section 2.7. LDP Identifiers and Next Hop Addresses")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddr.setDescription("The next hop address. The type of this address is specified by the value of the mplsLdpSessionPeerNextHopAddrType.")
_MplsLdpConformance_ObjectIdentity = ObjectIdentity
mplsLdpConformance = _MplsLdpConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2)
)
_MplsLdpGroups_ObjectIdentity = ObjectIdentity
mplsLdpGroups = _MplsLdpGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 1)
)
_MplsLdpCompliances_ObjectIdentity = ObjectIdentity
mplsLdpCompliances = _MplsLdpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 2)
)
mplsLdpEntityEntry.registerAugmentions(
    ("MPLS-LDP-STD-MIB",
     "mplsLdpEntityStatsEntry")
)
mplsLdpEntityStatsEntry.setIndexNames(*mplsLdpEntityEntry.getIndexNames())
mplsLdpPeerEntry.registerAugmentions(
    ("MPLS-LDP-STD-MIB",
     "mplsLdpSessionEntry")
)
mplsLdpSessionEntry.setIndexNames(*mplsLdpPeerEntry.getIndexNames())
mplsLdpPeerEntry.registerAugmentions(
    ("MPLS-LDP-STD-MIB",
     "mplsLdpSessionStatsEntry")
)
mplsLdpSessionStatsEntry.setIndexNames(*mplsLdpPeerEntry.getIndexNames())

# Managed Objects groups

mplsLdpGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 1, 1)
)
mplsLdpGeneralGroup.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpLsrId"),
        ("MPLS-LDP-STD-MIB", "mplsLdpLsrLoopDetectionCapable"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityLastChange"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityIndexNext"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityProtocolVersion"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityAdminStatus"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityOperStatus"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityTcpPort"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityUdpDscPort"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityMaxPduLength"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityKeepAliveHoldTimer"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityHelloHoldTimer"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityInitSessionThreshold"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityLabelDistMethod"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityLabelRetentionMode"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityPathVectorLimit"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityHopCountLimit"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityTransportAddrKind"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityTargetPeer"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityTargetPeerAddrType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityTargetPeerAddr"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityLabelType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityDiscontinuityTime"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStorageType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityRowStatus"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsSessionAttempts"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsSessionRejectedNoHelloErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsSessionRejectedAdErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsSessionRejectedMaxPduErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsSessionRejectedLRErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsBadLdpIdentifierErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsBadPduLengthErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsBadMessageLengthErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsBadTlvLengthErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsMalformedTlvValueErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsKeepAliveTimerExpErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsShutdownReceivedNotifications"),
        ("MPLS-LDP-STD-MIB", "mplsLdpEntityStatsShutdownSentNotifications"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPeerLastChange"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPeerLabelDistMethod"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPeerPathVectorLimit"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPeerTransportAddrType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPeerTransportAddr"),
        ("MPLS-LDP-STD-MIB", "mplsLdpHelloAdjacencyHoldTimeRem"),
        ("MPLS-LDP-STD-MIB", "mplsLdpHelloAdjacencyHoldTime"),
        ("MPLS-LDP-STD-MIB", "mplsLdpHelloAdjacencyType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStateLastChange"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionState"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionRole"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionProtocolVersion"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionKeepAliveHoldTimeRem"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionKeepAliveTime"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionMaxPduLength"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionDiscontinuityTime"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStatsUnknownMesTypeErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStatsUnknownTlvErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionPeerNextHopAddrType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionPeerNextHopAddr"),
        ("MPLS-LDP-STD-MIB", "mplsFecLastChange"),
        ("MPLS-LDP-STD-MIB", "mplsFecIndexNext"),
        ("MPLS-LDP-STD-MIB", "mplsFecType"),
        ("MPLS-LDP-STD-MIB", "mplsFecAddrType"),
        ("MPLS-LDP-STD-MIB", "mplsFecAddr"),
        ("MPLS-LDP-STD-MIB", "mplsFecAddrPrefixLength"),
        ("MPLS-LDP-STD-MIB", "mplsFecStorageType"),
        ("MPLS-LDP-STD-MIB", "mplsFecRowStatus"))
)
if mibBuilder.loadTexts:
    mplsLdpGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpGeneralGroup.setDescription("Objects that apply to all MPLS LDP implementations.")

mplsLdpLspGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 1, 2)
)
mplsLdpLspGroup.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsInSegmentLdpLspLabelType"),
        ("MPLS-LDP-STD-MIB", "mplsInSegmentLdpLspType"),
        ("MPLS-LDP-STD-MIB", "mplsOutSegmentLdpLspLabelType"),
        ("MPLS-LDP-STD-MIB", "mplsOutSegmentLdpLspType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpLspFecLastChange"),
        ("MPLS-LDP-STD-MIB", "mplsLdpLspFecStorageType"),
        ("MPLS-LDP-STD-MIB", "mplsLdpLspFecRowStatus"))
)
if mibBuilder.loadTexts:
    mplsLdpLspGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLspGroup.setDescription("These objects are for LDP implementations which interface to the Label Information Base (LIB) in the MPLS-LSR-STD-MIB. The LIB is represented in the mplsInSegmentTable, mplsOutSegmentTable and mplsXCTable.")


# Notification objects

mplsLdpInitSessionThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 0, 1)
)
mplsLdpInitSessionThresholdExceeded.setObjects(
    ("MPLS-LDP-STD-MIB", "mplsLdpEntityInitSessionThreshold")
)
if mibBuilder.loadTexts:
    mplsLdpInitSessionThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpInitSessionThresholdExceeded.setDescription("This notification is generated when the value of the 'mplsLdpEntityInitSessionThreshold' object is not zero, and the number of Session Initialization messages exceeds the value of the 'mplsLdpEntityInitSessionThreshold' object.")

mplsLdpPathVectorLimitMismatch = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 0, 2)
)
mplsLdpPathVectorLimitMismatch.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpEntityPathVectorLimit"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPeerPathVectorLimit"))
)
if mibBuilder.loadTexts:
    mplsLdpPathVectorLimitMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpPathVectorLimitMismatch.setDescription("This notification is sent when the 'mplsLdpEntityPathVectorLimit' does NOT match the value of the 'mplsLdpPeerPathVectorLimit' for a specific Entity.")

mplsLdpSessionUp = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 0, 3)
)
mplsLdpSessionUp.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpSessionState"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionDiscontinuityTime"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStatsUnknownMesTypeErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStatsUnknownTlvErrors"))
)
if mibBuilder.loadTexts:
    mplsLdpSessionUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpSessionUp.setDescription("If this notification is sent when the value of 'mplsLdpSessionState' enters the 'operational(5)' state.")

mplsLdpSessionDown = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 0, 4)
)
mplsLdpSessionDown.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpSessionState"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionDiscontinuityTime"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStatsUnknownMesTypeErrors"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionStatsUnknownTlvErrors"))
)
if mibBuilder.loadTexts:
    mplsLdpSessionDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpSessionDown.setDescription("This notification is sent when the value of 'mplsLdpSessionState' leaves the 'operational(5)' state.")


# Notifications groups

mplsLdpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 1, 3)
)
mplsLdpNotificationsGroup.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpInitSessionThresholdExceeded"),
        ("MPLS-LDP-STD-MIB", "mplsLdpPathVectorLimitMismatch"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionUp"),
        ("MPLS-LDP-STD-MIB", "mplsLdpSessionDown"))
)
if mibBuilder.loadTexts:
    mplsLdpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpNotificationsGroup.setDescription("The notification for an MPLS LDP implementation.")


# Agent capabilities


# Module compliance

mplsLdpModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 2, 1)
)
mplsLdpModuleFullCompliance.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpGeneralGroup"),
        ("MPLS-LDP-STD-MIB", "mplsLdpNotificationsGroup"),
        ("MPLS-LDP-STD-MIB", "mplsLdpLspGroup"))
)
if mibBuilder.loadTexts:
    mplsLdpModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpModuleFullCompliance.setDescription("The Module is implemented with support for read-create and read-write. In other words, both monitoring and configuration are available when using this MODULE-COMPLIANCE.")

mplsLdpModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 166, 4, 2, 2, 2)
)
mplsLdpModuleReadOnlyCompliance.setObjects(
      *(("MPLS-LDP-STD-MIB", "mplsLdpGeneralGroup"),
        ("MPLS-LDP-STD-MIB", "mplsLdpNotificationsGroup"),
        ("MPLS-LDP-STD-MIB", "mplsLdpLspGroup"))
)
if mibBuilder.loadTexts:
    mplsLdpModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpModuleReadOnlyCompliance.setDescription("The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-LDP-STD-MIB",
    **{"mplsLdpStdMIB": mplsLdpStdMIB,
       "mplsLdpNotifications": mplsLdpNotifications,
       "mplsLdpInitSessionThresholdExceeded": mplsLdpInitSessionThresholdExceeded,
       "mplsLdpPathVectorLimitMismatch": mplsLdpPathVectorLimitMismatch,
       "mplsLdpSessionUp": mplsLdpSessionUp,
       "mplsLdpSessionDown": mplsLdpSessionDown,
       "mplsLdpObjects": mplsLdpObjects,
       "mplsLdpLsrObjects": mplsLdpLsrObjects,
       "mplsLdpLsrId": mplsLdpLsrId,
       "mplsLdpLsrLoopDetectionCapable": mplsLdpLsrLoopDetectionCapable,
       "mplsLdpEntityObjects": mplsLdpEntityObjects,
       "mplsLdpEntityLastChange": mplsLdpEntityLastChange,
       "mplsLdpEntityIndexNext": mplsLdpEntityIndexNext,
       "mplsLdpEntityTable": mplsLdpEntityTable,
       "mplsLdpEntityEntry": mplsLdpEntityEntry,
       "mplsLdpEntityLdpId": mplsLdpEntityLdpId,
       "mplsLdpEntityIndex": mplsLdpEntityIndex,
       "mplsLdpEntityProtocolVersion": mplsLdpEntityProtocolVersion,
       "mplsLdpEntityAdminStatus": mplsLdpEntityAdminStatus,
       "mplsLdpEntityOperStatus": mplsLdpEntityOperStatus,
       "mplsLdpEntityTcpPort": mplsLdpEntityTcpPort,
       "mplsLdpEntityUdpDscPort": mplsLdpEntityUdpDscPort,
       "mplsLdpEntityMaxPduLength": mplsLdpEntityMaxPduLength,
       "mplsLdpEntityKeepAliveHoldTimer": mplsLdpEntityKeepAliveHoldTimer,
       "mplsLdpEntityHelloHoldTimer": mplsLdpEntityHelloHoldTimer,
       "mplsLdpEntityInitSessionThreshold": mplsLdpEntityInitSessionThreshold,
       "mplsLdpEntityLabelDistMethod": mplsLdpEntityLabelDistMethod,
       "mplsLdpEntityLabelRetentionMode": mplsLdpEntityLabelRetentionMode,
       "mplsLdpEntityPathVectorLimit": mplsLdpEntityPathVectorLimit,
       "mplsLdpEntityHopCountLimit": mplsLdpEntityHopCountLimit,
       "mplsLdpEntityTransportAddrKind": mplsLdpEntityTransportAddrKind,
       "mplsLdpEntityTargetPeer": mplsLdpEntityTargetPeer,
       "mplsLdpEntityTargetPeerAddrType": mplsLdpEntityTargetPeerAddrType,
       "mplsLdpEntityTargetPeerAddr": mplsLdpEntityTargetPeerAddr,
       "mplsLdpEntityLabelType": mplsLdpEntityLabelType,
       "mplsLdpEntityDiscontinuityTime": mplsLdpEntityDiscontinuityTime,
       "mplsLdpEntityStorageType": mplsLdpEntityStorageType,
       "mplsLdpEntityRowStatus": mplsLdpEntityRowStatus,
       "mplsLdpEntityStatsTable": mplsLdpEntityStatsTable,
       "mplsLdpEntityStatsEntry": mplsLdpEntityStatsEntry,
       "mplsLdpEntityStatsSessionAttempts": mplsLdpEntityStatsSessionAttempts,
       "mplsLdpEntityStatsSessionRejectedNoHelloErrors": mplsLdpEntityStatsSessionRejectedNoHelloErrors,
       "mplsLdpEntityStatsSessionRejectedAdErrors": mplsLdpEntityStatsSessionRejectedAdErrors,
       "mplsLdpEntityStatsSessionRejectedMaxPduErrors": mplsLdpEntityStatsSessionRejectedMaxPduErrors,
       "mplsLdpEntityStatsSessionRejectedLRErrors": mplsLdpEntityStatsSessionRejectedLRErrors,
       "mplsLdpEntityStatsBadLdpIdentifierErrors": mplsLdpEntityStatsBadLdpIdentifierErrors,
       "mplsLdpEntityStatsBadPduLengthErrors": mplsLdpEntityStatsBadPduLengthErrors,
       "mplsLdpEntityStatsBadMessageLengthErrors": mplsLdpEntityStatsBadMessageLengthErrors,
       "mplsLdpEntityStatsBadTlvLengthErrors": mplsLdpEntityStatsBadTlvLengthErrors,
       "mplsLdpEntityStatsMalformedTlvValueErrors": mplsLdpEntityStatsMalformedTlvValueErrors,
       "mplsLdpEntityStatsKeepAliveTimerExpErrors": mplsLdpEntityStatsKeepAliveTimerExpErrors,
       "mplsLdpEntityStatsShutdownReceivedNotifications": mplsLdpEntityStatsShutdownReceivedNotifications,
       "mplsLdpEntityStatsShutdownSentNotifications": mplsLdpEntityStatsShutdownSentNotifications,
       "mplsLdpSessionObjects": mplsLdpSessionObjects,
       "mplsLdpPeerLastChange": mplsLdpPeerLastChange,
       "mplsLdpPeerTable": mplsLdpPeerTable,
       "mplsLdpPeerEntry": mplsLdpPeerEntry,
       "mplsLdpPeerLdpId": mplsLdpPeerLdpId,
       "mplsLdpPeerLabelDistMethod": mplsLdpPeerLabelDistMethod,
       "mplsLdpPeerPathVectorLimit": mplsLdpPeerPathVectorLimit,
       "mplsLdpPeerTransportAddrType": mplsLdpPeerTransportAddrType,
       "mplsLdpPeerTransportAddr": mplsLdpPeerTransportAddr,
       "mplsLdpSessionTable": mplsLdpSessionTable,
       "mplsLdpSessionEntry": mplsLdpSessionEntry,
       "mplsLdpSessionStateLastChange": mplsLdpSessionStateLastChange,
       "mplsLdpSessionState": mplsLdpSessionState,
       "mplsLdpSessionRole": mplsLdpSessionRole,
       "mplsLdpSessionProtocolVersion": mplsLdpSessionProtocolVersion,
       "mplsLdpSessionKeepAliveHoldTimeRem": mplsLdpSessionKeepAliveHoldTimeRem,
       "mplsLdpSessionKeepAliveTime": mplsLdpSessionKeepAliveTime,
       "mplsLdpSessionMaxPduLength": mplsLdpSessionMaxPduLength,
       "mplsLdpSessionDiscontinuityTime": mplsLdpSessionDiscontinuityTime,
       "mplsLdpSessionStatsTable": mplsLdpSessionStatsTable,
       "mplsLdpSessionStatsEntry": mplsLdpSessionStatsEntry,
       "mplsLdpSessionStatsUnknownMesTypeErrors": mplsLdpSessionStatsUnknownMesTypeErrors,
       "mplsLdpSessionStatsUnknownTlvErrors": mplsLdpSessionStatsUnknownTlvErrors,
       "mplsLdpHelloAdjacencyObjects": mplsLdpHelloAdjacencyObjects,
       "mplsLdpHelloAdjacencyTable": mplsLdpHelloAdjacencyTable,
       "mplsLdpHelloAdjacencyEntry": mplsLdpHelloAdjacencyEntry,
       "mplsLdpHelloAdjacencyIndex": mplsLdpHelloAdjacencyIndex,
       "mplsLdpHelloAdjacencyHoldTimeRem": mplsLdpHelloAdjacencyHoldTimeRem,
       "mplsLdpHelloAdjacencyHoldTime": mplsLdpHelloAdjacencyHoldTime,
       "mplsLdpHelloAdjacencyType": mplsLdpHelloAdjacencyType,
       "mplsInSegmentLdpLspTable": mplsInSegmentLdpLspTable,
       "mplsInSegmentLdpLspEntry": mplsInSegmentLdpLspEntry,
       "mplsInSegmentLdpLspIndex": mplsInSegmentLdpLspIndex,
       "mplsInSegmentLdpLspLabelType": mplsInSegmentLdpLspLabelType,
       "mplsInSegmentLdpLspType": mplsInSegmentLdpLspType,
       "mplsOutSegmentLdpLspTable": mplsOutSegmentLdpLspTable,
       "mplsOutSegmentLdpLspEntry": mplsOutSegmentLdpLspEntry,
       "mplsOutSegmentLdpLspIndex": mplsOutSegmentLdpLspIndex,
       "mplsOutSegmentLdpLspLabelType": mplsOutSegmentLdpLspLabelType,
       "mplsOutSegmentLdpLspType": mplsOutSegmentLdpLspType,
       "mplsFecObjects": mplsFecObjects,
       "mplsFecLastChange": mplsFecLastChange,
       "mplsFecIndexNext": mplsFecIndexNext,
       "mplsFecTable": mplsFecTable,
       "mplsFecEntry": mplsFecEntry,
       "mplsFecIndex": mplsFecIndex,
       "mplsFecType": mplsFecType,
       "mplsFecAddrPrefixLength": mplsFecAddrPrefixLength,
       "mplsFecAddrType": mplsFecAddrType,
       "mplsFecAddr": mplsFecAddr,
       "mplsFecStorageType": mplsFecStorageType,
       "mplsFecRowStatus": mplsFecRowStatus,
       "mplsLdpLspFecLastChange": mplsLdpLspFecLastChange,
       "mplsLdpLspFecTable": mplsLdpLspFecTable,
       "mplsLdpLspFecEntry": mplsLdpLspFecEntry,
       "mplsLdpLspFecSegment": mplsLdpLspFecSegment,
       "mplsLdpLspFecSegmentIndex": mplsLdpLspFecSegmentIndex,
       "mplsLdpLspFecIndex": mplsLdpLspFecIndex,
       "mplsLdpLspFecStorageType": mplsLdpLspFecStorageType,
       "mplsLdpLspFecRowStatus": mplsLdpLspFecRowStatus,
       "mplsLdpSessionPeerAddrTable": mplsLdpSessionPeerAddrTable,
       "mplsLdpSessionPeerAddrEntry": mplsLdpSessionPeerAddrEntry,
       "mplsLdpSessionPeerAddrIndex": mplsLdpSessionPeerAddrIndex,
       "mplsLdpSessionPeerNextHopAddrType": mplsLdpSessionPeerNextHopAddrType,
       "mplsLdpSessionPeerNextHopAddr": mplsLdpSessionPeerNextHopAddr,
       "mplsLdpConformance": mplsLdpConformance,
       "mplsLdpGroups": mplsLdpGroups,
       "mplsLdpGeneralGroup": mplsLdpGeneralGroup,
       "mplsLdpLspGroup": mplsLdpLspGroup,
       "mplsLdpNotificationsGroup": mplsLdpNotificationsGroup,
       "mplsLdpCompliances": mplsLdpCompliances,
       "mplsLdpModuleFullCompliance": mplsLdpModuleFullCompliance,
       "mplsLdpModuleReadOnlyCompliance": mplsLdpModuleReadOnlyCompliance}
)
