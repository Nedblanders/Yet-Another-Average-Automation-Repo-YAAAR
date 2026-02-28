# SNMP MIB module (MPLS-LDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-LDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:08 2026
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

(AddressFamilyNumbers,) = mibBuilder.importSymbols(
    "IANA-ADDRESS-FAMILY-NUMBERS-MIB",
    "AddressFamilyNumbers")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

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
 RowPointer,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

mplsLdpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65)
)
if mibBuilder.loadTexts:
    mplsLdpMIB.setRevisions(
        ("2006-01-04 00:00",
         "2000-03-04 12:00")
    )
if mibBuilder.loadTexts:
    mplsLdpMIB.setLastUpdated("200601040000Z")
if mibBuilder.loadTexts:
    mplsLdpMIB.setOrganization("Multiprotocol Label Switching (mpls) Working Group")
if mibBuilder.loadTexts:
    mplsLdpMIB.setContactInfo("Joan Cucchiara (jcucchiara@brixnet.com) Brix Networks Hans Sjostrand (hans.sjostrand@etx.ericsson.se) Ericsson James V. Luciani (jluciani@tollbridgetech.com) TollBridge Technologies")
if mibBuilder.loadTexts:
    mplsLdpMIB.setDescription("This MIB contains managed object definitions for the Multiprotocol Label Switching, Label Distribution Protocol, LDP, as defined in draft-ietf-mpls-ldp-06.txt.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MplsLsrIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "The Label Switch Router (LSR) identifier is the first 4 bytes or the IP Address component of the Label Distribution Protocol (LDP) identifier."


class MplsLdpGenAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "The value of an network layer or data link layer address."


class MplsLabel(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "Represents an MPLS label. The label contents are are specific to the label being represented. The label carried in an MPLS shim header (for LDP, the Generic Label) is a 20-bit number represented by 4 octets. Bits 0-19 contain a label or a reserved label value. Bits 20-31 MUST be zero. The frame relay label can be either 10-bits or 23-bits depending on the DLCI field size and the upper 22-bits or upper 9-bits must be zero, respectively. For an ATM label the lower 16-bits represents the VCI, the next 8-bits represents the VPI and the remaining bits MUST be zero."
    if mibBuilder.loadTexts:
        reference = "1. 'MPLS Label Stack Encoding', Rosen et al., draft- ietf-mpls-label-encaps-07.txt, September 1999. 2. 'Use of Label Switching on Frame Relay Networks', Conta et al., draft-ietf-mpls-fr-03.txt, November 1998. 3. 'MPLS using LDP and ATM VC Switching', Davie et al., draft-ietf-mpls-atm-02.txt, April 1999."


class MplsLdpIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
    )
    fixed_length = 6

    if mibBuilder.loadTexts:
        description = "The LDP identifier is a six octet quantity which is used to identify an Label Switch Router (LSR) label space. The first four octets encode an IP address assigned to the LSR, and the last two octets identify a specific label space within the LSR."


class MplsLdpLabelTypes(TextualConvention, Integer32):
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
        *(("generic", 1),
          ("atm", 2),
          ("frameRelay", 3))
    )

    if mibBuilder.loadTexts:
        description = "The Layer 2 label types which are defined for MPLS LDP are generic(1), atm(2), or frameRelay(3)."


class AtmVcIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "The VCI value for a VCL. The maximum VCI value cannot exceed the value allowable by atmInterfaceMaxVciBits defined in ATM-MIB."


class AtmVpIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )

    if mibBuilder.loadTexts:
        description = "The VPI value for a VPL or VCL. The value VPI=0 is only allowed for a VCL. For ATM UNIs supporting VPCs the VPI value ranges from 0 to 255. The VPI value 0 is supported for ATM UNIs conforming to the ATM Forum UNI 4.0 Annex 8 (Virtual UNIs) specification. For ATM UNIs supporting VCCs the VPI value ranges from 0 to 255. For ATM NNIs the VPI value ranges from 0 to 4095. The maximum VPI value cannot exceed the value allowable by atmInterfaceMaxVpiBits defined in ATM-MIB."


# MIB Managed Objects in the order of their OIDs

_MplsLdpObjects_ObjectIdentity = ObjectIdentity
mplsLdpObjects = _MplsLdpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1)
)
_MplsLdpLsrObjects_ObjectIdentity = ObjectIdentity
mplsLdpLsrObjects = _MplsLdpLsrObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 1)
)
_MplsLdpLsrId_Type = MplsLsrIdentifier
_MplsLdpLsrId_Object = MibScalar
mplsLdpLsrId = _MplsLdpLsrId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 1, 1),
    _MplsLdpLsrId_Type()
)
mplsLdpLsrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLsrId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLsrId.setDescription("The LSR's Identifier.")


class _MplsLdpLsrLabelRetentionMode_Type(Integer32):
    """Custom type mplsLdpLsrLabelRetentionMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("conservative", 1),
          ("liberal", 2))
    )


_MplsLdpLsrLabelRetentionMode_Type.__name__ = "Integer32"
_MplsLdpLsrLabelRetentionMode_Object = MibScalar
mplsLdpLsrLabelRetentionMode = _MplsLdpLsrLabelRetentionMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 1, 2),
    _MplsLdpLsrLabelRetentionMode_Type()
)
mplsLdpLsrLabelRetentionMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsLdpLsrLabelRetentionMode.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLsrLabelRetentionMode.setDescription("The LSR can be configured to use either conservative or liberal label retention mode. If the value of this object is conservative(1) then advertized label mappings are retained only if they will be used to forward packets, i.e. if label came from a valid next hop. If the value of this object is liberal(2) then all advertized label mappings are retained whether they are from a valid next hop or not.")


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
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 1, 3),
    _MplsLdpLsrLoopDetectionCapable_Type()
)
mplsLdpLsrLoopDetectionCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLsrLoopDetectionCapable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLsrLoopDetectionCapable.setDescription("A indication of whether this LSR supports loop detection. none(1) -- Loop Detection is not supported on this LSR. other(2) -- Loop Detection is supported but by a method other than those listed below. hopCount(3) -- Loop Detection is supported by Hop Count only. pathVector(4) -- Loop Detection is supported by Path Vector only. hopCountAndPathVector(5) -- Loop Detection is supported by both Hop Count And Path Vector. Since Loop Detection is determined during Session Initialization, an individual session may not be running with loop detection. This object simply gives an indication of whether or not the LSR has the ability to support Loop Detection and which types.")
_MplsLdpEntityObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityObjects = _MplsLdpEntityObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2)
)


class _MplsLdpEntityIndexNext_Type(Unsigned32):
    """Custom type mplsLdpEntityIndexNext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_MplsLdpEntityIndexNext_Type.__name__ = "Unsigned32"
_MplsLdpEntityIndexNext_Object = MibScalar
mplsLdpEntityIndexNext = _MplsLdpEntityIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 1),
    _MplsLdpEntityIndexNext_Type()
)
mplsLdpEntityIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityIndexNext.setDescription("This object contains an appropriate value to be used for mplsLdpEntityIndex when creating entries in the mplsLdpEntityTable. The value 0 indicates that no unassigned entries are available. To obtain the mplsLdpEntityIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval, the agent should modify the value to the next unassigned index.")
_MplsLdpEntityTable_Object = MibTable
mplsLdpEntityTable = _MplsLdpEntityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2)
)
if mibBuilder.loadTexts:
    mplsLdpEntityTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTable.setDescription("This table contains information about the MPLS Label Distribution Protocol Entities which exist on this Label Switch Router (LSR).")
_MplsLdpEntityEntry_Object = MibTableRow
mplsLdpEntityEntry = _MplsLdpEntityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1)
)
mplsLdpEntityEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityEntry.setDescription("An entry in this table represents an LDP entity. An entry can be created by a network administrator or by an SNMP agent as instructed by LDP.")
_MplsLdpEntityLdpId_Type = MplsLdpIdentifier
_MplsLdpEntityLdpId_Object = MibTableColumn
mplsLdpEntityLdpId = _MplsLdpEntityLdpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 1),
    _MplsLdpEntityLdpId_Type()
)
mplsLdpEntityLdpId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityLdpId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLdpId.setReference("LDP Specification, Section on LDP Identifiers.")
if mibBuilder.loadTexts:
    mplsLdpEntityLdpId.setDescription("The LDP identifier. The first four octets encode an IP address assigned to the LSR, and the last two octets identify a specific label space within the LSR.")


class _MplsLdpEntityIndex_Type(Unsigned32):
    """Custom type mplsLdpEntityIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpEntityIndex_Type.__name__ = "Unsigned32"
_MplsLdpEntityIndex_Object = MibTableColumn
mplsLdpEntityIndex = _MplsLdpEntityIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 2),
    _MplsLdpEntityIndex_Type()
)
mplsLdpEntityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityIndex.setDescription("This index is used as a secondary index to uniquely identify this row. Before creating a row in this table, the 'mplsLdpEntityIndexNext' object should be retrieved. That value should be used for the value of this index when creating a row in this table. (NOTE: if a value of zero (0) is retrieved, that indicates that no rows can be created in this table at this time.")
_MplsLdpEntityProtocolVersion_Type = Integer32
_MplsLdpEntityProtocolVersion_Object = MibTableColumn
mplsLdpEntityProtocolVersion = _MplsLdpEntityProtocolVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 3),
    _MplsLdpEntityProtocolVersion_Type()
)
mplsLdpEntityProtocolVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityProtocolVersion.setDescription("The version number of the protocol. The value of 0 on a read indicates that the version of the protocol is unknown. Otherwise, the value of this object represents the version of the LDP protocol.")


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
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 4),
    _MplsLdpEntityAdminStatus_Type()
)
mplsLdpEntityAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAdminStatus.setDescription("The administrative status of this LDP Entity. If this object is changed from 'enable' to 'disable' and this entity has already attempted to establish contact with a Peer (which implies that the 'mplsLdpEntityRowStatus' object has been set to 'active'), then all contact with that Peer is lost and all information from that Peer needs to be removed from the MIB. At this point the user is able to change values which are related to this entity. When the admin status is set back to 'up', then this Entity will attempt to establish new sessions with the Peer.")


class _MplsLdpEntityOperStatus_Type(Integer32):
    """Custom type mplsLdpEntityOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("enabled", 1),
          ("disabled", 2))
    )


_MplsLdpEntityOperStatus_Type.__name__ = "Integer32"
_MplsLdpEntityOperStatus_Object = MibTableColumn
mplsLdpEntityOperStatus = _MplsLdpEntityOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 5),
    _MplsLdpEntityOperStatus_Type()
)
mplsLdpEntityOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityOperStatus.setDescription("The operational status of this LDP Entity.")
_MplsLdpEntityWellKnownDiscoveryPort_Type = Unsigned32
_MplsLdpEntityWellKnownDiscoveryPort_Object = MibTableColumn
mplsLdpEntityWellKnownDiscoveryPort = _MplsLdpEntityWellKnownDiscoveryPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 6),
    _MplsLdpEntityWellKnownDiscoveryPort_Type()
)
mplsLdpEntityWellKnownDiscoveryPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityWellKnownDiscoveryPort.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityWellKnownDiscoveryPort.setDescription("The well known LDP Discovery Port.")


class _MplsLdpEntityMaxPduLength_Type(Unsigned32):
    """Custom type mplsLdpEntityMaxPduLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsLdpEntityMaxPduLength_Type.__name__ = "Unsigned32"
_MplsLdpEntityMaxPduLength_Object = MibTableColumn
mplsLdpEntityMaxPduLength = _MplsLdpEntityMaxPduLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 7),
    _MplsLdpEntityMaxPduLength_Type()
)
mplsLdpEntityMaxPduLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setReference("See Section on the 'Initialization Message' in the LDP Specification.")
if mibBuilder.loadTexts:
    mplsLdpEntityMaxPduLength.setDescription("The maximum PDU Length that is sent in the Common Session Parameters of an Initialization Message. A value of 255 or less specifies the default maximum length of 4096 octets.")


class _MplsLdpEntityKeepAliveHoldTimer_Type(Integer32):
    """Custom type mplsLdpEntityKeepAliveHoldTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpEntityKeepAliveHoldTimer_Type.__name__ = "Integer32"
_MplsLdpEntityKeepAliveHoldTimer_Object = MibTableColumn
mplsLdpEntityKeepAliveHoldTimer = _MplsLdpEntityKeepAliveHoldTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 8),
    _MplsLdpEntityKeepAliveHoldTimer_Type()
)
mplsLdpEntityKeepAliveHoldTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityKeepAliveHoldTimer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityKeepAliveHoldTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    mplsLdpEntityKeepAliveHoldTimer.setDescription("The two octet value which is the proposed keep alive hold timer for this LDP Entity.")


class _MplsLdpEntityHelloHoldTimer_Type(Integer32):
    """Custom type mplsLdpEntityHelloHoldTimer based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsLdpEntityHelloHoldTimer_Type.__name__ = "Integer32"
_MplsLdpEntityHelloHoldTimer_Object = MibTableColumn
mplsLdpEntityHelloHoldTimer = _MplsLdpEntityHelloHoldTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 9),
    _MplsLdpEntityHelloHoldTimer_Type()
)
mplsLdpEntityHelloHoldTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    mplsLdpEntityHelloHoldTimer.setDescription("The two octet value which is the proposed Hello hold timer for this LDP Entity. A value of 0 means use the default, which is 15 seconds for Link Hellos and 45 seconds for Targeted Hellos. A value of 65535 means infinite.")


class _MplsLdpEntityFailedInitSessionTrapEnable_Type(Integer32):
    """Custom type mplsLdpEntityFailedInitSessionTrapEnable based on Integer32"""
    defaultValue = 1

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


_MplsLdpEntityFailedInitSessionTrapEnable_Type.__name__ = "Integer32"
_MplsLdpEntityFailedInitSessionTrapEnable_Object = MibTableColumn
mplsLdpEntityFailedInitSessionTrapEnable = _MplsLdpEntityFailedInitSessionTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 10),
    _MplsLdpEntityFailedInitSessionTrapEnable_Type()
)
mplsLdpEntityFailedInitSessionTrapEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFailedInitSessionTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFailedInitSessionTrapEnable.setDescription("Indicates whether the 'mplsLdpFailedInitSessionThresholdExceeded' trap should be generated. If the value of this object is 'enabled(1)' then the trap will generated. If the value of this object is 'disabled(2)' then the trap will not be generated. The DEFVAL is set to 'enabled(1)'.")
_MplsLdpEntityFailedInitSessionThreshold_Type = Integer32
_MplsLdpEntityFailedInitSessionThreshold_Object = MibTableColumn
mplsLdpEntityFailedInitSessionThreshold = _MplsLdpEntityFailedInitSessionThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 11),
    _MplsLdpEntityFailedInitSessionThreshold_Type()
)
mplsLdpEntityFailedInitSessionThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFailedInitSessionThreshold.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFailedInitSessionThreshold.setDescription("When attempting to establish a session with a given Peer, the given LDP Entity should send out the SNMP notification, 'mplsLdpFailedInitSessionThresholdExceeded', when the number of Session Initialization messages sent exceeds this threshold. A value of 0 (zero) for this object indicates that the threshold is infinity, and the SNMP notification will never be sent when the value of this object is 0 (zero).")


class _MplsLdpEntityLabelDistributionMethod_Type(Integer32):
    """Custom type mplsLdpEntityLabelDistributionMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("downstreamOnDemand", 1),
          ("downstreamUnsolicited", 2))
    )


_MplsLdpEntityLabelDistributionMethod_Type.__name__ = "Integer32"
_MplsLdpEntityLabelDistributionMethod_Object = MibTableColumn
mplsLdpEntityLabelDistributionMethod = _MplsLdpEntityLabelDistributionMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 12),
    _MplsLdpEntityLabelDistributionMethod_Type()
)
mplsLdpEntityLabelDistributionMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelDistributionMethod.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityLabelDistributionMethod.setDescription("For any given LDP session, the method of label distribution must be specified.")


class _MplsLdpEntityPVLimitMismatchTrapEnable_Type(Integer32):
    """Custom type mplsLdpEntityPVLimitMismatchTrapEnable based on Integer32"""
    defaultValue = 1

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


_MplsLdpEntityPVLimitMismatchTrapEnable_Type.__name__ = "Integer32"
_MplsLdpEntityPVLimitMismatchTrapEnable_Object = MibTableColumn
mplsLdpEntityPVLimitMismatchTrapEnable = _MplsLdpEntityPVLimitMismatchTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 13),
    _MplsLdpEntityPVLimitMismatchTrapEnable_Type()
)
mplsLdpEntityPVLimitMismatchTrapEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityPVLimitMismatchTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityPVLimitMismatchTrapEnable.setDescription("Indicates whether the 'mplsLdpPathVectorLimitMismatch' trap should be generated. If the value of this object is 'enabled(1)' then the trap will generated. If the value of this object is 'disabled(2)' then the trap will not be generated. The DEFVAL is set to 'enabled(1)'.")


class _MplsLdpEntityPathVectorLimit_Type(Integer32):
    """Custom type mplsLdpEntityPathVectorLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpEntityPathVectorLimit_Type.__name__ = "Integer32"
_MplsLdpEntityPathVectorLimit_Object = MibTableColumn
mplsLdpEntityPathVectorLimit = _MplsLdpEntityPathVectorLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 14),
    _MplsLdpEntityPathVectorLimit_Type()
)
mplsLdpEntityPathVectorLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityPathVectorLimit.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityPathVectorLimit.setDescription("If the value of this object is 0 (zero) then Loop Dection for Path Vectors is disabled. Otherwise, if this object has a value greater than zero, then Loop Dection for Path Vectors is enabled, and the Path Vector Limit is this value. Also, the value of the object, 'mplsLdpLsrLoopDetectionCapable', must be set to either 'pathVector(4)' or 'hopCountAndPathVector(5)', if this object has a value greater than 0 (zero).")


class _MplsLdpEntityHopCountLoopDetection_Type(Integer32):
    """Custom type mplsLdpEntityHopCountLoopDetection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_MplsLdpEntityHopCountLoopDetection_Type.__name__ = "Integer32"
_MplsLdpEntityHopCountLoopDetection_Object = MibTableColumn
mplsLdpEntityHopCountLoopDetection = _MplsLdpEntityHopCountLoopDetection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 15),
    _MplsLdpEntityHopCountLoopDetection_Type()
)
mplsLdpEntityHopCountLoopDetection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityHopCountLoopDetection.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityHopCountLoopDetection.setDescription("An indication of whether loop detection based on hop count is disabled or enabled for this Entity. If this object has the value of 'disabled(0)', then loop detection using hop counts is disabled. Otherwise, if this object has a value of 'enabled(1)', then loop detection based on hop counts is enabled. Also, the value of the object, 'mplsLdpLsrLoopDetectionCapable', must have the value of either: 'hopCount(3)' or 'hopCountAndPathVector(5)'.")


class _MplsLdpEntityHopCount_Type(Unsigned32):
    """Custom type mplsLdpEntityHopCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpEntityHopCount_Type.__name__ = "Unsigned32"
_MplsLdpEntityHopCount_Object = MibTableColumn
mplsLdpEntityHopCount = _MplsLdpEntityHopCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 16),
    _MplsLdpEntityHopCount_Type()
)
mplsLdpEntityHopCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityHopCount.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityHopCount.setDescription("If the value of 'mplsLdpEntityHopCountLoopDetection' for this entry is 'enabled(1)', then this object represents the initial Hop Count for this Entity. If the value of 'mplsLdpEntityHopCountLoopDetection' is 'disabled(0)', then the value of this object is undefined.")


class _MplsLdpEntityTargetedPeer_Type(TruthValue):
    """Custom type mplsLdpEntityTargetedPeer based on TruthValue"""
    defaultValue = 2


_MplsLdpEntityTargetedPeer_Type.__name__ = "TruthValue"
_MplsLdpEntityTargetedPeer_Object = MibTableColumn
mplsLdpEntityTargetedPeer = _MplsLdpEntityTargetedPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 17),
    _MplsLdpEntityTargetedPeer_Type()
)
mplsLdpEntityTargetedPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetedPeer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetedPeer.setDescription("If this LDP entity uses targeted peer then set this to true.")
_MplsLdpEntityTargetedPeerAddrType_Type = AddressFamilyNumbers
_MplsLdpEntityTargetedPeerAddrType_Object = MibTableColumn
mplsLdpEntityTargetedPeerAddrType = _MplsLdpEntityTargetedPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 18),
    _MplsLdpEntityTargetedPeerAddrType_Type()
)
mplsLdpEntityTargetedPeerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetedPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetedPeerAddrType.setDescription("The type of the internetwork layer address used for the Extended Discovery. This object indicates how the value of mplsLdpEntityTargetedPeerAddr is to be interpreted.")
_MplsLdpEntityTargetedPeerAddr_Type = MplsLdpGenAddr
_MplsLdpEntityTargetedPeerAddr_Object = MibTableColumn
mplsLdpEntityTargetedPeerAddr = _MplsLdpEntityTargetedPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 19),
    _MplsLdpEntityTargetedPeerAddr_Type()
)
mplsLdpEntityTargetedPeerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetedPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityTargetedPeerAddr.setDescription("The value of the internetwork layer address used for the Extended Discovery.")
_MplsLdpEntityOptionalParameters_Type = MplsLdpLabelTypes
_MplsLdpEntityOptionalParameters_Object = MibTableColumn
mplsLdpEntityOptionalParameters = _MplsLdpEntityOptionalParameters_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 20),
    _MplsLdpEntityOptionalParameters_Type()
)
mplsLdpEntityOptionalParameters.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityOptionalParameters.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityOptionalParameters.setDescription("Specifies the optional parameters for the LDP Initialization Message. If the value is generic(1) then no optional parameters will be sent in the LDP Initialization message associated with this Entity. If the value is atmParameters(2) then a row must be created in the mplsLdpEntityAtmParms Table, which corresponds to this entry. If the value is frameRelayParameters(3) then a row must be created in the mplsLdpEntityFrameRelayParms Table, which corresponds to this entry.")
_MplsLdpEntityDiscontinuityTime_Type = TimeStamp
_MplsLdpEntityDiscontinuityTime_Object = MibTableColumn
mplsLdpEntityDiscontinuityTime = _MplsLdpEntityDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 21),
    _MplsLdpEntityDiscontinuityTime_Type()
)
mplsLdpEntityDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpEntityDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this entity's counters suffered a discontinuity. The relevant counters are the specific instances associated with this entity of any Counter32, or Counter64 object contained in the 'mplsLdpEntityStatsTable'. If no such discontinuities have occurred since the last re-initialization of the local management subsytem, then this object contains a zero value.")
_MplsLdpEntityStorageType_Type = StorageType
_MplsLdpEntityStorageType_Object = MibTableColumn
mplsLdpEntityStorageType = _MplsLdpEntityStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 22),
    _MplsLdpEntityStorageType_Type()
)
mplsLdpEntityStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStorageType.setDescription("The storage type for this entry.")
_MplsLdpEntityRowStatus_Type = RowStatus
_MplsLdpEntityRowStatus_Object = MibTableColumn
mplsLdpEntityRowStatus = _MplsLdpEntityRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 2, 1, 23),
    _MplsLdpEntityRowStatus_Type()
)
mplsLdpEntityRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. Once the 'mplsLdpEntityAdminStatus' object has the value of 'up' and this object has the value of 'active' then the Entity will atttempt to contact an LDP Peer. If the value of this object is changed to 'notInService', then the Entity looses contact with the LDP Peer and all information related to that Peer must be removed from the MIB. This has the same effect as changing 'mplsLdpEntityAdminStatus' from 'enable' to 'disable'. When this object is set to 'active' and the value of the 'mplsLdpEntityAdminStatus' is 'enable' then this Entity will attempt to contact the Peer and establish new sessions.")
_MplsLdpEntityGenericObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityGenericObjects = _MplsLdpEntityGenericObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3)
)
_MplsLdpEntityConfGenericTable_Object = MibTable
mplsLdpEntityConfGenericTable = _MplsLdpEntityConfGenericTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityConfGenericTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfGenericTable.setDescription("This table provides a way to configure Generic Labels associated with LDP entities on the LSR.")
_MplsLdpEntityConfGenericEntry_Object = MibTableRow
mplsLdpEntityConfGenericEntry = _MplsLdpEntityConfGenericEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1, 1)
)
mplsLdpEntityConfGenericEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpConfGenericIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityConfGenericEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfGenericEntry.setDescription("An entry in this table provides a way to configure a 'Generic Label' for LDP. An entry in the 'mplsLdpEntityTable' will only have associated entries in this Table if Generic Labels are configured for a specific 'mplsLdpEntityEntry'. Thus, not every 'mplsLdpEntityEntry' will have associated entries in this table. The InterfaceIndex value for a Generic Label is from the 'ifLayer' where the label is created. Likewise, the ifType of the interface is the 'ifLayer' where the label is created. For example, if an implementation creates the generic label at the ifLayer which has the 'ifType' of 'mpls', then the 'mplsLdpConfGenericIfIndexOrZero' object should be set to the value of the InterfaceIndex for this 'ifLayer'. If the value of 'mplsLdpConfGenericIfIndexOrZero' is zero then the InterfaceIndex value of this object is not known. If this Generic Label is used, i.e. a session has been established successfully and data is forwarded using this label, then the value of the 'mplsLdpConfGenericIfIndexOrZero' object MUST be updated by the network management entity (e.g. SNMP agent) to reflect the InterfaceIndex value for the 'ifLayer' that created the Generic Label. To summarize, not all implementations may assign ifIndices at a label's creation time, thus, an ifIndex value may not be known, until a subsequent time. However, once that ifIndex value is known, the 'mplsLdpConfGenericIfIndexOrZero' object should be changed to reflect the ifIndex value.")


class _MplsLdpConfGenericIndex_Type(Unsigned32):
    """Custom type mplsLdpConfGenericIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpConfGenericIndex_Type.__name__ = "Unsigned32"
_MplsLdpConfGenericIndex_Object = MibTableColumn
mplsLdpConfGenericIndex = _MplsLdpConfGenericIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1, 1, 1),
    _MplsLdpConfGenericIndex_Type()
)
mplsLdpConfGenericIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpConfGenericIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfGenericIndex.setDescription("This index is used to distinguish between multiple Generic Labels configured for the same LDP Entity.")
_MplsLdpConfGenericIfIndexOrZero_Type = InterfaceIndexOrZero
_MplsLdpConfGenericIfIndexOrZero_Object = MibTableColumn
mplsLdpConfGenericIfIndexOrZero = _MplsLdpConfGenericIfIndexOrZero_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1, 1, 2),
    _MplsLdpConfGenericIfIndexOrZero_Type()
)
mplsLdpConfGenericIfIndexOrZero.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfGenericIfIndexOrZero.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfGenericIfIndexOrZero.setDescription("This value represents either the InterfaceIndex of the 'ifLayer' where this Generic Label was created, or 0 (zero). The value of zero means that the InterfaceIndex is not known. For example, if the InterfaceIndex is created subsequent to the Generic Label's creation, then it would not be known. However, if the InterfaceIndex is known, then it must be represented by this value. If an InterfaceIndex becomes known, then the network management entity (e.g. SNMP agent) responsible for this object MUST change the value from 0 (zero) to the value of the InterfaceIndex. If this Generic Label is being used in forwarding data, then the value of this object MUST be the InterfaceIndex.")


class _MplsLdpConfGenericLabel_Type(Unsigned32):
    """Custom type mplsLdpConfGenericLabel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1048575),
    )


_MplsLdpConfGenericLabel_Type.__name__ = "Unsigned32"
_MplsLdpConfGenericLabel_Object = MibTableColumn
mplsLdpConfGenericLabel = _MplsLdpConfGenericLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1, 1, 3),
    _MplsLdpConfGenericLabel_Type()
)
mplsLdpConfGenericLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfGenericLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfGenericLabel.setReference("Generic Label TLV Section of the LDP Specification.")
if mibBuilder.loadTexts:
    mplsLdpConfGenericLabel.setDescription("The value of this object represents the Generic Label used in the Generic Label TLV.")
_MplsLdpConfGenericStorageType_Type = StorageType
_MplsLdpConfGenericStorageType_Object = MibTableColumn
mplsLdpConfGenericStorageType = _MplsLdpConfGenericStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1, 1, 4),
    _MplsLdpConfGenericStorageType_Type()
)
mplsLdpConfGenericStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfGenericStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfGenericStorageType.setDescription("The storage type for this entry.")
_MplsLdpConfGenericRowStatus_Type = RowStatus
_MplsLdpConfGenericRowStatus_Object = MibTableColumn
mplsLdpConfGenericRowStatus = _MplsLdpConfGenericRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 3, 1, 1, 5),
    _MplsLdpConfGenericRowStatus_Type()
)
mplsLdpConfGenericRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfGenericRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfGenericRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. NOTE: This RowStatus object should have the same value of the 'mplsLdpEntityRowStatus' related to this entry.")
_MplsLdpEntityAtmObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityAtmObjects = _MplsLdpEntityAtmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4)
)
_MplsLdpEntityAtmParmsTable_Object = MibTable
mplsLdpEntityAtmParmsTable = _MplsLdpEntityAtmParmsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityAtmParmsTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmParmsTable.setDescription("This table contains information about the ATM specific information which could be used in the 'Optional Parameters' and other ATM specific information.")
_MplsLdpEntityAtmParmsEntry_Object = MibTableRow
mplsLdpEntityAtmParmsEntry = _MplsLdpEntityAtmParmsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1)
)
mplsLdpEntityAtmParmsEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityAtmParmsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmParmsEntry.setDescription("An entry in this table represents the ATM parameters and ATM information for this LDP entity.")
_MplsLdpEntityAtmIfIndexOrZero_Type = InterfaceIndexOrZero
_MplsLdpEntityAtmIfIndexOrZero_Object = MibTableColumn
mplsLdpEntityAtmIfIndexOrZero = _MplsLdpEntityAtmIfIndexOrZero_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 1),
    _MplsLdpEntityAtmIfIndexOrZero_Type()
)
mplsLdpEntityAtmIfIndexOrZero.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmIfIndexOrZero.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmIfIndexOrZero.setDescription("This value represents either the InterfaceIndex of the 'ifLayer' where the ATM Labels 'owned' by this entry were created, or 0 (zero). The value of zero means that the InterfaceIndex is not known. For example, if the InterfaceIndex is created subsequent to the ATM Label's creation, then it would not be known. However, if the InterfaceIndex is known, then it must be represented by this value. If an InterfaceIndex becomes known, then the network management entity (e.g. SNMP agent) responsible for this object MUST change the value from 0 (zero) to the value of the InterfaceIndex. If an ATM Label is being used in forwarding data, then the value of this object MUST be the InterfaceIndex.")


class _MplsLdpEntityAtmMergeCap_Type(Integer32):
    """Custom type mplsLdpEntityAtmMergeCap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notSupported", 0),
          ("vpMerge", 1),
          ("vcMerge", 2),
          ("vpAndVcMerge", 3))
    )


_MplsLdpEntityAtmMergeCap_Type.__name__ = "Integer32"
_MplsLdpEntityAtmMergeCap_Object = MibTableColumn
mplsLdpEntityAtmMergeCap = _MplsLdpEntityAtmMergeCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 2),
    _MplsLdpEntityAtmMergeCap_Type()
)
mplsLdpEntityAtmMergeCap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmMergeCap.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmMergeCap.setDescription("Denotes the Merge Capability of this Entity.")


class _MplsLdpEntityAtmLabelRangeComponents_Type(Unsigned32):
    """Custom type mplsLdpEntityAtmLabelRangeComponents based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpEntityAtmLabelRangeComponents_Type.__name__ = "Unsigned32"
_MplsLdpEntityAtmLabelRangeComponents_Object = MibTableColumn
mplsLdpEntityAtmLabelRangeComponents = _MplsLdpEntityAtmLabelRangeComponents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 3),
    _MplsLdpEntityAtmLabelRangeComponents_Type()
)
mplsLdpEntityAtmLabelRangeComponents.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmLabelRangeComponents.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmLabelRangeComponents.setDescription("Number of LabelRange Components in the Initialization message. This also represents the number of entries in the mplsLdpLabelRangeComponentsTable which correspond to this entry.")


class _MplsLdpEntityAtmVcDirectionality_Type(Integer32):
    """Custom type mplsLdpEntityAtmVcDirectionality based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("bidirectional", 0),
          ("unidirectional", 1))
    )


_MplsLdpEntityAtmVcDirectionality_Type.__name__ = "Integer32"
_MplsLdpEntityAtmVcDirectionality_Object = MibTableColumn
mplsLdpEntityAtmVcDirectionality = _MplsLdpEntityAtmVcDirectionality_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 4),
    _MplsLdpEntityAtmVcDirectionality_Type()
)
mplsLdpEntityAtmVcDirectionality.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmVcDirectionality.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmVcDirectionality.setDescription("If the value of this object is 'bidirectional(0)', a given VCI, within a given VPI, is used as a label for both directions independently. If the value of this object is 'unidirectional(1)', a given VCI within a VPI designates one direction.")


class _MplsLdpEntityAtmLsrConnectivity_Type(Integer32):
    """Custom type mplsLdpEntityAtmLsrConnectivity based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("direct", 1),
          ("indirect", 2))
    )


_MplsLdpEntityAtmLsrConnectivity_Type.__name__ = "Integer32"
_MplsLdpEntityAtmLsrConnectivity_Object = MibTableColumn
mplsLdpEntityAtmLsrConnectivity = _MplsLdpEntityAtmLsrConnectivity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 5),
    _MplsLdpEntityAtmLsrConnectivity_Type()
)
mplsLdpEntityAtmLsrConnectivity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmLsrConnectivity.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmLsrConnectivity.setReference("draft-ietf-mpls-atm-02.txt, Section 7")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmLsrConnectivity.setDescription("The peer LSR may be connected indirectly by means of an ATM VP so that the VPI values may be different on either endpoint so the label MUST be encoded entirely within the VCI field.")


class _MplsLdpEntityDefaultControlVpi_Type(AtmVpIdentifier):
    """Custom type mplsLdpEntityDefaultControlVpi based on AtmVpIdentifier"""
    defaultValue = 0


_MplsLdpEntityDefaultControlVpi_Type.__name__ = "AtmVpIdentifier"
_MplsLdpEntityDefaultControlVpi_Object = MibTableColumn
mplsLdpEntityDefaultControlVpi = _MplsLdpEntityDefaultControlVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 6),
    _MplsLdpEntityDefaultControlVpi_Type()
)
mplsLdpEntityDefaultControlVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityDefaultControlVpi.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityDefaultControlVpi.setReference("draft-ietf-mpls-atm-02.txt, Section 7.1")
if mibBuilder.loadTexts:
    mplsLdpEntityDefaultControlVpi.setDescription("The default VPI value for the non-MPLS connection. The default value of this is 0 (zero) but other values may be configured. This object allows a different value to be configured.")


class _MplsLdpEntityDefaultControlVci_Type(AtmVcIdentifier):
    """Custom type mplsLdpEntityDefaultControlVci based on AtmVcIdentifier"""
    defaultValue = 32


_MplsLdpEntityDefaultControlVci_Type.__name__ = "AtmVcIdentifier"
_MplsLdpEntityDefaultControlVci_Object = MibTableColumn
mplsLdpEntityDefaultControlVci = _MplsLdpEntityDefaultControlVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 7),
    _MplsLdpEntityDefaultControlVci_Type()
)
mplsLdpEntityDefaultControlVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityDefaultControlVci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityDefaultControlVci.setReference("draft-ietf-mpls-atm-02.txt, Section 7.1")
if mibBuilder.loadTexts:
    mplsLdpEntityDefaultControlVci.setDescription("The Default VCI value for a non-MPLS connection. The default value of this is 32 but other values may be configured. This object allows a different value to be configured.")


class _MplsLdpEntityUnlabTrafVpi_Type(AtmVpIdentifier):
    """Custom type mplsLdpEntityUnlabTrafVpi based on AtmVpIdentifier"""
    defaultValue = 0


_MplsLdpEntityUnlabTrafVpi_Type.__name__ = "AtmVpIdentifier"
_MplsLdpEntityUnlabTrafVpi_Object = MibTableColumn
mplsLdpEntityUnlabTrafVpi = _MplsLdpEntityUnlabTrafVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 8),
    _MplsLdpEntityUnlabTrafVpi_Type()
)
mplsLdpEntityUnlabTrafVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityUnlabTrafVpi.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityUnlabTrafVpi.setDescription("VPI value of the VCC supporting unlabelled traffic. This non-MPLS connection is used to carry unlabelled (IP) packets.")


class _MplsLdpEntityUnlabTrafVci_Type(AtmVcIdentifier):
    """Custom type mplsLdpEntityUnlabTrafVci based on AtmVcIdentifier"""
    defaultValue = 32


_MplsLdpEntityUnlabTrafVci_Type.__name__ = "AtmVcIdentifier"
_MplsLdpEntityUnlabTrafVci_Object = MibTableColumn
mplsLdpEntityUnlabTrafVci = _MplsLdpEntityUnlabTrafVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 9),
    _MplsLdpEntityUnlabTrafVci_Type()
)
mplsLdpEntityUnlabTrafVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityUnlabTrafVci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityUnlabTrafVci.setDescription("VCI value of the VCC supporting unlabelled traffic. This non-MPLS connection is used to carry unlabelled (IP) packets.")
_MplsLdpEntityAtmStorageType_Type = StorageType
_MplsLdpEntityAtmStorageType_Object = MibTableColumn
mplsLdpEntityAtmStorageType = _MplsLdpEntityAtmStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 10),
    _MplsLdpEntityAtmStorageType_Type()
)
mplsLdpEntityAtmStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmStorageType.setDescription("The storage type for this entry.")
_MplsLdpEntityAtmRowStatus_Type = RowStatus
_MplsLdpEntityAtmRowStatus_Object = MibTableColumn
mplsLdpEntityAtmRowStatus = _MplsLdpEntityAtmRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 1, 1, 11),
    _MplsLdpEntityAtmRowStatus_Type()
)
mplsLdpEntityAtmRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityAtmRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. NOTE: This RowStatus object should have the same value of the 'mplsLdpEntityRowStatus' related to this entry.")
_MplsLdpEntityConfAtmLabelRangeTable_Object = MibTable
mplsLdpEntityConfAtmLabelRangeTable = _MplsLdpEntityConfAtmLabelRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2)
)
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeTable.setDescription("The MPLS LDP Entity Configurable ATM Label Range Table. The purpose of this table is to provide a mechanism for specifying a contiguous range of vpi's with a contiguous range of vci's, or a 'label range' for LDP Entities. LDP Entities which use ATM must have at least one entry in this table.")
_MplsLdpEntityConfAtmLabelRangeEntry_Object = MibTableRow
mplsLdpEntityConfAtmLabelRangeEntry = _MplsLdpEntityConfAtmLabelRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1)
)
mplsLdpEntityConfAtmLabelRangeEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityConfAtmLabelRangeMinimumVpi"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityConfAtmLabelRangeMinimumVci"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeEntry.setDescription("A row in the LDP Entity Configurable ATM Label Range Table. One entry in this table contains information on a single range of labels represented by the configured Upper and Lower Bounds VPI/VCI pairs. These are the same data used in the Initialization Message. NOTE: The ranges for a specific LDP Entity are UNIQUE and non-overlapping. For example, for a specific LDP Entity index, there could be one entry having ConfLowerBound vpi/vci == 0/32, and ConfUpperBound vpi/vci == 0/100, and a second entry for this same interface with ConfLowerBound vpi/vci == 0/101 and ConfUpperBound vpi/vci == 0/200. However, there could not be a third entry with ConfLowerBound vpi/vci == 0/200 and ConfUpperBound vpi/vci == 0/300 because this label range overlaps with the second entry (i.e. both entries now have 0/200). A row will not be created unless a unique and non-overlapping range is specified. Thus, row creation implies a one-shot row creation of LDP EntityID and ConfLowerBound vpi/vci and ConfUpperBound vpi/vci. At least one label range entry for a specific LDP Entity MUST include the default VPI/VCI values denoted in the LDP Entity Table.")
_MplsLdpEntityConfAtmLabelRangeMinimumVpi_Type = AtmVpIdentifier
_MplsLdpEntityConfAtmLabelRangeMinimumVpi_Object = MibTableColumn
mplsLdpEntityConfAtmLabelRangeMinimumVpi = _MplsLdpEntityConfAtmLabelRangeMinimumVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1, 1),
    _MplsLdpEntityConfAtmLabelRangeMinimumVpi_Type()
)
mplsLdpEntityConfAtmLabelRangeMinimumVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMinimumVpi.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMinimumVpi.setDescription("The minimum VPI number configured for this range.")
_MplsLdpEntityConfAtmLabelRangeMinimumVci_Type = AtmVcIdentifier
_MplsLdpEntityConfAtmLabelRangeMinimumVci_Object = MibTableColumn
mplsLdpEntityConfAtmLabelRangeMinimumVci = _MplsLdpEntityConfAtmLabelRangeMinimumVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1, 2),
    _MplsLdpEntityConfAtmLabelRangeMinimumVci_Type()
)
mplsLdpEntityConfAtmLabelRangeMinimumVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMinimumVci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMinimumVci.setDescription("The minimum VCI number configured for this range.")
_MplsLdpEntityConfAtmLabelRangeMaximumVpi_Type = AtmVpIdentifier
_MplsLdpEntityConfAtmLabelRangeMaximumVpi_Object = MibTableColumn
mplsLdpEntityConfAtmLabelRangeMaximumVpi = _MplsLdpEntityConfAtmLabelRangeMaximumVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1, 3),
    _MplsLdpEntityConfAtmLabelRangeMaximumVpi_Type()
)
mplsLdpEntityConfAtmLabelRangeMaximumVpi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMaximumVpi.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMaximumVpi.setDescription("The maximum VPI number configured for this range.")
_MplsLdpEntityConfAtmLabelRangeMaximumVci_Type = AtmVcIdentifier
_MplsLdpEntityConfAtmLabelRangeMaximumVci_Object = MibTableColumn
mplsLdpEntityConfAtmLabelRangeMaximumVci = _MplsLdpEntityConfAtmLabelRangeMaximumVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1, 4),
    _MplsLdpEntityConfAtmLabelRangeMaximumVci_Type()
)
mplsLdpEntityConfAtmLabelRangeMaximumVci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMaximumVci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeMaximumVci.setDescription("The maximum VCI number configured for this range.")
_MplsLdpEntityConfAtmLabelRangeStorageType_Type = StorageType
_MplsLdpEntityConfAtmLabelRangeStorageType_Object = MibTableColumn
mplsLdpEntityConfAtmLabelRangeStorageType = _MplsLdpEntityConfAtmLabelRangeStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1, 5),
    _MplsLdpEntityConfAtmLabelRangeStorageType_Type()
)
mplsLdpEntityConfAtmLabelRangeStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeStorageType.setDescription("The storage type for this entry.")
_MplsLdpEntityConfAtmLabelRangeRowStatus_Type = RowStatus
_MplsLdpEntityConfAtmLabelRangeRowStatus_Object = MibTableColumn
mplsLdpEntityConfAtmLabelRangeRowStatus = _MplsLdpEntityConfAtmLabelRangeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 4, 2, 1, 6),
    _MplsLdpEntityConfAtmLabelRangeRowStatus_Type()
)
mplsLdpEntityConfAtmLabelRangeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfAtmLabelRangeRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. There must exist at least one entry in this table for every LDP Entity that has 'mplsLdpEntityOptionalParameters' object with a value of 'atmSessionParameters'. NOTE: This RowStatus object should have the same value of the 'mplsLdpEntityRowStatus' related to this entry.")
_MplsLdpEntityFrameRelayObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityFrameRelayObjects = _MplsLdpEntityFrameRelayObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5)
)
_MplsLdpEntityFrameRelayParmsTable_Object = MibTable
mplsLdpEntityFrameRelayParmsTable = _MplsLdpEntityFrameRelayParmsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityFrameRelayParmsTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrameRelayParmsTable.setDescription("This table contains information about the Optional Parameters to specify what this Entity is going to specify for Frame Relay specific LDP Intialization Messages.")
_MplsLdpEntityFrameRelayParmsEntry_Object = MibTableRow
mplsLdpEntityFrameRelayParmsEntry = _MplsLdpEntityFrameRelayParmsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1)
)
mplsLdpEntityFrameRelayParmsEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityFrameRelayParmsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrameRelayParmsEntry.setDescription("An entry in this table represents the Frame Relay optional parameters associated with the LDP entity.")
_MplsLdpEntityFrIfIndexOrZero_Type = InterfaceIndexOrZero
_MplsLdpEntityFrIfIndexOrZero_Object = MibTableColumn
mplsLdpEntityFrIfIndexOrZero = _MplsLdpEntityFrIfIndexOrZero_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 1),
    _MplsLdpEntityFrIfIndexOrZero_Type()
)
mplsLdpEntityFrIfIndexOrZero.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrIfIndexOrZero.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrIfIndexOrZero.setDescription("This value represents either the InterfaceIndex of the 'ifLayer' where the Frame Relay Labels 'owned' by this entry were created, or 0 (zero). The value of zero means that the InterfaceIndex is not known. For example, if the InterfaceIndex is created subsequent to the Frame Relay Label's creation, then it would not be known. However, if the InterfaceIndex is known, then it must be represented by this value. If an InterfaceIndex becomes known, then the network management entity (e.g. SNMP agent) responsible for this object MUST change the value from 0 (zero) to the value of the InterfaceIndex. If an Frame Relay Label is being used in forwarding data, then the value of this object MUST be the InterfaceIndex.")


class _MplsLdpEntityFrMergeCap_Type(Integer32):
    """Custom type mplsLdpEntityFrMergeCap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("notSupported", 0),
          ("supported", 1))
    )


_MplsLdpEntityFrMergeCap_Type.__name__ = "Integer32"
_MplsLdpEntityFrMergeCap_Object = MibTableColumn
mplsLdpEntityFrMergeCap = _MplsLdpEntityFrMergeCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 2),
    _MplsLdpEntityFrMergeCap_Type()
)
mplsLdpEntityFrMergeCap.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrMergeCap.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrMergeCap.setDescription("This represents whether or not Frame Relay merge capability is supported.")


class _MplsLdpEntityFrLabelRangeComponents_Type(Unsigned32):
    """Custom type mplsLdpEntityFrLabelRangeComponents based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpEntityFrLabelRangeComponents_Type.__name__ = "Unsigned32"
_MplsLdpEntityFrLabelRangeComponents_Object = MibTableColumn
mplsLdpEntityFrLabelRangeComponents = _MplsLdpEntityFrLabelRangeComponents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 3),
    _MplsLdpEntityFrLabelRangeComponents_Type()
)
mplsLdpEntityFrLabelRangeComponents.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrLabelRangeComponents.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrLabelRangeComponents.setDescription("Number of LabelRange Components in the Initialization message. This also represents the number of entries in the mplsLdpEntityConfFrLabelRangeTable which correspond to this entry.")


class _MplsLdpEntityFrLen_Type(Integer32):
    """Custom type mplsLdpEntityFrLen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tenDlciBits", 0),
          ("twentyThreeDlciBits", 2))
    )


_MplsLdpEntityFrLen_Type.__name__ = "Integer32"
_MplsLdpEntityFrLen_Object = MibTableColumn
mplsLdpEntityFrLen = _MplsLdpEntityFrLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 4),
    _MplsLdpEntityFrLen_Type()
)
mplsLdpEntityFrLen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrLen.setDescription("This object specifies the DLCI bits.")


class _MplsLdpEntityFrVcDirectionality_Type(Integer32):
    """Custom type mplsLdpEntityFrVcDirectionality based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("bidirectional", 0),
          ("unidirection", 1))
    )


_MplsLdpEntityFrVcDirectionality_Type.__name__ = "Integer32"
_MplsLdpEntityFrVcDirectionality_Object = MibTableColumn
mplsLdpEntityFrVcDirectionality = _MplsLdpEntityFrVcDirectionality_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 5),
    _MplsLdpEntityFrVcDirectionality_Type()
)
mplsLdpEntityFrVcDirectionality.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrVcDirectionality.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrVcDirectionality.setDescription("If the value of this object is 'bidirectional(0)', then the LSR supports the use of a given DLCI as a label for both directions independently. If the value of this object is 'unidirectional(1)', then the LSR uses the given DLCI as a label in only one direction.")
_MplsLdpEntityFrParmsStorageType_Type = StorageType
_MplsLdpEntityFrParmsStorageType_Object = MibTableColumn
mplsLdpEntityFrParmsStorageType = _MplsLdpEntityFrParmsStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 6),
    _MplsLdpEntityFrParmsStorageType_Type()
)
mplsLdpEntityFrParmsStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrParmsStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrParmsStorageType.setDescription("The storage type for this entry.")
_MplsLdpEntityFrParmsRowStatus_Type = RowStatus
_MplsLdpEntityFrParmsRowStatus_Object = MibTableColumn
mplsLdpEntityFrParmsRowStatus = _MplsLdpEntityFrParmsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 1, 1, 7),
    _MplsLdpEntityFrParmsRowStatus_Type()
)
mplsLdpEntityFrParmsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityFrParmsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityFrParmsRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. NOTE: This RowStatus object should have the same value of the 'mplsLdpEntityRowStatus' related to this entry.")
_MplsLdpEntityConfFrLabelRangeTable_Object = MibTable
mplsLdpEntityConfFrLabelRangeTable = _MplsLdpEntityConfFrLabelRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 2)
)
if mibBuilder.loadTexts:
    mplsLdpEntityConfFrLabelRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfFrLabelRangeTable.setDescription("This table contains information about the Optional Parameters to specify what this Entity is going to specify for Frame Relay specific LDP Intialization Messages.")
_MplsLdpEntityConfFrLabelRangeEntry_Object = MibTableRow
mplsLdpEntityConfFrLabelRangeEntry = _MplsLdpEntityConfFrLabelRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 2, 1)
)
mplsLdpEntityConfFrLabelRangeEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpConfFrMinimumDlci"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityConfFrLabelRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityConfFrLabelRangeEntry.setDescription("An entry in this table represents the Frame Relay optional parameters associated with the LDP entity.")


class _MplsLdpConfFrMinimumDlci_Type(Integer32):
    """Custom type mplsLdpConfFrMinimumDlci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4194303),
    )


_MplsLdpConfFrMinimumDlci_Type.__name__ = "Integer32"
_MplsLdpConfFrMinimumDlci_Object = MibTableColumn
mplsLdpConfFrMinimumDlci = _MplsLdpConfFrMinimumDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 2, 1, 1),
    _MplsLdpConfFrMinimumDlci_Type()
)
mplsLdpConfFrMinimumDlci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpConfFrMinimumDlci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfFrMinimumDlci.setDescription("The lower bound which is supported. This value should be the same as that in the Frame Relay Label Range Component's Minimum DLCI field.")


class _MplsLdpConfFrMaximumDlci_Type(Integer32):
    """Custom type mplsLdpConfFrMaximumDlci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4194303),
    )


_MplsLdpConfFrMaximumDlci_Type.__name__ = "Integer32"
_MplsLdpConfFrMaximumDlci_Object = MibTableColumn
mplsLdpConfFrMaximumDlci = _MplsLdpConfFrMaximumDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 2, 1, 2),
    _MplsLdpConfFrMaximumDlci_Type()
)
mplsLdpConfFrMaximumDlci.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfFrMaximumDlci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfFrMaximumDlci.setDescription("The upper bound which is supported. This value should be the same as that in the Frame Relay Label Range Component's Maximum DLCI field.")
_MplsLdpConfFrStorageType_Type = StorageType
_MplsLdpConfFrStorageType_Object = MibTableColumn
mplsLdpConfFrStorageType = _MplsLdpConfFrStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 2, 1, 3),
    _MplsLdpConfFrStorageType_Type()
)
mplsLdpConfFrStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfFrStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfFrStorageType.setDescription("The storage type for this entry.")
_MplsLdpConfFrRowStatus_Type = RowStatus
_MplsLdpConfFrRowStatus_Object = MibTableColumn
mplsLdpConfFrRowStatus = _MplsLdpConfFrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 5, 2, 1, 4),
    _MplsLdpConfFrRowStatus_Type()
)
mplsLdpConfFrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpConfFrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpConfFrRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention. If the value of the object 'mplsLdpEntityOptionalParameters' contains the value of 'frameRelaySessionParameters(3)' then there must be at least one corresponding entry in this table. NOTE: This RowStatus object should have the same value of the 'mplsLdpEntityRowStatus' related to this entry.")
_MplsLdpEntityStatsTable_Object = MibTable
mplsLdpEntityStatsTable = _MplsLdpEntityStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6)
)
if mibBuilder.loadTexts:
    mplsLdpEntityStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsTable.setDescription("This table is a read-only table which augments the mplsLdpEntityTable. The purpose of this table is to keep statistical information about the LDP Entities on the LSR.")
_MplsLdpEntityStatsEntry_Object = MibTableRow
mplsLdpEntityStatsEntry = _MplsLdpEntityStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityStatsEntry.setDescription("A row in this table contains statistical information about an LDP Entity. Some counters contained in a row are for fatal errors received during a former LDP Session associated with this entry. For example, an Ldp Pdu received on a TCP connection for an LDP Session which contains a fatal error is counted here, because the session is terminated. If the error is NOT fatal (i.e. and the Session remains), then the error is counted in the mplsLdpSessionStatsEntry.")
_MplsLdpAttemptedSessions_Type = Counter32
_MplsLdpAttemptedSessions_Object = MibTableColumn
mplsLdpAttemptedSessions = _MplsLdpAttemptedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 1),
    _MplsLdpAttemptedSessions_Type()
)
mplsLdpAttemptedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpAttemptedSessions.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpAttemptedSessions.setDescription("A count of the total attempted sessions for this LDP Entity.")
_MplsLdpSessionRejectedNoHelloErrors_Type = Counter32
_MplsLdpSessionRejectedNoHelloErrors_Object = MibTableColumn
mplsLdpSessionRejectedNoHelloErrors = _MplsLdpSessionRejectedNoHelloErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 2),
    _MplsLdpSessionRejectedNoHelloErrors_Type()
)
mplsLdpSessionRejectedNoHelloErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedNoHelloErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedNoHelloErrors.setDescription("A count of the Session Rejected/No Hello Error Notification Messages sent or received by this LDP Entity.")
_MplsLdpSessionRejectedAdvertisementErrors_Type = Counter32
_MplsLdpSessionRejectedAdvertisementErrors_Object = MibTableColumn
mplsLdpSessionRejectedAdvertisementErrors = _MplsLdpSessionRejectedAdvertisementErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 3),
    _MplsLdpSessionRejectedAdvertisementErrors_Type()
)
mplsLdpSessionRejectedAdvertisementErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedAdvertisementErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedAdvertisementErrors.setDescription("A count of the Session Rejected/Parameters Advertisement Mode Error Notification Messages sent or received by this LDP Entity.")
_MplsLdpSessionRejectedMaxPduErrors_Type = Counter32
_MplsLdpSessionRejectedMaxPduErrors_Object = MibTableColumn
mplsLdpSessionRejectedMaxPduErrors = _MplsLdpSessionRejectedMaxPduErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 4),
    _MplsLdpSessionRejectedMaxPduErrors_Type()
)
mplsLdpSessionRejectedMaxPduErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedMaxPduErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedMaxPduErrors.setDescription("A count of the Session Rejected/Parameters Max Pdu Length Error Notification Messages sent or received by this LDP Entity.")
_MplsLdpSessionRejectedLabelRangeErrors_Type = Counter32
_MplsLdpSessionRejectedLabelRangeErrors_Object = MibTableColumn
mplsLdpSessionRejectedLabelRangeErrors = _MplsLdpSessionRejectedLabelRangeErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 5),
    _MplsLdpSessionRejectedLabelRangeErrors_Type()
)
mplsLdpSessionRejectedLabelRangeErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedLabelRangeErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionRejectedLabelRangeErrors.setDescription("A count of the Session Rejected/Parameters Label Range Notification Notification Messages sent or received by this LDP Entity.")
_MplsLdpBadLdpIdentifierErrors_Type = Counter32
_MplsLdpBadLdpIdentifierErrors_Object = MibTableColumn
mplsLdpBadLdpIdentifierErrors = _MplsLdpBadLdpIdentifierErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 6),
    _MplsLdpBadLdpIdentifierErrors_Type()
)
mplsLdpBadLdpIdentifierErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpBadLdpIdentifierErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpBadLdpIdentifierErrors.setReference("LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpBadLdpIdentifierErrors.setDescription("This object counts the number of Bad LDP Identifier Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity.")
_MplsLdpBadPduLengthErrors_Type = Counter32
_MplsLdpBadPduLengthErrors_Object = MibTableColumn
mplsLdpBadPduLengthErrors = _MplsLdpBadPduLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 7),
    _MplsLdpBadPduLengthErrors_Type()
)
mplsLdpBadPduLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpBadPduLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpBadPduLengthErrors.setReference("LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpBadPduLengthErrors.setDescription("This object counts the number of Bad Pdu Length Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity.")
_MplsLdpBadMessageLengthErrors_Type = Counter32
_MplsLdpBadMessageLengthErrors_Object = MibTableColumn
mplsLdpBadMessageLengthErrors = _MplsLdpBadMessageLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 8),
    _MplsLdpBadMessageLengthErrors_Type()
)
mplsLdpBadMessageLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpBadMessageLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpBadMessageLengthErrors.setReference("LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpBadMessageLengthErrors.setDescription("This object counts the number of Bad Message Length Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity.")
_MplsLdpBadTlvLengthErrors_Type = Counter32
_MplsLdpBadTlvLengthErrors_Object = MibTableColumn
mplsLdpBadTlvLengthErrors = _MplsLdpBadTlvLengthErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 9),
    _MplsLdpBadTlvLengthErrors_Type()
)
mplsLdpBadTlvLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpBadTlvLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpBadTlvLengthErrors.setReference("LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpBadTlvLengthErrors.setDescription("This object counts the number of Bad TLV Length Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity.")
_MplsLdpMalformedTlvValueErrors_Type = Counter32
_MplsLdpMalformedTlvValueErrors_Object = MibTableColumn
mplsLdpMalformedTlvValueErrors = _MplsLdpMalformedTlvValueErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 10),
    _MplsLdpMalformedTlvValueErrors_Type()
)
mplsLdpMalformedTlvValueErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpMalformedTlvValueErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpMalformedTlvValueErrors.setReference("LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpMalformedTlvValueErrors.setDescription("This object counts the number of Malformed TLV Value Fatal Errors detected by the session(s) (past and present) associated with this LDP Entity.")
_MplsLdpKeepAliveTimerExpiredErrors_Type = Counter32
_MplsLdpKeepAliveTimerExpiredErrors_Object = MibTableColumn
mplsLdpKeepAliveTimerExpiredErrors = _MplsLdpKeepAliveTimerExpiredErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 11),
    _MplsLdpKeepAliveTimerExpiredErrors_Type()
)
mplsLdpKeepAliveTimerExpiredErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpKeepAliveTimerExpiredErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpKeepAliveTimerExpiredErrors.setReference("LDP Specification, Section 3.5.1.2.")
if mibBuilder.loadTexts:
    mplsLdpKeepAliveTimerExpiredErrors.setDescription("This object counts the number of Session Keep Alive Timer Expired Errors detected by the session(s) (past and present) associated with this LDP Entity.")
_MplsLdpShutdownNotifReceived_Type = Counter32
_MplsLdpShutdownNotifReceived_Object = MibTableColumn
mplsLdpShutdownNotifReceived = _MplsLdpShutdownNotifReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 12),
    _MplsLdpShutdownNotifReceived_Type()
)
mplsLdpShutdownNotifReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpShutdownNotifReceived.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpShutdownNotifReceived.setDescription("This object counts the number of Shutdown Notfications received related to session(s) (past and present) associated with this LDP Entity.")
_MplsLdpShutdownNotifSent_Type = Counter32
_MplsLdpShutdownNotifSent_Object = MibTableColumn
mplsLdpShutdownNotifSent = _MplsLdpShutdownNotifSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 2, 6, 1, 13),
    _MplsLdpShutdownNotifSent_Type()
)
mplsLdpShutdownNotifSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpShutdownNotifSent.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpShutdownNotifSent.setDescription("This object counts the number of Shutdown Notfications sent related to session(s) (past and present) associated with this LDP Entity.")
_MplsLdpEntityPeerObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityPeerObjects = _MplsLdpEntityPeerObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3)
)
_MplsLdpEntityPeerTable_Object = MibTable
mplsLdpEntityPeerTable = _MplsLdpEntityPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityPeerTable.setDescription("Information about LDP peers known by Entities in the mplsLdpEntityTable. The information in this table is based on information from the Entity-Peer interaction but is not appropriate for the mplsLdpSessionTable.")
_MplsLdpEntityPeerEntry_Object = MibTableRow
mplsLdpEntityPeerEntry = _MplsLdpEntityPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 1, 1)
)
mplsLdpEntityPeerEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpPeerLdpId"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityPeerEntry.setDescription("Information about a single Peer which is related to an entity.")
_MplsLdpPeerLdpId_Type = MplsLdpIdentifier
_MplsLdpPeerLdpId_Object = MibTableColumn
mplsLdpPeerLdpId = _MplsLdpPeerLdpId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 1, 1, 1),
    _MplsLdpPeerLdpId_Type()
)
mplsLdpPeerLdpId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpPeerLdpId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerLdpId.setDescription("The LDP identifier of this LDP Peer.")


class _MplsLdpPeerLabelDistributionMethod_Type(Integer32):
    """Custom type mplsLdpPeerLabelDistributionMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("downstreamOnDemand", 1),
          ("downstreamUnsolicited", 2))
    )


_MplsLdpPeerLabelDistributionMethod_Type.__name__ = "Integer32"
_MplsLdpPeerLabelDistributionMethod_Object = MibTableColumn
mplsLdpPeerLabelDistributionMethod = _MplsLdpPeerLabelDistributionMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 1, 1, 2),
    _MplsLdpPeerLabelDistributionMethod_Type()
)
mplsLdpPeerLabelDistributionMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerLabelDistributionMethod.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerLabelDistributionMethod.setReference("draft-ietf-mpls-arch-06.txt [20].")
if mibBuilder.loadTexts:
    mplsLdpPeerLabelDistributionMethod.setDescription("For any given LDP session, the method of label distribution must be specified.")


class _MplsLdpPeerLoopDetectionForPV_Type(Integer32):
    """Custom type mplsLdpPeerLoopDetectionForPV based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )


_MplsLdpPeerLoopDetectionForPV_Type.__name__ = "Integer32"
_MplsLdpPeerLoopDetectionForPV_Object = MibTableColumn
mplsLdpPeerLoopDetectionForPV = _MplsLdpPeerLoopDetectionForPV_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 1, 1, 3),
    _MplsLdpPeerLoopDetectionForPV_Type()
)
mplsLdpPeerLoopDetectionForPV.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerLoopDetectionForPV.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerLoopDetectionForPV.setDescription("An indication of whether loop detection based on path vectors is disabled or enabled for this Peer. If this object has a value of disabled(0), then loop detection is disabled. Otherwise, if this object has a value of enabled(1), then loop detection based on path vectors is enabled.")


class _MplsLdpPeerPathVectorLimit_Type(Integer32):
    """Custom type mplsLdpPeerPathVectorLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpPeerPathVectorLimit_Type.__name__ = "Integer32"
_MplsLdpPeerPathVectorLimit_Object = MibTableColumn
mplsLdpPeerPathVectorLimit = _MplsLdpPeerPathVectorLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 1, 1, 4),
    _MplsLdpPeerPathVectorLimit_Type()
)
mplsLdpPeerPathVectorLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpPeerPathVectorLimit.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpPeerPathVectorLimit.setDescription("If the value of 'mplsLdpPeerLoopDetectionForPV' for this entry is 'enabled(1)', the this object represents that Path Vector Limit for this peer. If the value of 'mplsLdpPeerLoopDetectionForPV' for this entry is 'disabled(0)', then this value should be 0 (zero).")
_MplsLdpHelloAdjacencyObjects_ObjectIdentity = ObjectIdentity
mplsLdpHelloAdjacencyObjects = _MplsLdpHelloAdjacencyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 2)
)
_MplsLdpHelloAdjacencyTable_Object = MibTable
mplsLdpHelloAdjacencyTable = _MplsLdpHelloAdjacencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyTable.setDescription("A table of Hello Adjacencies for Sessions.")
_MplsLdpHelloAdjacencyEntry_Object = MibTableRow
mplsLdpHelloAdjacencyEntry = _MplsLdpHelloAdjacencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 2, 1, 1)
)
mplsLdpHelloAdjacencyEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpHelloAdjacencyIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyEntry.setDescription("Each row represents a single LDP Hello Adjacency. An LDP Session can have one or more Hello adjacencies.")


class _MplsLdpHelloAdjacencyIndex_Type(Unsigned32):
    """Custom type mplsLdpHelloAdjacencyIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpHelloAdjacencyIndex_Type.__name__ = "Unsigned32"
_MplsLdpHelloAdjacencyIndex_Object = MibTableColumn
mplsLdpHelloAdjacencyIndex = _MplsLdpHelloAdjacencyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 2, 1, 1, 1),
    _MplsLdpHelloAdjacencyIndex_Type()
)
mplsLdpHelloAdjacencyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyIndex.setDescription("An identifier for this specific adjacency.")
_MplsLdpHelloAdjacencyHoldTimeRemaining_Type = TimeInterval
_MplsLdpHelloAdjacencyHoldTimeRemaining_Object = MibTableColumn
mplsLdpHelloAdjacencyHoldTimeRemaining = _MplsLdpHelloAdjacencyHoldTimeRemaining_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 2, 1, 1, 2),
    _MplsLdpHelloAdjacencyHoldTimeRemaining_Type()
)
mplsLdpHelloAdjacencyHoldTimeRemaining.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTimeRemaining.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyHoldTimeRemaining.setDescription("The time remaining for this Hello Adjacency. This interval will change when the 'next' Hello message which corresponds to this Hello Adjacency is received.")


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
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 2, 1, 1, 3),
    _MplsLdpHelloAdjacencyType_Type()
)
mplsLdpHelloAdjacencyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpHelloAdjacencyType.setDescription("This adjacency is the result of a 'link' hello if the value of this object is link(1). Otherwise, it is a result of a 'targeted' hello, targeted(2).")
_MplsLdpSessionObjects_ObjectIdentity = ObjectIdentity
mplsLdpSessionObjects = _MplsLdpSessionObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3)
)


class _MplsLdpSessionUpDownTrapEnable_Type(Integer32):
    """Custom type mplsLdpSessionUpDownTrapEnable based on Integer32"""
    defaultValue = 2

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


_MplsLdpSessionUpDownTrapEnable_Type.__name__ = "Integer32"
_MplsLdpSessionUpDownTrapEnable_Object = MibScalar
mplsLdpSessionUpDownTrapEnable = _MplsLdpSessionUpDownTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 1),
    _MplsLdpSessionUpDownTrapEnable_Type()
)
mplsLdpSessionUpDownTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsLdpSessionUpDownTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionUpDownTrapEnable.setDescription("Indicates whether the traps, 'mplsLdpSessionUp' and 'mplsLdpSessionDown' will be generated or not. If the value of this object is 'enabled(1)' then the traps will generated. If the value of this object is 'disabled(2)' then the traps will not be generated. The DEFVAL is set to 'disabled(1)'.")
_MplsLdpSessionTable_Object = MibTable
mplsLdpSessionTable = _MplsLdpSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2)
)
if mibBuilder.loadTexts:
    mplsLdpSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionTable.setDescription("A table of Sessions between the LDP Entities and LDP Peers. Each row represents a single session.")
_MplsLdpSessionEntry_Object = MibTableRow
mplsLdpSessionEntry = _MplsLdpSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2, 1)
)
mplsLdpSessionEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpPeerLdpId"),
)
if mibBuilder.loadTexts:
    mplsLdpSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionEntry.setDescription("An entry in this table represents information on a single session between an LDP Entity and LDP Peer. The information contained in a row is read-only.")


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
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2, 1, 1),
    _MplsLdpSessionState_Type()
)
mplsLdpSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionState.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionState.setDescription("The current state of the session, all of the states 1 - 5 are based on the state machine for session negotiation behavior.")


class _MplsLdpSessionProtocolVersion_Type(Integer32):
    """Custom type mplsLdpSessionProtocolVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpSessionProtocolVersion_Type.__name__ = "Integer32"
_MplsLdpSessionProtocolVersion_Object = MibTableColumn
mplsLdpSessionProtocolVersion = _MplsLdpSessionProtocolVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2, 1, 2),
    _MplsLdpSessionProtocolVersion_Type()
)
mplsLdpSessionProtocolVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionProtocolVersion.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionProtocolVersion.setDescription("The version of the LDP Protocol which this session is using.")
_MplsLdpSessionKeepAliveHoldTimeRemaining_Type = TimeInterval
_MplsLdpSessionKeepAliveHoldTimeRemaining_Object = MibTableColumn
mplsLdpSessionKeepAliveHoldTimeRemaining = _MplsLdpSessionKeepAliveHoldTimeRemaining_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2, 1, 3),
    _MplsLdpSessionKeepAliveHoldTimeRemaining_Type()
)
mplsLdpSessionKeepAliveHoldTimeRemaining.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveHoldTimeRemaining.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionKeepAliveHoldTimeRemaining.setDescription("The keep alive hold time remaining for this session.")


class _MplsLdpSessionMaxPduLength_Type(Unsigned32):
    """Custom type mplsLdpSessionMaxPduLength based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MplsLdpSessionMaxPduLength_Type.__name__ = "Unsigned32"
_MplsLdpSessionMaxPduLength_Object = MibTableColumn
mplsLdpSessionMaxPduLength = _MplsLdpSessionMaxPduLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2, 1, 4),
    _MplsLdpSessionMaxPduLength_Type()
)
mplsLdpSessionMaxPduLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionMaxPduLength.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionMaxPduLength.setDescription("The value of maximum allowable length for LDP PDUs for this session. This value may have been negotiated during the Session Initialization.")
_MplsLdpSessionDiscontinuityTime_Type = TimeStamp
_MplsLdpSessionDiscontinuityTime_Object = MibTableColumn
mplsLdpSessionDiscontinuityTime = _MplsLdpSessionDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 2, 1, 5),
    _MplsLdpSessionDiscontinuityTime_Type()
)
mplsLdpSessionDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this session's counters suffered a discontinuity. The relevant counters are the specific instances associated with this session of any Counter32 or Counter64 object contained in the mplsLdpSessionStatsTable. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value. Also, an NMS can distinguish when a session between a given Entity and Peer goes away and then is 're-established'. This value would change and thus indicate to the NMS that this is a different session.")
_MplsLdpAtmSessionTable_Object = MibTable
mplsLdpAtmSessionTable = _MplsLdpAtmSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 4)
)
if mibBuilder.loadTexts:
    mplsLdpAtmSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpAtmSessionTable.setDescription("A table which relates Sessions in the 'mplsLdpSessionTable' and their label range intersections. There could be one or more label range intersections between an LDP Entity and LDP Peer using ATM as the underlying media. Each row represents a single label range intersection. NOTE: this table cannot use the 'AUGMENTS' clause because there is not necessarily a one-to-one mapping between this table and the mplsLdpSessionTable.")
_MplsLdpAtmSessionEntry_Object = MibTableRow
mplsLdpAtmSessionEntry = _MplsLdpAtmSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 4, 1)
)
mplsLdpAtmSessionEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpSessionAtmLabelRangeLowerBoundVpi"),
    (0, "MPLS-LDP-MIB", "mplsLdpSessionAtmLabelRangeLowerBoundVci"),
)
if mibBuilder.loadTexts:
    mplsLdpAtmSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpAtmSessionEntry.setDescription("An entry in this table represents information on a single label range intersection between an LDP Entity and LDP Peer. The information contained in a row is read-only.")
_MplsLdpSessionAtmLabelRangeLowerBoundVpi_Type = AtmVpIdentifier
_MplsLdpSessionAtmLabelRangeLowerBoundVpi_Object = MibTableColumn
mplsLdpSessionAtmLabelRangeLowerBoundVpi = _MplsLdpSessionAtmLabelRangeLowerBoundVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 4, 1, 1),
    _MplsLdpSessionAtmLabelRangeLowerBoundVpi_Type()
)
mplsLdpSessionAtmLabelRangeLowerBoundVpi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeLowerBoundVpi.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeLowerBoundVpi.setDescription("The minimum VPI number for this range.")
_MplsLdpSessionAtmLabelRangeLowerBoundVci_Type = AtmVcIdentifier
_MplsLdpSessionAtmLabelRangeLowerBoundVci_Object = MibTableColumn
mplsLdpSessionAtmLabelRangeLowerBoundVci = _MplsLdpSessionAtmLabelRangeLowerBoundVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 4, 1, 2),
    _MplsLdpSessionAtmLabelRangeLowerBoundVci_Type()
)
mplsLdpSessionAtmLabelRangeLowerBoundVci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeLowerBoundVci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeLowerBoundVci.setDescription("The minimum VCI number for this range.")
_MplsLdpSessionAtmLabelRangeUpperBoundVpi_Type = AtmVpIdentifier
_MplsLdpSessionAtmLabelRangeUpperBoundVpi_Object = MibTableColumn
mplsLdpSessionAtmLabelRangeUpperBoundVpi = _MplsLdpSessionAtmLabelRangeUpperBoundVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 4, 1, 3),
    _MplsLdpSessionAtmLabelRangeUpperBoundVpi_Type()
)
mplsLdpSessionAtmLabelRangeUpperBoundVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeUpperBoundVpi.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeUpperBoundVpi.setDescription("The maximum VPI number for this range.")
_MplsLdpSessionAtmLabelRangeUpperBoundVci_Type = AtmVcIdentifier
_MplsLdpSessionAtmLabelRangeUpperBoundVci_Object = MibTableColumn
mplsLdpSessionAtmLabelRangeUpperBoundVci = _MplsLdpSessionAtmLabelRangeUpperBoundVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 4, 1, 4),
    _MplsLdpSessionAtmLabelRangeUpperBoundVci_Type()
)
mplsLdpSessionAtmLabelRangeUpperBoundVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeUpperBoundVci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionAtmLabelRangeUpperBoundVci.setDescription("The maximum VCI number for this range.")
_MplsLdpFrameRelaySessionTable_Object = MibTable
mplsLdpFrameRelaySessionTable = _MplsLdpFrameRelaySessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 5)
)
if mibBuilder.loadTexts:
    mplsLdpFrameRelaySessionTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFrameRelaySessionTable.setDescription("A table of Frame Relay label range intersections between the LDP Entities and LDP Peers. Each row represents a single label range intersection. NOTE: this table cannot use the 'AUGMENTS' clause because there is not necessarily a one-to-one mapping between this table and the mplsLdpSessionTable.")
_MplsLdpFrameRelaySessionEntry_Object = MibTableRow
mplsLdpFrameRelaySessionEntry = _MplsLdpFrameRelaySessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 5, 1)
)
mplsLdpFrameRelaySessionEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpFrSessionMinDlci"),
)
if mibBuilder.loadTexts:
    mplsLdpFrameRelaySessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFrameRelaySessionEntry.setDescription("An entry in this table represents information on a single label range intersection between an LDP Entity and LDP Peer. The information contained in a row is read-only.")


class _MplsLdpFrSessionMinDlci_Type(Integer32):
    """Custom type mplsLdpFrSessionMinDlci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4194303),
    )


_MplsLdpFrSessionMinDlci_Type.__name__ = "Integer32"
_MplsLdpFrSessionMinDlci_Object = MibTableColumn
mplsLdpFrSessionMinDlci = _MplsLdpFrSessionMinDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 5, 1, 1),
    _MplsLdpFrSessionMinDlci_Type()
)
mplsLdpFrSessionMinDlci.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpFrSessionMinDlci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFrSessionMinDlci.setDescription("The lower bound of DLCIs which are supported.")


class _MplsLdpFrSessionMaxDlci_Type(Integer32):
    """Custom type mplsLdpFrSessionMaxDlci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4194303),
    )


_MplsLdpFrSessionMaxDlci_Type.__name__ = "Integer32"
_MplsLdpFrSessionMaxDlci_Object = MibTableColumn
mplsLdpFrSessionMaxDlci = _MplsLdpFrSessionMaxDlci_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 5, 1, 2),
    _MplsLdpFrSessionMaxDlci_Type()
)
mplsLdpFrSessionMaxDlci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpFrSessionMaxDlci.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFrSessionMaxDlci.setDescription("The upper bound of DLCIs which are supported.")


class _MplsLdpFrSessionLen_Type(Integer32):
    """Custom type mplsLdpFrSessionLen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tenDlciBits", 0),
          ("twentyThreeDlciBits", 2))
    )


_MplsLdpFrSessionLen_Type.__name__ = "Integer32"
_MplsLdpFrSessionLen_Object = MibTableColumn
mplsLdpFrSessionLen = _MplsLdpFrSessionLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 5, 1, 3),
    _MplsLdpFrSessionLen_Type()
)
mplsLdpFrSessionLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpFrSessionLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFrSessionLen.setDescription("This object specifies the DLCI bits.")
_MplsLdpSessionStatsTable_Object = MibTable
mplsLdpSessionStatsTable = _MplsLdpSessionStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 6)
)
if mibBuilder.loadTexts:
    mplsLdpSessionStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsTable.setDescription("A table of statistics for Sessions between LDP Entities and LDP Peers.")
_MplsLdpSessionStatsEntry_Object = MibTableRow
mplsLdpSessionStatsEntry = _MplsLdpSessionStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 6, 1)
)
if mibBuilder.loadTexts:
    mplsLdpSessionStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsEntry.setDescription("An entry in this table represents statistical information on a single session between an LDP Entity and LDP Peer.")
_MplsLdpSessionStatsUnknownMessageTypeErrors_Type = Counter32
_MplsLdpSessionStatsUnknownMessageTypeErrors_Object = MibTableColumn
mplsLdpSessionStatsUnknownMessageTypeErrors = _MplsLdpSessionStatsUnknownMessageTypeErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 6, 1, 1),
    _MplsLdpSessionStatsUnknownMessageTypeErrors_Type()
)
mplsLdpSessionStatsUnknownMessageTypeErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownMessageTypeErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownMessageTypeErrors.setDescription("This object counts the number of Unknown Message Type Errors detected during this session. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpSeeionDiscontinuityTime.")
_MplsLdpSessionStatsUnknownTlvErrors_Type = Counter32
_MplsLdpSessionStatsUnknownTlvErrors_Object = MibTableColumn
mplsLdpSessionStatsUnknownTlvErrors = _MplsLdpSessionStatsUnknownTlvErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 6, 1, 2),
    _MplsLdpSessionStatsUnknownTlvErrors_Type()
)
mplsLdpSessionStatsUnknownTlvErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownTlvErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionStatsUnknownTlvErrors.setDescription("This object counts the number of Unknown TLV Errors detected during this session. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of mplsLdpSeeionDiscontinuityTime.")
_MplsLdpSessionPeerAddressTable_Object = MibTable
mplsLdpSessionPeerAddressTable = _MplsLdpSessionPeerAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 7)
)
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddressTable.setDescription("This table 'extends' the mplsLdpSessionTable. This table is used to store Label Address Information from Label Address Messages received by this LSR from Peers. This table is read-only and should be updated when Label Withdraw Address Messages are received, i.e. Rows should be deleted as apropriate. NOTE: since more than one address may be contained in a Label Address Message, this table 'extends', rather than 'AUGMENTS' the mplsLdpSessionTable's information.")
_MplsLdpSessionPeerAddressEntry_Object = MibTableRow
mplsLdpSessionPeerAddressEntry = _MplsLdpSessionPeerAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 7, 1)
)
mplsLdpSessionPeerAddressEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-MIB", "mplsLdpPeerLdpId"),
    (0, "MPLS-LDP-MIB", "mplsLdpSessionPeerAddressIndex"),
)
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddressEntry.setDescription("An entry in this table represents information on session's for a single next hop address which was advertised in an Address Message from the LDP peer. The information contained in a row is read-only.")


class _MplsLdpSessionPeerAddressIndex_Type(Unsigned32):
    """Custom type mplsLdpSessionPeerAddressIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpSessionPeerAddressIndex_Type.__name__ = "Unsigned32"
_MplsLdpSessionPeerAddressIndex_Object = MibTableColumn
mplsLdpSessionPeerAddressIndex = _MplsLdpSessionPeerAddressIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 7, 1, 1),
    _MplsLdpSessionPeerAddressIndex_Type()
)
mplsLdpSessionPeerAddressIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddressIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerAddressIndex.setDescription("An index which uniquely identifies this entry within a given session.")
_MplsLdpSessionPeerNextHopAddressType_Type = AddressFamilyNumbers
_MplsLdpSessionPeerNextHopAddressType_Object = MibTableColumn
mplsLdpSessionPeerNextHopAddressType = _MplsLdpSessionPeerNextHopAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 7, 1, 2),
    _MplsLdpSessionPeerNextHopAddressType_Type()
)
mplsLdpSessionPeerNextHopAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddressType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddressType.setDescription("The internetwork layer address type of this Next Hop Address as specified in the Label Address Message associated with this Session. The value of this object indicates how to interpret the value of mplsLdpSessionPeerNextHopAddress.")
_MplsLdpSessionPeerNextHopAddress_Type = MplsLdpGenAddr
_MplsLdpSessionPeerNextHopAddress_Object = MibTableColumn
mplsLdpSessionPeerNextHopAddress = _MplsLdpSessionPeerNextHopAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 3, 3, 7, 1, 3),
    _MplsLdpSessionPeerNextHopAddress_Type()
)
mplsLdpSessionPeerNextHopAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddress.setReference("LDP Specification [18] defines only IPv4 for LDP Protocol Version 1, see section 3.4.3.")
if mibBuilder.loadTexts:
    mplsLdpSessionPeerNextHopAddress.setDescription("The value of the next hop address.")
_MplsLdpLibObjects_ObjectIdentity = ObjectIdentity
mplsLdpLibObjects = _MplsLdpLibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6)
)


class _MplsLdpLibLspUpDownTrapEnable_Type(Integer32):
    """Custom type mplsLdpLibLspUpDownTrapEnable based on Integer32"""
    defaultValue = 2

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


_MplsLdpLibLspUpDownTrapEnable_Type.__name__ = "Integer32"
_MplsLdpLibLspUpDownTrapEnable_Object = MibScalar
mplsLdpLibLspUpDownTrapEnable = _MplsLdpLibLspUpDownTrapEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 1),
    _MplsLdpLibLspUpDownTrapEnable_Type()
)
mplsLdpLibLspUpDownTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsLdpLibLspUpDownTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibLspUpDownTrapEnable.setDescription("Indicates whether traps related to an LSP's operation status should be sent. If the value of this object is 'enabled(1)' then the 'mplsLdpLibLspUp' and the 'mplsLdpLibLspDown' traps will be sent. If the value of this object is 'disabled(2)' then those traps will not be sent.")
_MplsLdpLibTable_Object = MibTable
mplsLdpLibTable = _MplsLdpLibTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2)
)
if mibBuilder.loadTexts:
    mplsLdpLibTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibTable.setDescription("This table represents LIB (Label Information Base) Information. The table is read-only.")
_MplsLdpLibEntry_Object = MibTableRow
mplsLdpLibEntry = _MplsLdpLibEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1)
)
mplsLdpLibEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpLibLspId"),
)
if mibBuilder.loadTexts:
    mplsLdpLibEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibEntry.setDescription("Each row represents a single LDP LIB entry.")


class _MplsLdpLibLspId_Type(Unsigned32):
    """Custom type mplsLdpLibLspId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpLibLspId_Type.__name__ = "Unsigned32"
_MplsLdpLibLspId_Object = MibTableColumn
mplsLdpLibLspId = _MplsLdpLibLspId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 1),
    _MplsLdpLibLspId_Type()
)
mplsLdpLibLspId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpLibLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibLspId.setDescription("This number is used to uniquely identify this row, since this row is associated with a specific LSP, it may also be used to describe a unique number for an LSP. This number is used in the mplsLdpFecTable to identify which FECs or FEC is associated with this LIB entry.")
_MplsLdpLibLabelInIfIndex_Type = InterfaceIndex
_MplsLdpLibLabelInIfIndex_Object = MibTableColumn
mplsLdpLibLabelInIfIndex = _MplsLdpLibLabelInIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 2),
    _MplsLdpLibLabelInIfIndex_Type()
)
mplsLdpLibLabelInIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibLabelInIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibLabelInIfIndex.setDescription("The ifIndex of the 'mplsLdpInLabel'.")
_MplsLdpLibLabelOutIfIndex_Type = InterfaceIndex
_MplsLdpLibLabelOutIfIndex_Object = MibTableColumn
mplsLdpLibLabelOutIfIndex = _MplsLdpLibLabelOutIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 3),
    _MplsLdpLibLabelOutIfIndex_Type()
)
mplsLdpLibLabelOutIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibLabelOutIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibLabelOutIfIndex.setDescription("The ifIndex of the 'mplsLdpOutLabel'.")
_MplsLdpLibInLabelType_Type = MplsLdpLabelTypes
_MplsLdpLibInLabelType_Object = MibTableColumn
mplsLdpLibInLabelType = _MplsLdpLibInLabelType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 4),
    _MplsLdpLibInLabelType_Type()
)
mplsLdpLibInLabelType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibInLabelType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibInLabelType.setDescription("The Layer 2 Label Type for 'mplsLdpInLabel'.")
_MplsLdpLibInLabel_Type = MplsLabel
_MplsLdpLibInLabel_Object = MibTableColumn
mplsLdpLibInLabel = _MplsLdpLibInLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 5),
    _MplsLdpLibInLabel_Type()
)
mplsLdpLibInLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibInLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibInLabel.setDescription("The incoming label of this LSP.")
_MplsLdpLibOutLabelType_Type = MplsLdpLabelTypes
_MplsLdpLibOutLabelType_Object = MibTableColumn
mplsLdpLibOutLabelType = _MplsLdpLibOutLabelType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 6),
    _MplsLdpLibOutLabelType_Type()
)
mplsLdpLibOutLabelType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibOutLabelType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibOutLabelType.setDescription("The Layer 2 Label Type for 'mplsLdpOutLabel'.")
_MplsLdpLibOutLabel_Type = MplsLabel
_MplsLdpLibOutLabel_Object = MibTableColumn
mplsLdpLibOutLabel = _MplsLdpLibOutLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 7),
    _MplsLdpLibOutLabel_Type()
)
mplsLdpLibOutLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibOutLabel.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibOutLabel.setDescription("The outgoing label of this LSP.")


class _MplsLdpLibOperationStatus_Type(Integer32):
    """Custom type mplsLdpLibOperationStatus based on Integer32"""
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
          ("up", 2),
          ("down", 3))
    )


_MplsLdpLibOperationStatus_Type.__name__ = "Integer32"
_MplsLdpLibOperationStatus_Object = MibTableColumn
mplsLdpLibOperationStatus = _MplsLdpLibOperationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 8),
    _MplsLdpLibOperationStatus_Type()
)
mplsLdpLibOperationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibOperationStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibOperationStatus.setDescription("The operation status of this LSP. unknown(1), -- cannot be determined up(2), -- LSP is up down(3) -- LSP is down.")
_MplsLdpLibLspLastChange_Type = TimeStamp
_MplsLdpLibLspLastChange_Object = MibTableColumn
mplsLdpLibLspLastChange = _MplsLdpLibLspLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 2, 1, 9),
    _MplsLdpLibLspLastChange_Type()
)
mplsLdpLibLspLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpLibLspLastChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpLibLspLastChange.setDescription("The value of sysUpTime on the most recent occasion that the 'mplsLdpLibOperationStatus' changed. If the status has not changed since the last re-initialization of the network management entity (i.e. SNMP agent), then this object should have the value of 0 (zero).")
_MplsLdpFecTable_Object = MibTable
mplsLdpFecTable = _MplsLdpFecTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3)
)
if mibBuilder.loadTexts:
    mplsLdpFecTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecTable.setDescription("This table represents the FEC (Forwarding Equivalence Class) Information associated with an LSP. The table is read-only.")
_MplsLdpFecEntry_Object = MibTableRow
mplsLdpFecEntry = _MplsLdpFecEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1)
)
mplsLdpFecEntry.setIndexNames(
    (0, "MPLS-LDP-MIB", "mplsLdpFecType"),
    (0, "MPLS-LDP-MIB", "mplsLdpFecAddressFamily"),
    (0, "MPLS-LDP-MIB", "mplsLdpFecAddressLength"),
    (0, "MPLS-LDP-MIB", "mplsLdpFecAddress"),
    (0, "MPLS-LDP-MIB", "mplsLdpFecLspId"),
)
if mibBuilder.loadTexts:
    mplsLdpFecEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecEntry.setDescription("Each row represents a single FEC Element.")


class _MplsLdpFecType_Type(Integer32):
    """Custom type mplsLdpFecType based on Integer32"""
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


_MplsLdpFecType_Type.__name__ = "Integer32"
_MplsLdpFecType_Object = MibTableColumn
mplsLdpFecType = _MplsLdpFecType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1, 1),
    _MplsLdpFecType_Type()
)
mplsLdpFecType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpFecType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecType.setDescription("The type of the FEC. If the value of this object is 'prefix(1)' then the FEC type described by this row is for address prefixes. If the value of this object is 'hostAddress(2)' then the FEC type described by this row is a host address.")
_MplsLdpFecAddressFamily_Type = AddressFamilyNumbers
_MplsLdpFecAddressFamily_Object = MibTableColumn
mplsLdpFecAddressFamily = _MplsLdpFecAddressFamily_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1, 2),
    _MplsLdpFecAddressFamily_Type()
)
mplsLdpFecAddressFamily.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpFecAddressFamily.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecAddressFamily.setDescription("The value of this object is from the Address Family Numbers.")


class _MplsLdpFecAddressLength_Type(Integer32):
    """Custom type mplsLdpFecAddressLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsLdpFecAddressLength_Type.__name__ = "Integer32"
_MplsLdpFecAddressLength_Object = MibTableColumn
mplsLdpFecAddressLength = _MplsLdpFecAddressLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1, 3),
    _MplsLdpFecAddressLength_Type()
)
mplsLdpFecAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpFecAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecAddressLength.setDescription("If the value of 'mplsLdpFecType' is 'prefix(1)' then the value of this object is the length in bits of the address prefix represented by 'mplsLdpFecAddress', or if the length is zero then this is a special value which indicates that the prefix matches all addresses. In this case the prefix is also zero (i.e. 'mplsLdpFecAddress' will have the value of zero.)")
_MplsLdpFecAddress_Type = MplsLdpGenAddr
_MplsLdpFecAddress_Object = MibTableColumn
mplsLdpFecAddress = _MplsLdpFecAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1, 4),
    _MplsLdpFecAddress_Type()
)
mplsLdpFecAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpFecAddress.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecAddress.setDescription("If the value of 'mplsLdpFecType' is 'prefix(1)' then the value of this object is the address prefix. If the value of the 'mplsLdpFecAddressLength' is object is zero, then this object should also be zero.")


class _MplsLdpFecLspId_Type(Unsigned32):
    """Custom type mplsLdpFecLspId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_MplsLdpFecLspId_Type.__name__ = "Unsigned32"
_MplsLdpFecLspId_Object = MibTableColumn
mplsLdpFecLspId = _MplsLdpFecLspId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1, 5),
    _MplsLdpFecLspId_Type()
)
mplsLdpFecLspId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpFecLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecLspId.setDescription("This number represents the LSP which is related to this FEC. The value of this index should correspond to the 'mplsLdpLibLspId' in the LIB table.")
_MplsLdpFecSessionRowPointer_Type = RowPointer
_MplsLdpFecSessionRowPointer_Object = MibTableColumn
mplsLdpFecSessionRowPointer = _MplsLdpFecSessionRowPointer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 1, 6, 3, 1, 6),
    _MplsLdpFecSessionRowPointer_Type()
)
mplsLdpFecSessionRowPointer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsLdpFecSessionRowPointer.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFecSessionRowPointer.setDescription("A pointer to a row in the 'mplsLdpSessionTable' which is related to this FEC entry. The NULL OID zeroDotzero is interpreted to mean there is no known Session related to this FEC.")
_MplsLdpNotifications_ObjectIdentity = ObjectIdentity
mplsLdpNotifications = _MplsLdpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2)
)
_MplsLdpNotificationPrefix_ObjectIdentity = ObjectIdentity
mplsLdpNotificationPrefix = _MplsLdpNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0)
)
_MplsLdpConformance_ObjectIdentity = ObjectIdentity
mplsLdpConformance = _MplsLdpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3)
)
_MplsLdpGroups_ObjectIdentity = ObjectIdentity
mplsLdpGroups = _MplsLdpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 1)
)
_MplsLdpCompliances_ObjectIdentity = ObjectIdentity
mplsLdpCompliances = _MplsLdpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 2)
)
mplsLdpEntityEntry.registerAugmentions(
    ("MPLS-LDP-MIB",
     "mplsLdpEntityStatsEntry")
)
mplsLdpEntityStatsEntry.setIndexNames(*mplsLdpEntityEntry.getIndexNames())
mplsLdpSessionEntry.registerAugmentions(
    ("MPLS-LDP-MIB",
     "mplsLdpSessionStatsEntry")
)
mplsLdpSessionStatsEntry.setIndexNames(*mplsLdpSessionEntry.getIndexNames())

# Managed Objects groups

mplsLdpGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 1, 1)
)
mplsLdpGeneralGroup.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpLsrId"),
        ("MPLS-LDP-MIB", "mplsLdpLsrLabelRetentionMode"),
        ("MPLS-LDP-MIB", "mplsLdpLsrLoopDetectionCapable"),
        ("MPLS-LDP-MIB", "mplsLdpEntityIndexNext"),
        ("MPLS-LDP-MIB", "mplsLdpEntityProtocolVersion"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAdminStatus"),
        ("MPLS-LDP-MIB", "mplsLdpEntityOperStatus"),
        ("MPLS-LDP-MIB", "mplsLdpEntityWellKnownDiscoveryPort"),
        ("MPLS-LDP-MIB", "mplsLdpEntityMaxPduLength"),
        ("MPLS-LDP-MIB", "mplsLdpEntityKeepAliveHoldTimer"),
        ("MPLS-LDP-MIB", "mplsLdpEntityHelloHoldTimer"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFailedInitSessionTrapEnable"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFailedInitSessionThreshold"),
        ("MPLS-LDP-MIB", "mplsLdpEntityLabelDistributionMethod"),
        ("MPLS-LDP-MIB", "mplsLdpEntityPVLimitMismatchTrapEnable"),
        ("MPLS-LDP-MIB", "mplsLdpEntityPathVectorLimit"),
        ("MPLS-LDP-MIB", "mplsLdpEntityHopCountLoopDetection"),
        ("MPLS-LDP-MIB", "mplsLdpEntityHopCount"),
        ("MPLS-LDP-MIB", "mplsLdpEntityTargetedPeer"),
        ("MPLS-LDP-MIB", "mplsLdpEntityTargetedPeerAddrType"),
        ("MPLS-LDP-MIB", "mplsLdpEntityTargetedPeerAddr"),
        ("MPLS-LDP-MIB", "mplsLdpEntityOptionalParameters"),
        ("MPLS-LDP-MIB", "mplsLdpEntityDiscontinuityTime"),
        ("MPLS-LDP-MIB", "mplsLdpEntityStorageType"),
        ("MPLS-LDP-MIB", "mplsLdpEntityRowStatus"),
        ("MPLS-LDP-MIB", "mplsLdpAttemptedSessions"),
        ("MPLS-LDP-MIB", "mplsLdpSessionRejectedNoHelloErrors"),
        ("MPLS-LDP-MIB", "mplsLdpSessionRejectedAdvertisementErrors"),
        ("MPLS-LDP-MIB", "mplsLdpSessionRejectedMaxPduErrors"),
        ("MPLS-LDP-MIB", "mplsLdpSessionRejectedLabelRangeErrors"),
        ("MPLS-LDP-MIB", "mplsLdpBadLdpIdentifierErrors"),
        ("MPLS-LDP-MIB", "mplsLdpBadPduLengthErrors"),
        ("MPLS-LDP-MIB", "mplsLdpBadMessageLengthErrors"),
        ("MPLS-LDP-MIB", "mplsLdpBadTlvLengthErrors"),
        ("MPLS-LDP-MIB", "mplsLdpMalformedTlvValueErrors"),
        ("MPLS-LDP-MIB", "mplsLdpKeepAliveTimerExpiredErrors"),
        ("MPLS-LDP-MIB", "mplsLdpShutdownNotifReceived"),
        ("MPLS-LDP-MIB", "mplsLdpShutdownNotifSent"),
        ("MPLS-LDP-MIB", "mplsLdpPeerLabelDistributionMethod"),
        ("MPLS-LDP-MIB", "mplsLdpPeerLoopDetectionForPV"),
        ("MPLS-LDP-MIB", "mplsLdpPeerPathVectorLimit"),
        ("MPLS-LDP-MIB", "mplsLdpHelloAdjacencyHoldTimeRemaining"),
        ("MPLS-LDP-MIB", "mplsLdpHelloAdjacencyType"),
        ("MPLS-LDP-MIB", "mplsLdpSessionUpDownTrapEnable"),
        ("MPLS-LDP-MIB", "mplsLdpSessionState"),
        ("MPLS-LDP-MIB", "mplsLdpSessionProtocolVersion"),
        ("MPLS-LDP-MIB", "mplsLdpSessionKeepAliveHoldTimeRemaining"),
        ("MPLS-LDP-MIB", "mplsLdpSessionMaxPduLength"),
        ("MPLS-LDP-MIB", "mplsLdpSessionDiscontinuityTime"),
        ("MPLS-LDP-MIB", "mplsLdpSessionStatsUnknownMessageTypeErrors"),
        ("MPLS-LDP-MIB", "mplsLdpSessionStatsUnknownTlvErrors"),
        ("MPLS-LDP-MIB", "mplsLdpSessionPeerNextHopAddressType"),
        ("MPLS-LDP-MIB", "mplsLdpSessionPeerNextHopAddress"),
        ("MPLS-LDP-MIB", "mplsLdpLibLspUpDownTrapEnable"),
        ("MPLS-LDP-MIB", "mplsLdpLibLabelInIfIndex"),
        ("MPLS-LDP-MIB", "mplsLdpLibLabelOutIfIndex"),
        ("MPLS-LDP-MIB", "mplsLdpLibInLabelType"),
        ("MPLS-LDP-MIB", "mplsLdpLibInLabel"),
        ("MPLS-LDP-MIB", "mplsLdpLibOutLabelType"),
        ("MPLS-LDP-MIB", "mplsLdpLibOutLabel"),
        ("MPLS-LDP-MIB", "mplsLdpLibOperationStatus"),
        ("MPLS-LDP-MIB", "mplsLdpLibLspLastChange"),
        ("MPLS-LDP-MIB", "mplsLdpFecSessionRowPointer"))
)
if mibBuilder.loadTexts:
    mplsLdpGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpGeneralGroup.setDescription("Objects that apply to all MPLS LDP implementations.")

mplsLdpGenericGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 1, 2)
)
mplsLdpGenericGroup.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpConfGenericIfIndexOrZero"),
        ("MPLS-LDP-MIB", "mplsLdpConfGenericLabel"),
        ("MPLS-LDP-MIB", "mplsLdpConfGenericStorageType"),
        ("MPLS-LDP-MIB", "mplsLdpConfGenericRowStatus"))
)
if mibBuilder.loadTexts:
    mplsLdpGenericGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpGenericGroup.setDescription("Objects that apply to all MPLS LDP implementations using Generic Lables.")

mplsLdpAtmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 1, 3)
)
mplsLdpAtmGroup.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpEntityAtmIfIndexOrZero"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAtmMergeCap"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAtmLabelRangeComponents"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAtmVcDirectionality"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAtmLsrConnectivity"),
        ("MPLS-LDP-MIB", "mplsLdpEntityDefaultControlVpi"),
        ("MPLS-LDP-MIB", "mplsLdpEntityDefaultControlVci"),
        ("MPLS-LDP-MIB", "mplsLdpEntityUnlabTrafVpi"),
        ("MPLS-LDP-MIB", "mplsLdpEntityUnlabTrafVci"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAtmStorageType"),
        ("MPLS-LDP-MIB", "mplsLdpEntityAtmRowStatus"),
        ("MPLS-LDP-MIB", "mplsLdpEntityConfAtmLabelRangeMaximumVpi"),
        ("MPLS-LDP-MIB", "mplsLdpEntityConfAtmLabelRangeMaximumVci"),
        ("MPLS-LDP-MIB", "mplsLdpEntityConfAtmLabelRangeStorageType"),
        ("MPLS-LDP-MIB", "mplsLdpEntityConfAtmLabelRangeRowStatus"),
        ("MPLS-LDP-MIB", "mplsLdpSessionAtmLabelRangeUpperBoundVpi"),
        ("MPLS-LDP-MIB", "mplsLdpSessionAtmLabelRangeUpperBoundVci"))
)
if mibBuilder.loadTexts:
    mplsLdpAtmGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpAtmGroup.setDescription("Objects that apply to all MPLS LDP implementations over ATM.")

mplsLdpFrameRelayGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 1, 4)
)
mplsLdpFrameRelayGroup.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpEntityFrIfIndexOrZero"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFrMergeCap"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFrLabelRangeComponents"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFrLen"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFrVcDirectionality"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFrParmsStorageType"),
        ("MPLS-LDP-MIB", "mplsLdpEntityFrParmsRowStatus"),
        ("MPLS-LDP-MIB", "mplsLdpConfFrMaximumDlci"),
        ("MPLS-LDP-MIB", "mplsLdpConfFrStorageType"),
        ("MPLS-LDP-MIB", "mplsLdpConfFrRowStatus"),
        ("MPLS-LDP-MIB", "mplsLdpFrSessionMaxDlci"),
        ("MPLS-LDP-MIB", "mplsLdpFrSessionLen"))
)
if mibBuilder.loadTexts:
    mplsLdpFrameRelayGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpFrameRelayGroup.setDescription("Objects that apply to all MPLS LDP implementations over Frame Relay.")


# Notification objects

mplsLdpFailedInitSessionThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0, 1)
)
mplsLdpFailedInitSessionThresholdExceeded.setObjects(
    ("MPLS-LDP-MIB", "mplsLdpEntityFailedInitSessionThreshold")
)
if mibBuilder.loadTexts:
    mplsLdpFailedInitSessionThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpFailedInitSessionThresholdExceeded.setDescription("This notification is generated when the value of the 'mplsLdpEntityPVLimitMismatchTrapEnable' object is 'enabled(1)' and the value of the object, 'mplsLdpEntityFailedInitSessionThreshold' has been exceeded.")

mplsLdpPathVectorLimitMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0, 2)
)
mplsLdpPathVectorLimitMismatch.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpEntityPathVectorLimit"),
        ("MPLS-LDP-MIB", "mplsLdpPeerPathVectorLimit"))
)
if mibBuilder.loadTexts:
    mplsLdpPathVectorLimitMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpPathVectorLimitMismatch.setDescription("This notification is generated when the value of the value of the object, 'mplsLdpEntityFailedInitSessionTrapEnable' is 'enabled(1)' and the 'mplsLdpEntityPathVectorLimit' does NOT match the value of the 'mplsLdpPeerPathVectorLimit' for a specific Entity.")

mplsLdpSessionUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0, 3)
)
mplsLdpSessionUp.setObjects(
    ("MPLS-LDP-MIB", "mplsLdpSessionState")
)
if mibBuilder.loadTexts:
    mplsLdpSessionUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpSessionUp.setDescription("Generation of this trap occurs when the 'mplsLdpSessionUpDownTrapEnable' object is 'enabled(1)' and the value of mplsLdpSessionState changes from any state accept 'nonexistent(1)' to 'operational(5)'.")

mplsLdpSessionDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0, 4)
)
mplsLdpSessionDown.setObjects(
    ("MPLS-LDP-MIB", "mplsLdpSessionState")
)
if mibBuilder.loadTexts:
    mplsLdpSessionDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpSessionDown.setDescription("Generation of this trap occurs when the 'mplsLdpSessionUpDownTrapEnable' object is 'enabled(1)' and the value of mplsLdpSessionState changes from 'operational(5)' to any other state.")

mplsLdpLibLspUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0, 5)
)
mplsLdpLibLspUp.setObjects(
    ("MPLS-LDP-MIB", "mplsLdpLibOperationStatus")
)
if mibBuilder.loadTexts:
    mplsLdpLibLspUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpLibLspUp.setDescription("Generation of this trap occurs when the 'mplsLdpLibLspUpDownTrapEnable' object is 'enabled(1)' and the LSP operation status changes from any state to 'up'.")

mplsLdpLibLspDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 2, 0, 6)
)
mplsLdpLibLspDown.setObjects(
    ("MPLS-LDP-MIB", "mplsLdpLibOperationStatus")
)
if mibBuilder.loadTexts:
    mplsLdpLibLspDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpLibLspDown.setDescription("Generation of this trap occurs when the 'mplsLdpLibLspUpDownTrapEnable' object is 'enabled(1)' and the LSP operation status changes from any state to 'down'.")


# Notifications groups

mplsLdpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 1, 5)
)
mplsLdpNotificationsGroup.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpFailedInitSessionThresholdExceeded"),
        ("MPLS-LDP-MIB", "mplsLdpPathVectorLimitMismatch"),
        ("MPLS-LDP-MIB", "mplsLdpSessionUp"),
        ("MPLS-LDP-MIB", "mplsLdpSessionDown"),
        ("MPLS-LDP-MIB", "mplsLdpLibLspUp"),
        ("MPLS-LDP-MIB", "mplsLdpLibLspDown"))
)
if mibBuilder.loadTexts:
    mplsLdpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpNotificationsGroup.setDescription("The notification(s) which an MPLS LDP implemention is required to implement.")


# Agent capabilities


# Module compliance

mplsLdpModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 65, 3, 2, 1)
)
mplsLdpModuleCompliance.setObjects(
      *(("MPLS-LDP-MIB", "mplsLdpGeneralGroup"),
        ("MPLS-LDP-MIB", "mplsLdpNotificationsGroup"),
        ("MPLS-LDP-MIB", "mplsLdpAtmGroup"),
        ("MPLS-LDP-MIB", "mplsLdpFrameRelayGroup"),
        ("MPLS-LDP-MIB", "mplsLdpGenericGroup"))
)
if mibBuilder.loadTexts:
    mplsLdpModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpModuleCompliance.setDescription("The basic implentation requirements for agents that support the MPLS LDP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-LDP-MIB",
    **{"MplsLsrIdentifier": MplsLsrIdentifier,
       "MplsLdpGenAddr": MplsLdpGenAddr,
       "MplsLabel": MplsLabel,
       "MplsLdpIdentifier": MplsLdpIdentifier,
       "MplsLdpLabelTypes": MplsLdpLabelTypes,
       "AtmVcIdentifier": AtmVcIdentifier,
       "AtmVpIdentifier": AtmVpIdentifier,
       "mplsLdpMIB": mplsLdpMIB,
       "mplsLdpObjects": mplsLdpObjects,
       "mplsLdpLsrObjects": mplsLdpLsrObjects,
       "mplsLdpLsrId": mplsLdpLsrId,
       "mplsLdpLsrLabelRetentionMode": mplsLdpLsrLabelRetentionMode,
       "mplsLdpLsrLoopDetectionCapable": mplsLdpLsrLoopDetectionCapable,
       "mplsLdpEntityObjects": mplsLdpEntityObjects,
       "mplsLdpEntityIndexNext": mplsLdpEntityIndexNext,
       "mplsLdpEntityTable": mplsLdpEntityTable,
       "mplsLdpEntityEntry": mplsLdpEntityEntry,
       "mplsLdpEntityLdpId": mplsLdpEntityLdpId,
       "mplsLdpEntityIndex": mplsLdpEntityIndex,
       "mplsLdpEntityProtocolVersion": mplsLdpEntityProtocolVersion,
       "mplsLdpEntityAdminStatus": mplsLdpEntityAdminStatus,
       "mplsLdpEntityOperStatus": mplsLdpEntityOperStatus,
       "mplsLdpEntityWellKnownDiscoveryPort": mplsLdpEntityWellKnownDiscoveryPort,
       "mplsLdpEntityMaxPduLength": mplsLdpEntityMaxPduLength,
       "mplsLdpEntityKeepAliveHoldTimer": mplsLdpEntityKeepAliveHoldTimer,
       "mplsLdpEntityHelloHoldTimer": mplsLdpEntityHelloHoldTimer,
       "mplsLdpEntityFailedInitSessionTrapEnable": mplsLdpEntityFailedInitSessionTrapEnable,
       "mplsLdpEntityFailedInitSessionThreshold": mplsLdpEntityFailedInitSessionThreshold,
       "mplsLdpEntityLabelDistributionMethod": mplsLdpEntityLabelDistributionMethod,
       "mplsLdpEntityPVLimitMismatchTrapEnable": mplsLdpEntityPVLimitMismatchTrapEnable,
       "mplsLdpEntityPathVectorLimit": mplsLdpEntityPathVectorLimit,
       "mplsLdpEntityHopCountLoopDetection": mplsLdpEntityHopCountLoopDetection,
       "mplsLdpEntityHopCount": mplsLdpEntityHopCount,
       "mplsLdpEntityTargetedPeer": mplsLdpEntityTargetedPeer,
       "mplsLdpEntityTargetedPeerAddrType": mplsLdpEntityTargetedPeerAddrType,
       "mplsLdpEntityTargetedPeerAddr": mplsLdpEntityTargetedPeerAddr,
       "mplsLdpEntityOptionalParameters": mplsLdpEntityOptionalParameters,
       "mplsLdpEntityDiscontinuityTime": mplsLdpEntityDiscontinuityTime,
       "mplsLdpEntityStorageType": mplsLdpEntityStorageType,
       "mplsLdpEntityRowStatus": mplsLdpEntityRowStatus,
       "mplsLdpEntityGenericObjects": mplsLdpEntityGenericObjects,
       "mplsLdpEntityConfGenericTable": mplsLdpEntityConfGenericTable,
       "mplsLdpEntityConfGenericEntry": mplsLdpEntityConfGenericEntry,
       "mplsLdpConfGenericIndex": mplsLdpConfGenericIndex,
       "mplsLdpConfGenericIfIndexOrZero": mplsLdpConfGenericIfIndexOrZero,
       "mplsLdpConfGenericLabel": mplsLdpConfGenericLabel,
       "mplsLdpConfGenericStorageType": mplsLdpConfGenericStorageType,
       "mplsLdpConfGenericRowStatus": mplsLdpConfGenericRowStatus,
       "mplsLdpEntityAtmObjects": mplsLdpEntityAtmObjects,
       "mplsLdpEntityAtmParmsTable": mplsLdpEntityAtmParmsTable,
       "mplsLdpEntityAtmParmsEntry": mplsLdpEntityAtmParmsEntry,
       "mplsLdpEntityAtmIfIndexOrZero": mplsLdpEntityAtmIfIndexOrZero,
       "mplsLdpEntityAtmMergeCap": mplsLdpEntityAtmMergeCap,
       "mplsLdpEntityAtmLabelRangeComponents": mplsLdpEntityAtmLabelRangeComponents,
       "mplsLdpEntityAtmVcDirectionality": mplsLdpEntityAtmVcDirectionality,
       "mplsLdpEntityAtmLsrConnectivity": mplsLdpEntityAtmLsrConnectivity,
       "mplsLdpEntityDefaultControlVpi": mplsLdpEntityDefaultControlVpi,
       "mplsLdpEntityDefaultControlVci": mplsLdpEntityDefaultControlVci,
       "mplsLdpEntityUnlabTrafVpi": mplsLdpEntityUnlabTrafVpi,
       "mplsLdpEntityUnlabTrafVci": mplsLdpEntityUnlabTrafVci,
       "mplsLdpEntityAtmStorageType": mplsLdpEntityAtmStorageType,
       "mplsLdpEntityAtmRowStatus": mplsLdpEntityAtmRowStatus,
       "mplsLdpEntityConfAtmLabelRangeTable": mplsLdpEntityConfAtmLabelRangeTable,
       "mplsLdpEntityConfAtmLabelRangeEntry": mplsLdpEntityConfAtmLabelRangeEntry,
       "mplsLdpEntityConfAtmLabelRangeMinimumVpi": mplsLdpEntityConfAtmLabelRangeMinimumVpi,
       "mplsLdpEntityConfAtmLabelRangeMinimumVci": mplsLdpEntityConfAtmLabelRangeMinimumVci,
       "mplsLdpEntityConfAtmLabelRangeMaximumVpi": mplsLdpEntityConfAtmLabelRangeMaximumVpi,
       "mplsLdpEntityConfAtmLabelRangeMaximumVci": mplsLdpEntityConfAtmLabelRangeMaximumVci,
       "mplsLdpEntityConfAtmLabelRangeStorageType": mplsLdpEntityConfAtmLabelRangeStorageType,
       "mplsLdpEntityConfAtmLabelRangeRowStatus": mplsLdpEntityConfAtmLabelRangeRowStatus,
       "mplsLdpEntityFrameRelayObjects": mplsLdpEntityFrameRelayObjects,
       "mplsLdpEntityFrameRelayParmsTable": mplsLdpEntityFrameRelayParmsTable,
       "mplsLdpEntityFrameRelayParmsEntry": mplsLdpEntityFrameRelayParmsEntry,
       "mplsLdpEntityFrIfIndexOrZero": mplsLdpEntityFrIfIndexOrZero,
       "mplsLdpEntityFrMergeCap": mplsLdpEntityFrMergeCap,
       "mplsLdpEntityFrLabelRangeComponents": mplsLdpEntityFrLabelRangeComponents,
       "mplsLdpEntityFrLen": mplsLdpEntityFrLen,
       "mplsLdpEntityFrVcDirectionality": mplsLdpEntityFrVcDirectionality,
       "mplsLdpEntityFrParmsStorageType": mplsLdpEntityFrParmsStorageType,
       "mplsLdpEntityFrParmsRowStatus": mplsLdpEntityFrParmsRowStatus,
       "mplsLdpEntityConfFrLabelRangeTable": mplsLdpEntityConfFrLabelRangeTable,
       "mplsLdpEntityConfFrLabelRangeEntry": mplsLdpEntityConfFrLabelRangeEntry,
       "mplsLdpConfFrMinimumDlci": mplsLdpConfFrMinimumDlci,
       "mplsLdpConfFrMaximumDlci": mplsLdpConfFrMaximumDlci,
       "mplsLdpConfFrStorageType": mplsLdpConfFrStorageType,
       "mplsLdpConfFrRowStatus": mplsLdpConfFrRowStatus,
       "mplsLdpEntityStatsTable": mplsLdpEntityStatsTable,
       "mplsLdpEntityStatsEntry": mplsLdpEntityStatsEntry,
       "mplsLdpAttemptedSessions": mplsLdpAttemptedSessions,
       "mplsLdpSessionRejectedNoHelloErrors": mplsLdpSessionRejectedNoHelloErrors,
       "mplsLdpSessionRejectedAdvertisementErrors": mplsLdpSessionRejectedAdvertisementErrors,
       "mplsLdpSessionRejectedMaxPduErrors": mplsLdpSessionRejectedMaxPduErrors,
       "mplsLdpSessionRejectedLabelRangeErrors": mplsLdpSessionRejectedLabelRangeErrors,
       "mplsLdpBadLdpIdentifierErrors": mplsLdpBadLdpIdentifierErrors,
       "mplsLdpBadPduLengthErrors": mplsLdpBadPduLengthErrors,
       "mplsLdpBadMessageLengthErrors": mplsLdpBadMessageLengthErrors,
       "mplsLdpBadTlvLengthErrors": mplsLdpBadTlvLengthErrors,
       "mplsLdpMalformedTlvValueErrors": mplsLdpMalformedTlvValueErrors,
       "mplsLdpKeepAliveTimerExpiredErrors": mplsLdpKeepAliveTimerExpiredErrors,
       "mplsLdpShutdownNotifReceived": mplsLdpShutdownNotifReceived,
       "mplsLdpShutdownNotifSent": mplsLdpShutdownNotifSent,
       "mplsLdpEntityPeerObjects": mplsLdpEntityPeerObjects,
       "mplsLdpEntityPeerTable": mplsLdpEntityPeerTable,
       "mplsLdpEntityPeerEntry": mplsLdpEntityPeerEntry,
       "mplsLdpPeerLdpId": mplsLdpPeerLdpId,
       "mplsLdpPeerLabelDistributionMethod": mplsLdpPeerLabelDistributionMethod,
       "mplsLdpPeerLoopDetectionForPV": mplsLdpPeerLoopDetectionForPV,
       "mplsLdpPeerPathVectorLimit": mplsLdpPeerPathVectorLimit,
       "mplsLdpHelloAdjacencyObjects": mplsLdpHelloAdjacencyObjects,
       "mplsLdpHelloAdjacencyTable": mplsLdpHelloAdjacencyTable,
       "mplsLdpHelloAdjacencyEntry": mplsLdpHelloAdjacencyEntry,
       "mplsLdpHelloAdjacencyIndex": mplsLdpHelloAdjacencyIndex,
       "mplsLdpHelloAdjacencyHoldTimeRemaining": mplsLdpHelloAdjacencyHoldTimeRemaining,
       "mplsLdpHelloAdjacencyType": mplsLdpHelloAdjacencyType,
       "mplsLdpSessionObjects": mplsLdpSessionObjects,
       "mplsLdpSessionUpDownTrapEnable": mplsLdpSessionUpDownTrapEnable,
       "mplsLdpSessionTable": mplsLdpSessionTable,
       "mplsLdpSessionEntry": mplsLdpSessionEntry,
       "mplsLdpSessionState": mplsLdpSessionState,
       "mplsLdpSessionProtocolVersion": mplsLdpSessionProtocolVersion,
       "mplsLdpSessionKeepAliveHoldTimeRemaining": mplsLdpSessionKeepAliveHoldTimeRemaining,
       "mplsLdpSessionMaxPduLength": mplsLdpSessionMaxPduLength,
       "mplsLdpSessionDiscontinuityTime": mplsLdpSessionDiscontinuityTime,
       "mplsLdpAtmSessionTable": mplsLdpAtmSessionTable,
       "mplsLdpAtmSessionEntry": mplsLdpAtmSessionEntry,
       "mplsLdpSessionAtmLabelRangeLowerBoundVpi": mplsLdpSessionAtmLabelRangeLowerBoundVpi,
       "mplsLdpSessionAtmLabelRangeLowerBoundVci": mplsLdpSessionAtmLabelRangeLowerBoundVci,
       "mplsLdpSessionAtmLabelRangeUpperBoundVpi": mplsLdpSessionAtmLabelRangeUpperBoundVpi,
       "mplsLdpSessionAtmLabelRangeUpperBoundVci": mplsLdpSessionAtmLabelRangeUpperBoundVci,
       "mplsLdpFrameRelaySessionTable": mplsLdpFrameRelaySessionTable,
       "mplsLdpFrameRelaySessionEntry": mplsLdpFrameRelaySessionEntry,
       "mplsLdpFrSessionMinDlci": mplsLdpFrSessionMinDlci,
       "mplsLdpFrSessionMaxDlci": mplsLdpFrSessionMaxDlci,
       "mplsLdpFrSessionLen": mplsLdpFrSessionLen,
       "mplsLdpSessionStatsTable": mplsLdpSessionStatsTable,
       "mplsLdpSessionStatsEntry": mplsLdpSessionStatsEntry,
       "mplsLdpSessionStatsUnknownMessageTypeErrors": mplsLdpSessionStatsUnknownMessageTypeErrors,
       "mplsLdpSessionStatsUnknownTlvErrors": mplsLdpSessionStatsUnknownTlvErrors,
       "mplsLdpSessionPeerAddressTable": mplsLdpSessionPeerAddressTable,
       "mplsLdpSessionPeerAddressEntry": mplsLdpSessionPeerAddressEntry,
       "mplsLdpSessionPeerAddressIndex": mplsLdpSessionPeerAddressIndex,
       "mplsLdpSessionPeerNextHopAddressType": mplsLdpSessionPeerNextHopAddressType,
       "mplsLdpSessionPeerNextHopAddress": mplsLdpSessionPeerNextHopAddress,
       "mplsLdpLibObjects": mplsLdpLibObjects,
       "mplsLdpLibLspUpDownTrapEnable": mplsLdpLibLspUpDownTrapEnable,
       "mplsLdpLibTable": mplsLdpLibTable,
       "mplsLdpLibEntry": mplsLdpLibEntry,
       "mplsLdpLibLspId": mplsLdpLibLspId,
       "mplsLdpLibLabelInIfIndex": mplsLdpLibLabelInIfIndex,
       "mplsLdpLibLabelOutIfIndex": mplsLdpLibLabelOutIfIndex,
       "mplsLdpLibInLabelType": mplsLdpLibInLabelType,
       "mplsLdpLibInLabel": mplsLdpLibInLabel,
       "mplsLdpLibOutLabelType": mplsLdpLibOutLabelType,
       "mplsLdpLibOutLabel": mplsLdpLibOutLabel,
       "mplsLdpLibOperationStatus": mplsLdpLibOperationStatus,
       "mplsLdpLibLspLastChange": mplsLdpLibLspLastChange,
       "mplsLdpFecTable": mplsLdpFecTable,
       "mplsLdpFecEntry": mplsLdpFecEntry,
       "mplsLdpFecType": mplsLdpFecType,
       "mplsLdpFecAddressFamily": mplsLdpFecAddressFamily,
       "mplsLdpFecAddressLength": mplsLdpFecAddressLength,
       "mplsLdpFecAddress": mplsLdpFecAddress,
       "mplsLdpFecLspId": mplsLdpFecLspId,
       "mplsLdpFecSessionRowPointer": mplsLdpFecSessionRowPointer,
       "mplsLdpNotifications": mplsLdpNotifications,
       "mplsLdpNotificationPrefix": mplsLdpNotificationPrefix,
       "mplsLdpFailedInitSessionThresholdExceeded": mplsLdpFailedInitSessionThresholdExceeded,
       "mplsLdpPathVectorLimitMismatch": mplsLdpPathVectorLimitMismatch,
       "mplsLdpSessionUp": mplsLdpSessionUp,
       "mplsLdpSessionDown": mplsLdpSessionDown,
       "mplsLdpLibLspUp": mplsLdpLibLspUp,
       "mplsLdpLibLspDown": mplsLdpLibLspDown,
       "mplsLdpConformance": mplsLdpConformance,
       "mplsLdpGroups": mplsLdpGroups,
       "mplsLdpGeneralGroup": mplsLdpGeneralGroup,
       "mplsLdpGenericGroup": mplsLdpGenericGroup,
       "mplsLdpAtmGroup": mplsLdpAtmGroup,
       "mplsLdpFrameRelayGroup": mplsLdpFrameRelayGroup,
       "mplsLdpNotificationsGroup": mplsLdpNotificationsGroup,
       "mplsLdpCompliances": mplsLdpCompliances,
       "mplsLdpModuleCompliance": mplsLdpModuleCompliance}
)
