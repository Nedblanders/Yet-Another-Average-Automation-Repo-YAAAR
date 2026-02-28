# SNMP MIB module (MPLS-TE-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-TE-STD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:59 2026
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

(IndexIntegerNextFree,) = mibBuilder.importSymbols(
    "DIFFSERV-MIB",
    "IndexIntegerNextFree")

(InterfaceIndexOrZero,
 ifCounterDiscontinuityGroup,
 ifGeneralInformationGroup) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifCounterDiscontinuityGroup",
    "ifGeneralInformationGroup")

(InetAddressPrefixLength,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressPrefixLength")

(MplsBitRate,
 MplsBurstSize,
 MplsExtendedTunnelId,
 MplsLSPID,
 MplsOwner,
 MplsPathIndex,
 MplsPathIndexOrZero,
 MplsTunnelAffinity,
 MplsTunnelIndex,
 MplsTunnelInstanceIndex,
 TeHopAddress,
 TeHopAddressAS,
 TeHopAddressType,
 TeHopAddressUnnum,
 mplsStdMIB) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "MplsBitRate",
    "MplsBurstSize",
    "MplsExtendedTunnelId",
    "MplsLSPID",
    "MplsOwner",
    "MplsPathIndex",
    "MplsPathIndexOrZero",
    "MplsTunnelAffinity",
    "MplsTunnelIndex",
    "MplsTunnelInstanceIndex",
    "TeHopAddress",
    "TeHopAddressAS",
    "TeHopAddressType",
    "TeHopAddressUnnum",
    "mplsStdMIB")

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
 iso,
 zeroDotZero) = mibBuilder.importSymbols(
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
    "zeroDotZero")

(DisplayString,
 PhysAddress,
 RowPointer,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

mplsTeStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3)
)
if mibBuilder.loadTexts:
    mplsTeStdMIB.setRevisions(
        ("2004-06-03 00:00",)
    )
if mibBuilder.loadTexts:
    mplsTeStdMIB.setLastUpdated("200406030000Z")
if mibBuilder.loadTexts:
    mplsTeStdMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    mplsTeStdMIB.setContactInfo(" Cheenu Srinivasan Bloomberg L.P. Email: cheenu@bloomberg.net Arun Viswanathan Force10 Networks, Inc. Email: arunv@force10networks.com Thomas D. Nadeau Cisco Systems, Inc. Email: tnadeau@cisco.com Comments about this document should be emailed directly to the MPLS working group mailing list at mpls@uu.net.")
if mibBuilder.loadTexts:
    mplsTeStdMIB.setDescription("Copyright (C) The Internet Society (2004). The initial version of this MIB module was published in RFC 3812. For full legal notices see the RFC itself or see: http://www.ietf.org/copyrights/ianamib.html This MIB module contains managed object definitions for MPLS Traffic Engineering (TE) as defined in: 1. Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001 2. Constraint-Based LSP Setup using LDP, Jamoussi (Editor), RFC 3212, January 2002 3. Requirements for Traffic Engineering Over MPLS, Awduche, D., Malcolm, J., Agogbua, J., O'Dell, M., and J. McManus, [RFC2702], September 1999")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MplsTeNotifications_ObjectIdentity = ObjectIdentity
mplsTeNotifications = _MplsTeNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 0)
)
_MplsTeScalars_ObjectIdentity = ObjectIdentity
mplsTeScalars = _MplsTeScalars_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 1)
)
_MplsTunnelConfigured_Type = Unsigned32
_MplsTunnelConfigured_Object = MibScalar
mplsTunnelConfigured = _MplsTunnelConfigured_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 1, 1),
    _MplsTunnelConfigured_Type()
)
mplsTunnelConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelConfigured.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelConfigured.setDescription("The number of tunnels configured on this device. A tunnel is considered configured if the mplsTunnelRowStatus is active(1).")
_MplsTunnelActive_Type = Unsigned32
_MplsTunnelActive_Object = MibScalar
mplsTunnelActive = _MplsTunnelActive_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 1, 2),
    _MplsTunnelActive_Type()
)
mplsTunnelActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelActive.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelActive.setDescription("The number of tunnels active on this device. A tunnel is considered active if the mplsTunnelOperStatus is up(1).")


class _MplsTunnelTEDistProto_Type(Bits):
    """Custom type mplsTunnelTEDistProto based on Bits"""
    namedValues = NamedValues(
        *(("other", 0),
          ("ospf", 1),
          ("isis", 2))
    )

_MplsTunnelTEDistProto_Type.__name__ = "Bits"
_MplsTunnelTEDistProto_Object = MibScalar
mplsTunnelTEDistProto = _MplsTunnelTEDistProto_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 1, 3),
    _MplsTunnelTEDistProto_Type()
)
mplsTunnelTEDistProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelTEDistProto.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTEDistProto.setDescription("The traffic engineering distribution protocol(s) used by this LSR. Note that an LSR may support more than one distribution protocol simultaneously.")
_MplsTunnelMaxHops_Type = Unsigned32
_MplsTunnelMaxHops_Object = MibScalar
mplsTunnelMaxHops = _MplsTunnelMaxHops_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 1, 4),
    _MplsTunnelMaxHops_Type()
)
mplsTunnelMaxHops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelMaxHops.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelMaxHops.setDescription("The maximum number of hops that can be specified for a tunnel on this device.")


class _MplsTunnelNotificationMaxRate_Type(Unsigned32):
    """Custom type mplsTunnelNotificationMaxRate based on Unsigned32"""
    defaultValue = 0


_MplsTunnelNotificationMaxRate_Type.__name__ = "Unsigned32"
_MplsTunnelNotificationMaxRate_Object = MibScalar
mplsTunnelNotificationMaxRate = _MplsTunnelNotificationMaxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 1, 5),
    _MplsTunnelNotificationMaxRate_Type()
)
mplsTunnelNotificationMaxRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsTunnelNotificationMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelNotificationMaxRate.setDescription("This variable indicates the maximum number of notifications issued per second. If events occur more rapidly, the implementation may simply fail to emit these notifications during that period, or may queue them until an appropriate time. A value of 0 means no throttling is applied and events may be notified at the rate at which they occur.")
_MplsTeObjects_ObjectIdentity = ObjectIdentity
mplsTeObjects = _MplsTeObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2)
)


class _MplsTunnelIndexNext_Type(IndexIntegerNextFree):
    """Custom type mplsTunnelIndexNext based on IndexIntegerNextFree"""
    subtypeSpec = IndexIntegerNextFree.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsTunnelIndexNext_Type.__name__ = "IndexIntegerNextFree"
_MplsTunnelIndexNext_Object = MibScalar
mplsTunnelIndexNext = _MplsTunnelIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 1),
    _MplsTunnelIndexNext_Type()
)
mplsTunnelIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIndexNext.setDescription("This object contains an unused value for mplsTunnelIndex, or a zero to indicate that none exist. Negative values are not allowed, as they do not correspond to valid values of mplsTunnelIndex. Note that this object offers an unused value for an mplsTunnelIndex value at the ingress side of a tunnel. At other LSRs the value of mplsTunnelIndex SHOULD be taken from the value signaled by the MPLS signaling protocol. ")
_MplsTunnelTable_Object = MibTable
mplsTunnelTable = _MplsTunnelTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2)
)
if mibBuilder.loadTexts:
    mplsTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTable.setDescription("The mplsTunnelTable allows new MPLS tunnels to be created between an LSR and a remote endpoint, and existing tunnels to be reconfigured or removed. Note that only point-to-point tunnel segments are supported, although multipoint-to-point and point- to-multipoint connections are supported by an LSR acting as a cross-connect. Each MPLS tunnel can thus have one out-segment originating at this LSR and/or one in-segment terminating at this LSR.")
_MplsTunnelEntry_Object = MibTableRow
mplsTunnelEntry = _MplsTunnelEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1)
)
mplsTunnelEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    mplsTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelEntry.setReference("1. RFC 2863 - The Interfaces Group MIB, McCloghrie, K., and F. Kastenholtz, June 2000 ")
if mibBuilder.loadTexts:
    mplsTunnelEntry.setDescription("An entry in this table represents an MPLS tunnel. An entry can be created by a network administrator or by an SNMP agent as instructed by an MPLS signalling protocol. Whenever a new entry is created with mplsTunnelIsIf set to true(1), then a corresponding entry is created in ifTable as well (see RFC 2863). The ifType of this entry is mplsTunnel(150). A tunnel entry needs to be uniquely identified across a MPLS network. Indices mplsTunnelIndex and mplsTunnelInstance uniquely identify a tunnel on the LSR originating the tunnel. To uniquely identify a tunnel across an MPLS network requires index mplsTunnelIngressLSRId. The last index mplsTunnelEgressLSRId is useful in identifying all instances of a tunnel that terminate on the same egress LSR.")
_MplsTunnelIndex_Type = MplsTunnelIndex
_MplsTunnelIndex_Object = MibTableColumn
mplsTunnelIndex = _MplsTunnelIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 1),
    _MplsTunnelIndex_Type()
)
mplsTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIndex.setDescription("Uniquely identifies a set of tunnel instances between a pair of ingress and egress LSRs. Managers should obtain new values for row creation in this table by reading mplsTunnelIndexNext. When the MPLS signalling protocol is rsvp(2) this value SHOULD be equal to the value signaled in the Tunnel Id of the Session object. When the MPLS signalling protocol is crldp(3) this value SHOULD be equal to the value signaled in the LSP ID.")
_MplsTunnelInstance_Type = MplsTunnelInstanceIndex
_MplsTunnelInstance_Object = MibTableColumn
mplsTunnelInstance = _MplsTunnelInstance_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 2),
    _MplsTunnelInstance_Type()
)
mplsTunnelInstance.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelInstance.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelInstance.setDescription("Uniquely identifies a particular instance of a tunnel between a pair of ingress and egress LSRs. It is useful to identify multiple instances of tunnels for the purposes of backup and parallel tunnels. When the MPLS signaling protocol is rsvp(2) this value SHOULD be equal to the LSP Id of the Sender Template object. When the signaling protocol is crldp(3) there is no equivalent signaling object.")
_MplsTunnelIngressLSRId_Type = MplsExtendedTunnelId
_MplsTunnelIngressLSRId_Object = MibTableColumn
mplsTunnelIngressLSRId = _MplsTunnelIngressLSRId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 3),
    _MplsTunnelIngressLSRId_Type()
)
mplsTunnelIngressLSRId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelIngressLSRId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIngressLSRId.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001 2. Constraint-Based LSP Setup using LDP, Jamoussi (Editor), RFC 3212, January 2002")
if mibBuilder.loadTexts:
    mplsTunnelIngressLSRId.setDescription("Identity of the ingress LSR associated with this tunnel instance. When the MPLS signalling protocol is rsvp(2) this value SHOULD be equal to the Tunnel Sender Address in the Sender Template object and MAY be equal to the Extended Tunnel Id field in the SESSION object. When the MPLS signalling protocol is crldp(3) this value SHOULD be equal to the Ingress LSR Router ID field in the LSPID TLV object.")
_MplsTunnelEgressLSRId_Type = MplsExtendedTunnelId
_MplsTunnelEgressLSRId_Object = MibTableColumn
mplsTunnelEgressLSRId = _MplsTunnelEgressLSRId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 4),
    _MplsTunnelEgressLSRId_Type()
)
mplsTunnelEgressLSRId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelEgressLSRId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelEgressLSRId.setDescription("Identity of the egress LSR associated with this tunnel instance.")


class _MplsTunnelName_Type(SnmpAdminString):
    """Custom type mplsTunnelName based on SnmpAdminString"""
    defaultValue = OctetString("")


_MplsTunnelName_Type.__name__ = "SnmpAdminString"
_MplsTunnelName_Object = MibTableColumn
mplsTunnelName = _MplsTunnelName_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 5),
    _MplsTunnelName_Type()
)
mplsTunnelName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelName.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelName.setReference("RFC 2863 - The Interfaces Group MIB, McCloghrie, K., and F. Kastenholtz, June 2000")
if mibBuilder.loadTexts:
    mplsTunnelName.setDescription("The canonical name assigned to the tunnel. This name can be used to refer to the tunnel on the LSR's console port. If mplsTunnelIsIf is set to true then the ifName of the interface corresponding to this tunnel should have a value equal to mplsTunnelName. Also see the description of ifName in RFC 2863.")


class _MplsTunnelDescr_Type(SnmpAdminString):
    """Custom type mplsTunnelDescr based on SnmpAdminString"""
    defaultValue = OctetString("")


_MplsTunnelDescr_Type.__name__ = "SnmpAdminString"
_MplsTunnelDescr_Object = MibTableColumn
mplsTunnelDescr = _MplsTunnelDescr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 6),
    _MplsTunnelDescr_Type()
)
mplsTunnelDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelDescr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelDescr.setDescription("A textual string containing information about the tunnel. If there is no description this object contains a zero length string. This object is may not be signaled by MPLS signaling protocols, consequentally the value of this object at transit and egress LSRs MAY be automatically generated or absent.")


class _MplsTunnelIsIf_Type(TruthValue):
    """Custom type mplsTunnelIsIf based on TruthValue"""
    defaultValue = 2


_MplsTunnelIsIf_Type.__name__ = "TruthValue"
_MplsTunnelIsIf_Object = MibTableColumn
mplsTunnelIsIf = _MplsTunnelIsIf_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 7),
    _MplsTunnelIsIf_Type()
)
mplsTunnelIsIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelIsIf.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIsIf.setReference("RFC 2863 - The Interfaces Group MIB, McCloghrie, K., and F. Kastenholtz, June 2000")
if mibBuilder.loadTexts:
    mplsTunnelIsIf.setDescription("Denotes whether or not this tunnel corresponds to an interface represented in the interfaces group table. Note that if this variable is set to true then the ifName of the interface corresponding to this tunnel should have a value equal to mplsTunnelName. Also see the description of ifName in RFC 2863. This object is meaningful only at the ingress and egress LSRs.")


class _MplsTunnelIfIndex_Type(InterfaceIndexOrZero):
    """Custom type mplsTunnelIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_MplsTunnelIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_MplsTunnelIfIndex_Object = MibTableColumn
mplsTunnelIfIndex = _MplsTunnelIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 8),
    _MplsTunnelIfIndex_Type()
)
mplsTunnelIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIfIndex.setReference("RFC 2863 - The Interfaces Group MIB, McCloghrie, K., and F. Kastenholtz, June 2000")
if mibBuilder.loadTexts:
    mplsTunnelIfIndex.setDescription("If mplsTunnelIsIf is set to true, then this value contains the LSR-assigned ifIndex which corresponds to an entry in the interfaces table. Otherwise this variable should contain the value of zero indicating that a valid ifIndex was not assigned to this tunnel interface.")
_MplsTunnelOwner_Type = MplsOwner
_MplsTunnelOwner_Object = MibTableColumn
mplsTunnelOwner = _MplsTunnelOwner_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 9),
    _MplsTunnelOwner_Type()
)
mplsTunnelOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelOwner.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelOwner.setDescription("Denotes the entity that created and is responsible for managing this tunnel. This column is automatically filled by the agent on creation of a row.")


class _MplsTunnelRole_Type(Integer32):
    """Custom type mplsTunnelRole based on Integer32"""
    defaultValue = 1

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
        *(("head", 1),
          ("transit", 2),
          ("tail", 3),
          ("headTail", 4))
    )


_MplsTunnelRole_Type.__name__ = "Integer32"
_MplsTunnelRole_Object = MibTableColumn
mplsTunnelRole = _MplsTunnelRole_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 10),
    _MplsTunnelRole_Type()
)
mplsTunnelRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelRole.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelRole.setDescription("This value signifies the role that this tunnel entry/instance represents. This value MUST be set to head(1) at the originating point of the tunnel. This value MUST be set to transit(2) at transit points along the tunnel, if transit points are supported. This value MUST be set to tail(3) at the terminating point of the tunnel if tunnel tails are supported. The value headTail(4) is provided for tunnels that begin and end on the same LSR.")


class _MplsTunnelXCPointer_Type(RowPointer):
    """Custom type mplsTunnelXCPointer based on RowPointer"""
    defaultValue = (0, 0)


_MplsTunnelXCPointer_Type.__name__ = "RowPointer"
_MplsTunnelXCPointer_Object = MibTableColumn
mplsTunnelXCPointer = _MplsTunnelXCPointer_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 11),
    _MplsTunnelXCPointer_Type()
)
mplsTunnelXCPointer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelXCPointer.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelXCPointer.setReference("Srinivasan, C., Viswanathan, A., and T. Nadeau, Multiprotocol Label Switching (MPLS) Label Switching Router (LSR) Management Information Base (MIB), RFC 3813, June 2004")
if mibBuilder.loadTexts:
    mplsTunnelXCPointer.setDescription("This variable points to a row in the mplsXCTable. This table identifies the segments that compose this tunnel, their characteristics, and relationships to each other. A value of zeroDotZero indicates that no LSP has been associated with this tunnel yet.")


class _MplsTunnelSignallingProto_Type(Integer32):
    """Custom type mplsTunnelSignallingProto based on Integer32"""
    defaultValue = 1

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
        *(("none", 1),
          ("rsvp", 2),
          ("crldp", 3),
          ("other", 4))
    )


_MplsTunnelSignallingProto_Type.__name__ = "Integer32"
_MplsTunnelSignallingProto_Object = MibTableColumn
mplsTunnelSignallingProto = _MplsTunnelSignallingProto_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 12),
    _MplsTunnelSignallingProto_Type()
)
mplsTunnelSignallingProto.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelSignallingProto.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSignallingProto.setDescription("The signalling protocol, if any, used to setup this tunnel.")


class _MplsTunnelSetupPrio_Type(Integer32):
    """Custom type mplsTunnelSetupPrio based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_MplsTunnelSetupPrio_Type.__name__ = "Integer32"
_MplsTunnelSetupPrio_Object = MibTableColumn
mplsTunnelSetupPrio = _MplsTunnelSetupPrio_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 13),
    _MplsTunnelSetupPrio_Type()
)
mplsTunnelSetupPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelSetupPrio.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSetupPrio.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001 2. Constraint-Based LSP Setup using LDP, Jamoussi (Editor), RFC 3212, January 2002")
if mibBuilder.loadTexts:
    mplsTunnelSetupPrio.setDescription("Indicates the setup priority of this tunnel.")


class _MplsTunnelHoldingPrio_Type(Integer32):
    """Custom type mplsTunnelHoldingPrio based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_MplsTunnelHoldingPrio_Type.__name__ = "Integer32"
_MplsTunnelHoldingPrio_Object = MibTableColumn
mplsTunnelHoldingPrio = _MplsTunnelHoldingPrio_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 14),
    _MplsTunnelHoldingPrio_Type()
)
mplsTunnelHoldingPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHoldingPrio.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHoldingPrio.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001 2. Constraint-Based LSP Setup using LDP, Jamoussi (Editor), RFC 3212, January 2002")
if mibBuilder.loadTexts:
    mplsTunnelHoldingPrio.setDescription("Indicates the holding priority for this tunnel.")


class _MplsTunnelSessionAttributes_Type(Bits):
    """Custom type mplsTunnelSessionAttributes based on Bits"""
    namedValues = NamedValues(
        *(("fastReroute", 0),
          ("mergingPermitted", 1),
          ("isPersistent", 2),
          ("isPinned", 3),
          ("recordRoute", 4))
    )

_MplsTunnelSessionAttributes_Type.__name__ = "Bits"
_MplsTunnelSessionAttributes_Object = MibTableColumn
mplsTunnelSessionAttributes = _MplsTunnelSessionAttributes_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 15),
    _MplsTunnelSessionAttributes_Type()
)
mplsTunnelSessionAttributes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelSessionAttributes.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSessionAttributes.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    mplsTunnelSessionAttributes.setDescription("This bit mask indicates optional session values for this tunnel. The following describes these bit fields: fastRerouteThis flag indicates that the any tunnel hop may choose to reroute this tunnel without tearing it down. This flag permits transit routers to use a local repair mechanism which may result in violation of the explicit routing of this tunnel. When a fault is detected on an adjacent downstream link or node, a transit router can re-route traffic for fast service restoration. mergingPermitted This flag permits transit routers to merge this session with other RSVP sessions for the purpose of reducing resource overhead on downstream transit routers, thereby providing better network scaling. isPersistent Indicates whether this tunnel should be restored automatically after a failure occurs. isPinned This flag indicates whether the loose- routed hops of this tunnel are to be pinned. recordRouteThis flag indicates whether or not the signalling protocol should remember the tunnel path after it has been signaled.")


class _MplsTunnelLocalProtectInUse_Type(TruthValue):
    """Custom type mplsTunnelLocalProtectInUse based on TruthValue"""
    defaultValue = 2


_MplsTunnelLocalProtectInUse_Type.__name__ = "TruthValue"
_MplsTunnelLocalProtectInUse_Object = MibTableColumn
mplsTunnelLocalProtectInUse = _MplsTunnelLocalProtectInUse_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 16),
    _MplsTunnelLocalProtectInUse_Type()
)
mplsTunnelLocalProtectInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelLocalProtectInUse.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelLocalProtectInUse.setDescription("Indicates that the local repair mechanism is in use to maintain this tunnel (usually in the face of an outage of the link it was previously routed over).")


class _MplsTunnelResourcePointer_Type(RowPointer):
    """Custom type mplsTunnelResourcePointer based on RowPointer"""
    defaultValue = (0, 0)


_MplsTunnelResourcePointer_Type.__name__ = "RowPointer"
_MplsTunnelResourcePointer_Object = MibTableColumn
mplsTunnelResourcePointer = _MplsTunnelResourcePointer_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 17),
    _MplsTunnelResourcePointer_Type()
)
mplsTunnelResourcePointer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourcePointer.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourcePointer.setDescription("This variable represents a pointer to the traffic parameter specification for this tunnel. This value may point at an entry in the mplsTunnelResourceEntry to indicate which mplsTunnelResourceEntry is to be assigned to this LSP instance. This value may optionally point at an externally defined traffic parameter specification table. A value of zeroDotZero indicates best-effort treatment. By having the same value of this object, two or more LSPs can indicate resource sharing.")


class _MplsTunnelPrimaryInstance_Type(MplsTunnelInstanceIndex):
    """Custom type mplsTunnelPrimaryInstance based on MplsTunnelInstanceIndex"""
    defaultValue = 0


_MplsTunnelPrimaryInstance_Type.__name__ = "MplsTunnelInstanceIndex"
_MplsTunnelPrimaryInstance_Object = MibTableColumn
mplsTunnelPrimaryInstance = _MplsTunnelPrimaryInstance_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 18),
    _MplsTunnelPrimaryInstance_Type()
)
mplsTunnelPrimaryInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryInstance.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryInstance.setDescription("Specifies the instance index of the primary instance of this tunnel. More details of the definition of tunnel instances and the primary tunnel instance can be found in the description of the TEXTUAL-CONVENTION MplsTunnelInstanceIndex.")


class _MplsTunnelInstancePriority_Type(Unsigned32):
    """Custom type mplsTunnelInstancePriority based on Unsigned32"""
    defaultValue = 0


_MplsTunnelInstancePriority_Type.__name__ = "Unsigned32"
_MplsTunnelInstancePriority_Object = MibTableColumn
mplsTunnelInstancePriority = _MplsTunnelInstancePriority_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 19),
    _MplsTunnelInstancePriority_Type()
)
mplsTunnelInstancePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelInstancePriority.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelInstancePriority.setDescription("This value indicates which priority, in descending order, with 0 indicating the lowest priority, within a group of tunnel instances. A group of tunnel instances is defined as a set of LSPs with the same mplsTunnelIndex in this table, but with a different mplsTunnelInstance. Tunnel instance priorities are used to denote the priority at which a particular tunnel instance will supercede another. Instances of tunnels containing the same mplsTunnelInstancePriority will be used for load sharing.")


class _MplsTunnelHopTableIndex_Type(MplsPathIndexOrZero):
    """Custom type mplsTunnelHopTableIndex based on MplsPathIndexOrZero"""
    defaultValue = 0


_MplsTunnelHopTableIndex_Type.__name__ = "MplsPathIndexOrZero"
_MplsTunnelHopTableIndex_Object = MibTableColumn
mplsTunnelHopTableIndex = _MplsTunnelHopTableIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 20),
    _MplsTunnelHopTableIndex_Type()
)
mplsTunnelHopTableIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopTableIndex.setDescription("Index into the mplsTunnelHopTable entry that specifies the explicit route hops for this tunnel. This object is meaningful only at the head-end of the tunnel.")


class _MplsTunnelPathInUse_Type(MplsPathIndexOrZero):
    """Custom type mplsTunnelPathInUse based on MplsPathIndexOrZero"""
    defaultValue = 0


_MplsTunnelPathInUse_Type.__name__ = "MplsPathIndexOrZero"
_MplsTunnelPathInUse_Object = MibTableColumn
mplsTunnelPathInUse = _MplsTunnelPathInUse_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 21),
    _MplsTunnelPathInUse_Type()
)
mplsTunnelPathInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelPathInUse.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPathInUse.setDescription("This value denotes the configured path that was chosen for this tunnel. This value reflects the secondary index into mplsTunnelHopTable. This path may not exactly match the one in mplsTunnelARHopTable due to the fact that some CSPF modification may have taken place. See mplsTunnelARHopTable for the actual path being taken by the tunnel. A value of zero denotes that no path is currently in use or available.")


class _MplsTunnelARHopTableIndex_Type(MplsPathIndexOrZero):
    """Custom type mplsTunnelARHopTableIndex based on MplsPathIndexOrZero"""
    defaultValue = 0


_MplsTunnelARHopTableIndex_Type.__name__ = "MplsPathIndexOrZero"
_MplsTunnelARHopTableIndex_Object = MibTableColumn
mplsTunnelARHopTableIndex = _MplsTunnelARHopTableIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 22),
    _MplsTunnelARHopTableIndex_Type()
)
mplsTunnelARHopTableIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopTableIndex.setDescription("Index into the mplsTunnelARHopTable entry that specifies the actual hops traversed by the tunnel. This is automatically updated by the agent when the actual hops becomes available.")


class _MplsTunnelCHopTableIndex_Type(MplsPathIndexOrZero):
    """Custom type mplsTunnelCHopTableIndex based on MplsPathIndexOrZero"""
    defaultValue = 0


_MplsTunnelCHopTableIndex_Type.__name__ = "MplsPathIndexOrZero"
_MplsTunnelCHopTableIndex_Object = MibTableColumn
mplsTunnelCHopTableIndex = _MplsTunnelCHopTableIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 23),
    _MplsTunnelCHopTableIndex_Type()
)
mplsTunnelCHopTableIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopTableIndex.setDescription("Index into the mplsTunnelCHopTable entry that specifies the computed hops traversed by the tunnel. This is automatically updated by the agent when computed hops become available or when computed hops get modified.")
_MplsTunnelIncludeAnyAffinity_Type = MplsTunnelAffinity
_MplsTunnelIncludeAnyAffinity_Object = MibTableColumn
mplsTunnelIncludeAnyAffinity = _MplsTunnelIncludeAnyAffinity_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 24),
    _MplsTunnelIncludeAnyAffinity_Type()
)
mplsTunnelIncludeAnyAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAnyAffinity.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAnyAffinity.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAnyAffinity.setDescription("A link satisfies the include-any constraint if and only if the constraint is zero, or the link and the constraint have a resource class in common.")
_MplsTunnelIncludeAllAffinity_Type = MplsTunnelAffinity
_MplsTunnelIncludeAllAffinity_Object = MibTableColumn
mplsTunnelIncludeAllAffinity = _MplsTunnelIncludeAllAffinity_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 25),
    _MplsTunnelIncludeAllAffinity_Type()
)
mplsTunnelIncludeAllAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAllAffinity.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAllAffinity.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAllAffinity.setDescription("A link satisfies the include-all constraint if and only if the link contains all of the administrative groups specified in the constraint.")


class _MplsTunnelExcludeAnyAffinity_Type(MplsTunnelAffinity):
    """Custom type mplsTunnelExcludeAnyAffinity based on MplsTunnelAffinity"""
    defaultValue = 0


_MplsTunnelExcludeAnyAffinity_Type.__name__ = "MplsTunnelAffinity"
_MplsTunnelExcludeAnyAffinity_Object = MibTableColumn
mplsTunnelExcludeAnyAffinity = _MplsTunnelExcludeAnyAffinity_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 26),
    _MplsTunnelExcludeAnyAffinity_Type()
)
mplsTunnelExcludeAnyAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelExcludeAnyAffinity.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelExcludeAnyAffinity.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, RFC 3209, December 2001.")
if mibBuilder.loadTexts:
    mplsTunnelExcludeAnyAffinity.setDescription("A link satisfies the exclude-any constraint if and only if the link contains none of the administrative groups specified in the constraint.")
_MplsTunnelTotalUpTime_Type = TimeTicks
_MplsTunnelTotalUpTime_Object = MibTableColumn
mplsTunnelTotalUpTime = _MplsTunnelTotalUpTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 27),
    _MplsTunnelTotalUpTime_Type()
)
mplsTunnelTotalUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelTotalUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTotalUpTime.setDescription("This value represents the aggregate up time for all instances of this tunnel, if available. If this value is unavailable, it MUST return a value of 0.")
_MplsTunnelInstanceUpTime_Type = TimeTicks
_MplsTunnelInstanceUpTime_Object = MibTableColumn
mplsTunnelInstanceUpTime = _MplsTunnelInstanceUpTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 28),
    _MplsTunnelInstanceUpTime_Type()
)
mplsTunnelInstanceUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelInstanceUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelInstanceUpTime.setDescription("This value identifies the total time that this tunnel instance's operStatus has been Up(1).")
_MplsTunnelPrimaryUpTime_Type = TimeTicks
_MplsTunnelPrimaryUpTime_Object = MibTableColumn
mplsTunnelPrimaryUpTime = _MplsTunnelPrimaryUpTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 29),
    _MplsTunnelPrimaryUpTime_Type()
)
mplsTunnelPrimaryUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryUpTime.setDescription("Specifies the total time the primary instance of this tunnel has been active. The primary instance of this tunnel is defined in mplsTunnelPrimaryInstance.")
_MplsTunnelPathChanges_Type = Counter32
_MplsTunnelPathChanges_Object = MibTableColumn
mplsTunnelPathChanges = _MplsTunnelPathChanges_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 30),
    _MplsTunnelPathChanges_Type()
)
mplsTunnelPathChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPathChanges.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPathChanges.setDescription("Specifies the number of times the actual path for this tunnel instance has changed.")
_MplsTunnelLastPathChange_Type = TimeTicks
_MplsTunnelLastPathChange_Object = MibTableColumn
mplsTunnelLastPathChange = _MplsTunnelLastPathChange_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 31),
    _MplsTunnelLastPathChange_Type()
)
mplsTunnelLastPathChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelLastPathChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelLastPathChange.setDescription("Specifies the time since the last change to the actual path for this tunnel instance.")
_MplsTunnelCreationTime_Type = TimeStamp
_MplsTunnelCreationTime_Object = MibTableColumn
mplsTunnelCreationTime = _MplsTunnelCreationTime_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 32),
    _MplsTunnelCreationTime_Type()
)
mplsTunnelCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCreationTime.setDescription("Specifies the value of SysUpTime when the first instance of this tunnel came into existence. That is, when the value of mplsTunnelOperStatus was first set to up(1).")
_MplsTunnelStateTransitions_Type = Counter32
_MplsTunnelStateTransitions_Object = MibTableColumn
mplsTunnelStateTransitions = _MplsTunnelStateTransitions_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 33),
    _MplsTunnelStateTransitions_Type()
)
mplsTunnelStateTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelStateTransitions.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelStateTransitions.setDescription("Specifies the number of times the state (mplsTunnelOperStatus) of this tunnel instance has changed.")


class _MplsTunnelAdminStatus_Type(Integer32):
    """Custom type mplsTunnelAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_MplsTunnelAdminStatus_Type.__name__ = "Integer32"
_MplsTunnelAdminStatus_Object = MibTableColumn
mplsTunnelAdminStatus = _MplsTunnelAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 34),
    _MplsTunnelAdminStatus_Type()
)
mplsTunnelAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelAdminStatus.setDescription("Indicates the desired operational status of this tunnel.")


class _MplsTunnelOperStatus_Type(Integer32):
    """Custom type mplsTunnelOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4),
          ("dormant", 5),
          ("notPresent", 6),
          ("lowerLayerDown", 7))
    )


_MplsTunnelOperStatus_Type.__name__ = "Integer32"
_MplsTunnelOperStatus_Object = MibTableColumn
mplsTunnelOperStatus = _MplsTunnelOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 35),
    _MplsTunnelOperStatus_Type()
)
mplsTunnelOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelOperStatus.setDescription("Indicates the actual operational status of this tunnel, which is typically but not limited to, a function of the state of individual segments of this tunnel.")
_MplsTunnelRowStatus_Type = RowStatus
_MplsTunnelRowStatus_Object = MibTableColumn
mplsTunnelRowStatus = _MplsTunnelRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 36),
    _MplsTunnelRowStatus_Type()
)
mplsTunnelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified by the agent except mplsTunnelAdminStatus, mplsTunnelRowStatus and mplsTunnelStorageType.")


class _MplsTunnelStorageType_Type(StorageType):
    """Custom type mplsTunnelStorageType based on StorageType"""
    defaultValue = 2


_MplsTunnelStorageType_Type.__name__ = "StorageType"
_MplsTunnelStorageType_Object = MibTableColumn
mplsTunnelStorageType = _MplsTunnelStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 2, 1, 37),
    _MplsTunnelStorageType_Type()
)
mplsTunnelStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelStorageType.setDescription("The storage type for this tunnel entry. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_MplsTunnelHopListIndexNext_Type = MplsPathIndexOrZero
_MplsTunnelHopListIndexNext_Object = MibScalar
mplsTunnelHopListIndexNext = _MplsTunnelHopListIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 3),
    _MplsTunnelHopListIndexNext_Type()
)
mplsTunnelHopListIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndexNext.setDescription("This object contains an appropriate value to be used for mplsTunnelHopListIndex when creating entries in the mplsTunnelHopTable. If the number of unassigned entries is exhausted, a retrieval operation will return a value of 0. This object may also return a value of 0 when the LSR is unable to accept conceptual row creation, for example, if the mplsTunnelHopTable is implemented as read-only. To obtain the value of mplsTunnelHopListIndex for a new entry in the mplsTunnelHopTable, the manager issues a management protocol retrieval operation to obtain the current value of mplsTunnelHopIndex. When the SET is performed to create a row in the mplsTunnelHopTable, the Command Responder (agent) must determine whether the value is indeed still unused; Two Network Management Applications may attempt to create a row (configuration entry) simultaneously and use the same value. If it is currently unused, the SET succeeds and the Command Responder (agent) changes the value of this object, according to an implementation-specific algorithm. If the value is in use, however, the SET fails. The Network Management Application must then re-read this variable to obtain a new usable value.")
_MplsTunnelHopTable_Object = MibTable
mplsTunnelHopTable = _MplsTunnelHopTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4)
)
if mibBuilder.loadTexts:
    mplsTunnelHopTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopTable.setDescription("The mplsTunnelHopTable is used to indicate the hops, strict or loose, for an instance of an MPLS tunnel defined in mplsTunnelTable, when it is established via signalling, for the outgoing direction of the tunnel. Thus at a transit LSR, this table contains the desired path of the tunnel from this LSR onwards. Each row in this table is indexed by mplsTunnelHopListIndex which corresponds to a group of hop lists or path options. Each row also has a secondary index mplsTunnelHopIndex, which indicates a group of hops (also known as a path option). Finally, the third index, mplsTunnelHopIndex indicates the specific hop information for a path option. In case we want to specify a particular interface on the originating LSR of an outgoing tunnel by which we want packets to exit the LSR, we specify this as the first hop for this tunnel in mplsTunnelHopTable.")
_MplsTunnelHopEntry_Object = MibTableRow
mplsTunnelHopEntry = _MplsTunnelHopEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1)
)
mplsTunnelHopEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelHopListIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelHopPathOptionIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelHopIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopEntry.setDescription("An entry in this table represents a tunnel hop. An entry is created by a network administrator for signaled ERLSP set up by an MPLS signalling protocol.")
_MplsTunnelHopListIndex_Type = MplsPathIndex
_MplsTunnelHopListIndex_Object = MibTableColumn
mplsTunnelHopListIndex = _MplsTunnelHopListIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 1),
    _MplsTunnelHopListIndex_Type()
)
mplsTunnelHopListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndex.setDescription("Primary index into this table identifying a particular explicit route object.")
_MplsTunnelHopPathOptionIndex_Type = MplsPathIndex
_MplsTunnelHopPathOptionIndex_Object = MibTableColumn
mplsTunnelHopPathOptionIndex = _MplsTunnelHopPathOptionIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 2),
    _MplsTunnelHopPathOptionIndex_Type()
)
mplsTunnelHopPathOptionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelHopPathOptionIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopPathOptionIndex.setDescription("Secondary index into this table identifying a particular group of hops representing a particular configured path. This is otherwise known as a path option.")
_MplsTunnelHopIndex_Type = MplsPathIndex
_MplsTunnelHopIndex_Object = MibTableColumn
mplsTunnelHopIndex = _MplsTunnelHopIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 3),
    _MplsTunnelHopIndex_Type()
)
mplsTunnelHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIndex.setDescription("Tertiary index into this table identifying a particular hop.")


class _MplsTunnelHopAddrType_Type(TeHopAddressType):
    """Custom type mplsTunnelHopAddrType based on TeHopAddressType"""
    defaultValue = 1


_MplsTunnelHopAddrType_Type.__name__ = "TeHopAddressType"
_MplsTunnelHopAddrType_Object = MibTableColumn
mplsTunnelHopAddrType = _MplsTunnelHopAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 4),
    _MplsTunnelHopAddrType_Type()
)
mplsTunnelHopAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopAddrType.setDescription("The Hop Address Type of this tunnel hop. The value of this object cannot be changed if the value of the corresponding mplsTunnelHopRowStatus object is 'active'. Note that lspid(5) is a valid option only for tunnels signaled via CRLDP. ")


class _MplsTunnelHopIpAddr_Type(TeHopAddress):
    """Custom type mplsTunnelHopIpAddr based on TeHopAddress"""
    defaultHexValue = "00000000"


_MplsTunnelHopIpAddr_Type.__name__ = "TeHopAddress"
_MplsTunnelHopIpAddr_Object = MibTableColumn
mplsTunnelHopIpAddr = _MplsTunnelHopIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 5),
    _MplsTunnelHopIpAddr_Type()
)
mplsTunnelHopIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIpAddr.setDescription("The Tunnel Hop Address for this tunnel hop. The type of this address is determined by the value of the corresponding mplsTunnelHopAddrType. The value of this object cannot be changed if the value of the corresponding mplsTunnelHopRowStatus object is 'active'. ")


class _MplsTunnelHopIpPrefixLen_Type(InetAddressPrefixLength):
    """Custom type mplsTunnelHopIpPrefixLen based on InetAddressPrefixLength"""
    defaultValue = 32


_MplsTunnelHopIpPrefixLen_Type.__name__ = "InetAddressPrefixLength"
_MplsTunnelHopIpPrefixLen_Object = MibTableColumn
mplsTunnelHopIpPrefixLen = _MplsTunnelHopIpPrefixLen_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 6),
    _MplsTunnelHopIpPrefixLen_Type()
)
mplsTunnelHopIpPrefixLen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopIpPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIpPrefixLen.setDescription("If mplsTunnelHopAddrType is set to ipv4(1) or ipv6(2), then this value will contain an appropriate prefix length for the IP address in object mplsTunnelHopIpAddr. Otherwise this value is irrelevant and should be ignored. ")
_MplsTunnelHopAsNumber_Type = TeHopAddressAS
_MplsTunnelHopAsNumber_Object = MibTableColumn
mplsTunnelHopAsNumber = _MplsTunnelHopAsNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 7),
    _MplsTunnelHopAsNumber_Type()
)
mplsTunnelHopAsNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopAsNumber.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopAsNumber.setDescription("If mplsTunnelHopAddrType is set to asnumber(3), then this value will contain the AS number of this hop. Otherwise the agent should set this object to zero- length string and the manager should ignore this.")
_MplsTunnelHopAddrUnnum_Type = TeHopAddressUnnum
_MplsTunnelHopAddrUnnum_Object = MibTableColumn
mplsTunnelHopAddrUnnum = _MplsTunnelHopAddrUnnum_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 8),
    _MplsTunnelHopAddrUnnum_Type()
)
mplsTunnelHopAddrUnnum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopAddrUnnum.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopAddrUnnum.setDescription("If mplsTunnelHopAddrType is set to unnum(4), then this value will contain the interface identifier of the unnumbered interface for this hop. This object should be used in conjunction with mplsTunnelHopIpAddress which would contain the LSR Router ID in this case. Otherwise the agent should set this object to zero-length string and the manager should ignore this.")
_MplsTunnelHopLspId_Type = MplsLSPID
_MplsTunnelHopLspId_Object = MibTableColumn
mplsTunnelHopLspId = _MplsTunnelHopLspId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 9),
    _MplsTunnelHopLspId_Type()
)
mplsTunnelHopLspId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopLspId.setDescription("If mplsTunnelHopAddrType is set to lspid(5), then this value will contain the LSPID of a tunnel of this hop. The present tunnel being configured is tunneled through this hop (using label stacking). This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")


class _MplsTunnelHopType_Type(Integer32):
    """Custom type mplsTunnelHopType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("strict", 1),
          ("loose", 2))
    )


_MplsTunnelHopType_Type.__name__ = "Integer32"
_MplsTunnelHopType_Object = MibTableColumn
mplsTunnelHopType = _MplsTunnelHopType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 10),
    _MplsTunnelHopType_Type()
)
mplsTunnelHopType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopType.setDescription("Denotes whether this tunnel hop is routed in a strict or loose fashion. The value of this object has no meaning if the mplsTunnelHopInclude object is set to 'false'.")


class _MplsTunnelHopInclude_Type(TruthValue):
    """Custom type mplsTunnelHopInclude based on TruthValue"""
    defaultValue = 1


_MplsTunnelHopInclude_Type.__name__ = "TruthValue"
_MplsTunnelHopInclude_Object = MibTableColumn
mplsTunnelHopInclude = _MplsTunnelHopInclude_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 11),
    _MplsTunnelHopInclude_Type()
)
mplsTunnelHopInclude.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopInclude.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopInclude.setDescription("If this value is set to true, then this indicates that this hop must be included in the tunnel's path. If this value is set to 'false', then this hop must be avoided when calculating the path for this tunnel. The default value of this object is 'true', so that by default all indicated hops are included in the CSPF path computation. If this object is set to 'false' the value of mplsTunnelHopType should be ignored.")
_MplsTunnelHopPathOptionName_Type = SnmpAdminString
_MplsTunnelHopPathOptionName_Object = MibTableColumn
mplsTunnelHopPathOptionName = _MplsTunnelHopPathOptionName_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 12),
    _MplsTunnelHopPathOptionName_Type()
)
mplsTunnelHopPathOptionName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopPathOptionName.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopPathOptionName.setDescription("The description of this series of hops as they relate to the specified path option. The value of this object SHOULD be the same for each hop in the series that comprises a path option.")


class _MplsTunnelHopEntryPathComp_Type(Integer32):
    """Custom type mplsTunnelHopEntryPathComp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dynamic", 1),
          ("explicit", 2))
    )


_MplsTunnelHopEntryPathComp_Type.__name__ = "Integer32"
_MplsTunnelHopEntryPathComp_Object = MibTableColumn
mplsTunnelHopEntryPathComp = _MplsTunnelHopEntryPathComp_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 13),
    _MplsTunnelHopEntryPathComp_Type()
)
mplsTunnelHopEntryPathComp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopEntryPathComp.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopEntryPathComp.setDescription("If this value is set to dynamic, then the user should only specify the source and destination of the path and expect that the CSPF will calculate the remainder of the path. If this value is set to explicit, the user should specify the entire path for the tunnel to take. This path may contain strict or loose hops. Each hop along a specific path SHOULD have this object set to the same value")
_MplsTunnelHopRowStatus_Type = RowStatus
_MplsTunnelHopRowStatus_Object = MibTableColumn
mplsTunnelHopRowStatus = _MplsTunnelHopRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 14),
    _MplsTunnelHopRowStatus_Type()
)
mplsTunnelHopRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified by the agent except mplsTunnelHopRowStatus and mplsTunnelHopStorageType.")


class _MplsTunnelHopStorageType_Type(StorageType):
    """Custom type mplsTunnelHopStorageType based on StorageType"""
    defaultValue = 2


_MplsTunnelHopStorageType_Type.__name__ = "StorageType"
_MplsTunnelHopStorageType_Object = MibTableColumn
mplsTunnelHopStorageType = _MplsTunnelHopStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 4, 1, 15),
    _MplsTunnelHopStorageType_Type()
)
mplsTunnelHopStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopStorageType.setDescription("The storage type for this Hop entry. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _MplsTunnelResourceIndexNext_Type(Unsigned32):
    """Custom type mplsTunnelResourceIndexNext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsTunnelResourceIndexNext_Type.__name__ = "Unsigned32"
_MplsTunnelResourceIndexNext_Object = MibScalar
mplsTunnelResourceIndexNext = _MplsTunnelResourceIndexNext_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 5),
    _MplsTunnelResourceIndexNext_Type()
)
mplsTunnelResourceIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelResourceIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceIndexNext.setDescription("This object contains the next appropriate value to be used for mplsTunnelResourceIndex when creating entries in the mplsTunnelResourceTable. If the number of unassigned entries is exhausted, a retrieval operation will return a value of 0. This object may also return a value of 0 when the LSR is unable to accept conceptual row creation, for example, if the mplsTunnelTable is implemented as read-only. To obtain the mplsTunnelResourceIndex value for a new entry, the manager must first issue a management protocol retrieval operation to obtain the current value of this object. When the SET is performed to create a row in the mplsTunnelResourceTable, the Command Responder (agent) must determine whether the value is indeed still unused; Two Network Management Applications may attempt to create a row (configuration entry) simultaneously and use the same value. If it is currently unused, the SET succeeds and the Command Responder (agent) changes the value of this object, according to an implementation-specific algorithm. If the value is in use, however, the SET fails. The Network Management Application must then re-read this variable to obtain a new usable value.")
_MplsTunnelResourceTable_Object = MibTable
mplsTunnelResourceTable = _MplsTunnelResourceTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6)
)
if mibBuilder.loadTexts:
    mplsTunnelResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceTable.setDescription("The mplsTunnelResourceTable allows a manager to specify which resources are desired for an MPLS tunnel. This table also allows several tunnels to point to a single entry in this table, implying that these tunnels should share resources.")
_MplsTunnelResourceEntry_Object = MibTableRow
mplsTunnelResourceEntry = _MplsTunnelResourceEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1)
)
mplsTunnelResourceEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelResourceIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceEntry.setDescription("An entry in this table represents a set of resources for an MPLS tunnel. An entry can be created by a network administrator or by an SNMP agent as instructed by any MPLS signalling protocol. An entry in this table referenced by a tunnel instance with zero mplsTunnelInstance value indicates a configured set of resource parameter. An entry referenced by a tunnel instance with a non-zero mplsTunnelInstance reflects the in-use resource parameters for the tunnel instance which may have been negotiated or modified by the MPLS signaling protocols.")


class _MplsTunnelResourceIndex_Type(Unsigned32):
    """Custom type mplsTunnelResourceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTunnelResourceIndex_Type.__name__ = "Unsigned32"
_MplsTunnelResourceIndex_Object = MibTableColumn
mplsTunnelResourceIndex = _MplsTunnelResourceIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 1),
    _MplsTunnelResourceIndex_Type()
)
mplsTunnelResourceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelResourceIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceIndex.setDescription("Uniquely identifies this row.")
_MplsTunnelResourceMaxRate_Type = MplsBitRate
_MplsTunnelResourceMaxRate_Object = MibTableColumn
mplsTunnelResourceMaxRate = _MplsTunnelResourceMaxRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 2),
    _MplsTunnelResourceMaxRate_Type()
)
mplsTunnelResourceMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setDescription("The maximum rate in bits/second. Note that setting mplsTunnelResourceMaxRate, mplsTunnelResourceMeanRate, and mplsTunnelResourceMaxBurstSize to 0 indicates best- effort treatment.")
_MplsTunnelResourceMeanRate_Type = MplsBitRate
_MplsTunnelResourceMeanRate_Object = MibTableColumn
mplsTunnelResourceMeanRate = _MplsTunnelResourceMeanRate_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 3),
    _MplsTunnelResourceMeanRate_Type()
)
mplsTunnelResourceMeanRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setDescription("This object is copied into an instance of mplsTrafficParamMeanRate in the mplsTrafficParamTable. The OID of this table entry is then copied into the corresponding mplsInSegmentTrafficParamPtr.")
_MplsTunnelResourceMaxBurstSize_Type = MplsBurstSize
_MplsTunnelResourceMaxBurstSize_Object = MibTableColumn
mplsTunnelResourceMaxBurstSize = _MplsTunnelResourceMaxBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 4),
    _MplsTunnelResourceMaxBurstSize_Type()
)
mplsTunnelResourceMaxBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setDescription("The maximum burst size in bytes.")
_MplsTunnelResourceMeanBurstSize_Type = MplsBurstSize
_MplsTunnelResourceMeanBurstSize_Object = MibTableColumn
mplsTunnelResourceMeanBurstSize = _MplsTunnelResourceMeanBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 5),
    _MplsTunnelResourceMeanBurstSize_Type()
)
mplsTunnelResourceMeanBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanBurstSize.setDescription("The mean burst size in bytes. The implementations which do not implement this variable must return a noSuchObject exception for this object and must not allow a user to set this object.")
_MplsTunnelResourceExBurstSize_Type = MplsBurstSize
_MplsTunnelResourceExBurstSize_Object = MibTableColumn
mplsTunnelResourceExBurstSize = _MplsTunnelResourceExBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 6),
    _MplsTunnelResourceExBurstSize_Type()
)
mplsTunnelResourceExBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceExBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceExBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTunnelResourceExBurstSize.setReference("CR-LDP Specification, Section 4.3.")
if mibBuilder.loadTexts:
    mplsTunnelResourceExBurstSize.setDescription("The Excess burst size in bytes. The implementations which do not implement this variable must return noSuchObject exception for this object and must not allow a user to set this value.")


class _MplsTunnelResourceFrequency_Type(Integer32):
    """Custom type mplsTunnelResourceFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unspecified", 1),
          ("frequent", 2),
          ("veryFrequent", 3))
    )


_MplsTunnelResourceFrequency_Type.__name__ = "Integer32"
_MplsTunnelResourceFrequency_Object = MibTableColumn
mplsTunnelResourceFrequency = _MplsTunnelResourceFrequency_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 7),
    _MplsTunnelResourceFrequency_Type()
)
mplsTunnelResourceFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceFrequency.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceFrequency.setReference("CR-LDP Specification, Section 4.3.")
if mibBuilder.loadTexts:
    mplsTunnelResourceFrequency.setDescription("The granularity of the availability of committed rate. The implementations which do not implement this variable must return unspecified(1) for this value and must not allow a user to set this value.")


class _MplsTunnelResourceWeight_Type(Unsigned32):
    """Custom type mplsTunnelResourceWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsTunnelResourceWeight_Type.__name__ = "Unsigned32"
_MplsTunnelResourceWeight_Object = MibTableColumn
mplsTunnelResourceWeight = _MplsTunnelResourceWeight_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 8),
    _MplsTunnelResourceWeight_Type()
)
mplsTunnelResourceWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceWeight.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceWeight.setReference("CR-LDP Specification, Section 4.3.")
if mibBuilder.loadTexts:
    mplsTunnelResourceWeight.setDescription("The relative weight for using excess bandwidth above its committed rate. The value of 0 means that weight is not applicable for the CR-LSP.")
_MplsTunnelResourceRowStatus_Type = RowStatus
_MplsTunnelResourceRowStatus_Object = MibTableColumn
mplsTunnelResourceRowStatus = _MplsTunnelResourceRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 9),
    _MplsTunnelResourceRowStatus_Type()
)
mplsTunnelResourceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified by the agent except mplsTunnelResourceRowStatus and mplsTunnelResourceStorageType.")


class _MplsTunnelResourceStorageType_Type(StorageType):
    """Custom type mplsTunnelResourceStorageType based on StorageType"""
    defaultValue = 2


_MplsTunnelResourceStorageType_Type.__name__ = "StorageType"
_MplsTunnelResourceStorageType_Object = MibTableColumn
mplsTunnelResourceStorageType = _MplsTunnelResourceStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 6, 1, 10),
    _MplsTunnelResourceStorageType_Type()
)
mplsTunnelResourceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceStorageType.setDescription("The storage type for this Hop entry. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_MplsTunnelARHopTable_Object = MibTable
mplsTunnelARHopTable = _MplsTunnelARHopTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7)
)
if mibBuilder.loadTexts:
    mplsTunnelARHopTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopTable.setDescription("The mplsTunnelARHopTable is used to indicate the hops for an MPLS tunnel defined in mplsTunnelTable, as reported by the MPLS signalling protocol. Thus at a transit LSR, this table (if the table is supported and if the signaling protocol is recording actual route information) contains the actual route of the whole tunnel. If the signaling protocol is not recording the actual route, this table MAY report the information from the mplsTunnelHopTable or the mplsTunnelCHopTable. Each row in this table is indexed by mplsTunnelARHopListIndex. Each row also has a secondary index mplsTunnelARHopIndex, corresponding to the next hop that this row corresponds to. Please note that since the information necessary to build entries within this table is not provided by some MPLS signalling protocols, implementation of this table is optional. Furthermore, since the information in this table is actually provided by the MPLS signalling protocol after the path has been set-up, the entries in this table are provided only for observation, and hence, all variables in this table are accessible exclusively as read- only. Note also that the contents of this table may change while it is being read because of re-routing activities. A network administrator may verify that the actual route read is consistent by reference to the mplsTunnelLastPathChange object.")
_MplsTunnelARHopEntry_Object = MibTableRow
mplsTunnelARHopEntry = _MplsTunnelARHopEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1)
)
mplsTunnelARHopEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelARHopListIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelARHopIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelARHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopEntry.setDescription("An entry in this table represents a tunnel hop. An entry is created by the agent for signaled ERLSP set up by an MPLS signalling protocol.")
_MplsTunnelARHopListIndex_Type = MplsPathIndex
_MplsTunnelARHopListIndex_Object = MibTableColumn
mplsTunnelARHopListIndex = _MplsTunnelARHopListIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1, 1),
    _MplsTunnelARHopListIndex_Type()
)
mplsTunnelARHopListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelARHopListIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopListIndex.setDescription("Primary index into this table identifying a particular recorded hop list.")
_MplsTunnelARHopIndex_Type = MplsPathIndex
_MplsTunnelARHopIndex_Object = MibTableColumn
mplsTunnelARHopIndex = _MplsTunnelARHopIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1, 2),
    _MplsTunnelARHopIndex_Type()
)
mplsTunnelARHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelARHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIndex.setDescription("Secondary index into this table identifying the particular hop.")


class _MplsTunnelARHopAddrType_Type(TeHopAddressType):
    """Custom type mplsTunnelARHopAddrType based on TeHopAddressType"""
    defaultValue = 1


_MplsTunnelARHopAddrType_Type.__name__ = "TeHopAddressType"
_MplsTunnelARHopAddrType_Object = MibTableColumn
mplsTunnelARHopAddrType = _MplsTunnelARHopAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1, 3),
    _MplsTunnelARHopAddrType_Type()
)
mplsTunnelARHopAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopAddrType.setDescription("The Hop Address Type of this tunnel hop. Note that lspid(5) is a valid option only for tunnels signaled via CRLDP.")


class _MplsTunnelARHopIpAddr_Type(TeHopAddress):
    """Custom type mplsTunnelARHopIpAddr based on TeHopAddress"""
    defaultHexValue = "00000000"


_MplsTunnelARHopIpAddr_Type.__name__ = "TeHopAddress"
_MplsTunnelARHopIpAddr_Object = MibTableColumn
mplsTunnelARHopIpAddr = _MplsTunnelARHopIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1, 4),
    _MplsTunnelARHopIpAddr_Type()
)
mplsTunnelARHopIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpAddr.setDescription("The Tunnel Hop Address for this tunnel hop. The type of this address is determined by the value of the corresponding mplsTunnelARHopAddrType. If mplsTunnelARHopAddrType is set to unnum(4), then this value contains the LSR Router ID of the unnumbered interface. Otherwise the agent SHOULD set this object to the zero-length string and the manager should ignore this object.")
_MplsTunnelARHopAddrUnnum_Type = TeHopAddressUnnum
_MplsTunnelARHopAddrUnnum_Object = MibTableColumn
mplsTunnelARHopAddrUnnum = _MplsTunnelARHopAddrUnnum_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1, 5),
    _MplsTunnelARHopAddrUnnum_Type()
)
mplsTunnelARHopAddrUnnum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopAddrUnnum.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopAddrUnnum.setDescription("If mplsTunnelARHopAddrType is set to unnum(4), then this value will contain the interface identifier of the unnumbered interface for this hop. This object should be used in conjunction with mplsTunnelARHopIpAddr which would contain the LSR Router ID in this case. Otherwise the agent should set this object to zero-length string and the manager should ignore this.")
_MplsTunnelARHopLspId_Type = MplsLSPID
_MplsTunnelARHopLspId_Object = MibTableColumn
mplsTunnelARHopLspId = _MplsTunnelARHopLspId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 7, 1, 6),
    _MplsTunnelARHopLspId_Type()
)
mplsTunnelARHopLspId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopLspId.setDescription("If mplsTunnelARHopAddrType is set to lspid(5), then this value will contain the LSP ID of this hop. This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")
_MplsTunnelCHopTable_Object = MibTable
mplsTunnelCHopTable = _MplsTunnelCHopTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8)
)
if mibBuilder.loadTexts:
    mplsTunnelCHopTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopTable.setDescription("The mplsTunnelCHopTable is used to indicate the hops, strict or loose, for an MPLS tunnel defined in mplsTunnelTable, as computed by a constraint- based routing protocol, based on the mplsTunnelHopTable for the outgoing direction of the tunnel. Thus at a transit LSR, this table (if the table is supported) MAY contain the path computed by the CSPF engine on (or on behalf of) this LSR. Each row in this table is indexed by mplsTunnelCHopListIndex. Each row also has a secondary index mplsTunnelCHopIndex, corresponding to the next hop that this row corresponds to. In case we want to specify a particular interface on the originating LSR of an outgoing tunnel by which we want packets to exit the LSR, we specify this as the first hop for this tunnel in mplsTunnelCHopTable. Please note that since the information necessary to build entries within this table may not be supported by some LSRs, implementation of this table is optional. Furthermore, since the information in this table describes the path computed by the CSPF engine the entries in this table are read-only.")
_MplsTunnelCHopEntry_Object = MibTableRow
mplsTunnelCHopEntry = _MplsTunnelCHopEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1)
)
mplsTunnelCHopEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelCHopListIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelCHopIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelCHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopEntry.setDescription("An entry in this table represents a tunnel hop. An entry in this table is created by a path computation engine using CSPF techniques applied to the information collected by routing protocols and the hops specified in the corresponding mplsTunnelHopTable.")
_MplsTunnelCHopListIndex_Type = MplsPathIndex
_MplsTunnelCHopListIndex_Object = MibTableColumn
mplsTunnelCHopListIndex = _MplsTunnelCHopListIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 1),
    _MplsTunnelCHopListIndex_Type()
)
mplsTunnelCHopListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelCHopListIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopListIndex.setDescription("Primary index into this table identifying a particular computed hop list.")
_MplsTunnelCHopIndex_Type = MplsPathIndex
_MplsTunnelCHopIndex_Object = MibTableColumn
mplsTunnelCHopIndex = _MplsTunnelCHopIndex_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 2),
    _MplsTunnelCHopIndex_Type()
)
mplsTunnelCHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelCHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIndex.setDescription("Secondary index into this table identifying the particular hop.")


class _MplsTunnelCHopAddrType_Type(TeHopAddressType):
    """Custom type mplsTunnelCHopAddrType based on TeHopAddressType"""
    defaultValue = 1


_MplsTunnelCHopAddrType_Type.__name__ = "TeHopAddressType"
_MplsTunnelCHopAddrType_Object = MibTableColumn
mplsTunnelCHopAddrType = _MplsTunnelCHopAddrType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 3),
    _MplsTunnelCHopAddrType_Type()
)
mplsTunnelCHopAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopAddrType.setDescription("The Hop Address Type of this tunnel hop. Note that lspid(5) is a valid option only for tunnels signaled via CRLDP.")


class _MplsTunnelCHopIpAddr_Type(TeHopAddress):
    """Custom type mplsTunnelCHopIpAddr based on TeHopAddress"""
    defaultHexValue = "00000000"


_MplsTunnelCHopIpAddr_Type.__name__ = "TeHopAddress"
_MplsTunnelCHopIpAddr_Object = MibTableColumn
mplsTunnelCHopIpAddr = _MplsTunnelCHopIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 4),
    _MplsTunnelCHopIpAddr_Type()
)
mplsTunnelCHopIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpAddr.setDescription("The Tunnel Hop Address for this tunnel hop. The type of this address is determined by the value of the corresponding mplsTunnelCHopAddrType. If mplsTunnelCHopAddrType is set to unnum(4), then this value will contain the LSR Router ID of the unnumbered interface. Otherwise the agent should set this object to the zero-length string and the manager SHOULD ignore this object.")


class _MplsTunnelCHopIpPrefixLen_Type(InetAddressPrefixLength):
    """Custom type mplsTunnelCHopIpPrefixLen based on InetAddressPrefixLength"""
    defaultValue = 32


_MplsTunnelCHopIpPrefixLen_Type.__name__ = "InetAddressPrefixLength"
_MplsTunnelCHopIpPrefixLen_Object = MibTableColumn
mplsTunnelCHopIpPrefixLen = _MplsTunnelCHopIpPrefixLen_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 5),
    _MplsTunnelCHopIpPrefixLen_Type()
)
mplsTunnelCHopIpPrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpPrefixLen.setDescription("If mplsTunnelCHopAddrType is set to ipv4(1) or ipv6(2), then this value will contain an appropriate prefix length for the IP address in object mplsTunnelCHopIpAddr. Otherwise this value is irrelevant and should be ignored. ")
_MplsTunnelCHopAsNumber_Type = TeHopAddressAS
_MplsTunnelCHopAsNumber_Object = MibTableColumn
mplsTunnelCHopAsNumber = _MplsTunnelCHopAsNumber_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 6),
    _MplsTunnelCHopAsNumber_Type()
)
mplsTunnelCHopAsNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopAsNumber.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopAsNumber.setDescription("If mplsTunnelCHopAddrType is set to asnumber(3), then this value will contain the AS number of this hop. Otherwise the agent should set this object to zero-length string and the manager should ignore this.")
_MplsTunnelCHopAddrUnnum_Type = TeHopAddressUnnum
_MplsTunnelCHopAddrUnnum_Object = MibTableColumn
mplsTunnelCHopAddrUnnum = _MplsTunnelCHopAddrUnnum_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 7),
    _MplsTunnelCHopAddrUnnum_Type()
)
mplsTunnelCHopAddrUnnum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopAddrUnnum.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopAddrUnnum.setDescription("If mplsTunnelCHopAddrType is set to unnum(4), then this value will contain the unnumbered interface identifier of this hop. This object should be used in conjunction with mplsTunnelCHopIpAddr which would contain the LSR Router ID in this case. Otherwise the agent should set this object to zero- length string and the manager should ignore this.")
_MplsTunnelCHopLspId_Type = MplsLSPID
_MplsTunnelCHopLspId_Object = MibTableColumn
mplsTunnelCHopLspId = _MplsTunnelCHopLspId_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 8),
    _MplsTunnelCHopLspId_Type()
)
mplsTunnelCHopLspId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopLspId.setDescription("If mplsTunnelCHopAddrType is set to lspid(5), then this value will contain the LSP ID of this hop. This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")


class _MplsTunnelCHopType_Type(Integer32):
    """Custom type mplsTunnelCHopType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("strict", 1),
          ("loose", 2))
    )


_MplsTunnelCHopType_Type.__name__ = "Integer32"
_MplsTunnelCHopType_Object = MibTableColumn
mplsTunnelCHopType = _MplsTunnelCHopType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 8, 1, 9),
    _MplsTunnelCHopType_Type()
)
mplsTunnelCHopType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopType.setDescription("Denotes whether this is tunnel hop is routed in a strict or loose fashion.")
_MplsTunnelPerfTable_Object = MibTable
mplsTunnelPerfTable = _MplsTunnelPerfTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9)
)
if mibBuilder.loadTexts:
    mplsTunnelPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfTable.setDescription("This table provides per-tunnel instance MPLS performance information.")
_MplsTunnelPerfEntry_Object = MibTableRow
mplsTunnelPerfEntry = _MplsTunnelPerfEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9, 1)
)
if mibBuilder.loadTexts:
    mplsTunnelPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfEntry.setDescription("An entry in this table is created by the LSR for every tunnel. Its is an extension to mplsTunnelEntry.")
_MplsTunnelPerfPackets_Type = Counter32
_MplsTunnelPerfPackets_Object = MibTableColumn
mplsTunnelPerfPackets = _MplsTunnelPerfPackets_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9, 1, 1),
    _MplsTunnelPerfPackets_Type()
)
mplsTunnelPerfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfPackets.setDescription("Number of packets forwarded by the tunnel. This object should represents the 32-bit value of the least significant part of the 64-bit value if both mplsTunnelPerfHCPackets is returned.")
_MplsTunnelPerfHCPackets_Type = Counter64
_MplsTunnelPerfHCPackets_Object = MibTableColumn
mplsTunnelPerfHCPackets = _MplsTunnelPerfHCPackets_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9, 1, 2),
    _MplsTunnelPerfHCPackets_Type()
)
mplsTunnelPerfHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCPackets.setDescription("High capacity counter for number of packets forwarded by the tunnel. ")
_MplsTunnelPerfErrors_Type = Counter32
_MplsTunnelPerfErrors_Object = MibTableColumn
mplsTunnelPerfErrors = _MplsTunnelPerfErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9, 1, 3),
    _MplsTunnelPerfErrors_Type()
)
mplsTunnelPerfErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfErrors.setDescription("Number of packets dropped because of errors or for other reasons.")
_MplsTunnelPerfBytes_Type = Counter32
_MplsTunnelPerfBytes_Object = MibTableColumn
mplsTunnelPerfBytes = _MplsTunnelPerfBytes_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9, 1, 4),
    _MplsTunnelPerfBytes_Type()
)
mplsTunnelPerfBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfBytes.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfBytes.setDescription("Number of bytes forwarded by the tunnel. This object should represents the 32-bit value of the least significant part of the 64-bit value if both mplsTunnelPerfHCBytes is returned.")
_MplsTunnelPerfHCBytes_Type = Counter64
_MplsTunnelPerfHCBytes_Object = MibTableColumn
mplsTunnelPerfHCBytes = _MplsTunnelPerfHCBytes_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 9, 1, 5),
    _MplsTunnelPerfHCBytes_Type()
)
mplsTunnelPerfHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCBytes.setDescription("High capacity counter for number of bytes forwarded by the tunnel.")
_MplsTunnelCRLDPResTable_Object = MibTable
mplsTunnelCRLDPResTable = _MplsTunnelCRLDPResTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10)
)
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResTable.setDescription("The mplsTunnelCRLDPResTable allows a manager to specify which CR-LDP-specific resources are desired for an MPLS tunnel if that tunnel is signaled using CR-LDP. Note that these attributes are in addition to those specified in mplsTunnelResourceTable. This table also allows several tunnels to point to a single entry in this table, implying that these tunnels should share resources.")
_MplsTunnelCRLDPResEntry_Object = MibTableRow
mplsTunnelCRLDPResEntry = _MplsTunnelCRLDPResEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1)
)
mplsTunnelCRLDPResEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelResourceIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResEntry.setDescription("An entry in this table represents a set of resources for an MPLS tunnel established using CRLDP (mplsTunnelSignallingProto equal to crldp (3)). An entry can be created by a network administrator or by an SNMP agent as instructed by any MPLS signalling protocol.")
_MplsTunnelCRLDPResMeanBurstSize_Type = MplsBurstSize
_MplsTunnelCRLDPResMeanBurstSize_Object = MibTableColumn
mplsTunnelCRLDPResMeanBurstSize = _MplsTunnelCRLDPResMeanBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 1),
    _MplsTunnelCRLDPResMeanBurstSize_Type()
)
mplsTunnelCRLDPResMeanBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResMeanBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResMeanBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResMeanBurstSize.setDescription("The mean burst size in bytes.")
_MplsTunnelCRLDPResExBurstSize_Type = MplsBurstSize
_MplsTunnelCRLDPResExBurstSize_Object = MibTableColumn
mplsTunnelCRLDPResExBurstSize = _MplsTunnelCRLDPResExBurstSize_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 2),
    _MplsTunnelCRLDPResExBurstSize_Type()
)
mplsTunnelCRLDPResExBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResExBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResExBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResExBurstSize.setReference("CR-LDP Specification, Section 4.3.")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResExBurstSize.setDescription("The Excess burst size in bytes.")


class _MplsTunnelCRLDPResFrequency_Type(Integer32):
    """Custom type mplsTunnelCRLDPResFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unspecified", 1),
          ("frequent", 2),
          ("veryFrequent", 3))
    )


_MplsTunnelCRLDPResFrequency_Type.__name__ = "Integer32"
_MplsTunnelCRLDPResFrequency_Object = MibTableColumn
mplsTunnelCRLDPResFrequency = _MplsTunnelCRLDPResFrequency_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 3),
    _MplsTunnelCRLDPResFrequency_Type()
)
mplsTunnelCRLDPResFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResFrequency.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResFrequency.setReference("CR-LDP Specification, Section 4.3.")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResFrequency.setDescription("The granularity of the availability of committed rate.")


class _MplsTunnelCRLDPResWeight_Type(Unsigned32):
    """Custom type mplsTunnelCRLDPResWeight based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_MplsTunnelCRLDPResWeight_Type.__name__ = "Unsigned32"
_MplsTunnelCRLDPResWeight_Object = MibTableColumn
mplsTunnelCRLDPResWeight = _MplsTunnelCRLDPResWeight_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 4),
    _MplsTunnelCRLDPResWeight_Type()
)
mplsTunnelCRLDPResWeight.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResWeight.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResWeight.setReference("CR-LDP Specification, Section 4.3.")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResWeight.setDescription("The relative weight for using excess bandwidth above its committed rate. The value of 0 means that weight is not applicable for the CR-LSP.")


class _MplsTunnelCRLDPResFlags_Type(Unsigned32):
    """Custom type mplsTunnelCRLDPResFlags based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )


_MplsTunnelCRLDPResFlags_Type.__name__ = "Unsigned32"
_MplsTunnelCRLDPResFlags_Object = MibTableColumn
mplsTunnelCRLDPResFlags = _MplsTunnelCRLDPResFlags_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 5),
    _MplsTunnelCRLDPResFlags_Type()
)
mplsTunnelCRLDPResFlags.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResFlags.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResFlags.setReference("1. Section 4.3, Constraint-Based LSP Setup using LDP, Jamoussi (Editor), RFC 3212, January 2002")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResFlags.setDescription("The value of the 1 byte Flags conveyed as part of the traffic parameters during the establishment of the CRLSP. The bits in this object are to be interpreted as follows. +--+--+--+--+--+--+--+--+ | Res |F6|F5|F4|F3|F2|F1| +--+--+--+--+--+--+--+--+ Res - These bits are reserved. Zero on transmission. Ignored on receipt. F1 - Corresponds to the PDR. F2 - Corresponds to the PBS. F3 - Corresponds to the CDR. F4 - Corresponds to the CBS. F5 - Corresponds to the EBS. F6 - Corresponds to the Weight. Each flag if is a Negotiable Flag corresponding to a Traffic Parameter. The Negotiable Flag value zero denotes Not Negotiable and value one denotes Negotiable.")
_MplsTunnelCRLDPResRowStatus_Type = RowStatus
_MplsTunnelCRLDPResRowStatus_Object = MibTableColumn
mplsTunnelCRLDPResRowStatus = _MplsTunnelCRLDPResRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 6),
    _MplsTunnelCRLDPResRowStatus_Type()
)
mplsTunnelCRLDPResRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified by the agent except mplsTunnelCRLDPResRowStatus and mplsTunnelCRLDPResStorageType.")


class _MplsTunnelCRLDPResStorageType_Type(StorageType):
    """Custom type mplsTunnelCRLDPResStorageType based on StorageType"""
    defaultValue = 2


_MplsTunnelCRLDPResStorageType_Type.__name__ = "StorageType"
_MplsTunnelCRLDPResStorageType_Object = MibTableColumn
mplsTunnelCRLDPResStorageType = _MplsTunnelCRLDPResStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 10, 1, 7),
    _MplsTunnelCRLDPResStorageType_Type()
)
mplsTunnelCRLDPResStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResStorageType.setDescription("The storage type for this CR-LDP Resource entry. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _MplsTunnelNotificationEnable_Type(TruthValue):
    """Custom type mplsTunnelNotificationEnable based on TruthValue"""
    defaultValue = 2


_MplsTunnelNotificationEnable_Type.__name__ = "TruthValue"
_MplsTunnelNotificationEnable_Object = MibScalar
mplsTunnelNotificationEnable = _MplsTunnelNotificationEnable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 2, 11),
    _MplsTunnelNotificationEnable_Type()
)
mplsTunnelNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsTunnelNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelNotificationEnable.setDescription("If this object is true, then it enables the generation of mplsTunnelUp and mplsTunnelDown traps, otherwise these traps are not emitted.")
_MplsTeConformance_ObjectIdentity = ObjectIdentity
mplsTeConformance = _MplsTeConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3)
)
_MplsTeGroups_ObjectIdentity = ObjectIdentity
mplsTeGroups = _MplsTeGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1)
)
_MplsTeCompliances_ObjectIdentity = ObjectIdentity
mplsTeCompliances = _MplsTeCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 2)
)
mplsTunnelEntry.registerAugmentions(
    ("MPLS-TE-STD-MIB",
     "mplsTunnelPerfEntry")
)
mplsTunnelPerfEntry.setIndexNames(*mplsTunnelEntry.getIndexNames())

# Managed Objects groups

mplsTunnelGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 1)
)
mplsTunnelGroup.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelIndexNext"),
        ("MPLS-TE-STD-MIB", "mplsTunnelName"),
        ("MPLS-TE-STD-MIB", "mplsTunnelDescr"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOwner"),
        ("MPLS-TE-STD-MIB", "mplsTunnelXCPointer"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIfIndex"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopTableIndex"),
        ("MPLS-TE-STD-MIB", "mplsTunnelARHopTableIndex"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopTableIndex"),
        ("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelRowStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelNotificationEnable"),
        ("MPLS-TE-STD-MIB", "mplsTunnelStorageType"),
        ("MPLS-TE-STD-MIB", "mplsTunnelConfigured"),
        ("MPLS-TE-STD-MIB", "mplsTunnelActive"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPrimaryInstance"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPrimaryUpTime"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPathChanges"),
        ("MPLS-TE-STD-MIB", "mplsTunnelLastPathChange"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCreationTime"),
        ("MPLS-TE-STD-MIB", "mplsTunnelStateTransitions"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIncludeAnyAffinity"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIncludeAllAffinity"),
        ("MPLS-TE-STD-MIB", "mplsTunnelExcludeAnyAffinity"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPerfPackets"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPerfHCPackets"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPerfErrors"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPerfBytes"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPerfHCBytes"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourcePointer"),
        ("MPLS-TE-STD-MIB", "mplsTunnelInstancePriority"),
        ("MPLS-TE-STD-MIB", "mplsTunnelPathInUse"),
        ("MPLS-TE-STD-MIB", "mplsTunnelRole"),
        ("MPLS-TE-STD-MIB", "mplsTunnelTotalUpTime"),
        ("MPLS-TE-STD-MIB", "mplsTunnelInstanceUpTime"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceIndexNext"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceMaxRate"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceMeanRate"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceMaxBurstSize"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceMeanBurstSize"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceExBurstSize"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceFrequency"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceWeight"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceRowStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelResourceStorageType"),
        ("MPLS-TE-STD-MIB", "mplsTunnelARHopAddrType"),
        ("MPLS-TE-STD-MIB", "mplsTunnelARHopIpAddr"),
        ("MPLS-TE-STD-MIB", "mplsTunnelARHopAddrUnnum"),
        ("MPLS-TE-STD-MIB", "mplsTunnelARHopLspId"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopAddrType"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopIpAddr"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopIpPrefixLen"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopAsNumber"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopAddrUnnum"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopLspId"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCHopType"))
)
if mibBuilder.loadTexts:
    mplsTunnelGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelGroup.setDescription("Necessary, but not sufficient, set of objects to implement tunnels. In addition, depending on the type of the tunnels supported (for example, manually configured or signaled, persistent or non- persistent, etc.), the following other groups defined below are mandatory: mplsTunnelManualGroup and/or mplsTunnelSignaledGroup, mplsTunnelIsNotIntfcGroup and/or mplsTunnelIsIntfcGroup.")

mplsTunnelManualGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 2)
)
mplsTunnelManualGroup.setObjects(
    ("MPLS-TE-STD-MIB", "mplsTunnelSignallingProto")
)
if mibBuilder.loadTexts:
    mplsTunnelManualGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelManualGroup.setDescription("Object(s) needed to implement manually configured tunnels.")

mplsTunnelSignaledGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 3)
)
mplsTunnelSignaledGroup.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelSetupPrio"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHoldingPrio"),
        ("MPLS-TE-STD-MIB", "mplsTunnelSignallingProto"),
        ("MPLS-TE-STD-MIB", "mplsTunnelLocalProtectInUse"),
        ("MPLS-TE-STD-MIB", "mplsTunnelSessionAttributes"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopListIndexNext"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopAddrType"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopIpAddr"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopIpPrefixLen"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopAddrUnnum"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopAsNumber"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopLspId"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopType"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopInclude"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopPathOptionName"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopEntryPathComp"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopRowStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelHopStorageType"))
)
if mibBuilder.loadTexts:
    mplsTunnelSignaledGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSignaledGroup.setDescription("Objects needed to implement signaled tunnels.")

mplsTunnelScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 4)
)
mplsTunnelScalarGroup.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelConfigured"),
        ("MPLS-TE-STD-MIB", "mplsTunnelActive"),
        ("MPLS-TE-STD-MIB", "mplsTunnelTEDistProto"),
        ("MPLS-TE-STD-MIB", "mplsTunnelMaxHops"),
        ("MPLS-TE-STD-MIB", "mplsTunnelNotificationMaxRate"))
)
if mibBuilder.loadTexts:
    mplsTunnelScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelScalarGroup.setDescription("Scalar object needed to implement MPLS tunnels.")

mplsTunnelIsIntfcGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 5)
)
mplsTunnelIsIntfcGroup.setObjects(
    ("MPLS-TE-STD-MIB", "mplsTunnelIsIf")
)
if mibBuilder.loadTexts:
    mplsTunnelIsIntfcGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIsIntfcGroup.setDescription("Objects needed to implement tunnels that are interfaces.")

mplsTunnelIsNotIntfcGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 6)
)
mplsTunnelIsNotIntfcGroup.setObjects(
    ("MPLS-TE-STD-MIB", "mplsTunnelIsIf")
)
if mibBuilder.loadTexts:
    mplsTunnelIsNotIntfcGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIsNotIntfcGroup.setDescription("Objects needed to implement tunnels that are not interfaces.")

mplsTunnelCRLDPResOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 7)
)
mplsTunnelCRLDPResOptionalGroup.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResMeanBurstSize"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResExBurstSize"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResFrequency"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResWeight"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResFlags"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResRowStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResStorageType"))
)
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCRLDPResOptionalGroup.setDescription("Set of objects implemented for resources applicable for tunnels signaled using CR-LDP.")


# Notification objects

mplsTunnelUp = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 0, 1)
)
mplsTunnelUp.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelUp.setDescription("This notification is generated when a mplsTunnelOperStatus object for one of the configured tunnels is about to leave the down state and transition into some other state (but not into the notPresent state). This other state is indicated by the included value of mplsTunnelOperStatus.")

mplsTunnelDown = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 0, 2)
)
mplsTunnelDown.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelDown.setDescription("This notification is generated when a mplsTunnelOperStatus object for one of the configured tunnels is about to enter the down state from some other state (but not from the notPresent state). This other state is indicated by the included value of mplsTunnelOperStatus.")

mplsTunnelRerouted = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 0, 3)
)
mplsTunnelRerouted.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelRerouted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelRerouted.setDescription("This notification is generated when a tunnel is rerouted. If the mplsTunnelARHopTable is used, then this tunnel instance's entry in the mplsTunnelARHopTable MAY contain the new path for this tunnel some time after this trap is issued by the agent.")

mplsTunnelReoptimized = NotificationType(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 0, 4)
)
mplsTunnelReoptimized.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-STD-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelReoptimized.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelReoptimized.setDescription("This notification is generated when a tunnel is reoptimized. If the mplsTunnelARHopTable is used, then this tunnel instance's entry in the mplsTunnelARHopTable MAY contain the new path for this tunnel some time after this trap is issued by the agent.")


# Notifications groups

mplsTeNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 1, 8)
)
mplsTeNotificationGroup.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelUp"),
        ("MPLS-TE-STD-MIB", "mplsTunnelDown"),
        ("MPLS-TE-STD-MIB", "mplsTunnelRerouted"),
        ("MPLS-TE-STD-MIB", "mplsTunnelReoptimized"))
)
if mibBuilder.loadTexts:
    mplsTeNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTeNotificationGroup.setDescription("Set of notifications implemented in this module. None is mandatory.")


# Agent capabilities


# Module compliance

mplsTeModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 2, 1)
)
mplsTeModuleFullCompliance.setObjects(
      *(("IF-MIB", "ifGeneralInformationGroup"),
        ("IF-MIB", "ifCounterDiscontinuityGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelScalarGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelManualGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelSignaledGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIsNotIntfcGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIsIntfcGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResOptionalGroup"),
        ("MPLS-TE-STD-MIB", "mplsTeNotificationGroup"))
)
if mibBuilder.loadTexts:
    mplsTeModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTeModuleFullCompliance.setDescription("Compliance statement for agents that provide full support the MPLS-TE-STD-MIB module.")

mplsTeModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 166, 3, 3, 2, 2)
)
mplsTeModuleReadOnlyCompliance.setObjects(
      *(("MPLS-TE-STD-MIB", "mplsTunnelGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelScalarGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelManualGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelSignaledGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIsNotIntfcGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelIsIntfcGroup"),
        ("MPLS-TE-STD-MIB", "mplsTunnelCRLDPResOptionalGroup"),
        ("MPLS-TE-STD-MIB", "mplsTeNotificationGroup"))
)
if mibBuilder.loadTexts:
    mplsTeModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTeModuleReadOnlyCompliance.setDescription("Compliance requirement for implementations that only provide read-only support for MPLS-TE-STD-MIB. Such devices can then be monitored but cannot be configured using this MIB modules.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-TE-STD-MIB",
    **{"mplsTeStdMIB": mplsTeStdMIB,
       "mplsTeNotifications": mplsTeNotifications,
       "mplsTunnelUp": mplsTunnelUp,
       "mplsTunnelDown": mplsTunnelDown,
       "mplsTunnelRerouted": mplsTunnelRerouted,
       "mplsTunnelReoptimized": mplsTunnelReoptimized,
       "mplsTeScalars": mplsTeScalars,
       "mplsTunnelConfigured": mplsTunnelConfigured,
       "mplsTunnelActive": mplsTunnelActive,
       "mplsTunnelTEDistProto": mplsTunnelTEDistProto,
       "mplsTunnelMaxHops": mplsTunnelMaxHops,
       "mplsTunnelNotificationMaxRate": mplsTunnelNotificationMaxRate,
       "mplsTeObjects": mplsTeObjects,
       "mplsTunnelIndexNext": mplsTunnelIndexNext,
       "mplsTunnelTable": mplsTunnelTable,
       "mplsTunnelEntry": mplsTunnelEntry,
       "mplsTunnelIndex": mplsTunnelIndex,
       "mplsTunnelInstance": mplsTunnelInstance,
       "mplsTunnelIngressLSRId": mplsTunnelIngressLSRId,
       "mplsTunnelEgressLSRId": mplsTunnelEgressLSRId,
       "mplsTunnelName": mplsTunnelName,
       "mplsTunnelDescr": mplsTunnelDescr,
       "mplsTunnelIsIf": mplsTunnelIsIf,
       "mplsTunnelIfIndex": mplsTunnelIfIndex,
       "mplsTunnelOwner": mplsTunnelOwner,
       "mplsTunnelRole": mplsTunnelRole,
       "mplsTunnelXCPointer": mplsTunnelXCPointer,
       "mplsTunnelSignallingProto": mplsTunnelSignallingProto,
       "mplsTunnelSetupPrio": mplsTunnelSetupPrio,
       "mplsTunnelHoldingPrio": mplsTunnelHoldingPrio,
       "mplsTunnelSessionAttributes": mplsTunnelSessionAttributes,
       "mplsTunnelLocalProtectInUse": mplsTunnelLocalProtectInUse,
       "mplsTunnelResourcePointer": mplsTunnelResourcePointer,
       "mplsTunnelPrimaryInstance": mplsTunnelPrimaryInstance,
       "mplsTunnelInstancePriority": mplsTunnelInstancePriority,
       "mplsTunnelHopTableIndex": mplsTunnelHopTableIndex,
       "mplsTunnelPathInUse": mplsTunnelPathInUse,
       "mplsTunnelARHopTableIndex": mplsTunnelARHopTableIndex,
       "mplsTunnelCHopTableIndex": mplsTunnelCHopTableIndex,
       "mplsTunnelIncludeAnyAffinity": mplsTunnelIncludeAnyAffinity,
       "mplsTunnelIncludeAllAffinity": mplsTunnelIncludeAllAffinity,
       "mplsTunnelExcludeAnyAffinity": mplsTunnelExcludeAnyAffinity,
       "mplsTunnelTotalUpTime": mplsTunnelTotalUpTime,
       "mplsTunnelInstanceUpTime": mplsTunnelInstanceUpTime,
       "mplsTunnelPrimaryUpTime": mplsTunnelPrimaryUpTime,
       "mplsTunnelPathChanges": mplsTunnelPathChanges,
       "mplsTunnelLastPathChange": mplsTunnelLastPathChange,
       "mplsTunnelCreationTime": mplsTunnelCreationTime,
       "mplsTunnelStateTransitions": mplsTunnelStateTransitions,
       "mplsTunnelAdminStatus": mplsTunnelAdminStatus,
       "mplsTunnelOperStatus": mplsTunnelOperStatus,
       "mplsTunnelRowStatus": mplsTunnelRowStatus,
       "mplsTunnelStorageType": mplsTunnelStorageType,
       "mplsTunnelHopListIndexNext": mplsTunnelHopListIndexNext,
       "mplsTunnelHopTable": mplsTunnelHopTable,
       "mplsTunnelHopEntry": mplsTunnelHopEntry,
       "mplsTunnelHopListIndex": mplsTunnelHopListIndex,
       "mplsTunnelHopPathOptionIndex": mplsTunnelHopPathOptionIndex,
       "mplsTunnelHopIndex": mplsTunnelHopIndex,
       "mplsTunnelHopAddrType": mplsTunnelHopAddrType,
       "mplsTunnelHopIpAddr": mplsTunnelHopIpAddr,
       "mplsTunnelHopIpPrefixLen": mplsTunnelHopIpPrefixLen,
       "mplsTunnelHopAsNumber": mplsTunnelHopAsNumber,
       "mplsTunnelHopAddrUnnum": mplsTunnelHopAddrUnnum,
       "mplsTunnelHopLspId": mplsTunnelHopLspId,
       "mplsTunnelHopType": mplsTunnelHopType,
       "mplsTunnelHopInclude": mplsTunnelHopInclude,
       "mplsTunnelHopPathOptionName": mplsTunnelHopPathOptionName,
       "mplsTunnelHopEntryPathComp": mplsTunnelHopEntryPathComp,
       "mplsTunnelHopRowStatus": mplsTunnelHopRowStatus,
       "mplsTunnelHopStorageType": mplsTunnelHopStorageType,
       "mplsTunnelResourceIndexNext": mplsTunnelResourceIndexNext,
       "mplsTunnelResourceTable": mplsTunnelResourceTable,
       "mplsTunnelResourceEntry": mplsTunnelResourceEntry,
       "mplsTunnelResourceIndex": mplsTunnelResourceIndex,
       "mplsTunnelResourceMaxRate": mplsTunnelResourceMaxRate,
       "mplsTunnelResourceMeanRate": mplsTunnelResourceMeanRate,
       "mplsTunnelResourceMaxBurstSize": mplsTunnelResourceMaxBurstSize,
       "mplsTunnelResourceMeanBurstSize": mplsTunnelResourceMeanBurstSize,
       "mplsTunnelResourceExBurstSize": mplsTunnelResourceExBurstSize,
       "mplsTunnelResourceFrequency": mplsTunnelResourceFrequency,
       "mplsTunnelResourceWeight": mplsTunnelResourceWeight,
       "mplsTunnelResourceRowStatus": mplsTunnelResourceRowStatus,
       "mplsTunnelResourceStorageType": mplsTunnelResourceStorageType,
       "mplsTunnelARHopTable": mplsTunnelARHopTable,
       "mplsTunnelARHopEntry": mplsTunnelARHopEntry,
       "mplsTunnelARHopListIndex": mplsTunnelARHopListIndex,
       "mplsTunnelARHopIndex": mplsTunnelARHopIndex,
       "mplsTunnelARHopAddrType": mplsTunnelARHopAddrType,
       "mplsTunnelARHopIpAddr": mplsTunnelARHopIpAddr,
       "mplsTunnelARHopAddrUnnum": mplsTunnelARHopAddrUnnum,
       "mplsTunnelARHopLspId": mplsTunnelARHopLspId,
       "mplsTunnelCHopTable": mplsTunnelCHopTable,
       "mplsTunnelCHopEntry": mplsTunnelCHopEntry,
       "mplsTunnelCHopListIndex": mplsTunnelCHopListIndex,
       "mplsTunnelCHopIndex": mplsTunnelCHopIndex,
       "mplsTunnelCHopAddrType": mplsTunnelCHopAddrType,
       "mplsTunnelCHopIpAddr": mplsTunnelCHopIpAddr,
       "mplsTunnelCHopIpPrefixLen": mplsTunnelCHopIpPrefixLen,
       "mplsTunnelCHopAsNumber": mplsTunnelCHopAsNumber,
       "mplsTunnelCHopAddrUnnum": mplsTunnelCHopAddrUnnum,
       "mplsTunnelCHopLspId": mplsTunnelCHopLspId,
       "mplsTunnelCHopType": mplsTunnelCHopType,
       "mplsTunnelPerfTable": mplsTunnelPerfTable,
       "mplsTunnelPerfEntry": mplsTunnelPerfEntry,
       "mplsTunnelPerfPackets": mplsTunnelPerfPackets,
       "mplsTunnelPerfHCPackets": mplsTunnelPerfHCPackets,
       "mplsTunnelPerfErrors": mplsTunnelPerfErrors,
       "mplsTunnelPerfBytes": mplsTunnelPerfBytes,
       "mplsTunnelPerfHCBytes": mplsTunnelPerfHCBytes,
       "mplsTunnelCRLDPResTable": mplsTunnelCRLDPResTable,
       "mplsTunnelCRLDPResEntry": mplsTunnelCRLDPResEntry,
       "mplsTunnelCRLDPResMeanBurstSize": mplsTunnelCRLDPResMeanBurstSize,
       "mplsTunnelCRLDPResExBurstSize": mplsTunnelCRLDPResExBurstSize,
       "mplsTunnelCRLDPResFrequency": mplsTunnelCRLDPResFrequency,
       "mplsTunnelCRLDPResWeight": mplsTunnelCRLDPResWeight,
       "mplsTunnelCRLDPResFlags": mplsTunnelCRLDPResFlags,
       "mplsTunnelCRLDPResRowStatus": mplsTunnelCRLDPResRowStatus,
       "mplsTunnelCRLDPResStorageType": mplsTunnelCRLDPResStorageType,
       "mplsTunnelNotificationEnable": mplsTunnelNotificationEnable,
       "mplsTeConformance": mplsTeConformance,
       "mplsTeGroups": mplsTeGroups,
       "mplsTunnelGroup": mplsTunnelGroup,
       "mplsTunnelManualGroup": mplsTunnelManualGroup,
       "mplsTunnelSignaledGroup": mplsTunnelSignaledGroup,
       "mplsTunnelScalarGroup": mplsTunnelScalarGroup,
       "mplsTunnelIsIntfcGroup": mplsTunnelIsIntfcGroup,
       "mplsTunnelIsNotIntfcGroup": mplsTunnelIsNotIntfcGroup,
       "mplsTunnelCRLDPResOptionalGroup": mplsTunnelCRLDPResOptionalGroup,
       "mplsTeNotificationGroup": mplsTeNotificationGroup,
       "mplsTeCompliances": mplsTeCompliances,
       "mplsTeModuleFullCompliance": mplsTeModuleFullCompliance,
       "mplsTeModuleReadOnlyCompliance": mplsTeModuleReadOnlyCompliance}
)
