# SNMP MIB module (CISCO-IETF-MPLS-TE-P2MP-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-MPLS-TE-P2MP-STD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:05 2026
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

(IndexInteger,
 IndexIntegerNextFree) = mibBuilder.importSymbols(
    "DIFFSERV-MIB",
    "IndexInteger",
    "IndexIntegerNextFree")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(MplsIndexType,) = mibBuilder.importSymbols(
    "MPLS-LSR-STD-MIB",
    "MplsIndexType")

(MplsLabel,
 MplsPathIndexOrZero) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "MplsLabel",
    "MplsPathIndexOrZero")

(mplsTunnelEgressLSRId,
 mplsTunnelIndex,
 mplsTunnelIngressLSRId,
 mplsTunnelInstance) = mibBuilder.importSymbols(
    "MPLS-TE-STD-MIB",
    "mplsTunnelEgressLSRId",
    "mplsTunnelIndex",
    "mplsTunnelIngressLSRId",
    "mplsTunnelInstance")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

cmplsTeP2mpStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142)
)
if mibBuilder.loadTexts:
    cmplsTeP2mpStdMIB.setRevisions(
        ("2009-09-30 00:00",
         "2009-09-01 00:00",
         "2009-05-07 00:00")
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpStdMIB.setLastUpdated("200909300000Z")
if mibBuilder.loadTexts:
    cmplsTeP2mpStdMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cmplsTeP2mpStdMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    cmplsTeP2mpStdMIB.setDescription("This MIB module contains managed object definitions for Point-to-Multipoint (P2MP) MPLS Traffic Engineering (TE) defined in: 1. Signaling Requirements for Point-to-Multipoint Traffic-Engineered MPLS Label Switched Paths (LSPs), S. Yasukawa, RFC 4461, April 2006. 2. Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), Aggarwal, R., Papadimitriou, D., and Yasukawa, S., RFC 4875, May 2007.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmplsTeP2mpNotifications_ObjectIdentity = ObjectIdentity
cmplsTeP2mpNotifications = _CmplsTeP2mpNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 0)
)
_CmplsTeP2mpScalars_ObjectIdentity = ObjectIdentity
cmplsTeP2mpScalars = _CmplsTeP2mpScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 1)
)
_CmplsTeP2mpTunnelConfigured_Type = Unsigned32
_CmplsTeP2mpTunnelConfigured_Object = MibScalar
cmplsTeP2mpTunnelConfigured = _CmplsTeP2mpTunnelConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 1, 1),
    _CmplsTeP2mpTunnelConfigured_Type()
)
cmplsTeP2mpTunnelConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelConfigured.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelConfigured.setDescription("The number of P2MP tunnels configured on this device. A tunnel is considered configured if the mplsTunnelRowStatus in MPLS-TE-STD-MIB is active(1).")
_CmplsTeP2mpTunnelActive_Type = Unsigned32
_CmplsTeP2mpTunnelActive_Object = MibScalar
cmplsTeP2mpTunnelActive = _CmplsTeP2mpTunnelActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 1, 2),
    _CmplsTeP2mpTunnelActive_Type()
)
cmplsTeP2mpTunnelActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelActive.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelActive.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelActive.setDescription("The number of P2MP tunnels active on this device. A tunnel is considered active if the mplsTunnelOperStatus in MPLS-TE-STD-MIB is up(1).")
_CmplsTeP2mpTunnelTotalMaxHops_Type = Unsigned32
_CmplsTeP2mpTunnelTotalMaxHops_Object = MibScalar
cmplsTeP2mpTunnelTotalMaxHops = _CmplsTeP2mpTunnelTotalMaxHops_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 1, 3),
    _CmplsTeP2mpTunnelTotalMaxHops_Type()
)
cmplsTeP2mpTunnelTotalMaxHops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelTotalMaxHops.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelTotalMaxHops.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelTotalMaxHops.setDescription("The maximum number of hops that can be specified for an entire P2MP tunnel on this device. This object should be used in conjunction with mplsTunnelMaxHops in MPLS-TE-STD-MIB that is used in the context of P2MP tunnels to express the maximum number of hops to any individual destination of a P2MP tunnel that can be configured on this device. cmplsTeP2mpTunnelTotalMaxHops would normally be set larger than or equal to mplsTunnelMaxHops.")
_CmplsTeP2mpObjects_ObjectIdentity = ObjectIdentity
cmplsTeP2mpObjects = _CmplsTeP2mpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2)
)
_CmplsTeP2mpTunnelTable_Object = MibTable
cmplsTeP2mpTunnelTable = _CmplsTeP2mpTunnelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1)
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelTable.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelTable.setDescription("The cmplsTeP2mpTunnelTable allows new P2MP MPLS tunnels to be created between an LSR and one or more remote end-points, and existing P2MP tunnels to be reconfigured or removed. This table sparse augments mplsTunnelTable in MPLS-TE-STD-MIB such that entries in that table can be flagged as point-to-multipoint, and can be configured and monitored appropriately.")
_CmplsTeP2mpTunnelEntry_Object = MibTableRow
cmplsTeP2mpTunnelEntry = _CmplsTeP2mpTunnelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1, 1)
)
cmplsTeP2mpTunnelEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelEntry.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelEntry.setDescription("An entry in this table represents a P2MP MPLS tunnel. An entry can be created by a network administrator or by an SNMP agent as instructed by an MPLS signaling protocol. An entry in this table MUST correspond to an entry in the mplsTunnelTable in MPLS-TE-STD-MIB. This table shares index objects with that table and sparse augments that table. Thus, an entry in this table can only be created at the same time as or after a corresponding entry in mplsTunnelTable, and an entry in mplsTunnelTable cannot be deleted while a corresponding entry exists in this table. This table entry includes a row status object, but administrative and operational statuses should be taken from mplsTunnelAdminStatus and mplsTunnelOperStatus in the corresponding entry in mplsTunnelTable.")


class _CmplsTeP2mpTunnelP2mpIntegrity_Type(TruthValue):
    """Custom type cmplsTeP2mpTunnelP2mpIntegrity based on TruthValue"""
    defaultValue = 2


_CmplsTeP2mpTunnelP2mpIntegrity_Type.__name__ = "TruthValue"
_CmplsTeP2mpTunnelP2mpIntegrity_Object = MibTableColumn
cmplsTeP2mpTunnelP2mpIntegrity = _CmplsTeP2mpTunnelP2mpIntegrity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1, 1, 2),
    _CmplsTeP2mpTunnelP2mpIntegrity_Type()
)
cmplsTeP2mpTunnelP2mpIntegrity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelP2mpIntegrity.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelP2mpIntegrity.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelP2mpIntegrity.setDescription("Denotes whether or not P2MP Integrity is required for this tunnel. If P2MP integrity is operational on a P2MP tunnel then the failure of the path to any of the tunnel destinations should cause the teardown of the entire P2MP tunnel.")


class _CmplsTeP2mpTunnelBranchRole_Type(Integer32):
    """Custom type cmplsTeP2mpTunnelBranchRole based on Integer32"""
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
        *(("notBranch", 1),
          ("branch", 2),
          ("bud", 3))
    )


_CmplsTeP2mpTunnelBranchRole_Type.__name__ = "Integer32"
_CmplsTeP2mpTunnelBranchRole_Object = MibTableColumn
cmplsTeP2mpTunnelBranchRole = _CmplsTeP2mpTunnelBranchRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1, 1, 3),
    _CmplsTeP2mpTunnelBranchRole_Type()
)
cmplsTeP2mpTunnelBranchRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchRole.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchRole.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchRole.setDescription("This value supplements the value in the object mplsTunnelRole in MPLS-TE-STD-MIB that indicates the role of this LSR in the tunnel represented by this entry in cmplsTeP2mpTunnelTable. mplsTunnelRole may take any of the values: head(1), transit(2), tail(3), headTail(4) If this LSR is an ingress and there is exactly one out-segment, mplsTunnelRole should contain the value head(1), and cmplsTeP2mpTunnelBranchRole should have the value notBranch(1). If this LSR is an ingress with more than one out segment, mplsTunnelRole should contain the value head(1), and cmplsTeP2mpTunnelBranchRole should have the value branch(2). If this LSR is an ingress, an egress, and there is one or more out-segments, mplsTunnelRole should contain the value headTail(4), and cmplsTeP2mpTunnelBranchRole should have the value bud(3). If this LSR is a transit with exactly one out-segment, mplsTunnelRole should contain the value transit(2), and cmplsTeP2mpTunnelBranchRole should have the value notBranch(1). If this LSR is a transit with more than one out-segment, mplsTunnelRole should contain the value transit(2), and cmplsTeP2mpTunnelBranchRole should have the value branch(2). If this LSR is a transit with one or more out-segments and is also an egress, mplsTunnelRole should contain the value transit(2), and cmplsTeP2mpTunnelBranchRole should have the value bud(3). If this LSR is an egress with no out-segment and is not the ingress, mplsTunnelRole should contain the value tail(3), and cmplsTeP2mpTunnelBranchRole should have the value notBranch(1). If this LSR is an egress and has one or more out-segments, mplsTunnelRole should contain the value transit(1), and cmplsTeP2mpTunnelBranchRole should have the value bud(3).")
_CmplsTeP2mpTunnelP2mpXcIndex_Type = MplsIndexType
_CmplsTeP2mpTunnelP2mpXcIndex_Object = MibTableColumn
cmplsTeP2mpTunnelP2mpXcIndex = _CmplsTeP2mpTunnelP2mpXcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1, 1, 4),
    _CmplsTeP2mpTunnelP2mpXcIndex_Type()
)
cmplsTeP2mpTunnelP2mpXcIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelP2mpXcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelP2mpXcIndex.setReference("RFC 3813 - Multiprotocol Label Switching (MPLS) Label Switching (LSR) Router Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelP2mpXcIndex.setDescription("This object contains the value of mplsXCIndex, the primary index of the mplsXCTable for all cross-connect entries for this P2MP LSP. If no XC entries have been created yet, this object must return zero. The set of entries in the mplsXCTable for this P2MP LSP can be walked by reading Get-or-GetNext starting with the three indexes to mplsXCTable set as: mplsXCIndex = the value of this object mplsXCInSegmentIndex = 0x0 mplsXCOutSegmentIndex = 0x0")
_CmplsTeP2mpTunnelRowStatus_Type = RowStatus
_CmplsTeP2mpTunnelRowStatus_Object = MibTableColumn
cmplsTeP2mpTunnelRowStatus = _CmplsTeP2mpTunnelRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1, 1, 5),
    _CmplsTeP2mpTunnelRowStatus_Type()
)
cmplsTeP2mpTunnelRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelRowStatus.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelRowStatus.setDescription("This variable is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified by the agent except cmplsTeP2mpTunnelRowStatus and cmplsTeP2mpTunnelStorageType. This object and mplsTunnelRowStatus in the corresponding entry in mplsTunnelTable in MPLS-TE-STD-MIB should be managed together. No objects in a row in this table can be modified when the mplsTunnelRowStatus object in the corresponding row in mplsTunnelTable has value active(1). Note that no admin or oper status objects are provided in this table. The administrative and operational status of P2MP tunnels is taken from the values of mplsTunnelAdminStatus and mplsTunnelOperStatus in the corresponding row mplsTunnelTable.")


class _CmplsTeP2mpTunnelStorageType_Type(StorageType):
    """Custom type cmplsTeP2mpTunnelStorageType based on StorageType"""
    defaultValue = 2


_CmplsTeP2mpTunnelStorageType_Type.__name__ = "StorageType"
_CmplsTeP2mpTunnelStorageType_Object = MibTableColumn
cmplsTeP2mpTunnelStorageType = _CmplsTeP2mpTunnelStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 1, 1, 6),
    _CmplsTeP2mpTunnelStorageType_Type()
)
cmplsTeP2mpTunnelStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelStorageType.setDescription("The storage type for this tunnel entry. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")


class _CmplsTeP2mpTunnelSubGroupIDNext_Type(IndexIntegerNextFree):
    """Custom type cmplsTeP2mpTunnelSubGroupIDNext based on IndexIntegerNextFree"""
    subtypeSpec = IndexIntegerNextFree.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CmplsTeP2mpTunnelSubGroupIDNext_Type.__name__ = "IndexIntegerNextFree"
_CmplsTeP2mpTunnelSubGroupIDNext_Object = MibScalar
cmplsTeP2mpTunnelSubGroupIDNext = _CmplsTeP2mpTunnelSubGroupIDNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 2),
    _CmplsTeP2mpTunnelSubGroupIDNext_Type()
)
cmplsTeP2mpTunnelSubGroupIDNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelSubGroupIDNext.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelSubGroupIDNext.setDescription("This object contains an unused value for cmplsTeP2mpTunnelDestSubGroupID, or a zero to indicate that none exists. Negative values are not allowed, as they do not correspond to valid values of cmplsTeP2mpTunnelDestSubGroupID. Note that this object offers an unused value for an cmplsTeP2mpTunnelDestSubGroupID value at the local LSR when it is a sub-group originator. In other cases, the value of cmplsTeP2mpTunnelDestSubGroupID SHOULD be taken from the received value signaled by the signaling protocol and corresponds to the value in cmplsTeP2mpTunnelDestSrcSubGroupID.")
_CmplsTeP2mpTunnelDestTable_Object = MibTable
cmplsTeP2mpTunnelDestTable = _CmplsTeP2mpTunnelDestTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3)
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestTable.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestTable.setDescription("The cmplsTeP2mpTunnelDestTable allows new destinations of P2MP MPLS tunnels to be added to and removed from P2MP tunnels.")
_CmplsTeP2mpTunnelDestEntry_Object = MibTableRow
cmplsTeP2mpTunnelDestEntry = _CmplsTeP2mpTunnelDestEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1)
)
cmplsTeP2mpTunnelDestEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestSrcSubGroupOriginType"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestSrcSubGroupOrigin"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestSrcSubGroupID"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestSubGroupOriginType"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestSubGroupOrigin"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestSubGroupID"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestDestinationType"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestDestination"),
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestEntry.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestEntry.setDescription("An entry in this table represents a destination of a P2MP MPLS tunnel. An entry can be created by a network administrator or by an SNMP agent as instructed by an MPLS signaling protocol. Entries in this table share some index fields with the cmplsTeP2mpTunnelTable and the mplsTunnelTable in MPLS-TE-STD-MIB. Entries in this table have no meaning unless there is a corresponding entry in cmplsTeP2mpTunnelTable (which, itself, depends on a corresponding entry in mplsTunnelTable). Note that the same destination may be present more than once if it is in more than one sub-group as reflected by the cmplsTeP2mpTunnelDestSrcSubGroupOriginType, cmplsTeP2mpTunnelDestSrcSubGroupOrigin, cmplsTeP2mpTunnelDestSrcSubGroupID, cmplsTeP2mpTunnelDestSubGroupOriginType, cmplsTeP2mpTunnelDestSubGroupOrigin, and cmplsTeP2mpTunnelDestSubGroupID, index objects. Entries in this table may be created at any time. If created before an entry in the cmplsTeP2mpTunnelTable the entries have no meaning, but may be kept ready for the creation of the P2MP tunnel. If created after the entry in cmplsTeP2mpTunnelTable, entries in this table may reflect the addition of destinations to active P2MP tunnels. For this reason, entries in this table are equipped with row, admin, and oper status objects.")
_CmplsTeP2mpTunnelDestSrcSubGroupOriginType_Type = InetAddressType
_CmplsTeP2mpTunnelDestSrcSubGroupOriginType_Object = MibTableColumn
cmplsTeP2mpTunnelDestSrcSubGroupOriginType = _CmplsTeP2mpTunnelDestSrcSubGroupOriginType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 1),
    _CmplsTeP2mpTunnelDestSrcSubGroupOriginType_Type()
)
cmplsTeP2mpTunnelDestSrcSubGroupOriginType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupOriginType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupOriginType.setDescription("This object identifies the type of address carried in cmplsTeP2mpTunnelDestSrcSubGroupOrigin. Since the object cmplsTeP2mpTunnelDestSrcSubGroupOrigin must conform to the protocol specification, this object must return either ipv4(1) or ipv6(2) at a transit or egress LSR. At an ingress LSR, there is no source sub-group and this object should return the value unknown(0).")


class _CmplsTeP2mpTunnelDestSrcSubGroupOrigin_Type(InetAddress):
    """Custom type cmplsTeP2mpTunnelDestSrcSubGroupOrigin based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CmplsTeP2mpTunnelDestSrcSubGroupOrigin_Type.__name__ = "InetAddress"
_CmplsTeP2mpTunnelDestSrcSubGroupOrigin_Object = MibTableColumn
cmplsTeP2mpTunnelDestSrcSubGroupOrigin = _CmplsTeP2mpTunnelDestSrcSubGroupOrigin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 2),
    _CmplsTeP2mpTunnelDestSrcSubGroupOrigin_Type()
)
cmplsTeP2mpTunnelDestSrcSubGroupOrigin.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupOrigin.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupOrigin.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupOrigin.setDescription("The TE Router ID (reachable and stable IP address) of the originator of the P2MP sub-group as received on a Path message by a transit or egress LSR. This object is interpreted in the context of cmplsTeP2mpTunnelDestSrcSubGroupOriginType. The value of the sub-group originator used on outgoing Path messages is found in cmplsTeP2mpTunnelDestSubGroupOrigin and is copied from this object unless this LSR is responsible for changing the sub-group ID. At an ingress LSR there is no received Path message. cmplsTeP2mpTunnelDestSrcSubGroupOriginType should return unknown(0), and this object should return a zero-length string.")


class _CmplsTeP2mpTunnelDestSrcSubGroupID_Type(IndexInteger):
    """Custom type cmplsTeP2mpTunnelDestSrcSubGroupID based on IndexInteger"""
    subtypeSpec = IndexInteger.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CmplsTeP2mpTunnelDestSrcSubGroupID_Type.__name__ = "IndexInteger"
_CmplsTeP2mpTunnelDestSrcSubGroupID_Object = MibTableColumn
cmplsTeP2mpTunnelDestSrcSubGroupID = _CmplsTeP2mpTunnelDestSrcSubGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 3),
    _CmplsTeP2mpTunnelDestSrcSubGroupID_Type()
)
cmplsTeP2mpTunnelDestSrcSubGroupID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupID.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSrcSubGroupID.setDescription("The unique identifier assigned by the sub-group originator for this sub-group of this P2MP tunnel as received on a Path message by a transit or egress LSR. The value of the sub-group identifier used on outgoing Path messages is found in cmplsTeP2mpTunnelDestSubGroupID and is copied from this object unless this LSR is responsible for changing the sub-group ID. At an ingress LSR there is no received Path message, and this object should return zero.")
_CmplsTeP2mpTunnelDestSubGroupOriginType_Type = InetAddressType
_CmplsTeP2mpTunnelDestSubGroupOriginType_Object = MibTableColumn
cmplsTeP2mpTunnelDestSubGroupOriginType = _CmplsTeP2mpTunnelDestSubGroupOriginType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 4),
    _CmplsTeP2mpTunnelDestSubGroupOriginType_Type()
)
cmplsTeP2mpTunnelDestSubGroupOriginType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupOriginType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupOriginType.setDescription("This object identifies the type of address carried in cmplsTeP2mpTunnelDestSubGroupOrigin. This object must return either ipv4(1) or ipv6(2) in keeping with the protocol specification.")


class _CmplsTeP2mpTunnelDestSubGroupOrigin_Type(InetAddress):
    """Custom type cmplsTeP2mpTunnelDestSubGroupOrigin based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CmplsTeP2mpTunnelDestSubGroupOrigin_Type.__name__ = "InetAddress"
_CmplsTeP2mpTunnelDestSubGroupOrigin_Object = MibTableColumn
cmplsTeP2mpTunnelDestSubGroupOrigin = _CmplsTeP2mpTunnelDestSubGroupOrigin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 5),
    _CmplsTeP2mpTunnelDestSubGroupOrigin_Type()
)
cmplsTeP2mpTunnelDestSubGroupOrigin.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupOrigin.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupOrigin.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupOrigin.setDescription("The TE Router ID (reachable and stable IP address) of the originator of the P2MP sub-group. In many cases, this will be the ingress LSR of the P2MP tunnel and will be the received signaled value as available in cmplsTeP2mpTunnelDestSrcSubGroupOrigin. When a signaling protocol is used, this object corresponds to the Sub-Group Originator field in the SENDER_TEMPLATE object. This object is interpreted in the context of cmplsTeP2mpTunnelDestSubGroupOriginType.")


class _CmplsTeP2mpTunnelDestSubGroupID_Type(IndexInteger):
    """Custom type cmplsTeP2mpTunnelDestSubGroupID based on IndexInteger"""
    subtypeSpec = IndexInteger.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CmplsTeP2mpTunnelDestSubGroupID_Type.__name__ = "IndexInteger"
_CmplsTeP2mpTunnelDestSubGroupID_Object = MibTableColumn
cmplsTeP2mpTunnelDestSubGroupID = _CmplsTeP2mpTunnelDestSubGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 6),
    _CmplsTeP2mpTunnelDestSubGroupID_Type()
)
cmplsTeP2mpTunnelDestSubGroupID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupID.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestSubGroupID.setDescription("The unique identifier assigned by the sub-group originator for this sub-group of this P2MP tunnel. An appropriate value for this object during row creation when the sub-group origin in cmplsTeP2mpTunnelDestSubGroupOrigin is the local LSR can be obtained by reading cmplsTeP2mpTunnelSubGroupIDNext. At an egress, there is no downstream sub-group ID. This object should return the value received from upstream and reported in cmplsTeP2mpTunnelDestSrcSubGroupID.")
_CmplsTeP2mpTunnelDestDestinationType_Type = InetAddressType
_CmplsTeP2mpTunnelDestDestinationType_Object = MibTableColumn
cmplsTeP2mpTunnelDestDestinationType = _CmplsTeP2mpTunnelDestDestinationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 7),
    _CmplsTeP2mpTunnelDestDestinationType_Type()
)
cmplsTeP2mpTunnelDestDestinationType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDestinationType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDestinationType.setDescription("This object identifies the type of address carried in cmplsTeP2mpTunnelDestDestination. This object forms part of the index of this table and can, therefore, not return the value unknown(0). Similarly, since the object cmplsTeP2mpTunnelDestDestination must conform to the protocol specification, this object must return either ipv4(1) or ipv6(2).")


class _CmplsTeP2mpTunnelDestDestination_Type(InetAddress):
    """Custom type cmplsTeP2mpTunnelDestDestination based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_CmplsTeP2mpTunnelDestDestination_Type.__name__ = "InetAddress"
_CmplsTeP2mpTunnelDestDestination_Object = MibTableColumn
cmplsTeP2mpTunnelDestDestination = _CmplsTeP2mpTunnelDestDestination_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 8),
    _CmplsTeP2mpTunnelDestDestination_Type()
)
cmplsTeP2mpTunnelDestDestination.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDestination.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDestination.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDestination.setDescription("A single destination of this P2MP tunnel. That is, a routable TE address of a leaf. This will often be the TE Router ID of the leaf, but can be any interface address. When a signaling protocol is used, this object corresponds to the S2L Sub-LSP destination address field in the S2L_SUB_LSP object. This object is interpreted in the context of cmplsTeP2mpTunnelDestDestinationType.")
_CmplsTeP2mpTunnelDestBranchOutSegment_Type = MplsIndexType
_CmplsTeP2mpTunnelDestBranchOutSegment_Object = MibTableColumn
cmplsTeP2mpTunnelDestBranchOutSegment = _CmplsTeP2mpTunnelDestBranchOutSegment_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 9),
    _CmplsTeP2mpTunnelDestBranchOutSegment_Type()
)
cmplsTeP2mpTunnelDestBranchOutSegment.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestBranchOutSegment.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestBranchOutSegment.setDescription("This object identifies the outgoing branch from this LSR towards the destination represented by this table entry. It must be a unique identifier within the scope of this tunnel. If MPLS-LSR-STD-MIB is implemented, this object should contain an index into mplsOutSegmentTable. If MPLS-LSR-STD-MIB is not implemented, the LSR should assign a unique value to each branch of the tunnel. The value of this object is also used as an index into cmplsTeP2mpTunnelBranchPerfTable.")


class _CmplsTeP2mpTunnelDestHopTableIndex_Type(MplsPathIndexOrZero):
    """Custom type cmplsTeP2mpTunnelDestHopTableIndex based on MplsPathIndexOrZero"""
    defaultValue = 0


_CmplsTeP2mpTunnelDestHopTableIndex_Type.__name__ = "MplsPathIndexOrZero"
_CmplsTeP2mpTunnelDestHopTableIndex_Object = MibTableColumn
cmplsTeP2mpTunnelDestHopTableIndex = _CmplsTeP2mpTunnelDestHopTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 10),
    _CmplsTeP2mpTunnelDestHopTableIndex_Type()
)
cmplsTeP2mpTunnelDestHopTableIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestHopTableIndex.setDescription("Index into the mplsTunnelHopTable entry that specifies the explicit route hops for this destination of the P2MP tunnel. This object represents the configured route for the branch of the P2MP tree to this destination and is meaningful only at the head-end (ingress or root) of the P2MP tunnel. Note that many such paths may be configured within the mplsTunnelHopTable for each destination, and that the object cmplsTeP2mpTunnelDestPathInUse identifies which path has been selected for use.")


class _CmplsTeP2mpTunnelDestPathInUse_Type(MplsPathIndexOrZero):
    """Custom type cmplsTeP2mpTunnelDestPathInUse based on MplsPathIndexOrZero"""
    defaultValue = 0


_CmplsTeP2mpTunnelDestPathInUse_Type.__name__ = "MplsPathIndexOrZero"
_CmplsTeP2mpTunnelDestPathInUse_Object = MibTableColumn
cmplsTeP2mpTunnelDestPathInUse = _CmplsTeP2mpTunnelDestPathInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 11),
    _CmplsTeP2mpTunnelDestPathInUse_Type()
)
cmplsTeP2mpTunnelDestPathInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestPathInUse.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestPathInUse.setDescription("This value denotes the configured path that was chosen as the explicit path to this destination of this P2MP tunnel. This value reflects the secondary index into mplsTunnelHopTable where the primary index comes from cmplsTeP2mpTunnelDestHopTableIndex. The path indicated by this object might not exactly match the one signaled and recorded in mplsTunnelCHopTable as specific details of the path might be computed locally. Similarly, the path might not match the actual path in use as recorded in mplsTunnelARHopTable due to the fact that some details of the path may have been resolved within the network. A value of zero denotes that no path is currently in use or available.")
_CmplsTeP2mpTunnelDestCHopTableIndex_Type = MplsPathIndexOrZero
_CmplsTeP2mpTunnelDestCHopTableIndex_Object = MibTableColumn
cmplsTeP2mpTunnelDestCHopTableIndex = _CmplsTeP2mpTunnelDestCHopTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 12),
    _CmplsTeP2mpTunnelDestCHopTableIndex_Type()
)
cmplsTeP2mpTunnelDestCHopTableIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestCHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestCHopTableIndex.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestCHopTableIndex.setDescription("Index into the mplsTunnelCHopTable that identifies the explicit path for this destination of the P2MP tunnel. This path is based on the chosen configured path identified by cmplsTeP2mpTunnelDestHopTableIndex and cmplsTeP2mpTunnelDestPathInUse, but may have been modified and automatically updated by the agent when computed hops become available or when computed hops get modified. If this destination is the destination of the 'first S2L sub-LSP' then this path will be signaled in the Explicit Route Object. If this destination is the destination of a 'subsequent S2L sub-LSP' then this path will be signaled in a Secondary Explicit Route Object.")
_CmplsTeP2mpTunnelDestARHopTableIndex_Type = MplsPathIndexOrZero
_CmplsTeP2mpTunnelDestARHopTableIndex_Object = MibTableColumn
cmplsTeP2mpTunnelDestARHopTableIndex = _CmplsTeP2mpTunnelDestARHopTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 13),
    _CmplsTeP2mpTunnelDestARHopTableIndex_Type()
)
cmplsTeP2mpTunnelDestARHopTableIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestARHopTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestARHopTableIndex.setReference("RFC 4875 - Extensions to Resource Reservation Protocol - Traffic Engineering (RSVP-TE) for Point-to-Multipoint TE Label Switched Paths (LSPs), R. Aggarwal, D. Papadimitriou, and S. Yasukawa, May 2007.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestARHopTableIndex.setDescription("Index into the mplsTunnelARHopTable that identifies the actual hops traversed to this destination of the P2MP tunnel. This is automatically updated by the agent when the actual hops becomes available. If this destination is the destination of the 'first S2L sub-LSP' then this path will be signaled in the Recorded Route Object. If this destination is the destination of a 'subsequent S2L sub-LSP' then this path will be signaled in a Secondary Recorded Route Object.")
_CmplsTeP2mpTunnelDestTotalUpTime_Type = TimeTicks
_CmplsTeP2mpTunnelDestTotalUpTime_Object = MibTableColumn
cmplsTeP2mpTunnelDestTotalUpTime = _CmplsTeP2mpTunnelDestTotalUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 14),
    _CmplsTeP2mpTunnelDestTotalUpTime_Type()
)
cmplsTeP2mpTunnelDestTotalUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestTotalUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestTotalUpTime.setDescription("This value represents the aggregate up time for all instances of this tunnel to this destination, if this information is available. If this information is not available, this object MUST return a value of 0.")
_CmplsTeP2mpTunnelDestInstanceUpTime_Type = TimeTicks
_CmplsTeP2mpTunnelDestInstanceUpTime_Object = MibTableColumn
cmplsTeP2mpTunnelDestInstanceUpTime = _CmplsTeP2mpTunnelDestInstanceUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 15),
    _CmplsTeP2mpTunnelDestInstanceUpTime_Type()
)
cmplsTeP2mpTunnelDestInstanceUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestInstanceUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestInstanceUpTime.setDescription("This value identifies the total time that the currently active tunnel instance to this destination has had its operational status (mplsTeP2mpTunnelDestOperStatus) set to up(1) since it was last previously not up(1).")
_CmplsTeP2mpTunnelDestPathChanges_Type = Counter32
_CmplsTeP2mpTunnelDestPathChanges_Object = MibTableColumn
cmplsTeP2mpTunnelDestPathChanges = _CmplsTeP2mpTunnelDestPathChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 16),
    _CmplsTeP2mpTunnelDestPathChanges_Type()
)
cmplsTeP2mpTunnelDestPathChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestPathChanges.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestPathChanges.setDescription("This object counts the number of times the actual path for this destination of this P2MP tunnel instance has changed. This object should be read in conjunction with cmplsTeP2mpTunnelDestDiscontinuityTime.")
_CmplsTeP2mpTunnelDestLastPathChange_Type = TimeTicks
_CmplsTeP2mpTunnelDestLastPathChange_Object = MibTableColumn
cmplsTeP2mpTunnelDestLastPathChange = _CmplsTeP2mpTunnelDestLastPathChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 17),
    _CmplsTeP2mpTunnelDestLastPathChange_Type()
)
cmplsTeP2mpTunnelDestLastPathChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestLastPathChange.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestLastPathChange.setDescription("Specifies the time since the last change to the actual path for this destination of this P2MP tunnel instance.")
_CmplsTeP2mpTunnelDestCreationTime_Type = TimeStamp
_CmplsTeP2mpTunnelDestCreationTime_Object = MibTableColumn
cmplsTeP2mpTunnelDestCreationTime = _CmplsTeP2mpTunnelDestCreationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 18),
    _CmplsTeP2mpTunnelDestCreationTime_Type()
)
cmplsTeP2mpTunnelDestCreationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestCreationTime.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestCreationTime.setDescription("Specifies the value of sysUpTime when the first instance of this tunnel came into existence for this destination. That is, when the value of cmplsTeP2mpTunnelDestOperStatus was first set to up(1).")
_CmplsTeP2mpTunnelDestStateTransitions_Type = Counter32
_CmplsTeP2mpTunnelDestStateTransitions_Object = MibTableColumn
cmplsTeP2mpTunnelDestStateTransitions = _CmplsTeP2mpTunnelDestStateTransitions_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 19),
    _CmplsTeP2mpTunnelDestStateTransitions_Type()
)
cmplsTeP2mpTunnelDestStateTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestStateTransitions.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestStateTransitions.setDescription("This object counts the number of times the status (mplsTeP2mpTunnelDestOperStatus) of this tunnel instance to this destination has changed. This object should be read in conjunction with cmplsTeP2mpTunnelDestDiscontinuityTime.")
_CmplsTeP2mpTunnelDestDiscontinuityTime_Type = TimeStamp
_CmplsTeP2mpTunnelDestDiscontinuityTime_Object = MibTableColumn
cmplsTeP2mpTunnelDestDiscontinuityTime = _CmplsTeP2mpTunnelDestDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 20),
    _CmplsTeP2mpTunnelDestDiscontinuityTime_Type()
)
cmplsTeP2mpTunnelDestDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this row's Counter32 objects experienced a discontinuity. If no such discontinuity has occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")


class _CmplsTeP2mpTunnelDestAdminStatus_Type(Integer32):
    """Custom type cmplsTeP2mpTunnelDestAdminStatus based on Integer32"""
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
        *(("up", 1),
          ("down", 2),
          ("testing", 3))
    )


_CmplsTeP2mpTunnelDestAdminStatus_Type.__name__ = "Integer32"
_CmplsTeP2mpTunnelDestAdminStatus_Object = MibTableColumn
cmplsTeP2mpTunnelDestAdminStatus = _CmplsTeP2mpTunnelDestAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 21),
    _CmplsTeP2mpTunnelDestAdminStatus_Type()
)
cmplsTeP2mpTunnelDestAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestAdminStatus.setDescription("Indicates the desired operational status of this destination of this P2MP tunnel.")


class _CmplsTeP2mpTunnelDestOperStatus_Type(Integer32):
    """Custom type cmplsTeP2mpTunnelDestOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              7)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("testing", 3),
          ("unknown", 4),
          ("lowerLayerDown", 7))
    )


_CmplsTeP2mpTunnelDestOperStatus_Type.__name__ = "Integer32"
_CmplsTeP2mpTunnelDestOperStatus_Object = MibTableColumn
cmplsTeP2mpTunnelDestOperStatus = _CmplsTeP2mpTunnelDestOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 22),
    _CmplsTeP2mpTunnelDestOperStatus_Type()
)
cmplsTeP2mpTunnelDestOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestOperStatus.setReference("RFC 3812 - Multiprotocol Label Switching (MPLS) Traffic Engineering (TE) Management Information Base (MIB), Srinivasan, C., Viswanathan, A., and T. Nadeau, June 2004.")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestOperStatus.setDescription("Indicates the actual operational status of this destination of this P2MP tunnel. This object may be compared to mplsTunnelOperStatus that includes two other values: dormant(5) -- some component is missing notPresent(6) -- down due to the state of -- lower layer interfaces. These states do not apply to an individual destination of a P2MP MPLS-TE LSP and so are not included in this object.")
_CmplsTeP2mpTunnelDestRowStatus_Type = RowStatus
_CmplsTeP2mpTunnelDestRowStatus_Object = MibTableColumn
cmplsTeP2mpTunnelDestRowStatus = _CmplsTeP2mpTunnelDestRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 23),
    _CmplsTeP2mpTunnelDestRowStatus_Type()
)
cmplsTeP2mpTunnelDestRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestRowStatus.setDescription("This object is used to create, modify, and/or delete a row in this table. When a row in this table is in active(1) state, no objects in that row can be modified by SET operations except cmplsTeP2mpTunnelDestAdminStatus and cmplsTeP2mpTunnelDestStorageType.")


class _CmplsTeP2mpTunnelDestStorageType_Type(StorageType):
    """Custom type cmplsTeP2mpTunnelDestStorageType based on StorageType"""
    defaultValue = 2


_CmplsTeP2mpTunnelDestStorageType_Type.__name__ = "StorageType"
_CmplsTeP2mpTunnelDestStorageType_Object = MibTableColumn
cmplsTeP2mpTunnelDestStorageType = _CmplsTeP2mpTunnelDestStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 3, 1, 24),
    _CmplsTeP2mpTunnelDestStorageType_Type()
)
cmplsTeP2mpTunnelDestStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestStorageType.setDescription("The storage type for this table entry. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CmplsTeP2mpTunnelBranchPerfTable_Object = MibTable
cmplsTeP2mpTunnelBranchPerfTable = _CmplsTeP2mpTunnelBranchPerfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4)
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfTable.setDescription("This table provides per-tunnel branch MPLS performance information. This table is not valid for switching types other than packet.")
_CmplsTeP2mpTunnelBranchPerfEntry_Object = MibTableRow
cmplsTeP2mpTunnelBranchPerfEntry = _CmplsTeP2mpTunnelBranchPerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1)
)
cmplsTeP2mpTunnelBranchPerfEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
    (0, "CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchPerfBranch"),
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfEntry.setDescription("An entry in this table is created by the LSR for each downstream branch (out-segment) from this LSR for this P2MP tunnel. More than one destination as represented by an entry in the cmplsTeP2mpTunnelDestTable may be reached through a single out-segment. More than one out-segment may belong to a single P2MP tunnel represented by an entry in cmplsTeP2mpTunnelTable. Each entry in the table is indexed by the four identifiers of the P2MP tunnel, and the out-segment that identifies the outgoing branch.")
_CmplsTeP2mpTunnelBranchPerfBranch_Type = MplsIndexType
_CmplsTeP2mpTunnelBranchPerfBranch_Object = MibTableColumn
cmplsTeP2mpTunnelBranchPerfBranch = _CmplsTeP2mpTunnelBranchPerfBranch_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 1),
    _CmplsTeP2mpTunnelBranchPerfBranch_Type()
)
cmplsTeP2mpTunnelBranchPerfBranch.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfBranch.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfBranch.setDescription("This object identifies an outgoing branch from this LSR for this tunnel. Its value is unique within the context of the tunnel. If MPLS-LSR-STD-MIB is implemented, this object should contain an index into mplsOutSegmentTable. Under all circumstances, this object should contain the same value as cmplsTeP2mpTunnelDestBranchOutSegment for destinations reached on this branch.")
_CmplsTeP2mpTunnelBranchPerfPackets_Type = Counter32
_CmplsTeP2mpTunnelBranchPerfPackets_Object = MibTableColumn
cmplsTeP2mpTunnelBranchPerfPackets = _CmplsTeP2mpTunnelBranchPerfPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 2),
    _CmplsTeP2mpTunnelBranchPerfPackets_Type()
)
cmplsTeP2mpTunnelBranchPerfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfPackets.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfPackets.setDescription("Number of packets forwarded by the tunnel onto this branch. This object should represents the 32-bit value of the least significant part of the 64-bit value if both cmplsTeP2mpTunnelBranchPerfHCPackets is returned. This object should be read in conjunction with cmplsTeP2mpTunnelBranchDiscontinuityTime.")
_CmplsTeP2mpTunnelBranchPerfHCPackets_Type = Counter64
_CmplsTeP2mpTunnelBranchPerfHCPackets_Object = MibTableColumn
cmplsTeP2mpTunnelBranchPerfHCPackets = _CmplsTeP2mpTunnelBranchPerfHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 3),
    _CmplsTeP2mpTunnelBranchPerfHCPackets_Type()
)
cmplsTeP2mpTunnelBranchPerfHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfHCPackets.setDescription("High capacity counter for number of packets forwarded by the tunnel onto this branch. This object should be read in conjunction with cmplsTeP2mpTunnelBranchDiscontinuityTime.")
_CmplsTeP2mpTunnelBranchPerfErrors_Type = Counter32
_CmplsTeP2mpTunnelBranchPerfErrors_Object = MibTableColumn
cmplsTeP2mpTunnelBranchPerfErrors = _CmplsTeP2mpTunnelBranchPerfErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 4),
    _CmplsTeP2mpTunnelBranchPerfErrors_Type()
)
cmplsTeP2mpTunnelBranchPerfErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfErrors.setDescription("Number of packets dropped because of errors or for other reasons, that were supposed to be forwarded onto this branch for this tunnel. This object should be read in conjunction with cmplsTeP2mpTunnelBranchDiscontinuityTime.")
_CmplsTeP2mpTunnelBranchPerfBytes_Type = Counter32
_CmplsTeP2mpTunnelBranchPerfBytes_Object = MibTableColumn
cmplsTeP2mpTunnelBranchPerfBytes = _CmplsTeP2mpTunnelBranchPerfBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 5),
    _CmplsTeP2mpTunnelBranchPerfBytes_Type()
)
cmplsTeP2mpTunnelBranchPerfBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfBytes.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfBytes.setDescription("Number of bytes forwarded by the tunnel onto this branch. This object should represents the 32-bit value of the least significant part of the 64-bit value if both cmplsTeP2mpTunnelBranchPerfHCBytes is returned. This object should be read in conjunction with cmplsTeP2mpTunnelBranchDiscontinuityTime.")
_CmplsTeP2mpTunnelBranchPerfHCBytes_Type = Counter64
_CmplsTeP2mpTunnelBranchPerfHCBytes_Object = MibTableColumn
cmplsTeP2mpTunnelBranchPerfHCBytes = _CmplsTeP2mpTunnelBranchPerfHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 6),
    _CmplsTeP2mpTunnelBranchPerfHCBytes_Type()
)
cmplsTeP2mpTunnelBranchPerfHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchPerfHCBytes.setDescription("High capacity counter for number of bytes forwarded by the tunnel onto this branch. This object should be read in conjunction with cmplsTeP2mpTunnelBranchDiscontinuityTime.")
_CmplsTeP2mpTunnelBranchDiscontinuityTime_Type = TimeStamp
_CmplsTeP2mpTunnelBranchDiscontinuityTime_Object = MibTableColumn
cmplsTeP2mpTunnelBranchDiscontinuityTime = _CmplsTeP2mpTunnelBranchDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 7),
    _CmplsTeP2mpTunnelBranchDiscontinuityTime_Type()
)
cmplsTeP2mpTunnelBranchDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this row's Counter32 or Counter64 objects experienced a discontinuity. If no such discontinuity has occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CmplsTeP2mpTunnelBranchLocalLabel_Type = MplsLabel
_CmplsTeP2mpTunnelBranchLocalLabel_Object = MibTableColumn
cmplsTeP2mpTunnelBranchLocalLabel = _CmplsTeP2mpTunnelBranchLocalLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 8),
    _CmplsTeP2mpTunnelBranchLocalLabel_Type()
)
cmplsTeP2mpTunnelBranchLocalLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchLocalLabel.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchLocalLabel.setDescription("The local MPLS label for this branch. This object is not part of the original draft")
_CmplsTeP2mpTunnelBranchOutIfIndex_Type = InterfaceIndexOrZero
_CmplsTeP2mpTunnelBranchOutIfIndex_Object = MibTableColumn
cmplsTeP2mpTunnelBranchOutIfIndex = _CmplsTeP2mpTunnelBranchOutIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 9),
    _CmplsTeP2mpTunnelBranchOutIfIndex_Type()
)
cmplsTeP2mpTunnelBranchOutIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchOutIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchOutIfIndex.setDescription("This is the index of outgoing TE link physical I/F for the P2MP egress tunnel branch. It is non-zero when the P2MP tunnel's outgoing branch has been signaled. This object is not part of the original draft")
_CmplsTeP2mpTunnelBranchOutLabel_Type = MplsLabel
_CmplsTeP2mpTunnelBranchOutLabel_Object = MibTableColumn
cmplsTeP2mpTunnelBranchOutLabel = _CmplsTeP2mpTunnelBranchOutLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 10),
    _CmplsTeP2mpTunnelBranchOutLabel_Type()
)
cmplsTeP2mpTunnelBranchOutLabel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchOutLabel.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchOutLabel.setDescription("The outgoing MPLS label for this branch.")
_CmplsTeP2mpTunnelBranchSignalArea_Type = OctetString
_CmplsTeP2mpTunnelBranchSignalArea_Object = MibTableColumn
cmplsTeP2mpTunnelBranchSignalArea = _CmplsTeP2mpTunnelBranchSignalArea_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 11),
    _CmplsTeP2mpTunnelBranchSignalArea_Type()
)
cmplsTeP2mpTunnelBranchSignalArea.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchSignalArea.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchSignalArea.setDescription("This is the IGP area instance name/number that the outgoing tunnel branch is signaled in. TE can allow (currently not supported for P2MP tunnels but could be in the future) the operator to restrict path computation to specific areas and this represents the actual IGP instance/area that this outgoing branch is taking. This object is not part of the original draft")
_CmplsTeP2mpTunnelBranchInIfIndex_Type = InterfaceIndexOrZero
_CmplsTeP2mpTunnelBranchInIfIndex_Object = MibTableColumn
cmplsTeP2mpTunnelBranchInIfIndex = _CmplsTeP2mpTunnelBranchInIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 4, 1, 12),
    _CmplsTeP2mpTunnelBranchInIfIndex_Type()
)
cmplsTeP2mpTunnelBranchInIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchInIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelBranchInIfIndex.setDescription("This is the index of incoming TE link physical I/F for the P2MP ingress tunnel branch. It is non-zero when the P2MP tunnel's incoming branch has been signaled and it is applicable only on mid point routers for tunnels having out-segment up and running. This object is not part of the original draft")


class _CmplsTeP2mpTunnelNotificationEnable_Type(TruthValue):
    """Custom type cmplsTeP2mpTunnelNotificationEnable based on TruthValue"""
    defaultValue = 2


_CmplsTeP2mpTunnelNotificationEnable_Type.__name__ = "TruthValue"
_CmplsTeP2mpTunnelNotificationEnable_Object = MibScalar
cmplsTeP2mpTunnelNotificationEnable = _CmplsTeP2mpTunnelNotificationEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 2, 5),
    _CmplsTeP2mpTunnelNotificationEnable_Type()
)
cmplsTeP2mpTunnelNotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelNotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelNotificationEnable.setDescription("If this object is true(1), then it enables the generation of cmplsTeP2mpTunnelDestUp and cmplsTeP2mpTunnelDestDown notifications. Otherwise these notifications are not emitted. Note that when tunnels have large numbers of destinations, setting this object to true(1) may result in the generation of large numbers of notifications.")
_CmplsTeP2mpConformance_ObjectIdentity = ObjectIdentity
cmplsTeP2mpConformance = _CmplsTeP2mpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3)
)
_CmplsTeP2mpGroups_ObjectIdentity = ObjectIdentity
cmplsTeP2mpGroups = _CmplsTeP2mpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 1)
)
_CmplsTeP2mpCompliances_ObjectIdentity = ObjectIdentity
cmplsTeP2mpCompliances = _CmplsTeP2mpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2)
)

# Managed Objects groups

cmplsTeP2mpGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 1, 1)
)
cmplsTeP2mpGeneralGroup.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelConfigured"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelActive"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelTotalMaxHops"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelP2mpIntegrity"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchRole"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelP2mpXcIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelRowStatus"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelStorageType"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelSubGroupIDNext"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestBranchOutSegment"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestHopTableIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestPathInUse"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestCHopTableIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestARHopTableIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestTotalUpTime"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestInstanceUpTime"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestPathChanges"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestLastPathChange"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestCreationTime"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestStateTransitions"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestDiscontinuityTime"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestAdminStatus"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestOperStatus"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestRowStatus"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestStorageType"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchPerfPackets"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchPerfHCPackets"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchPerfErrors"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchPerfBytes"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchPerfHCBytes"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchDiscontinuityTime"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchLocalLabel"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchOutIfIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchOutLabel"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchSignalArea"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchInIfIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelNotificationEnable"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpGeneralGroup.setDescription("Collection of objects needed for MPLS P2MP.")

cmplsTeP2mpScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 1, 3)
)
cmplsTeP2mpScalarGroup.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelConfigured"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelActive"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelTotalMaxHops"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpScalarGroup.setDescription("Scalar objects needed to implement P2MP MPLS tunnels.")

cmplsTeP2mpGeneralGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 1, 4)
)
cmplsTeP2mpGeneralGroupSup1.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchLocalLabel"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchOutIfIndex"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchOutLabel"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchSignalArea"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpGeneralGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpGeneralGroupSup1.setDescription("Addition to collection of objects needed for MPLS P2MP.")

cmplsTeP2mpGeneralGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 1, 5)
)
cmplsTeP2mpGeneralGroupSup2.setObjects(
    ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelBranchInIfIndex")
)
if mibBuilder.loadTexts:
    cmplsTeP2mpGeneralGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTeP2mpGeneralGroupSup2.setDescription("Addition to collection of objects needed for MPLS P2MP.")


# Notification objects

cmplsTeP2mpTunnelDestUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 0, 1)
)
cmplsTeP2mpTunnelDestUp.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestAdminStatus"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestOperStatus"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestUp.setDescription("This notification is generated when a cmplsTeP2mpTunnelDestOperStatus object for one of the destinations of one of the configured tunnels is about to leave the down(2) state and transition into some other state. This other state is indicated by the included value of cmplsTeP2mpTunnelDestOperStatus. This reporting of state transitions mirrors mplsTunnelUp.")

cmplsTeP2mpTunnelDestDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 0, 2)
)
cmplsTeP2mpTunnelDestDown.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestAdminStatus"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestOperStatus"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpTunnelDestDown.setDescription("This notification is generated when a cmplsTeP2mpTunnelDestOperStatus object for one of the destinations of one of the configured tunnels is about to enter the down(2) state from some other state. This other state is indicated by the included value of cmplsTeP2mpTunnelDestOperStatus. This reporting of state transitions mirrors mplsTunnelDown.")


# Notifications groups

cmplsTeP2mpNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 1, 2)
)
cmplsTeP2mpNotifGroup.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestUp"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpTunnelDestDown"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpNotifGroup.setDescription("Notifications implemented in this module.")


# Agent capabilities


# Module compliance

cmplsTeP2mpModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2, 1)
)
cmplsTeP2mpModuleFullCompliance.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpNotifGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpScalarGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleFullCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleFullCompliance.setDescription("Compliance statement for agents that provide full support for MPLS-TE-P2MP-STD-MIB. Such devices can be monitored and also be configured using this MIB module. The Module is implemented with support for read-create and read-write. In other words, both monitoring and configuration are available when using this MODULE-COMPLIANCE.")

cmplsTeP2mpModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2, 2)
)
cmplsTeP2mpModuleReadOnlyCompliance.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpScalarGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpNotifGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleReadOnlyCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleReadOnlyCompliance.setDescription("Compliance statement for agents that provide read-only support for MPLS-TE-P2MP-STD-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")

cmplsTeP2mpModuleFullComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2, 3)
)
cmplsTeP2mpModuleFullComplianceRev1.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroupSup1"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpNotifGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpScalarGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleFullComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleFullComplianceRev1.setDescription("Compliance statement for agents that provide full support for MPLS-TE-P2MP-STD-MIB. Such devices can be monitored and also be configured using this MIB module. The Module is implemented with support for read-create and read-write. In other words, both monitoring and configuration are available when using this MODULE-COMPLIANCE.")

cmplsTeP2mpModuleReadOnlyComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2, 4)
)
cmplsTeP2mpModuleReadOnlyComplianceRev1.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroupSup1"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpScalarGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpNotifGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleReadOnlyComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleReadOnlyComplianceRev1.setDescription("Compliance statement for agents that provide read-only support for MPLS-TE-P2MP-STD-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")

cmplsTeP2mpModuleFullComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2, 5)
)
cmplsTeP2mpModuleFullComplianceRev2.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroupSup1"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroupSup2"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpNotifGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpScalarGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleFullComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleFullComplianceRev2.setDescription("Compliance statement for agents that provide full support for MPLS-TE-P2MP-STD-MIB. Such devices can be monitored and also be configured using this MIB module. The Module is implemented with support for read-create and read-write. In other words, both monitoring and configuration are available when using this MODULE-COMPLIANCE.")

cmplsTeP2mpModuleReadOnlyComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 142, 3, 2, 6)
)
cmplsTeP2mpModuleReadOnlyComplianceRev2.setObjects(
      *(("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroupSup1"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpGeneralGroupSup2"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpScalarGroup"),
        ("CISCO-IETF-MPLS-TE-P2MP-STD-MIB", "cmplsTeP2mpNotifGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleReadOnlyComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeP2mpModuleReadOnlyComplianceRev2.setDescription("Compliance statement for agents that provide read-only support for MPLS-TE-P2MP-STD-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-MPLS-TE-P2MP-STD-MIB",
    **{"cmplsTeP2mpStdMIB": cmplsTeP2mpStdMIB,
       "cmplsTeP2mpNotifications": cmplsTeP2mpNotifications,
       "cmplsTeP2mpTunnelDestUp": cmplsTeP2mpTunnelDestUp,
       "cmplsTeP2mpTunnelDestDown": cmplsTeP2mpTunnelDestDown,
       "cmplsTeP2mpScalars": cmplsTeP2mpScalars,
       "cmplsTeP2mpTunnelConfigured": cmplsTeP2mpTunnelConfigured,
       "cmplsTeP2mpTunnelActive": cmplsTeP2mpTunnelActive,
       "cmplsTeP2mpTunnelTotalMaxHops": cmplsTeP2mpTunnelTotalMaxHops,
       "cmplsTeP2mpObjects": cmplsTeP2mpObjects,
       "cmplsTeP2mpTunnelTable": cmplsTeP2mpTunnelTable,
       "cmplsTeP2mpTunnelEntry": cmplsTeP2mpTunnelEntry,
       "cmplsTeP2mpTunnelP2mpIntegrity": cmplsTeP2mpTunnelP2mpIntegrity,
       "cmplsTeP2mpTunnelBranchRole": cmplsTeP2mpTunnelBranchRole,
       "cmplsTeP2mpTunnelP2mpXcIndex": cmplsTeP2mpTunnelP2mpXcIndex,
       "cmplsTeP2mpTunnelRowStatus": cmplsTeP2mpTunnelRowStatus,
       "cmplsTeP2mpTunnelStorageType": cmplsTeP2mpTunnelStorageType,
       "cmplsTeP2mpTunnelSubGroupIDNext": cmplsTeP2mpTunnelSubGroupIDNext,
       "cmplsTeP2mpTunnelDestTable": cmplsTeP2mpTunnelDestTable,
       "cmplsTeP2mpTunnelDestEntry": cmplsTeP2mpTunnelDestEntry,
       "cmplsTeP2mpTunnelDestSrcSubGroupOriginType": cmplsTeP2mpTunnelDestSrcSubGroupOriginType,
       "cmplsTeP2mpTunnelDestSrcSubGroupOrigin": cmplsTeP2mpTunnelDestSrcSubGroupOrigin,
       "cmplsTeP2mpTunnelDestSrcSubGroupID": cmplsTeP2mpTunnelDestSrcSubGroupID,
       "cmplsTeP2mpTunnelDestSubGroupOriginType": cmplsTeP2mpTunnelDestSubGroupOriginType,
       "cmplsTeP2mpTunnelDestSubGroupOrigin": cmplsTeP2mpTunnelDestSubGroupOrigin,
       "cmplsTeP2mpTunnelDestSubGroupID": cmplsTeP2mpTunnelDestSubGroupID,
       "cmplsTeP2mpTunnelDestDestinationType": cmplsTeP2mpTunnelDestDestinationType,
       "cmplsTeP2mpTunnelDestDestination": cmplsTeP2mpTunnelDestDestination,
       "cmplsTeP2mpTunnelDestBranchOutSegment": cmplsTeP2mpTunnelDestBranchOutSegment,
       "cmplsTeP2mpTunnelDestHopTableIndex": cmplsTeP2mpTunnelDestHopTableIndex,
       "cmplsTeP2mpTunnelDestPathInUse": cmplsTeP2mpTunnelDestPathInUse,
       "cmplsTeP2mpTunnelDestCHopTableIndex": cmplsTeP2mpTunnelDestCHopTableIndex,
       "cmplsTeP2mpTunnelDestARHopTableIndex": cmplsTeP2mpTunnelDestARHopTableIndex,
       "cmplsTeP2mpTunnelDestTotalUpTime": cmplsTeP2mpTunnelDestTotalUpTime,
       "cmplsTeP2mpTunnelDestInstanceUpTime": cmplsTeP2mpTunnelDestInstanceUpTime,
       "cmplsTeP2mpTunnelDestPathChanges": cmplsTeP2mpTunnelDestPathChanges,
       "cmplsTeP2mpTunnelDestLastPathChange": cmplsTeP2mpTunnelDestLastPathChange,
       "cmplsTeP2mpTunnelDestCreationTime": cmplsTeP2mpTunnelDestCreationTime,
       "cmplsTeP2mpTunnelDestStateTransitions": cmplsTeP2mpTunnelDestStateTransitions,
       "cmplsTeP2mpTunnelDestDiscontinuityTime": cmplsTeP2mpTunnelDestDiscontinuityTime,
       "cmplsTeP2mpTunnelDestAdminStatus": cmplsTeP2mpTunnelDestAdminStatus,
       "cmplsTeP2mpTunnelDestOperStatus": cmplsTeP2mpTunnelDestOperStatus,
       "cmplsTeP2mpTunnelDestRowStatus": cmplsTeP2mpTunnelDestRowStatus,
       "cmplsTeP2mpTunnelDestStorageType": cmplsTeP2mpTunnelDestStorageType,
       "cmplsTeP2mpTunnelBranchPerfTable": cmplsTeP2mpTunnelBranchPerfTable,
       "cmplsTeP2mpTunnelBranchPerfEntry": cmplsTeP2mpTunnelBranchPerfEntry,
       "cmplsTeP2mpTunnelBranchPerfBranch": cmplsTeP2mpTunnelBranchPerfBranch,
       "cmplsTeP2mpTunnelBranchPerfPackets": cmplsTeP2mpTunnelBranchPerfPackets,
       "cmplsTeP2mpTunnelBranchPerfHCPackets": cmplsTeP2mpTunnelBranchPerfHCPackets,
       "cmplsTeP2mpTunnelBranchPerfErrors": cmplsTeP2mpTunnelBranchPerfErrors,
       "cmplsTeP2mpTunnelBranchPerfBytes": cmplsTeP2mpTunnelBranchPerfBytes,
       "cmplsTeP2mpTunnelBranchPerfHCBytes": cmplsTeP2mpTunnelBranchPerfHCBytes,
       "cmplsTeP2mpTunnelBranchDiscontinuityTime": cmplsTeP2mpTunnelBranchDiscontinuityTime,
       "cmplsTeP2mpTunnelBranchLocalLabel": cmplsTeP2mpTunnelBranchLocalLabel,
       "cmplsTeP2mpTunnelBranchOutIfIndex": cmplsTeP2mpTunnelBranchOutIfIndex,
       "cmplsTeP2mpTunnelBranchOutLabel": cmplsTeP2mpTunnelBranchOutLabel,
       "cmplsTeP2mpTunnelBranchSignalArea": cmplsTeP2mpTunnelBranchSignalArea,
       "cmplsTeP2mpTunnelBranchInIfIndex": cmplsTeP2mpTunnelBranchInIfIndex,
       "cmplsTeP2mpTunnelNotificationEnable": cmplsTeP2mpTunnelNotificationEnable,
       "cmplsTeP2mpConformance": cmplsTeP2mpConformance,
       "cmplsTeP2mpGroups": cmplsTeP2mpGroups,
       "cmplsTeP2mpGeneralGroup": cmplsTeP2mpGeneralGroup,
       "cmplsTeP2mpNotifGroup": cmplsTeP2mpNotifGroup,
       "cmplsTeP2mpScalarGroup": cmplsTeP2mpScalarGroup,
       "cmplsTeP2mpGeneralGroupSup1": cmplsTeP2mpGeneralGroupSup1,
       "cmplsTeP2mpGeneralGroupSup2": cmplsTeP2mpGeneralGroupSup2,
       "cmplsTeP2mpCompliances": cmplsTeP2mpCompliances,
       "cmplsTeP2mpModuleFullCompliance": cmplsTeP2mpModuleFullCompliance,
       "cmplsTeP2mpModuleReadOnlyCompliance": cmplsTeP2mpModuleReadOnlyCompliance,
       "cmplsTeP2mpModuleFullComplianceRev1": cmplsTeP2mpModuleFullComplianceRev1,
       "cmplsTeP2mpModuleReadOnlyComplianceRev1": cmplsTeP2mpModuleReadOnlyComplianceRev1,
       "cmplsTeP2mpModuleFullComplianceRev2": cmplsTeP2mpModuleFullComplianceRev2,
       "cmplsTeP2mpModuleReadOnlyComplianceRev2": cmplsTeP2mpModuleReadOnlyComplianceRev2}
)
