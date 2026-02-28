# SNMP MIB module (MPLS-TE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-TE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:35 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddressIPv4,
 InetAddressIPv6) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6")

(MplsBitRate,
 MplsBurstSize,
 MplsLSPID) = mibBuilder.importSymbols(
    "MPLS-LSR-MIB",
    "MplsBitRate",
    "MplsBurstSize",
    "MplsLSPID")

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
 experimental,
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
    "experimental",
    "iso")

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

mplsTeMIB = ModuleIdentity(
    (1, 3, 6, 1, 3, 95)
)
if mibBuilder.loadTexts:
    mplsTeMIB.setRevisions(
        ("2000-11-21 12:00",
         "2000-07-14 12:00",
         "2000-05-26 12:00",
         "2000-03-03 12:00",
         "1999-07-16 12:00")
    )
if mibBuilder.loadTexts:
    mplsTeMIB.setLastUpdated("200011211200Z")
if mibBuilder.loadTexts:
    mplsTeMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    mplsTeMIB.setContactInfo(" Cheenu Srinivasan Postal: Tachion Networks, Inc. Monmouth Park Corporate Center I Building C, 185 Monmouth Park Highway West Long Branch, NJ 07764 Tel: +1-732-542-7750 x1234 Email: cheenu@tachion.com Arun Viswanathan Postal: Force10 Networks, Inc. 1440 McCarthy Blvd Milpitas, CA 95035 Tel: +1-408-571-3516 Email: arun@force10networks.com Thomas D. Nadeau Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01824 Tel: +1-978-244-3051 Email: tnadeau@cisco.com")
if mibBuilder.loadTexts:
    mplsTeMIB.setDescription("This MIB module contains managed object definitions for MPLS Traffic Engineering (TE) as defined in: Extensions to RSVP for LSP Tunnels, Awduche et al, Internet Draft <draft-ietf-mpls- rsvp-lsp-tunnel-07.txt>, August 2000; Constraint- Based LSP Setup using LDP, B. Jamoussi, Internet Draft <draft-ietf-mpls-cr-ldp-04.txt>, July 2000; Requirements for Traffic Engineering Over MPLS, Awduche, D., J. Malcolm, J., Agogbua, J., O'Dell, M., J. McManus, <rfc2702.txt>, September 1999.")


# Types definitions


# TEXTUAL-CONVENTIONS



class MplsTunnelIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "Index into mplsTunnelTable."


class MplsTunnelInstanceIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "Instance index into mplsTunnelTable."


class MplsLsrId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A unique identifier for an MPLS LSR. This MAY represent an IpV4 address."


class MplsPathIndex(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A unique identifier used to identify a specific path used by a tunnel."


class MplsPathIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A unique identifier used to identify a specific path used by a tunnel. If this value is set to 0, it indicates that no path is in use."


# MIB Managed Objects in the order of their OIDs

_MplsTeScalars_ObjectIdentity = ObjectIdentity
mplsTeScalars = _MplsTeScalars_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 1)
)
_MplsTunnelConfigured_Type = Unsigned32
_MplsTunnelConfigured_Object = MibScalar
mplsTunnelConfigured = _MplsTunnelConfigured_Object(
    (1, 3, 6, 1, 3, 95, 1, 1),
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
    (1, 3, 6, 1, 3, 95, 1, 2),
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
    (1, 3, 6, 1, 3, 95, 1, 3),
    _MplsTunnelTEDistProto_Type()
)
mplsTunnelTEDistProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelTEDistProto.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTEDistProto.setDescription("The traffic engineering distribution protocol(s) used by this LSR. Note that an LSR may support more than one distribution protocols simultaneously.")
_MplsTunnelMaxHops_Type = Unsigned32
_MplsTunnelMaxHops_Object = MibScalar
mplsTunnelMaxHops = _MplsTunnelMaxHops_Object(
    (1, 3, 6, 1, 3, 95, 1, 4),
    _MplsTunnelMaxHops_Type()
)
mplsTunnelMaxHops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelMaxHops.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelMaxHops.setDescription("The maximum number of hops that can be specified for a tunnel on this device.")
_MplsTeObjects_ObjectIdentity = ObjectIdentity
mplsTeObjects = _MplsTeObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 2)
)


class _MplsTunnelIndexNext_Type(Integer32):
    """Custom type mplsTunnelIndexNext based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsTunnelIndexNext_Type.__name__ = "Integer32"
_MplsTunnelIndexNext_Object = MibScalar
mplsTunnelIndexNext = _MplsTunnelIndexNext_Object(
    (1, 3, 6, 1, 3, 95, 2, 1),
    _MplsTunnelIndexNext_Type()
)
mplsTunnelIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIndexNext.setDescription("This object contains the next appropriate value to be used for mplsTunnelIndex when creating entries in mplsTunnelTable. If the number of unassigned entries is exhausted, a retrival operation will return a value of 0. This object may also return a value of 0 when the LSR is unable to accept conceptual row creation, for example, if the mplsTunnelTable is implemented as read-only. To obtain the value of mplsTunnelIndex for a new entry, the manager must first issue a management protocol retrieval operation to obtain the current value of this object. The agent should modify the value to reflect the next unassigned index after each retrieval operation. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsTunnelTable_Object = MibTable
mplsTunnelTable = _MplsTunnelTable_Object(
    (1, 3, 6, 1, 3, 95, 2, 2)
)
if mibBuilder.loadTexts:
    mplsTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTable.setDescription("The mplsTunnelTable allows new MPLS tunnels to be created between an LSR and a remote endpoint, and existing tunnels to be reconfigured or removed. Note that only point-to-point tunnel segments are supported, although multi-point-to-point and point- to-multi-point connections are supported by an LSR acting as a cross-connect. Each MPLS tunnel can thus have one out-segment originating at this LSR and/or one in-segment terminating at this LSR.")
_MplsTunnelEntry_Object = MibTableRow
mplsTunnelEntry = _MplsTunnelEntry_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1)
)
mplsTunnelEntry.setIndexNames(
    (0, "MPLS-TE-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    mplsTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelEntry.setReference("1. RFC 2233 - The Interfaces Group MIB using SMIv2, McCloghrie, K., and F. Kastenholtz, Nov. 1997 2. RFC 1700 - Assigned Numbers, Reynolds, J. and J. Postel, Oct. 1994")
if mibBuilder.loadTexts:
    mplsTunnelEntry.setDescription("An entry in this table represents an MPLS tunnel. An entry can be created by a network administrator or by an SNMP agent as instructed by an MPLS signaling protocol. Whenever a new entry is created with mplsTunnelIsIf set to true(1), then a corresponding entry is created in ifTable as well (see RFC 2233). The ifType of this entry is mplsTunnel(150).")
_MplsTunnelIndex_Type = MplsTunnelIndex
_MplsTunnelIndex_Object = MibTableColumn
mplsTunnelIndex = _MplsTunnelIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 1),
    _MplsTunnelIndex_Type()
)
mplsTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIndex.setDescription("Uniquely identifies this row.")
_MplsTunnelInstance_Type = MplsTunnelInstanceIndex
_MplsTunnelInstance_Object = MibTableColumn
mplsTunnelInstance = _MplsTunnelInstance_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 2),
    _MplsTunnelInstance_Type()
)
mplsTunnelInstance.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelInstance.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelInstance.setDescription("Uniquely identifies an instance of a tunnel. It is useful to identify multiple instances of tunnels for the purposes of backup and parallel tunnels.")
_MplsTunnelIngressLSRId_Type = MplsLsrId
_MplsTunnelIngressLSRId_Object = MibTableColumn
mplsTunnelIngressLSRId = _MplsTunnelIngressLSRId_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 3),
    _MplsTunnelIngressLSRId_Type()
)
mplsTunnelIngressLSRId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelIngressLSRId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIngressLSRId.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, Internet Draft <draft-ietf-mpls- rsvp-lsp-tunnel-07.txt>, August 2000., 2. Constraint-Based LSP Setup using LDP, Jamoussi, Internet Draft <draft-ietf-mpls-cr-ldp-04.txt>, July 2000.")
if mibBuilder.loadTexts:
    mplsTunnelIngressLSRId.setDescription("The purpose of this object is to uniquely identity a tunnel within a network. When the MPLS signalling protoocol is rsvp(2) this value should mimic the Extended Tunnel Id field in the Session object. When the MPLS signalling protoocol is crldp(3) this value should mimic the Ingress LSR Router ID field in the LSPID TLV object.")
_MplsTunnelEgressLSRId_Type = MplsLsrId
_MplsTunnelEgressLSRId_Object = MibTableColumn
mplsTunnelEgressLSRId = _MplsTunnelEgressLSRId_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 4),
    _MplsTunnelEgressLSRId_Type()
)
mplsTunnelEgressLSRId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelEgressLSRId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelEgressLSRId.setDescription("Specifies the egress LSR Id.")
_MplsTunnelName_Type = DisplayString
_MplsTunnelName_Object = MibTableColumn
mplsTunnelName = _MplsTunnelName_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 5),
    _MplsTunnelName_Type()
)
mplsTunnelName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelName.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelName.setReference("RFC 2233 - The Interfaces Group MIB using SMIv2, McCloghrie, K., and F. Kastenholtz, Nov. 1997")
if mibBuilder.loadTexts:
    mplsTunnelName.setDescription("The canonical name assigned to the tunnel. This name can be used to refer to the tunnel on the LSRs console port. If mplsTunnelIsIf is set to true then the ifName of the interface corresponding to this tunnel should have a value equal to mplsTunnelName. Also see the description of ifName in RFC 2233.")
_MplsTunnelDescr_Type = DisplayString
_MplsTunnelDescr_Object = MibTableColumn
mplsTunnelDescr = _MplsTunnelDescr_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 6),
    _MplsTunnelDescr_Type()
)
mplsTunnelDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelDescr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelDescr.setDescription("A textual string containing information about the tunnel. If there is no description this object contains a zero length string.")


class _MplsTunnelIsIf_Type(TruthValue):
    """Custom type mplsTunnelIsIf based on TruthValue"""
    defaultValue = 2


_MplsTunnelIsIf_Type.__name__ = "TruthValue"
_MplsTunnelIsIf_Object = MibTableColumn
mplsTunnelIsIf = _MplsTunnelIsIf_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 7),
    _MplsTunnelIsIf_Type()
)
mplsTunnelIsIf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelIsIf.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIsIf.setReference("RFC 2233 - The Interfaces Group MIB using SMIv2, McCloghrie, K., and F. Kastenholtz, Nov. 1997")
if mibBuilder.loadTexts:
    mplsTunnelIsIf.setDescription("Denotes whether or not this tunnel corresponds to an interface represented in the interfaces group table. Note that if this variable is set to true then the ifName of the interface corresponding to this tunnel should have a value equal to mplsTunnelName. Also see the description of ifName in RFC 2233.")
_MplsTunnelIfIndex_Type = InterfaceIndexOrZero
_MplsTunnelIfIndex_Object = MibTableColumn
mplsTunnelIfIndex = _MplsTunnelIfIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 8),
    _MplsTunnelIfIndex_Type()
)
mplsTunnelIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIfIndex.setReference("RFC 2233 - The Interfaces Group MIB using SMIv2, McCloghrie, K., and F. Kastenholtz, Nov. 1997")
if mibBuilder.loadTexts:
    mplsTunnelIfIndex.setDescription("If mplsTunnelIsIf is set to true, then this value contains the LSR-assigned ifIndex which corresponds to an entry in the interfaces table. Otherwise this variable should contain the value of zero indicating that a valid ifIndex was not assigned to this tunnel interface.")
_MplsTunnelXCPointer_Type = RowPointer
_MplsTunnelXCPointer_Object = MibTableColumn
mplsTunnelXCPointer = _MplsTunnelXCPointer_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 9),
    _MplsTunnelXCPointer_Type()
)
mplsTunnelXCPointer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelXCPointer.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelXCPointer.setReference("Srinivasan, C., Viswanathan, A., and T. Nadeau, MPLS Label Switch Router Management Information Base Using SMIv2, Internet Draft <draft-ietf-mpls- lsr-mib-06.txt>, July 2000.")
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
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 10),
    _MplsTunnelSignallingProto_Type()
)
mplsTunnelSignallingProto.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelSignallingProto.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSignallingProto.setDescription("The signaling protocol, if any, which was used to setup this tunnel.")


class _MplsTunnelSetupPrio_Type(Integer32):
    """Custom type mplsTunnelSetupPrio based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_MplsTunnelSetupPrio_Type.__name__ = "Integer32"
_MplsTunnelSetupPrio_Object = MibTableColumn
mplsTunnelSetupPrio = _MplsTunnelSetupPrio_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 11),
    _MplsTunnelSetupPrio_Type()
)
mplsTunnelSetupPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelSetupPrio.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSetupPrio.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, Internet Draft <draft-ietf-mpls- rsvp-lsp-tunnel-07.txt>, August 2000., 2. Constraint-Based LSP Setup using LDP, Jamoussi, Internet Draft <draft-ietf-mpls-cr-ldp-04.txt>, July 2000.")
if mibBuilder.loadTexts:
    mplsTunnelSetupPrio.setDescription("Indicates the setup priority of this tunnel.")


class _MplsTunnelHoldingPrio_Type(Integer32):
    """Custom type mplsTunnelHoldingPrio based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_MplsTunnelHoldingPrio_Type.__name__ = "Integer32"
_MplsTunnelHoldingPrio_Object = MibTableColumn
mplsTunnelHoldingPrio = _MplsTunnelHoldingPrio_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 12),
    _MplsTunnelHoldingPrio_Type()
)
mplsTunnelHoldingPrio.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHoldingPrio.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHoldingPrio.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, Internet Draft <draft-ietf-mpls- rsvp-lsp-tunnel-07.txt>, August 2000., 2. Constraint-Based LSP Setup using LDP, Jamoussi, Internet Draft <draft-ietf-mpls-cr-ldp-04.txt>, July 2000.")
if mibBuilder.loadTexts:
    mplsTunnelHoldingPrio.setDescription("Indicates the holding priority for this tunnel.")


class _MplsTunnelSessionAttributes_Type(Bits):
    """Custom type mplsTunnelSessionAttributes based on Bits"""
    namedValues = NamedValues(
        *(("fastReroute", 0),
          ("mergingPermitted", 1),
          ("isPersistent", 2),
          ("isPinned", 3),
          ("isComputed", 4),
          ("recordRoute", 5))
    )

_MplsTunnelSessionAttributes_Type.__name__ = "Bits"
_MplsTunnelSessionAttributes_Object = MibTableColumn
mplsTunnelSessionAttributes = _MplsTunnelSessionAttributes_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 13),
    _MplsTunnelSessionAttributes_Type()
)
mplsTunnelSessionAttributes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelSessionAttributes.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSessionAttributes.setReference("1. RSVP-TE: Extensions to RSVP for LSP Tunnels, Awduche et al, Internet Draft <draft-ietf-mpls- rsvp-lsp-tunnel-07.txt>, August 2000.")
if mibBuilder.loadTexts:
    mplsTunnelSessionAttributes.setDescription("This bitmask indicates optional session values for this tunnel. The following describes these bitfields: fastRerouteThis flag indicates that the any tunnel hop may choose to reroute this tunnel without tearing it down. This flag permits transit routers to use a local repair mechanism which may result in violation of the explicit routing of this tunnel. When a fault is detected on an adjacent downstream link or node, a transit router can reroute traffic for fast service restoration. mergingPermitted This flag permits transit routers to merge this session with other RSVP sessions for the purpose of reducing resource overhead on downstream transit routers, thereby providing better network scalability. isPersistent Indicates whether this tunnel should be restored automatically after a failure occurs. isPinned This flag indicates whether the loose- routed hops of this tunnel are to be pinned. isComputed This flag indicates whether the tunnel path is computed using a constraint-based routing algorithm based on the mplsTunnelHopTable entries. recordRoute This flag indicates whether or not the signaling protocol should remember the tunnel path after it has been signaled.")


class _MplsTunnelOwner_Type(Integer32):
    """Custom type mplsTunnelOwner based on Integer32"""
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
        *(("admin", 1),
          ("rsvp", 2),
          ("crldp", 3),
          ("policyAgent", 4),
          ("other", 5))
    )


_MplsTunnelOwner_Type.__name__ = "Integer32"
_MplsTunnelOwner_Object = MibTableColumn
mplsTunnelOwner = _MplsTunnelOwner_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 14),
    _MplsTunnelOwner_Type()
)
mplsTunnelOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelOwner.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelOwner.setDescription("Indicates which protocol created and is responsible for managing this tunnel. Values rsvp(2) and crldp(3) should not be used at the head-end of a MPLS tunnel.")
_MplsTunnelLocalProtectInUse_Type = TruthValue
_MplsTunnelLocalProtectInUse_Object = MibTableColumn
mplsTunnelLocalProtectInUse = _MplsTunnelLocalProtectInUse_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 15),
    _MplsTunnelLocalProtectInUse_Type()
)
mplsTunnelLocalProtectInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelLocalProtectInUse.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelLocalProtectInUse.setDescription("Indicates that the local repair mechanism is in use to maintain this tunnel (usually in the face of an outage of the link it was previously routed over).")
_MplsTunnelResourcePointer_Type = RowPointer
_MplsTunnelResourcePointer_Object = MibTableColumn
mplsTunnelResourcePointer = _MplsTunnelResourcePointer_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 16),
    _MplsTunnelResourcePointer_Type()
)
mplsTunnelResourcePointer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourcePointer.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourcePointer.setDescription("This variable represents a pointer to the traffic parameter specification for this tunnel. This value may point at an entry in the mplsTunnelResourceEntry to indicate which mplsTunnelResourceEntry is to be assigned to this segment. This value may optionally point at an externally defined traffic parameter specification table. A value of zeroDotZero indicates best- effort treatment. By having the same value of this object, two or more segments can indicate resource sharing.")


class _MplsTunnelInstancePriority_Type(Unsigned32):
    """Custom type mplsTunnelInstancePriority based on Unsigned32"""
    defaultValue = 0


_MplsTunnelInstancePriority_Type.__name__ = "Unsigned32"
_MplsTunnelInstancePriority_Object = MibTableColumn
mplsTunnelInstancePriority = _MplsTunnelInstancePriority_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 17),
    _MplsTunnelInstancePriority_Type()
)
mplsTunnelInstancePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelInstancePriority.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelInstancePriority.setDescription("This value indicates which priority, in descending order, with 0 indicating the lowest priority, within a group of tunnel instances. A group of tunnel instances is defined as a set of tunnels with the same mplsTunnelIndex in this table, but with a different mplsTunnelInstance. Tunnel group priorities are used to denote the priority at which a particular tunnel instance will supercede another. Instances of tunnels containing the same mplsTunnelInstancePriority will be used for load sharing.")
_MplsTunnelHopTableIndex_Type = MplsPathIndexOrZero
_MplsTunnelHopTableIndex_Object = MibTableColumn
mplsTunnelHopTableIndex = _MplsTunnelHopTableIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 18),
    _MplsTunnelHopTableIndex_Type()
)
mplsTunnelHopTableIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopTableIndex.setDescription("Index into the mplsTunnelHopTable entry that specifies the explicit route hops for this tunnel.")
_MplsTunnelARHopTableIndex_Type = MplsPathIndexOrZero
_MplsTunnelARHopTableIndex_Object = MibTableColumn
mplsTunnelARHopTableIndex = _MplsTunnelARHopTableIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 19),
    _MplsTunnelARHopTableIndex_Type()
)
mplsTunnelARHopTableIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopTableIndex.setDescription("Index into the mplsTunnelARHopTable entry that specifies the actual hops traversed by the tunnel.")
_MplsTunnelCHopTableIndex_Type = MplsPathIndexOrZero
_MplsTunnelCHopTableIndex_Object = MibTableColumn
mplsTunnelCHopTableIndex = _MplsTunnelCHopTableIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 20),
    _MplsTunnelCHopTableIndex_Type()
)
mplsTunnelCHopTableIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopTableIndex.setDescription("Index into the mplsTunnelCHopTable entry that specifies the computed hops traversed by the tunnel.")
_MplsTunnelPrimaryInstance_Type = MplsTunnelInstanceIndex
_MplsTunnelPrimaryInstance_Object = MibTableColumn
mplsTunnelPrimaryInstance = _MplsTunnelPrimaryInstance_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 21),
    _MplsTunnelPrimaryInstance_Type()
)
mplsTunnelPrimaryInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryInstance.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryInstance.setDescription("Specifies the instance index of the primary instance of this tunnel.")
_MplsTunnelPrimaryTimeUp_Type = TimeTicks
_MplsTunnelPrimaryTimeUp_Object = MibTableColumn
mplsTunnelPrimaryTimeUp = _MplsTunnelPrimaryTimeUp_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 22),
    _MplsTunnelPrimaryTimeUp_Type()
)
mplsTunnelPrimaryTimeUp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryTimeUp.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPrimaryTimeUp.setDescription("Specifies the total time the primary instance of this tunnel has been active. The primary instance of this tunnel is defined in mplsTunnelPrimaryInstance.")
_MplsTunnelPathChanges_Type = Counter32
_MplsTunnelPathChanges_Object = MibTableColumn
mplsTunnelPathChanges = _MplsTunnelPathChanges_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 23),
    _MplsTunnelPathChanges_Type()
)
mplsTunnelPathChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPathChanges.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPathChanges.setDescription("Specifies the number of times the paths has changed for this tunnel.")
_MplsTunnelLastPathChange_Type = TimeTicks
_MplsTunnelLastPathChange_Object = MibTableColumn
mplsTunnelLastPathChange = _MplsTunnelLastPathChange_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 24),
    _MplsTunnelLastPathChange_Type()
)
mplsTunnelLastPathChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelLastPathChange.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelLastPathChange.setDescription("Specifies the time since the last path change for this tunnel.")
_MplsTunnelCreationTime_Type = TimeStamp
_MplsTunnelCreationTime_Object = MibTableColumn
mplsTunnelCreationTime = _MplsTunnelCreationTime_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 25),
    _MplsTunnelCreationTime_Type()
)
mplsTunnelCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCreationTime.setDescription("Specifies the value of SysUpTime when the first instance of this tunnel came into existence.")
_MplsTunnelStateTransitions_Type = Counter32
_MplsTunnelStateTransitions_Object = MibTableColumn
mplsTunnelStateTransitions = _MplsTunnelStateTransitions_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 26),
    _MplsTunnelStateTransitions_Type()
)
mplsTunnelStateTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelStateTransitions.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelStateTransitions.setDescription("Specifies the number of times the state of this tunnel instance has changed.")
_MplsTunnelIncludeAnyAffinity_Type = Unsigned32
_MplsTunnelIncludeAnyAffinity_Object = MibTableColumn
mplsTunnelIncludeAnyAffinity = _MplsTunnelIncludeAnyAffinity_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 27),
    _MplsTunnelIncludeAnyAffinity_Type()
)
mplsTunnelIncludeAnyAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAnyAffinity.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAnyAffinity.setReference("RSVP-TE: Extensions to RSVP for LSP Tunnels, draft-ietf-mpls-rsvp-lsp-tunnel-07.txt")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAnyAffinity.setDescription("A link satisfies the include-any constraint if and only if the constraint is zero, or the link and the constraint have a resource class in common.")
_MplsTunnelIncludeAllAffinity_Type = Unsigned32
_MplsTunnelIncludeAllAffinity_Object = MibTableColumn
mplsTunnelIncludeAllAffinity = _MplsTunnelIncludeAllAffinity_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 28),
    _MplsTunnelIncludeAllAffinity_Type()
)
mplsTunnelIncludeAllAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAllAffinity.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAllAffinity.setReference("RSVP-TE: Extensions to RSVP for LSP Tunnels, draft-ietf-mpls-rsvp-lsp-tunnel-07.txt")
if mibBuilder.loadTexts:
    mplsTunnelIncludeAllAffinity.setDescription("A link satisfies the include-all constraint if and only if the link contains all of the adminstrative groups specified in the constraint.")
_MplsTunnelExcludeAllAffinity_Type = Unsigned32
_MplsTunnelExcludeAllAffinity_Object = MibTableColumn
mplsTunnelExcludeAllAffinity = _MplsTunnelExcludeAllAffinity_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 29),
    _MplsTunnelExcludeAllAffinity_Type()
)
mplsTunnelExcludeAllAffinity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelExcludeAllAffinity.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelExcludeAllAffinity.setReference("RSVP-TE: Extensions to RSVP for LSP Tunnels, draft-ietf-mpls-rsvp-lsp-tunnel-07.txt")
if mibBuilder.loadTexts:
    mplsTunnelExcludeAllAffinity.setDescription("A link satisfies the exclude-all constraint if and only if the link contains none of the adminstrative groups specifie in the constraint.")
_MplsTunnelPathInUse_Type = MplsPathIndexOrZero
_MplsTunnelPathInUse_Object = MibTableColumn
mplsTunnelPathInUse = _MplsTunnelPathInUse_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 30),
    _MplsTunnelPathInUse_Type()
)
mplsTunnelPathInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelPathInUse.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPathInUse.setDescription("This value denotes the configured path that was chosen for this tunnel. This value reflects the secondary index into the TunnelHopTable. This path may not exactly match the one in the ARHopTable due to the fact that some CSPF modification may have taken place. See the ARHopTable for the actual path being taken by the tunnel. A value of zero denotes that no path is currently in use or available.")


class _MplsTunnelRole_Type(Integer32):
    """Custom type mplsTunnelRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("head", 1),
          ("transit", 2),
          ("tail", 3))
    )


_MplsTunnelRole_Type.__name__ = "Integer32"
_MplsTunnelRole_Object = MibTableColumn
mplsTunnelRole = _MplsTunnelRole_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 31),
    _MplsTunnelRole_Type()
)
mplsTunnelRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelRole.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelRole.setDescription("This value signifies the role that this tunnel entry/instance represents. This value MUST be set to head(1) at the originating point of the tunnel. This value MUST be set to transit(2) at transit points along the tunnel, if transit points are supported. This value MUST be set to tail(3) at the terminating point of the tunnel if tunnel tails are supported.")
_MplsTunnelTotalUpTime_Type = TimeTicks
_MplsTunnelTotalUpTime_Object = MibTableColumn
mplsTunnelTotalUpTime = _MplsTunnelTotalUpTime_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 32),
    _MplsTunnelTotalUpTime_Type()
)
mplsTunnelTotalUpTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelTotalUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTotalUpTime.setDescription("This value represents the aggregate up time for all instances of this tunnel, if available. If this value is unavailable, it MUST return a value of 0.")
_MplsTunnelInstanceUpTime_Type = TimeTicks
_MplsTunnelInstanceUpTime_Object = MibTableColumn
mplsTunnelInstanceUpTime = _MplsTunnelInstanceUpTime_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 33),
    _MplsTunnelInstanceUpTime_Type()
)
mplsTunnelInstanceUpTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelInstanceUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelInstanceUpTime.setDescription("This value identifies the total time that this tunnel instance's operStatus has been Up(1).")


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
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 34),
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
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 35),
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
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 36),
    _MplsTunnelRowStatus_Type()
)
mplsTunnelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table.")
_MplsTunnelStorageType_Type = StorageType
_MplsTunnelStorageType_Object = MibTableColumn
mplsTunnelStorageType = _MplsTunnelStorageType_Object(
    (1, 3, 6, 1, 3, 95, 2, 2, 1, 37),
    _MplsTunnelStorageType_Type()
)
mplsTunnelStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelStorageType.setDescription("This variable indicates the storage type for this object.")


class _MplsTunnelHopListIndexNext_Type(Unsigned32):
    """Custom type mplsTunnelHopListIndexNext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsTunnelHopListIndexNext_Type.__name__ = "Unsigned32"
_MplsTunnelHopListIndexNext_Object = MibScalar
mplsTunnelHopListIndexNext = _MplsTunnelHopListIndexNext_Object(
    (1, 3, 6, 1, 3, 95, 2, 3),
    _MplsTunnelHopListIndexNext_Type()
)
mplsTunnelHopListIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndexNext.setDescription("This object contains an appropriate value to be used for mplsTunnelHopListIndex when creating entries in the mplsTunnelHopTable. If the number of unassigned entries is exhausted, a retrival operation will return a value of 0. This object may also return a value of 0 when the LSR is unable to accept conceptual row creation, for example, if the mplsTunnelHopTable is implemented as read-only. To obtain the value of mplsTunnelHopListIndex for a new entry in the mplsTunnelHopTable, the manager issues a management protocol retrieval operation to obtain the current value of mplsTunnelHopIndex. After each retrieval operation, the agent should modify the value to reflect the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsTunnelHopTable_Object = MibTable
mplsTunnelHopTable = _MplsTunnelHopTable_Object(
    (1, 3, 6, 1, 3, 95, 2, 4)
)
if mibBuilder.loadTexts:
    mplsTunnelHopTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopTable.setDescription("The mplsTunnelHopTable is used to indicate the hops, strict or loose, for an MPLS tunnel defined in mplsTunnelTable, when it is established via signaling, for the outgoing direction of the tunnel. Each row in this table is indexed by mplsTunnelHopListIndex. Each row also has a secondary index mplsTunnelHopIndex corresponding to the next hop that this row corresponds to. The first row in the table is the first hop after the origination point of the tunnel. In case we want to specify a particular interface on the originating LSR of an outgoing tunnel by which we want packets to exit the LSR, we specify this as the first hop for this tunnel in mplsTunnelHopTable.")
_MplsTunnelHopEntry_Object = MibTableRow
mplsTunnelHopEntry = _MplsTunnelHopEntry_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1)
)
mplsTunnelHopEntry.setIndexNames(
    (0, "MPLS-TE-MIB", "mplsTunnelHopListIndex"),
    (0, "MPLS-TE-MIB", "mplsPathOptionIndex"),
    (0, "MPLS-TE-MIB", "mplsTunnelHopIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopEntry.setDescription("An entry in this table represents a tunnel hop. An entry is created by a network administrator for signaled ERLSP set up by an MPLS signaling protocol.")
_MplsTunnelHopListIndex_Type = MplsPathIndex
_MplsTunnelHopListIndex_Object = MibTableColumn
mplsTunnelHopListIndex = _MplsTunnelHopListIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 1),
    _MplsTunnelHopListIndex_Type()
)
mplsTunnelHopListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopListIndex.setDescription("Primary index into this table identifying a particular explicit route object.")
_MplsPathOptionIndex_Type = MplsPathIndex
_MplsPathOptionIndex_Object = MibTableColumn
mplsPathOptionIndex = _MplsPathOptionIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 2),
    _MplsPathOptionIndex_Type()
)
mplsPathOptionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsPathOptionIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsPathOptionIndex.setDescription("Secondary index into this table identifying a particular group of hops representing a particular configured path. This is otherwise known as a path option.")
_MplsTunnelHopIndex_Type = MplsPathIndex
_MplsTunnelHopIndex_Object = MibTableColumn
mplsTunnelHopIndex = _MplsTunnelHopIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 3),
    _MplsTunnelHopIndex_Type()
)
mplsTunnelHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIndex.setDescription("Secondary index into this table identifying a particular hop.")


class _MplsTunnelHopAddrType_Type(Integer32):
    """Custom type mplsTunnelHopAddrType based on Integer32"""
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
        *(("ipV4", 1),
          ("ipV6", 2),
          ("asNumber", 3),
          ("lspid", 4))
    )


_MplsTunnelHopAddrType_Type.__name__ = "Integer32"
_MplsTunnelHopAddrType_Object = MibTableColumn
mplsTunnelHopAddrType = _MplsTunnelHopAddrType_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 4),
    _MplsTunnelHopAddrType_Type()
)
mplsTunnelHopAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopAddrType.setDescription("Denotes the address type of this tunnel hop.")
_MplsTunnelHopIpv4Addr_Type = InetAddressIPv4
_MplsTunnelHopIpv4Addr_Object = MibTableColumn
mplsTunnelHopIpv4Addr = _MplsTunnelHopIpv4Addr_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 5),
    _MplsTunnelHopIpv4Addr_Type()
)
mplsTunnelHopIpv4Addr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv4Addr.setDescription("If mplsTunnelHopAddrType is set to ipV4(1), then this value will contain the IPv4 address of this hop. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelHopIpv4PrefixLen_Type(Unsigned32):
    """Custom type mplsTunnelHopIpv4PrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_MplsTunnelHopIpv4PrefixLen_Type.__name__ = "Unsigned32"
_MplsTunnelHopIpv4PrefixLen_Object = MibTableColumn
mplsTunnelHopIpv4PrefixLen = _MplsTunnelHopIpv4PrefixLen_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 6),
    _MplsTunnelHopIpv4PrefixLen_Type()
)
mplsTunnelHopIpv4PrefixLen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv4PrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv4PrefixLen.setDescription("If mplsTunnelHopAddrType is ipV4(1), then the prefix length for this hop's IPv4 address is contained herein. This object is otherwise insignificant and should contain a value of 0.")
_MplsTunnelHopIpv6Addr_Type = InetAddressIPv6
_MplsTunnelHopIpv6Addr_Object = MibTableColumn
mplsTunnelHopIpv6Addr = _MplsTunnelHopIpv6Addr_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 7),
    _MplsTunnelHopIpv6Addr_Type()
)
mplsTunnelHopIpv6Addr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv6Addr.setDescription("If the mplsTunnelHopAddrType is set to ipV6(2), then this variable contains the IPv6 address of this hop. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelHopIpv6PrefixLen_Type(Unsigned32):
    """Custom type mplsTunnelHopIpv6PrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_MplsTunnelHopIpv6PrefixLen_Type.__name__ = "Unsigned32"
_MplsTunnelHopIpv6PrefixLen_Object = MibTableColumn
mplsTunnelHopIpv6PrefixLen = _MplsTunnelHopIpv6PrefixLen_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 8),
    _MplsTunnelHopIpv6PrefixLen_Type()
)
mplsTunnelHopIpv6PrefixLen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv6PrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopIpv6PrefixLen.setDescription("If mplsTunnelHopAddrType is set to ipV6(2), this value will contain the prefix length for this hop's IPv6 address. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelHopAsNumber_Type(Unsigned32):
    """Custom type mplsTunnelHopAsNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsTunnelHopAsNumber_Type.__name__ = "Unsigned32"
_MplsTunnelHopAsNumber_Object = MibTableColumn
mplsTunnelHopAsNumber = _MplsTunnelHopAsNumber_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 9),
    _MplsTunnelHopAsNumber_Type()
)
mplsTunnelHopAsNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopAsNumber.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopAsNumber.setDescription("If mplsTunnelHopAddrType is set to asNumber(3), then this value will contain the AS number of this hop. This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")
_MplsTunnelHopLspId_Type = MplsLSPID
_MplsTunnelHopLspId_Object = MibTableColumn
mplsTunnelHopLspId = _MplsTunnelHopLspId_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 10),
    _MplsTunnelHopLspId_Type()
)
mplsTunnelHopLspId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopLspId.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopLspId.setDescription("If mplsTunnelHopAddrType is set to lspid(4), then this value will contain the LSPID of a tunnel of this hop. The present tunnel being configured is tunneled through this hop (using label stacking). This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")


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
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 11),
    _MplsTunnelHopType_Type()
)
mplsTunnelHopType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopType.setDescription("Denotes whether this tunnel hop is routed in a strict or loose fashion.")
_MplsTunnelHopRowStatus_Type = RowStatus
_MplsTunnelHopRowStatus_Object = MibTableColumn
mplsTunnelHopRowStatus = _MplsTunnelHopRowStatus_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 12),
    _MplsTunnelHopRowStatus_Type()
)
mplsTunnelHopRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table.")
_MplsTunnelHopStorageType_Type = StorageType
_MplsTunnelHopStorageType_Object = MibTableColumn
mplsTunnelHopStorageType = _MplsTunnelHopStorageType_Object(
    (1, 3, 6, 1, 3, 95, 2, 4, 1, 13),
    _MplsTunnelHopStorageType_Type()
)
mplsTunnelHopStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelHopStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelHopStorageType.setDescription("This variable indicates the storage type for this object.")


class _MplsTunnelResourceIndexNext_Type(Unsigned32):
    """Custom type mplsTunnelResourceIndexNext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_MplsTunnelResourceIndexNext_Type.__name__ = "Unsigned32"
_MplsTunnelResourceIndexNext_Object = MibScalar
mplsTunnelResourceIndexNext = _MplsTunnelResourceIndexNext_Object(
    (1, 3, 6, 1, 3, 95, 2, 5),
    _MplsTunnelResourceIndexNext_Type()
)
mplsTunnelResourceIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelResourceIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceIndexNext.setDescription("This object contains the next appropriate value to be used for mplsTunnelResourceIndex when creating entries in the mplsTunnelResourceTable. If the number of unassigned entries is exhausted, a retrival operation will return a value of 0. This object may also return a value of 0 when the LSR is unable to accept conceptual row creation, for example, if the mplsTunnelTable is implemented as read-only. To obtain the mplsTunnelResourceIndex value for a new entry, the manager must first issue a management protocol retrieval operation to obtain the current value of this object. The agent should modify the value to reflect the next unassigned index after each retrieval operation. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_MplsTunnelResourceTable_Object = MibTable
mplsTunnelResourceTable = _MplsTunnelResourceTable_Object(
    (1, 3, 6, 1, 3, 95, 2, 6)
)
if mibBuilder.loadTexts:
    mplsTunnelResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceTable.setDescription("The mplsTunnelResourceTable allows a manager to specify which resources are desired for an MPLS tunnel. This table also allows several tunnels to point to a single entry in this table, implying that these tunnels should share resources.")
_MplsTunnelResourceEntry_Object = MibTableRow
mplsTunnelResourceEntry = _MplsTunnelResourceEntry_Object(
    (1, 3, 6, 1, 3, 95, 2, 6, 1)
)
mplsTunnelResourceEntry.setIndexNames(
    (0, "MPLS-TE-MIB", "mplsTunnelResourceIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceEntry.setDescription("An entry in this table represents a set of resources for an MPLS tunnel. An entry can be created by a network administrator or by an SNMP agent as instructed by any MPLS signaling protocol.")


class _MplsTunnelResourceIndex_Type(Unsigned32):
    """Custom type mplsTunnelResourceIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTunnelResourceIndex_Type.__name__ = "Unsigned32"
_MplsTunnelResourceIndex_Object = MibTableColumn
mplsTunnelResourceIndex = _MplsTunnelResourceIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 6, 1, 1),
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
    (1, 3, 6, 1, 3, 95, 2, 6, 1, 2),
    _MplsTunnelResourceMaxRate_Type()
)
mplsTunnelResourceMaxRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setReference("Srinivasan, C., Viswanathan, A., and T. Nadeau, MPLS Label Switch Router Management Information Base Using SMIv2, Internet Draft <draft-ietf-mpls- lsr-mib-06.txt>, July 2000.")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxRate.setDescription("The maximum rate in bits/second. Note that setting mplsTunnelResourceMaxRate, mplsTunnelResourceMeanRate, and mplsTunnelResourceMaxBurstSize to 0 indicates best- effort treatment. This object is copied to an instance of mplsTrafficParamMaxRate in mplsTrafficParamTable the OID of which is copied into the corresponding mplsInSegmentTrafficParamPtr.")
_MplsTunnelResourceMeanRate_Type = MplsBitRate
_MplsTunnelResourceMeanRate_Object = MibTableColumn
mplsTunnelResourceMeanRate = _MplsTunnelResourceMeanRate_Object(
    (1, 3, 6, 1, 3, 95, 2, 6, 1, 3),
    _MplsTunnelResourceMeanRate_Type()
)
mplsTunnelResourceMeanRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setReference("Srinivasan, C., Viswanathan, A., and T. Nadeau, MPLS Label Switch Router Management Information Base Using SMIv2, Internet Draft <draft-ietf-mpls- lsr-mib-06.txt>, July 2000.")
if mibBuilder.loadTexts:
    mplsTunnelResourceMeanRate.setDescription("This object is copied into an instance of mplsTrafficParamMeanRate in the mplsTrafficParamTable. The OID of this table entry is then copied into the corresponding mplsInSegmentTrafficParamPtr. When resource allocation is performed as requested by this TSpec object, it is copied into an entry in mplsTrafficParamTable [LSRMIB]: mplsTunnelInMeanRate to mplsTrafficParamMeanRate. The OID of this entry is copied to mplsInSegmentTrafficParamPtr of the corresponding in-segment entry.")
_MplsTunnelResourceMaxBurstSize_Type = MplsBurstSize
_MplsTunnelResourceMaxBurstSize_Object = MibTableColumn
mplsTunnelResourceMaxBurstSize = _MplsTunnelResourceMaxBurstSize_Object(
    (1, 3, 6, 1, 3, 95, 2, 6, 1, 4),
    _MplsTunnelResourceMaxBurstSize_Type()
)
mplsTunnelResourceMaxBurstSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setUnits("bytes")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setReference("Srinivasan, C., Viswanathan, A., and T. Nadeau, MPLS Label Switch Router Management Information Base Using SMIv2, Internet Draft <draft-ietf-mpls- lsr-mib-06.txt>, July 2000.")
if mibBuilder.loadTexts:
    mplsTunnelResourceMaxBurstSize.setDescription("The maximum burst size in bytes. This object is copied to mplsInSegmentMaxBurstSize of the corresponding in-segment. When resource allocation is performed as requested by this TSpec object, it is copied into an entry in mplsTrafficParamTable [LSRMIB]: mplsTunnelInMaxBurstSize to mplsTrafficParamMaxBurstSize. The OID of this entry is copied to mplsInSegmentTrafficParamPtr of the corresponding in-segment entry.")
_MplsTunnelResourceRowStatus_Type = RowStatus
_MplsTunnelResourceRowStatus_Object = MibTableColumn
mplsTunnelResourceRowStatus = _MplsTunnelResourceRowStatus_Object(
    (1, 3, 6, 1, 3, 95, 2, 6, 1, 5),
    _MplsTunnelResourceRowStatus_Type()
)
mplsTunnelResourceRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table.")
_MplsTunnelResourceStorageType_Type = StorageType
_MplsTunnelResourceStorageType_Object = MibTableColumn
mplsTunnelResourceStorageType = _MplsTunnelResourceStorageType_Object(
    (1, 3, 6, 1, 3, 95, 2, 6, 1, 6),
    _MplsTunnelResourceStorageType_Type()
)
mplsTunnelResourceStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsTunnelResourceStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelResourceStorageType.setDescription("This variable indicates the storage type for this object.")
_MplsTunnelARHopTable_Object = MibTable
mplsTunnelARHopTable = _MplsTunnelARHopTable_Object(
    (1, 3, 6, 1, 3, 95, 2, 7)
)
if mibBuilder.loadTexts:
    mplsTunnelARHopTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopTable.setDescription("The mplsTunnelARHopTable is used to indicate the hops, strict or loose, for an MPLS tunnel defined in mplsTunnelTable, as reported by the MPLS signaling protocol, for the outgoing direction of the tunnel. Each row in this table is indexed by mplsTunnelARHopListIndex. Each row also has a secondary index mplsTunnelARHopIndex, corresponding to the next hop that this row corresponds to. The first row in the table is the first hop after the origination point of the tunnel. In case we want to specify a particular interface on the originating LSR of an outgoing tunnel by which we want packets to exit the LSR, we specify this as the first hop for this tunnel in mplsTunnelARHopTable. Please note that since the information necessary to build entries within this table are not provided by some MPLS signaling protocols, implementation of this table is optional. Furthermore, since the information in this table is actually provided by the MPLS signaling protocol after the path has been set-up, the entries in this table are provided only for observation, and hence, all variables in this table are accessible exclusively as read-only.")
_MplsTunnelARHopEntry_Object = MibTableRow
mplsTunnelARHopEntry = _MplsTunnelARHopEntry_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1)
)
mplsTunnelARHopEntry.setIndexNames(
    (0, "MPLS-TE-MIB", "mplsTunnelARHopListIndex"),
    (0, "MPLS-TE-MIB", "mplsTunnelARHopIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelARHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopEntry.setDescription("An entry in this table represents a tunnel hop. An entry is created by a network administrator for signaled ERLSP set up by an MPLS signaling protocol.")


class _MplsTunnelARHopListIndex_Type(Unsigned32):
    """Custom type mplsTunnelARHopListIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTunnelARHopListIndex_Type.__name__ = "Unsigned32"
_MplsTunnelARHopListIndex_Object = MibTableColumn
mplsTunnelARHopListIndex = _MplsTunnelARHopListIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 1),
    _MplsTunnelARHopListIndex_Type()
)
mplsTunnelARHopListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelARHopListIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopListIndex.setDescription("Primary index into this table identifying a particular recorded hop list.")


class _MplsTunnelARHopIndex_Type(Unsigned32):
    """Custom type mplsTunnelARHopIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTunnelARHopIndex_Type.__name__ = "Unsigned32"
_MplsTunnelARHopIndex_Object = MibTableColumn
mplsTunnelARHopIndex = _MplsTunnelARHopIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 2),
    _MplsTunnelARHopIndex_Type()
)
mplsTunnelARHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelARHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIndex.setDescription("Secondary index into this table identifying the particular hop.")


class _MplsTunnelARHopAddrType_Type(Integer32):
    """Custom type mplsTunnelARHopAddrType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ipV4", 1),
          ("ipV6", 2),
          ("asNumber", 3))
    )


_MplsTunnelARHopAddrType_Type.__name__ = "Integer32"
_MplsTunnelARHopAddrType_Object = MibTableColumn
mplsTunnelARHopAddrType = _MplsTunnelARHopAddrType_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 3),
    _MplsTunnelARHopAddrType_Type()
)
mplsTunnelARHopAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopAddrType.setDescription("Denotes the address type of this tunnel hop.")
_MplsTunnelARHopIpv4Addr_Type = InetAddressIPv4
_MplsTunnelARHopIpv4Addr_Object = MibTableColumn
mplsTunnelARHopIpv4Addr = _MplsTunnelARHopIpv4Addr_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 4),
    _MplsTunnelARHopIpv4Addr_Type()
)
mplsTunnelARHopIpv4Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv4Addr.setDescription("If mplsTunnelARHopAddrType is set to ipV4(1), then this value will contain the IPv4 address of this hop. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelARHopIpv4PrefixLen_Type(Unsigned32):
    """Custom type mplsTunnelARHopIpv4PrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_MplsTunnelARHopIpv4PrefixLen_Type.__name__ = "Unsigned32"
_MplsTunnelARHopIpv4PrefixLen_Object = MibTableColumn
mplsTunnelARHopIpv4PrefixLen = _MplsTunnelARHopIpv4PrefixLen_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 5),
    _MplsTunnelARHopIpv4PrefixLen_Type()
)
mplsTunnelARHopIpv4PrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv4PrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv4PrefixLen.setDescription("If mplsTunnelARHopAddrType is ipV4(1), then the prefix length for this hop's IPv4 address is contained herein. This object is otherwise insignificant and should contain a value of 0.")
_MplsTunnelARHopIpv6Addr_Type = InetAddressIPv6
_MplsTunnelARHopIpv6Addr_Object = MibTableColumn
mplsTunnelARHopIpv6Addr = _MplsTunnelARHopIpv6Addr_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 6),
    _MplsTunnelARHopIpv6Addr_Type()
)
mplsTunnelARHopIpv6Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv6Addr.setDescription("If the mplsTunnelARHopAddrType is set to ipV6(2), then this variable contains the IPv6 address of this hop. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelARHopIpv6PrefixLen_Type(Unsigned32):
    """Custom type mplsTunnelARHopIpv6PrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_MplsTunnelARHopIpv6PrefixLen_Type.__name__ = "Unsigned32"
_MplsTunnelARHopIpv6PrefixLen_Object = MibTableColumn
mplsTunnelARHopIpv6PrefixLen = _MplsTunnelARHopIpv6PrefixLen_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 7),
    _MplsTunnelARHopIpv6PrefixLen_Type()
)
mplsTunnelARHopIpv6PrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv6PrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopIpv6PrefixLen.setDescription("If mplsTunnelARHopAddrType is set to ipV6(2), this value will contain the prefix length for this hop's IPv6 address. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelARHopAsNumber_Type(Unsigned32):
    """Custom type mplsTunnelARHopAsNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsTunnelARHopAsNumber_Type.__name__ = "Unsigned32"
_MplsTunnelARHopAsNumber_Object = MibTableColumn
mplsTunnelARHopAsNumber = _MplsTunnelARHopAsNumber_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 8),
    _MplsTunnelARHopAsNumber_Type()
)
mplsTunnelARHopAsNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopAsNumber.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopAsNumber.setDescription("If mplsTunnelARHopAddrType is set to asNumber(3), then this value will contain the AS number of this hop. This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")


class _MplsTunnelARHopType_Type(Integer32):
    """Custom type mplsTunnelARHopType based on Integer32"""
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


_MplsTunnelARHopType_Type.__name__ = "Integer32"
_MplsTunnelARHopType_Object = MibTableColumn
mplsTunnelARHopType = _MplsTunnelARHopType_Object(
    (1, 3, 6, 1, 3, 95, 2, 7, 1, 9),
    _MplsTunnelARHopType_Type()
)
mplsTunnelARHopType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelARHopType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelARHopType.setDescription("Denotes whether this is tunnel hop is routed in a strict or loose fashion.")
_MplsTunnelCHopTable_Object = MibTable
mplsTunnelCHopTable = _MplsTunnelCHopTable_Object(
    (1, 3, 6, 1, 3, 95, 2, 8)
)
if mibBuilder.loadTexts:
    mplsTunnelCHopTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopTable.setDescription("The mplsTunnelCHopTable is used to indicate the hops, strict or loose, for an MPLS tunnel defined in mplsTunnelTable, as computed by a constraint- based routing protocol, based on the mplsTunnelHopTable for the outgoing direction of the tunnel. Each row in this table is indexed by mplsTunnelCHopListIndex. Each row also has a secondary index mplsTunnelCHopIndex, corresponding to the next hop that this row corresponds to. The first row in the table is the first hop after the origination point of the tunnel. In case we want to specify a particular interface on the originating LSR of an outgoing tunnel by which we want packets to exit the LSR, we specify this as the first hop for this tunnel in mplsTunnelCHopTable. Please note that since the information necessary to build entries within this table may not be supported by some LSRs, implementation of this table is optional. Furthermore, since the information in this table is actually provided by routing protocol after the path has been computed, the entries in this table are provided only for observation, and hence, all variables in this table are accessible exclusively as read-only.")
_MplsTunnelCHopEntry_Object = MibTableRow
mplsTunnelCHopEntry = _MplsTunnelCHopEntry_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1)
)
mplsTunnelCHopEntry.setIndexNames(
    (0, "MPLS-TE-MIB", "mplsTunnelCHopListIndex"),
    (0, "MPLS-TE-MIB", "mplsTunnelCHopIndex"),
)
if mibBuilder.loadTexts:
    mplsTunnelCHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopEntry.setDescription("An entry in this table represents a tunnel hop. An entry in this table is created by a constraint- based routing protocol based on the hops specified in the corresponding mplsTunnelHopTable.")


class _MplsTunnelCHopListIndex_Type(Unsigned32):
    """Custom type mplsTunnelCHopListIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTunnelCHopListIndex_Type.__name__ = "Unsigned32"
_MplsTunnelCHopListIndex_Object = MibTableColumn
mplsTunnelCHopListIndex = _MplsTunnelCHopListIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 1),
    _MplsTunnelCHopListIndex_Type()
)
mplsTunnelCHopListIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelCHopListIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopListIndex.setDescription("Primary index into this table identifying a particular computed hop list.")


class _MplsTunnelCHopIndex_Type(Unsigned32):
    """Custom type mplsTunnelCHopIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_MplsTunnelCHopIndex_Type.__name__ = "Unsigned32"
_MplsTunnelCHopIndex_Object = MibTableColumn
mplsTunnelCHopIndex = _MplsTunnelCHopIndex_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 2),
    _MplsTunnelCHopIndex_Type()
)
mplsTunnelCHopIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsTunnelCHopIndex.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIndex.setDescription("Secondary index into this table identifying the particular hop.")


class _MplsTunnelCHopAddrType_Type(Integer32):
    """Custom type mplsTunnelCHopAddrType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ipV4", 1),
          ("ipV6", 2),
          ("asNumber", 3))
    )


_MplsTunnelCHopAddrType_Type.__name__ = "Integer32"
_MplsTunnelCHopAddrType_Object = MibTableColumn
mplsTunnelCHopAddrType = _MplsTunnelCHopAddrType_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 3),
    _MplsTunnelCHopAddrType_Type()
)
mplsTunnelCHopAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopAddrType.setDescription("Denotes the address type of this tunnel hop.")
_MplsTunnelCHopIpv4Addr_Type = InetAddressIPv4
_MplsTunnelCHopIpv4Addr_Object = MibTableColumn
mplsTunnelCHopIpv4Addr = _MplsTunnelCHopIpv4Addr_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 4),
    _MplsTunnelCHopIpv4Addr_Type()
)
mplsTunnelCHopIpv4Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv4Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv4Addr.setDescription("If mplsTunnelCHopAddrType is set to ipV4(1), then this value will contain the IPv4 address of this hop. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelCHopIpv4PrefixLen_Type(Unsigned32):
    """Custom type mplsTunnelCHopIpv4PrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_MplsTunnelCHopIpv4PrefixLen_Type.__name__ = "Unsigned32"
_MplsTunnelCHopIpv4PrefixLen_Object = MibTableColumn
mplsTunnelCHopIpv4PrefixLen = _MplsTunnelCHopIpv4PrefixLen_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 5),
    _MplsTunnelCHopIpv4PrefixLen_Type()
)
mplsTunnelCHopIpv4PrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv4PrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv4PrefixLen.setDescription("If mplsTunnelCHopAddrType is ipV4(1), then the prefix length for this hop's IPv4 address is contained herein. This object is otherwise insignificant and should contain a value of 0.")
_MplsTunnelCHopIpv6Addr_Type = InetAddressIPv6
_MplsTunnelCHopIpv6Addr_Object = MibTableColumn
mplsTunnelCHopIpv6Addr = _MplsTunnelCHopIpv6Addr_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 6),
    _MplsTunnelCHopIpv6Addr_Type()
)
mplsTunnelCHopIpv6Addr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv6Addr.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv6Addr.setDescription("If the mplsTunnelCHopAddrType is set to ipV6(2), then this variable contains the IPv6 address of this hop. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelCHopIpv6PrefixLen_Type(Unsigned32):
    """Custom type mplsTunnelCHopIpv6PrefixLen based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_MplsTunnelCHopIpv6PrefixLen_Type.__name__ = "Unsigned32"
_MplsTunnelCHopIpv6PrefixLen_Object = MibTableColumn
mplsTunnelCHopIpv6PrefixLen = _MplsTunnelCHopIpv6PrefixLen_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 7),
    _MplsTunnelCHopIpv6PrefixLen_Type()
)
mplsTunnelCHopIpv6PrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv6PrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopIpv6PrefixLen.setDescription("If mplsTunnelCHopAddrType is set to ipV6(2), this value will contain the prefix length for this hop's IPv6 address. This object is otherwise insignificant and should contain a value of 0.")


class _MplsTunnelCHopAsNumber_Type(Unsigned32):
    """Custom type mplsTunnelCHopAsNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MplsTunnelCHopAsNumber_Type.__name__ = "Unsigned32"
_MplsTunnelCHopAsNumber_Object = MibTableColumn
mplsTunnelCHopAsNumber = _MplsTunnelCHopAsNumber_Object(
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 8),
    _MplsTunnelCHopAsNumber_Type()
)
mplsTunnelCHopAsNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopAsNumber.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopAsNumber.setDescription("If mplsTunnelCHopAddrType is set to asNumber(3), then this value will contain the AS number of this hop. This object is otherwise insignificant and should contain a value of 0 to indicate this fact.")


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
    (1, 3, 6, 1, 3, 95, 2, 8, 1, 9),
    _MplsTunnelCHopType_Type()
)
mplsTunnelCHopType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelCHopType.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelCHopType.setDescription("Denotes whether this is tunnel hop is routed in a strict or loose fashion.")
_MplsTunnelPerfTable_Object = MibTable
mplsTunnelPerfTable = _MplsTunnelPerfTable_Object(
    (1, 3, 6, 1, 3, 95, 2, 9)
)
if mibBuilder.loadTexts:
    mplsTunnelPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfTable.setDescription("This table provides per-tunnel MPLS performance information.")
_MplsTunnelPerfEntry_Object = MibTableRow
mplsTunnelPerfEntry = _MplsTunnelPerfEntry_Object(
    (1, 3, 6, 1, 3, 95, 2, 9, 1)
)
if mibBuilder.loadTexts:
    mplsTunnelPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfEntry.setDescription("An entry in this table is created by the LSR for every tunnel. Its is an extension to mplsTunnelEntry.")
_MplsTunnelPerfPackets_Type = Counter32
_MplsTunnelPerfPackets_Object = MibTableColumn
mplsTunnelPerfPackets = _MplsTunnelPerfPackets_Object(
    (1, 3, 6, 1, 3, 95, 2, 9, 1, 1),
    _MplsTunnelPerfPackets_Type()
)
mplsTunnelPerfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfPackets.setDescription("Number of packets forwarded by the tunnel.")
_MplsTunnelPerfHCPackets_Type = Counter64
_MplsTunnelPerfHCPackets_Object = MibTableColumn
mplsTunnelPerfHCPackets = _MplsTunnelPerfHCPackets_Object(
    (1, 3, 6, 1, 3, 95, 2, 9, 1, 2),
    _MplsTunnelPerfHCPackets_Type()
)
mplsTunnelPerfHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCPackets.setDescription("High capacity counter for number of packets forwarded by the tunnel.")
_MplsTunnelPerfErrors_Type = Counter32
_MplsTunnelPerfErrors_Object = MibTableColumn
mplsTunnelPerfErrors = _MplsTunnelPerfErrors_Object(
    (1, 3, 6, 1, 3, 95, 2, 9, 1, 3),
    _MplsTunnelPerfErrors_Type()
)
mplsTunnelPerfErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfErrors.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfErrors.setDescription("Number of errored packets.")
_MplsTunnelPerfBytes_Type = Counter32
_MplsTunnelPerfBytes_Object = MibTableColumn
mplsTunnelPerfBytes = _MplsTunnelPerfBytes_Object(
    (1, 3, 6, 1, 3, 95, 2, 9, 1, 4),
    _MplsTunnelPerfBytes_Type()
)
mplsTunnelPerfBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfBytes.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfBytes.setDescription("Number of bytes forwarded by the tunnel.")
_MplsTunnelPerfHCBytes_Type = Counter64
_MplsTunnelPerfHCBytes_Object = MibTableColumn
mplsTunnelPerfHCBytes = _MplsTunnelPerfHCBytes_Object(
    (1, 3, 6, 1, 3, 95, 2, 9, 1, 5),
    _MplsTunnelPerfHCBytes_Type()
)
mplsTunnelPerfHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelPerfHCBytes.setDescription("High capacity counter for number of bytes forwarded by the tunnel.")


class _MplsTunnelTrapEnable_Type(TruthValue):
    """Custom type mplsTunnelTrapEnable based on TruthValue"""
    defaultValue = 2


_MplsTunnelTrapEnable_Type.__name__ = "TruthValue"
_MplsTunnelTrapEnable_Object = MibScalar
mplsTunnelTrapEnable = _MplsTunnelTrapEnable_Object(
    (1, 3, 6, 1, 3, 95, 2, 10),
    _MplsTunnelTrapEnable_Type()
)
mplsTunnelTrapEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mplsTunnelTrapEnable.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelTrapEnable.setDescription("If this object is true, then it enables the generation of mplsTunnelUp and mplsTunnelDown traps, otherwise these traps are not emitted.")
_MplsTeNotifications_ObjectIdentity = ObjectIdentity
mplsTeNotifications = _MplsTeNotifications_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 3)
)
_MplsTeNotifyPrefix_ObjectIdentity = ObjectIdentity
mplsTeNotifyPrefix = _MplsTeNotifyPrefix_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 3, 0)
)
_MplsTeConformance_ObjectIdentity = ObjectIdentity
mplsTeConformance = _MplsTeConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 4)
)
_MplsTeGroups_ObjectIdentity = ObjectIdentity
mplsTeGroups = _MplsTeGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 4, 1)
)
_MplsTeCompliances_ObjectIdentity = ObjectIdentity
mplsTeCompliances = _MplsTeCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 95, 4, 2)
)
mplsTunnelEntry.registerAugmentions(
    ("MPLS-TE-MIB",
     "mplsTunnelPerfEntry")
)
mplsTunnelPerfEntry.setIndexNames(*mplsTunnelEntry.getIndexNames())

# Managed Objects groups

mplsTunnelGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 1)
)
mplsTunnelGroup.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelIndexNext"),
        ("MPLS-TE-MIB", "mplsTunnelName"),
        ("MPLS-TE-MIB", "mplsTunnelDescr"),
        ("MPLS-TE-MIB", "mplsTunnelOwner"),
        ("MPLS-TE-MIB", "mplsTunnelXCPointer"),
        ("MPLS-TE-MIB", "mplsTunnelIfIndex"),
        ("MPLS-TE-MIB", "mplsTunnelHopTableIndex"),
        ("MPLS-TE-MIB", "mplsTunnelARHopTableIndex"),
        ("MPLS-TE-MIB", "mplsTunnelCHopTableIndex"),
        ("MPLS-TE-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-MIB", "mplsTunnelOperStatus"),
        ("MPLS-TE-MIB", "mplsTunnelRowStatus"),
        ("MPLS-TE-MIB", "mplsTunnelTrapEnable"),
        ("MPLS-TE-MIB", "mplsTunnelStorageType"),
        ("MPLS-TE-MIB", "mplsTunnelConfigured"),
        ("MPLS-TE-MIB", "mplsTunnelActive"),
        ("MPLS-TE-MIB", "mplsTunnelPrimaryInstance"),
        ("MPLS-TE-MIB", "mplsTunnelPrimaryTimeUp"),
        ("MPLS-TE-MIB", "mplsTunnelPathChanges"),
        ("MPLS-TE-MIB", "mplsTunnelLastPathChange"),
        ("MPLS-TE-MIB", "mplsTunnelCreationTime"),
        ("MPLS-TE-MIB", "mplsTunnelStateTransitions"),
        ("MPLS-TE-MIB", "mplsTunnelEgressLSRId"),
        ("MPLS-TE-MIB", "mplsTunnelIncludeAnyAffinity"),
        ("MPLS-TE-MIB", "mplsTunnelIncludeAllAffinity"),
        ("MPLS-TE-MIB", "mplsTunnelExcludeAllAffinity"),
        ("MPLS-TE-MIB", "mplsTunnelPerfPackets"),
        ("MPLS-TE-MIB", "mplsTunnelPerfHCPackets"),
        ("MPLS-TE-MIB", "mplsTunnelPerfErrors"),
        ("MPLS-TE-MIB", "mplsTunnelPerfBytes"),
        ("MPLS-TE-MIB", "mplsTunnelPerfHCBytes"),
        ("MPLS-TE-MIB", "mplsTunnelResourcePointer"),
        ("MPLS-TE-MIB", "mplsTunnelInstancePriority"),
        ("MPLS-TE-MIB", "mplsTunnelPathInUse"),
        ("MPLS-TE-MIB", "mplsTunnelRole"),
        ("MPLS-TE-MIB", "mplsTunnelTotalUpTime"),
        ("MPLS-TE-MIB", "mplsTunnelInstanceUpTime"))
)
if mibBuilder.loadTexts:
    mplsTunnelGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelGroup.setDescription("Necessary, but not sufficient, set of objects to implement tunnels. In addition, depending on the type of the tunnels supported (for example, manually configured or signaled, persistent or non- persistent, etc.), the following other groups defined below are mandatory: mplsTunnelManualGroup and/or mplsTunnelSignaledGroup, mplsTunnelIsNotIntfcGroup and/or mplsTunnelIsIntfcGroup.")

mplsTunnelManualGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 2)
)
mplsTunnelManualGroup.setObjects(
    ("MPLS-TE-MIB", "mplsTunnelSignallingProto")
)
if mibBuilder.loadTexts:
    mplsTunnelManualGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelManualGroup.setDescription("Object(s) needed to implement manually configured tunnels.")

mplsTunnelSignaledGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 3)
)
mplsTunnelSignaledGroup.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelSetupPrio"),
        ("MPLS-TE-MIB", "mplsTunnelHoldingPrio"),
        ("MPLS-TE-MIB", "mplsTunnelSignallingProto"),
        ("MPLS-TE-MIB", "mplsTunnelLocalProtectInUse"),
        ("MPLS-TE-MIB", "mplsTunnelSessionAttributes"),
        ("MPLS-TE-MIB", "mplsTunnelHopListIndexNext"),
        ("MPLS-TE-MIB", "mplsTunnelHopAddrType"),
        ("MPLS-TE-MIB", "mplsTunnelHopIpv4Addr"),
        ("MPLS-TE-MIB", "mplsTunnelHopIpv4PrefixLen"),
        ("MPLS-TE-MIB", "mplsTunnelHopIpv6Addr"),
        ("MPLS-TE-MIB", "mplsTunnelHopIpv6PrefixLen"),
        ("MPLS-TE-MIB", "mplsTunnelHopAsNumber"),
        ("MPLS-TE-MIB", "mplsTunnelHopLspId"),
        ("MPLS-TE-MIB", "mplsTunnelHopType"),
        ("MPLS-TE-MIB", "mplsTunnelHopRowStatus"),
        ("MPLS-TE-MIB", "mplsTunnelHopStorageType"))
)
if mibBuilder.loadTexts:
    mplsTunnelSignaledGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelSignaledGroup.setDescription("Object needed to implement signaled tunnels.")

mplsTunnelScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 4)
)
mplsTunnelScalarGroup.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelConfigured"),
        ("MPLS-TE-MIB", "mplsTunnelActive"),
        ("MPLS-TE-MIB", "mplsTunnelTEDistProto"),
        ("MPLS-TE-MIB", "mplsTunnelMaxHops"))
)
if mibBuilder.loadTexts:
    mplsTunnelScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelScalarGroup.setDescription("Scalar object needed to implement MPLS tunnels.")

mplsTunnelIsIntfcGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 5)
)
mplsTunnelIsIntfcGroup.setObjects(
    ("MPLS-TE-MIB", "mplsTunnelIsIf")
)
if mibBuilder.loadTexts:
    mplsTunnelIsIntfcGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIsIntfcGroup.setDescription("Objects needed to implement tunnels that are interfaces.")

mplsTunnelIsNotIntfcGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 6)
)
mplsTunnelIsNotIntfcGroup.setObjects(
    ("MPLS-TE-MIB", "mplsTunnelIsIf")
)
if mibBuilder.loadTexts:
    mplsTunnelIsNotIntfcGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelIsNotIntfcGroup.setDescription("Objects needed to implement tunnels that are not interfaces.")

mplsTunnelOptionalGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 7)
)
mplsTunnelOptionalGroup.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelResourceIndexNext"),
        ("MPLS-TE-MIB", "mplsTunnelResourceMaxRate"),
        ("MPLS-TE-MIB", "mplsTunnelResourceMeanRate"),
        ("MPLS-TE-MIB", "mplsTunnelResourceMaxBurstSize"),
        ("MPLS-TE-MIB", "mplsTunnelResourceRowStatus"),
        ("MPLS-TE-MIB", "mplsTunnelResourceStorageType"),
        ("MPLS-TE-MIB", "mplsTunnelARHopAddrType"),
        ("MPLS-TE-MIB", "mplsTunnelARHopIpv4Addr"),
        ("MPLS-TE-MIB", "mplsTunnelARHopIpv4PrefixLen"),
        ("MPLS-TE-MIB", "mplsTunnelARHopIpv6Addr"),
        ("MPLS-TE-MIB", "mplsTunnelARHopIpv6PrefixLen"),
        ("MPLS-TE-MIB", "mplsTunnelARHopAsNumber"),
        ("MPLS-TE-MIB", "mplsTunnelARHopType"),
        ("MPLS-TE-MIB", "mplsTunnelCHopAddrType"),
        ("MPLS-TE-MIB", "mplsTunnelCHopIpv4Addr"),
        ("MPLS-TE-MIB", "mplsTunnelCHopIpv4PrefixLen"),
        ("MPLS-TE-MIB", "mplsTunnelCHopIpv6Addr"),
        ("MPLS-TE-MIB", "mplsTunnelCHopIpv6PrefixLen"),
        ("MPLS-TE-MIB", "mplsTunnelCHopAsNumber"),
        ("MPLS-TE-MIB", "mplsTunnelCHopType"))
)
if mibBuilder.loadTexts:
    mplsTunnelOptionalGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsTunnelOptionalGroup.setDescription("The objects in this group are optional.")


# Notification objects

mplsTunnelUp = NotificationType(
    (1, 3, 6, 1, 3, 95, 3, 0, 1)
)
mplsTunnelUp.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelUp.setDescription("This notification is generated when a mplsTunnelOperStatus object for one of the configured tunnels is about to leave the down state and transition into some other state (but not into the notPresent state). This other state is indicated by the included value of mplsTunnelOperStatus.")

mplsTunnelDown = NotificationType(
    (1, 3, 6, 1, 3, 95, 3, 0, 2)
)
mplsTunnelDown.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelDown.setDescription("This notification is generated when a mplsTunnelOperStatus object for one of the configured tunnels is about to enter the down state from some other state (but not from the notPresent state). This other state is indicated by the included value of mplsTunnelOperStatus.")

mplsTunnelRerouted = NotificationType(
    (1, 3, 6, 1, 3, 95, 3, 0, 3)
)
mplsTunnelRerouted.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelAdminStatus"),
        ("MPLS-TE-MIB", "mplsTunnelOperStatus"))
)
if mibBuilder.loadTexts:
    mplsTunnelRerouted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTunnelRerouted.setDescription("This notification is generated when a tunnel is rerouted or re-optimized. If the Actual Path is used, then this object MAY contain the new path for this tunnel some time after this trap is issued by the agent.")


# Notifications groups

mplsTeNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 3, 95, 4, 1, 8)
)
mplsTeNotificationGroup.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelUp"),
        ("MPLS-TE-MIB", "mplsTunnelDown"),
        ("MPLS-TE-MIB", "mplsTunnelRerouted"))
)
if mibBuilder.loadTexts:
    mplsTeNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTeNotificationGroup.setDescription("Set of notifications implemented in this module. None is mandatory.")


# Agent capabilities


# Module compliance

mplsTeModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 95, 4, 2, 1)
)
mplsTeModuleCompliance.setObjects(
      *(("MPLS-TE-MIB", "mplsTunnelGroup"),
        ("MPLS-TE-MIB", "mplsTunnelScalarGroup"),
        ("MPLS-TE-MIB", "mplsTunnelManualGroup"),
        ("MPLS-TE-MIB", "mplsTunnelSignaledGroup"),
        ("MPLS-TE-MIB", "mplsTunnelIsNotIntfcGroup"),
        ("MPLS-TE-MIB", "mplsTunnelIsIntfcGroup"),
        ("MPLS-TE-MIB", "mplsTunnelOptionalGroup"))
)
if mibBuilder.loadTexts:
    mplsTeModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsTeModuleCompliance.setDescription("Compliance statement for agents that support the MPLS TE MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-TE-MIB",
    **{"MplsTunnelIndex": MplsTunnelIndex,
       "MplsTunnelInstanceIndex": MplsTunnelInstanceIndex,
       "MplsLsrId": MplsLsrId,
       "MplsPathIndex": MplsPathIndex,
       "MplsPathIndexOrZero": MplsPathIndexOrZero,
       "mplsTeMIB": mplsTeMIB,
       "mplsTeScalars": mplsTeScalars,
       "mplsTunnelConfigured": mplsTunnelConfigured,
       "mplsTunnelActive": mplsTunnelActive,
       "mplsTunnelTEDistProto": mplsTunnelTEDistProto,
       "mplsTunnelMaxHops": mplsTunnelMaxHops,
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
       "mplsTunnelXCPointer": mplsTunnelXCPointer,
       "mplsTunnelSignallingProto": mplsTunnelSignallingProto,
       "mplsTunnelSetupPrio": mplsTunnelSetupPrio,
       "mplsTunnelHoldingPrio": mplsTunnelHoldingPrio,
       "mplsTunnelSessionAttributes": mplsTunnelSessionAttributes,
       "mplsTunnelOwner": mplsTunnelOwner,
       "mplsTunnelLocalProtectInUse": mplsTunnelLocalProtectInUse,
       "mplsTunnelResourcePointer": mplsTunnelResourcePointer,
       "mplsTunnelInstancePriority": mplsTunnelInstancePriority,
       "mplsTunnelHopTableIndex": mplsTunnelHopTableIndex,
       "mplsTunnelARHopTableIndex": mplsTunnelARHopTableIndex,
       "mplsTunnelCHopTableIndex": mplsTunnelCHopTableIndex,
       "mplsTunnelPrimaryInstance": mplsTunnelPrimaryInstance,
       "mplsTunnelPrimaryTimeUp": mplsTunnelPrimaryTimeUp,
       "mplsTunnelPathChanges": mplsTunnelPathChanges,
       "mplsTunnelLastPathChange": mplsTunnelLastPathChange,
       "mplsTunnelCreationTime": mplsTunnelCreationTime,
       "mplsTunnelStateTransitions": mplsTunnelStateTransitions,
       "mplsTunnelIncludeAnyAffinity": mplsTunnelIncludeAnyAffinity,
       "mplsTunnelIncludeAllAffinity": mplsTunnelIncludeAllAffinity,
       "mplsTunnelExcludeAllAffinity": mplsTunnelExcludeAllAffinity,
       "mplsTunnelPathInUse": mplsTunnelPathInUse,
       "mplsTunnelRole": mplsTunnelRole,
       "mplsTunnelTotalUpTime": mplsTunnelTotalUpTime,
       "mplsTunnelInstanceUpTime": mplsTunnelInstanceUpTime,
       "mplsTunnelAdminStatus": mplsTunnelAdminStatus,
       "mplsTunnelOperStatus": mplsTunnelOperStatus,
       "mplsTunnelRowStatus": mplsTunnelRowStatus,
       "mplsTunnelStorageType": mplsTunnelStorageType,
       "mplsTunnelHopListIndexNext": mplsTunnelHopListIndexNext,
       "mplsTunnelHopTable": mplsTunnelHopTable,
       "mplsTunnelHopEntry": mplsTunnelHopEntry,
       "mplsTunnelHopListIndex": mplsTunnelHopListIndex,
       "mplsPathOptionIndex": mplsPathOptionIndex,
       "mplsTunnelHopIndex": mplsTunnelHopIndex,
       "mplsTunnelHopAddrType": mplsTunnelHopAddrType,
       "mplsTunnelHopIpv4Addr": mplsTunnelHopIpv4Addr,
       "mplsTunnelHopIpv4PrefixLen": mplsTunnelHopIpv4PrefixLen,
       "mplsTunnelHopIpv6Addr": mplsTunnelHopIpv6Addr,
       "mplsTunnelHopIpv6PrefixLen": mplsTunnelHopIpv6PrefixLen,
       "mplsTunnelHopAsNumber": mplsTunnelHopAsNumber,
       "mplsTunnelHopLspId": mplsTunnelHopLspId,
       "mplsTunnelHopType": mplsTunnelHopType,
       "mplsTunnelHopRowStatus": mplsTunnelHopRowStatus,
       "mplsTunnelHopStorageType": mplsTunnelHopStorageType,
       "mplsTunnelResourceIndexNext": mplsTunnelResourceIndexNext,
       "mplsTunnelResourceTable": mplsTunnelResourceTable,
       "mplsTunnelResourceEntry": mplsTunnelResourceEntry,
       "mplsTunnelResourceIndex": mplsTunnelResourceIndex,
       "mplsTunnelResourceMaxRate": mplsTunnelResourceMaxRate,
       "mplsTunnelResourceMeanRate": mplsTunnelResourceMeanRate,
       "mplsTunnelResourceMaxBurstSize": mplsTunnelResourceMaxBurstSize,
       "mplsTunnelResourceRowStatus": mplsTunnelResourceRowStatus,
       "mplsTunnelResourceStorageType": mplsTunnelResourceStorageType,
       "mplsTunnelARHopTable": mplsTunnelARHopTable,
       "mplsTunnelARHopEntry": mplsTunnelARHopEntry,
       "mplsTunnelARHopListIndex": mplsTunnelARHopListIndex,
       "mplsTunnelARHopIndex": mplsTunnelARHopIndex,
       "mplsTunnelARHopAddrType": mplsTunnelARHopAddrType,
       "mplsTunnelARHopIpv4Addr": mplsTunnelARHopIpv4Addr,
       "mplsTunnelARHopIpv4PrefixLen": mplsTunnelARHopIpv4PrefixLen,
       "mplsTunnelARHopIpv6Addr": mplsTunnelARHopIpv6Addr,
       "mplsTunnelARHopIpv6PrefixLen": mplsTunnelARHopIpv6PrefixLen,
       "mplsTunnelARHopAsNumber": mplsTunnelARHopAsNumber,
       "mplsTunnelARHopType": mplsTunnelARHopType,
       "mplsTunnelCHopTable": mplsTunnelCHopTable,
       "mplsTunnelCHopEntry": mplsTunnelCHopEntry,
       "mplsTunnelCHopListIndex": mplsTunnelCHopListIndex,
       "mplsTunnelCHopIndex": mplsTunnelCHopIndex,
       "mplsTunnelCHopAddrType": mplsTunnelCHopAddrType,
       "mplsTunnelCHopIpv4Addr": mplsTunnelCHopIpv4Addr,
       "mplsTunnelCHopIpv4PrefixLen": mplsTunnelCHopIpv4PrefixLen,
       "mplsTunnelCHopIpv6Addr": mplsTunnelCHopIpv6Addr,
       "mplsTunnelCHopIpv6PrefixLen": mplsTunnelCHopIpv6PrefixLen,
       "mplsTunnelCHopAsNumber": mplsTunnelCHopAsNumber,
       "mplsTunnelCHopType": mplsTunnelCHopType,
       "mplsTunnelPerfTable": mplsTunnelPerfTable,
       "mplsTunnelPerfEntry": mplsTunnelPerfEntry,
       "mplsTunnelPerfPackets": mplsTunnelPerfPackets,
       "mplsTunnelPerfHCPackets": mplsTunnelPerfHCPackets,
       "mplsTunnelPerfErrors": mplsTunnelPerfErrors,
       "mplsTunnelPerfBytes": mplsTunnelPerfBytes,
       "mplsTunnelPerfHCBytes": mplsTunnelPerfHCBytes,
       "mplsTunnelTrapEnable": mplsTunnelTrapEnable,
       "mplsTeNotifications": mplsTeNotifications,
       "mplsTeNotifyPrefix": mplsTeNotifyPrefix,
       "mplsTunnelUp": mplsTunnelUp,
       "mplsTunnelDown": mplsTunnelDown,
       "mplsTunnelRerouted": mplsTunnelRerouted,
       "mplsTeConformance": mplsTeConformance,
       "mplsTeGroups": mplsTeGroups,
       "mplsTunnelGroup": mplsTunnelGroup,
       "mplsTunnelManualGroup": mplsTunnelManualGroup,
       "mplsTunnelSignaledGroup": mplsTunnelSignaledGroup,
       "mplsTunnelScalarGroup": mplsTunnelScalarGroup,
       "mplsTunnelIsIntfcGroup": mplsTunnelIsIntfcGroup,
       "mplsTunnelIsNotIntfcGroup": mplsTunnelIsNotIntfcGroup,
       "mplsTunnelOptionalGroup": mplsTunnelOptionalGroup,
       "mplsTeNotificationGroup": mplsTeNotificationGroup,
       "mplsTeCompliances": mplsTeCompliances,
       "mplsTeModuleCompliance": mplsTeModuleCompliance}
)
