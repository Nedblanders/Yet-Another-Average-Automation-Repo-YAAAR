# SNMP MIB module (CISCO-IETF-PW-MPLS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PW-MPLS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:01 2026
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

(cpwVcIndex,) = mibBuilder.importSymbols(
    "CISCO-IETF-PW-MIB",
    "cpwVcIndex")

(CpwVcIndexType,) = mibBuilder.importSymbols(
    "CISCO-IETF-PW-TC-MIB",
    "CpwVcIndexType")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(MplsLdpIdentifier,
 MplsLsrIdentifier,
 MplsTunnelIndex,
 MplsTunnelInstanceIndex) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "MplsLdpIdentifier",
    "MplsLsrIdentifier",
    "MplsTunnelIndex",
    "MplsTunnelInstanceIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

cpwVcMplsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107)
)
if mibBuilder.loadTexts:
    cpwVcMplsMIB.setRevisions(
        ("2003-02-26 12:00",
         "2002-06-02 12:00",
         "2002-01-29 12:00",
         "2001-07-11 12:00",
         "2001-07-11 12:00")
    )
if mibBuilder.loadTexts:
    cpwVcMplsMIB.setLastUpdated("200302261200Z")
if mibBuilder.loadTexts:
    cpwVcMplsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cpwVcMplsMIB.setContactInfo(" Thomas D. Nadeau Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01824 Tel: +1-978-497-3051 Email: tnadeau@cisco.com MPLS MIB Development Team Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01924 Tel: +1-978-497-3989 Email: ch-mpls-mib-dev@cisco.com ")
if mibBuilder.loadTexts:
    cpwVcMplsMIB.setDescription("This MIB complements the CISCO-IETF-PW-MIB for PW operation over MPLS. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CpwVcMplsNotifications_ObjectIdentity = ObjectIdentity
cpwVcMplsNotifications = _CpwVcMplsNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 0)
)
_CpwVcMplsNotifyPrefix_ObjectIdentity = ObjectIdentity
cpwVcMplsNotifyPrefix = _CpwVcMplsNotifyPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 0, 0)
)
_CpwVcMplsObjects_ObjectIdentity = ObjectIdentity
cpwVcMplsObjects = _CpwVcMplsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1)
)
_CpwVcMplsTable_Object = MibTable
cpwVcMplsTable = _CpwVcMplsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1)
)
if mibBuilder.loadTexts:
    cpwVcMplsTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTable.setDescription("This table specifies information for VC to be carried over MPLS PSN.")
_CpwVcMplsEntry_Object = MibTableRow
cpwVcMplsEntry = _CpwVcMplsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1)
)
cpwVcMplsEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcMplsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsEntry.setDescription("A row in this table represents parameters specific to MPLS PSN for a pseudo wire connection (VC). The row is created automatically by the local agent if the cpwVcPsnType is MPLS. It is indexed by cpwVcIndex, which uniquely identifying a singular connection. ")


class _CpwVcMplsMplsType_Type(Bits):
    """Custom type cpwVcMplsMplsType based on Bits"""
    namedValues = NamedValues(
        *(("mplsTe", 0),
          ("mplsNonTe", 1),
          ("vcOnly", 2))
    )

_CpwVcMplsMplsType_Type.__name__ = "Bits"
_CpwVcMplsMplsType_Object = MibTableColumn
cpwVcMplsMplsType = _CpwVcMplsMplsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 1),
    _CpwVcMplsMplsType_Type()
)
cpwVcMplsMplsType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsMplsType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsMplsType.setDescription("Set by the operator to indicate the outer tunnel types, if exists. mplsTe is used if the outer tunnel was set-up by MPLS-TE, and mplsNonTe is used the outer tunnel was set up by LDP or manually. Combination of mplsTe and mplsNonTe may exist in case of outer tunnel protection. vcOnly is used if there is no outer tunnel label. vcOnly cannot be combined with mplsNonTe or mplsTe.")


class _CpwVcMplsExpBitsMode_Type(Integer32):
    """Custom type cpwVcMplsExpBitsMode based on Integer32"""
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
        *(("outerTunnel", 1),
          ("specifiedValue", 2),
          ("serviceDependant", 3))
    )


_CpwVcMplsExpBitsMode_Type.__name__ = "Integer32"
_CpwVcMplsExpBitsMode_Object = MibTableColumn
cpwVcMplsExpBitsMode = _CpwVcMplsExpBitsMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 2),
    _CpwVcMplsExpBitsMode_Type()
)
cpwVcMplsExpBitsMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsExpBitsMode.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsExpBitsMode.setReference("martini et al, <draft-martini-l2circuit-encap-mpls.txt>")
if mibBuilder.loadTexts:
    cpwVcMplsExpBitsMode.setDescription("Set by the operator to indicate the way the VC shim label EXP bits are to be determined. The value of outerTunnel(1) is used where there is an outer tunnel - cpwVcMplsMplsType is mplsTe or mplsNonTe. Note that in this case there is no need to mark the VC label with the EXP bits since the VC label is not visible to the intermediate nodes. If there is no outer tunnel, specifiedValue(2) indicate that the value is specified by cpwVcMplsExpBits, and serviceDependant(3) indicate that the EXP bits are setup based on a rule specified in the emulated service specific tables, for example when the EXP bits are a function of 802.1p marking for Ethernet emulated service.")


class _CpwVcMplsExpBits_Type(Unsigned32):
    """Custom type cpwVcMplsExpBits based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CpwVcMplsExpBits_Type.__name__ = "Unsigned32"
_CpwVcMplsExpBits_Object = MibTableColumn
cpwVcMplsExpBits = _CpwVcMplsExpBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 3),
    _CpwVcMplsExpBits_Type()
)
cpwVcMplsExpBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsExpBits.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsExpBits.setDescription("Set by the operator to indicate the MPLS EXP bits to be used on the VC shim label if cpwVcMplsExpBitsMode is specifiedValue(2), zero otherwise.")


class _CpwVcMplsTtl_Type(Unsigned32):
    """Custom type cpwVcMplsTtl based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CpwVcMplsTtl_Type.__name__ = "Unsigned32"
_CpwVcMplsTtl_Object = MibTableColumn
cpwVcMplsTtl = _CpwVcMplsTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 4),
    _CpwVcMplsTtl_Type()
)
cpwVcMplsTtl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsTtl.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTtl.setReference("martini et al, <draft-martini-l2circuit-encap-mpls> ")
if mibBuilder.loadTexts:
    cpwVcMplsTtl.setDescription("Set by the operator to indicate the VC TTL bits to be used on the VC shim label.")
_CpwVcMplsLocalLdpID_Type = MplsLdpIdentifier
_CpwVcMplsLocalLdpID_Object = MibTableColumn
cpwVcMplsLocalLdpID = _CpwVcMplsLocalLdpID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 5),
    _CpwVcMplsLocalLdpID_Type()
)
cpwVcMplsLocalLdpID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsLocalLdpID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsLocalLdpID.setReference("<draft-ietf-ldp-mib>, <draft-martini-l2circuit-encap-mpls>. ")
if mibBuilder.loadTexts:
    cpwVcMplsLocalLdpID.setDescription("The local LDP identifier of the LDP entity creating this VC in the local node. As the VC labels are always set from the per platform label space, the last two octets in the LDP ID MUST be always both zeros.")
_CpwVcMplsLocalLdpEntityID_Type = Unsigned32
_CpwVcMplsLocalLdpEntityID_Object = MibTableColumn
cpwVcMplsLocalLdpEntityID = _CpwVcMplsLocalLdpEntityID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 6),
    _CpwVcMplsLocalLdpEntityID_Type()
)
cpwVcMplsLocalLdpEntityID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsLocalLdpEntityID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsLocalLdpEntityID.setReference("<draft-ietf-ldp-mib> ")
if mibBuilder.loadTexts:
    cpwVcMplsLocalLdpEntityID.setDescription("The local LDP Entity index of the LDP entity to be used for this VC on the local node. Should be set to all zeros if not used.")
_CpwVcMplsPeerLdpID_Type = MplsLdpIdentifier
_CpwVcMplsPeerLdpID_Object = MibTableColumn
cpwVcMplsPeerLdpID = _CpwVcMplsPeerLdpID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 7),
    _CpwVcMplsPeerLdpID_Type()
)
cpwVcMplsPeerLdpID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcMplsPeerLdpID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsPeerLdpID.setReference("<draft-ietf-ldp-mib>, <draft-martini-l2circuit-encap-mpls>. ")
if mibBuilder.loadTexts:
    cpwVcMplsPeerLdpID.setDescription("The peer LDP identifier as identified from the LDP session. Should be zero if not relevant or not known yet.")
_CpwVcMplsStorageType_Type = StorageType
_CpwVcMplsStorageType_Object = MibTableColumn
cpwVcMplsStorageType = _CpwVcMplsStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 1, 1, 8),
    _CpwVcMplsStorageType_Type()
)
cpwVcMplsStorageType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcMplsStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsStorageType.setDescription("This variable indicates the storage type for this row.")


class _CpwVcMplsOutboundIndexNext_Type(Unsigned32):
    """Custom type cpwVcMplsOutboundIndexNext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpwVcMplsOutboundIndexNext_Type.__name__ = "Unsigned32"
_CpwVcMplsOutboundIndexNext_Object = MibScalar
cpwVcMplsOutboundIndexNext = _CpwVcMplsOutboundIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 2),
    _CpwVcMplsOutboundIndexNext_Type()
)
cpwVcMplsOutboundIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundIndexNext.setDescription("This object contains an appropriate value to be used for cpwVcMplsOutboundIndex when creating entries in the cpwVcMplsOutboundTable. The value 0 indicates that no unassigned entries are available. To obtain the cpwVcMplsOutboundIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval, the agent should modify the value to the next unassigned index, however the agent MUST NOT assume such retrieval will be done for each row created.")
_CpwVcMplsOutboundTable_Object = MibTable
cpwVcMplsOutboundTable = _CpwVcMplsOutboundTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3)
)
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTable.setDescription("This table associates VCs using MPLS PSN with the outbound MPLS tunnels (i.e. toward the PSN) or the physical interface in case of VC only.")
_CpwVcMplsOutboundEntry_Object = MibTableRow
cpwVcMplsOutboundEntry = _CpwVcMplsOutboundEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1)
)
cpwVcMplsOutboundEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundIndex"),
)
if mibBuilder.loadTexts:
    cpwVcMplsOutboundEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundEntry.setDescription("A row in this table represents a link between PW VC (that require MPLS tunnels) and MPLS tunnel toward the PSN. In the case of VC only, it associate the VC with the interface that shall carry the VC. This table is indexed by the pwVcIndex and an additional index enabling multiple rows for the same VC index. At least one entry is created in this table by the operator for each PW VC that requires MPLS PSN. Note that the first entry for each VC can be indexed by cpwVcMplsOutboundIndex equal zero without a need for retrieval of cpwVcMplsOutboundIndexNext. This table points to the appropriate MPLS MIB. In the case of MPLS-TE, the 4 variables relevant to the indexing of a TE MPLS tunnel are set as in Srinivasan, et al, <draft- ietf-mpls-te-mib>. In case of Non-TE MPLS (an outer tunnel label assigned by LDP or manually) the table points to the XC entry in the LSR MIB as in Srinivasan, et al, <draft-ietf-mpls-lsr-mib>. In case of VC only (no outer tunnel) the ifIndex of the port to carry the VC is configured. Each VC may have multiple rows in this tables if protection is available at the outer tunnel level, each row may be of different type except for VC only, on which only rows with ifIndex of the port are allowed. ")


class _CpwVcMplsOutboundIndex_Type(Unsigned32):
    """Custom type cpwVcMplsOutboundIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpwVcMplsOutboundIndex_Type.__name__ = "Unsigned32"
_CpwVcMplsOutboundIndex_Object = MibTableColumn
cpwVcMplsOutboundIndex = _CpwVcMplsOutboundIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 1),
    _CpwVcMplsOutboundIndex_Type()
)
cpwVcMplsOutboundIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundIndex.setDescription("Arbitrary index for enabling multiple rows per VC in this table. Next available free index can be retrieved using cpwVcMplsOutboundIndexNext. ")
_CpwVcMplsOutboundLsrXcIndex_Type = Unsigned32
_CpwVcMplsOutboundLsrXcIndex_Object = MibTableColumn
cpwVcMplsOutboundLsrXcIndex = _CpwVcMplsOutboundLsrXcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 2),
    _CpwVcMplsOutboundLsrXcIndex_Type()
)
cpwVcMplsOutboundLsrXcIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundLsrXcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundLsrXcIndex.setDescription("This object will be set by the operator. If the outer label is defined in the MPL-LSR-MIB, i.e. set by LDP or manually, this object points to the XC index of the outer tunnel. Otherwise, it is set to zero.")
_CpwVcMplsOutboundTunnelIndex_Type = MplsTunnelIndex
_CpwVcMplsOutboundTunnelIndex_Object = MibTableColumn
cpwVcMplsOutboundTunnelIndex = _CpwVcMplsOutboundTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 3),
    _CpwVcMplsOutboundTunnelIndex_Type()
)
cpwVcMplsOutboundTunnelIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelIndex.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsOutboundTunnelInstance_Type = MplsTunnelInstanceIndex
_CpwVcMplsOutboundTunnelInstance_Object = MibTableColumn
cpwVcMplsOutboundTunnelInstance = _CpwVcMplsOutboundTunnelInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 4),
    _CpwVcMplsOutboundTunnelInstance_Type()
)
cpwVcMplsOutboundTunnelInstance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelInstance.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelInstance.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsOutboundTunnelLclLSR_Type = MplsLsrIdentifier
_CpwVcMplsOutboundTunnelLclLSR_Object = MibTableColumn
cpwVcMplsOutboundTunnelLclLSR = _CpwVcMplsOutboundTunnelLclLSR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 5),
    _CpwVcMplsOutboundTunnelLclLSR_Type()
)
cpwVcMplsOutboundTunnelLclLSR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelLclLSR.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelLclLSR.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsOutboundTunnelPeerLSR_Type = MplsLsrIdentifier
_CpwVcMplsOutboundTunnelPeerLSR_Object = MibTableColumn
cpwVcMplsOutboundTunnelPeerLSR = _CpwVcMplsOutboundTunnelPeerLSR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 6),
    _CpwVcMplsOutboundTunnelPeerLSR_Type()
)
cpwVcMplsOutboundTunnelPeerLSR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelPeerLSR.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundTunnelPeerLSR.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsOutboundIfIndex_Type = InterfaceIndexOrZero
_CpwVcMplsOutboundIfIndex_Object = MibTableColumn
cpwVcMplsOutboundIfIndex = _CpwVcMplsOutboundIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 7),
    _CpwVcMplsOutboundIfIndex_Type()
)
cpwVcMplsOutboundIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundIfIndex.setDescription("In case of VC only (no outer tunnel), this object holds the ifIndex of the outbound port, otherwise set to zero.")
_CpwVcMplsOutboundRowStatus_Type = RowStatus
_CpwVcMplsOutboundRowStatus_Object = MibTableColumn
cpwVcMplsOutboundRowStatus = _CpwVcMplsOutboundRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 8),
    _CpwVcMplsOutboundRowStatus_Type()
)
cpwVcMplsOutboundRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundRowStatus.setDescription("For creating, modifying, and deleting this row.")
_CpwVcMplsOutboundStorageType_Type = StorageType
_CpwVcMplsOutboundStorageType_Object = MibTableColumn
cpwVcMplsOutboundStorageType = _CpwVcMplsOutboundStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 3, 1, 9),
    _CpwVcMplsOutboundStorageType_Type()
)
cpwVcMplsOutboundStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundStorageType.setDescription("This variable indicates the storage type for this object.")


class _CpwVcMplsInboundIndexNext_Type(Unsigned32):
    """Custom type cpwVcMplsInboundIndexNext based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpwVcMplsInboundIndexNext_Type.__name__ = "Unsigned32"
_CpwVcMplsInboundIndexNext_Object = MibScalar
cpwVcMplsInboundIndexNext = _CpwVcMplsInboundIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 4),
    _CpwVcMplsInboundIndexNext_Type()
)
cpwVcMplsInboundIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcMplsInboundIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundIndexNext.setDescription("This object contains an appropriate value to be used for cpwVcMplsInboundIndex when creating entries in the cpwVcMplsInboundTable. The value 0 indicates that no unassigned entries are available. To obtain the cpwVcMplsInboundIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. After each retrieval, the agent should modify the value to the next unassigned index, however the agent MUST NOT assume such retrieval will be done for each row created.")
_CpwVcMplsInboundTable_Object = MibTable
cpwVcMplsInboundTable = _CpwVcMplsInboundTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5)
)
if mibBuilder.loadTexts:
    cpwVcMplsInboundTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTable.setDescription("This table associates VCs using MPLS PSN with the inbound MPLS tunnels (i.e. for packets coming from the PSN), if such association is desired (mainly for security reasons).")
_CpwVcMplsInboundEntry_Object = MibTableRow
cpwVcMplsInboundEntry = _CpwVcMplsInboundEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1)
)
cpwVcMplsInboundEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundIndex"),
)
if mibBuilder.loadTexts:
    cpwVcMplsInboundEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundEntry.setDescription("A row in this table represents a link between PW VCs (that require MPLS tunnels) and MPLS tunnel for packets arriving from the PSN. This table is indexed by the set of indexes used to identify the VC - cpwVcIndex and an additional index enabling multiple rows for the same VC index. Note that the first entry for each VC can be indexed by cpwVcMplsOutboundIndex equal zero without a need for retrieval of cpwVcMplsInboundIndexNext. An entry is created in this table either automatically by the local agent or created manually by the operator in cases that strict mode is required. Note that the control messages contain VC ID and VC type, which together with the remote IP address identify the cpwVcIndex in the local node. This table points to the appropriate MPLS MIB. In the case of MPLS-TE, the 4 variables relevant to the indexing of a TE MPLS tunnel are set as in Srinivasan, et al, <draft- ietf-mpls-te-mib>. In case of non-TE MPLS tunnel (an outer tunnel label assigned by LDP or manually) the table points to the XC entry in the MPLS-LSR-MIB as in Srinivasan, et al, <draft- ietf-mpls-lsr-mib>. Each VC may have multiple rows in this tables if protection is available at the outer tunnel level, each row may be of different type except for VC only, on which only rows with ifIndex of the port are allowed. ")


class _CpwVcMplsInboundIndex_Type(Unsigned32):
    """Custom type cpwVcMplsInboundIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpwVcMplsInboundIndex_Type.__name__ = "Unsigned32"
_CpwVcMplsInboundIndex_Object = MibTableColumn
cpwVcMplsInboundIndex = _CpwVcMplsInboundIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 1),
    _CpwVcMplsInboundIndex_Type()
)
cpwVcMplsInboundIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsInboundIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundIndex.setDescription("Arbitrary index for enabling multiple rows per VC in this table. Next available free index can be retrieved using cpwVcMplsInboundIndexNext. ")
_CpwVcMplsInboundLsrXcIndex_Type = Unsigned32
_CpwVcMplsInboundLsrXcIndex_Object = MibTableColumn
cpwVcMplsInboundLsrXcIndex = _CpwVcMplsInboundLsrXcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 2),
    _CpwVcMplsInboundLsrXcIndex_Type()
)
cpwVcMplsInboundLsrXcIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundLsrXcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundLsrXcIndex.setDescription("If the outer label is defined in the MPL-LSR-MIB, i.e. set by LDP or manually, this object points to the XC index of the outer tunnel. Otherwise, it is set to zero.")
_CpwVcMplsInboundTunnelIndex_Type = MplsTunnelIndex
_CpwVcMplsInboundTunnelIndex_Object = MibTableColumn
cpwVcMplsInboundTunnelIndex = _CpwVcMplsInboundTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 3),
    _CpwVcMplsInboundTunnelIndex_Type()
)
cpwVcMplsInboundTunnelIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelIndex.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsInboundTunnelInstance_Type = MplsTunnelInstanceIndex
_CpwVcMplsInboundTunnelInstance_Object = MibTableColumn
cpwVcMplsInboundTunnelInstance = _CpwVcMplsInboundTunnelInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 4),
    _CpwVcMplsInboundTunnelInstance_Type()
)
cpwVcMplsInboundTunnelInstance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelInstance.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelInstance.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsInboundTunnelLclLSR_Type = MplsLsrIdentifier
_CpwVcMplsInboundTunnelLclLSR_Object = MibTableColumn
cpwVcMplsInboundTunnelLclLSR = _CpwVcMplsInboundTunnelLclLSR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 5),
    _CpwVcMplsInboundTunnelLclLSR_Type()
)
cpwVcMplsInboundTunnelLclLSR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelLclLSR.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelLclLSR.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsInboundTunnelPeerLSR_Type = MplsLsrIdentifier
_CpwVcMplsInboundTunnelPeerLSR_Object = MibTableColumn
cpwVcMplsInboundTunnelPeerLSR = _CpwVcMplsInboundTunnelPeerLSR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 6),
    _CpwVcMplsInboundTunnelPeerLSR_Type()
)
cpwVcMplsInboundTunnelPeerLSR.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelPeerLSR.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundTunnelPeerLSR.setDescription("Part of set of indexes for outbound tunnel in the case of MPLS-TE outer tunnel, otherwise set to zero.")
_CpwVcMplsInboundIfIndex_Type = InterfaceIndexOrZero
_CpwVcMplsInboundIfIndex_Object = MibTableColumn
cpwVcMplsInboundIfIndex = _CpwVcMplsInboundIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 7),
    _CpwVcMplsInboundIfIndex_Type()
)
cpwVcMplsInboundIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundIfIndex.setDescription("In case of VC only (no outer tunnel), this object holds the ifIndex of the inbound port, otherwise set to zero.")
_CpwVcMplsInboundRowStatus_Type = RowStatus
_CpwVcMplsInboundRowStatus_Object = MibTableColumn
cpwVcMplsInboundRowStatus = _CpwVcMplsInboundRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 8),
    _CpwVcMplsInboundRowStatus_Type()
)
cpwVcMplsInboundRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundRowStatus.setDescription("For creating, modifying, and deleting this row.")
_CpwVcMplsInboundStorageType_Type = StorageType
_CpwVcMplsInboundStorageType_Object = MibTableColumn
cpwVcMplsInboundStorageType = _CpwVcMplsInboundStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 5, 1, 9),
    _CpwVcMplsInboundStorageType_Type()
)
cpwVcMplsInboundStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcMplsInboundStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundStorageType.setDescription("This variable indicates the storage type for this row.")
_CpwVcMplsNonTeMappingTable_Object = MibTable
cpwVcMplsNonTeMappingTable = _CpwVcMplsNonTeMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 6)
)
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingTable.setDescription("This table maps an inbound/outbound Tunnel to a VC in non- TE applications.")
_CpwVcMplsNonTeMappingEntry_Object = MibTableRow
cpwVcMplsNonTeMappingEntry = _CpwVcMplsNonTeMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 6, 1)
)
cpwVcMplsNonTeMappingEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsNonTeMappingTunnelDirection"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsNonTeMappingXcTunnelIndex"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsNonTeMappingIfIndex"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsNonTeMappingVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingEntry.setDescription("A row in this table represents the association between the PW VC and it's non TE MPLS outer Tunnel it's physical interface if there is no outer tunnel (VC only). An application can use this table to quickly retrieve the PW carried over specific non-TE MPLS outer tunnel or physical interface. The table in indexed by the XC index for MPLS Non-TE tunnel, or ifIndex of the port in VC only case, the direction of the VC in the specific entry and the VCIndex. The same table is used in both inbound and outbound directions, but in a different row for each direction. If the inbound association is not known, no rows should exist for it. Rows are created by the local agent when all the association data is available for display.")


class _CpwVcMplsNonTeMappingTunnelDirection_Type(Integer32):
    """Custom type cpwVcMplsNonTeMappingTunnelDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("outbound", 1),
          ("inbound", 2))
    )


_CpwVcMplsNonTeMappingTunnelDirection_Type.__name__ = "Integer32"
_CpwVcMplsNonTeMappingTunnelDirection_Object = MibTableColumn
cpwVcMplsNonTeMappingTunnelDirection = _CpwVcMplsNonTeMappingTunnelDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 6, 1, 1),
    _CpwVcMplsNonTeMappingTunnelDirection_Type()
)
cpwVcMplsNonTeMappingTunnelDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingTunnelDirection.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingTunnelDirection.setDescription("Identifies if the row represent an outbound or inbound mapping.")


class _CpwVcMplsNonTeMappingXcTunnelIndex_Type(Unsigned32):
    """Custom type cpwVcMplsNonTeMappingXcTunnelIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CpwVcMplsNonTeMappingXcTunnelIndex_Type.__name__ = "Unsigned32"
_CpwVcMplsNonTeMappingXcTunnelIndex_Object = MibTableColumn
cpwVcMplsNonTeMappingXcTunnelIndex = _CpwVcMplsNonTeMappingXcTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 6, 1, 2),
    _CpwVcMplsNonTeMappingXcTunnelIndex_Type()
)
cpwVcMplsNonTeMappingXcTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingXcTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingXcTunnelIndex.setDescription("Index for the conceptual XC row identifying Tunnel to VC mappings when the outer tunnel is created by the MPLS-LSR- MIB, Zero otherwise.")
_CpwVcMplsNonTeMappingIfIndex_Type = InterfaceIndexOrZero
_CpwVcMplsNonTeMappingIfIndex_Object = MibTableColumn
cpwVcMplsNonTeMappingIfIndex = _CpwVcMplsNonTeMappingIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 6, 1, 3),
    _CpwVcMplsNonTeMappingIfIndex_Type()
)
cpwVcMplsNonTeMappingIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingIfIndex.setDescription("Identify the port on which the VC is carried for VC only case.")
_CpwVcMplsNonTeMappingVcIndex_Type = CpwVcIndexType
_CpwVcMplsNonTeMappingVcIndex_Object = MibTableColumn
cpwVcMplsNonTeMappingVcIndex = _CpwVcMplsNonTeMappingVcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 6, 1, 4),
    _CpwVcMplsNonTeMappingVcIndex_Type()
)
cpwVcMplsNonTeMappingVcIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingVcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsNonTeMappingVcIndex.setDescription("The value that represent the VC in the cpwVcTable.")
_CpwVcMplsTeMappingTable_Object = MibTable
cpwVcMplsTeMappingTable = _CpwVcMplsTeMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7)
)
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTable.setDescription("This table maps an inbound/outbound Tunnel to a VC in MPLS-TE applications.")
_CpwVcMplsTeMappingEntry_Object = MibTableRow
cpwVcMplsTeMappingEntry = _CpwVcMplsTeMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1)
)
cpwVcMplsTeMappingEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingTunnelDirection"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingTunnelIndex"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingTunnelInstance"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingTunnelPeerLsrID"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingTunnelLocalLsrID"),
    (0, "CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingEntry.setDescription("A row in this table represents the association between a PW VC and it's MPLS-TE outer Tunnel. An application can use this table to quickly retrieve the PW carried over specific TE MPLS outer tunnel. The table in indexed by the 4 indexes of a TE tunnel, the direction of the VC specific entry and the VcIndex. The same table is used in both inbound and outbound directions, a different row for each direction. If the inbound association is not known, no rows should exist for it. Rows are created by the local agent when all the association data is available for display.")


class _CpwVcMplsTeMappingTunnelDirection_Type(Integer32):
    """Custom type cpwVcMplsTeMappingTunnelDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("outbound", 1),
          ("inbound", 2))
    )


_CpwVcMplsTeMappingTunnelDirection_Type.__name__ = "Integer32"
_CpwVcMplsTeMappingTunnelDirection_Object = MibTableColumn
cpwVcMplsTeMappingTunnelDirection = _CpwVcMplsTeMappingTunnelDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1, 1),
    _CpwVcMplsTeMappingTunnelDirection_Type()
)
cpwVcMplsTeMappingTunnelDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelDirection.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelDirection.setDescription("Identifies if the row represent an outbound or inbound mapping.")
_CpwVcMplsTeMappingTunnelIndex_Type = MplsTunnelIndex
_CpwVcMplsTeMappingTunnelIndex_Object = MibTableColumn
cpwVcMplsTeMappingTunnelIndex = _CpwVcMplsTeMappingTunnelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1, 2),
    _CpwVcMplsTeMappingTunnelIndex_Type()
)
cpwVcMplsTeMappingTunnelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelIndex.setDescription("Primary index for the conceptual row identifying the MPLS-TE tunnel.")
_CpwVcMplsTeMappingTunnelInstance_Type = MplsTunnelInstanceIndex
_CpwVcMplsTeMappingTunnelInstance_Object = MibTableColumn
cpwVcMplsTeMappingTunnelInstance = _CpwVcMplsTeMappingTunnelInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1, 3),
    _CpwVcMplsTeMappingTunnelInstance_Type()
)
cpwVcMplsTeMappingTunnelInstance.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelInstance.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelInstance.setDescription("Identifies an instance of the MPLS-TE tunnel.")
_CpwVcMplsTeMappingTunnelPeerLsrID_Type = MplsLsrIdentifier
_CpwVcMplsTeMappingTunnelPeerLsrID_Object = MibTableColumn
cpwVcMplsTeMappingTunnelPeerLsrID = _CpwVcMplsTeMappingTunnelPeerLsrID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1, 4),
    _CpwVcMplsTeMappingTunnelPeerLsrID_Type()
)
cpwVcMplsTeMappingTunnelPeerLsrID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelPeerLsrID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelPeerLsrID.setDescription("Identifies an Peer LSR when the outer tunnel is MPLS-TE based.")
_CpwVcMplsTeMappingTunnelLocalLsrID_Type = MplsLsrIdentifier
_CpwVcMplsTeMappingTunnelLocalLsrID_Object = MibTableColumn
cpwVcMplsTeMappingTunnelLocalLsrID = _CpwVcMplsTeMappingTunnelLocalLsrID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1, 5),
    _CpwVcMplsTeMappingTunnelLocalLsrID_Type()
)
cpwVcMplsTeMappingTunnelLocalLsrID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelLocalLsrID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingTunnelLocalLsrID.setDescription("Identifies the local LSR.")
_CpwVcMplsTeMappingVcIndex_Type = CpwVcIndexType
_CpwVcMplsTeMappingVcIndex_Object = MibTableColumn
cpwVcMplsTeMappingVcIndex = _CpwVcMplsTeMappingVcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 1, 7, 1, 6),
    _CpwVcMplsTeMappingVcIndex_Type()
)
cpwVcMplsTeMappingVcIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingVcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsTeMappingVcIndex.setDescription("The value that represent the VC in the cpwVcTable.")
_CpwVcMplsConformance_ObjectIdentity = ObjectIdentity
cpwVcMplsConformance = _CpwVcMplsConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2)
)
_CpwVcMplsGroups_ObjectIdentity = ObjectIdentity
cpwVcMplsGroups = _CpwVcMplsGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 1)
)
_CpwVcMplsCompliances_ObjectIdentity = ObjectIdentity
cpwVcMplsCompliances = _CpwVcMplsCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 2)
)

# Managed Objects groups

cpwVcMplsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 1, 1)
)
cpwVcMplsGroup.setObjects(
      *(("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsMplsType"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsExpBitsMode"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsExpBits"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTtl"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsLocalLdpID"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsLocalLdpEntityID"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsPeerLdpID"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsStorageType"))
)
if mibBuilder.loadTexts:
    cpwVcMplsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsGroup.setDescription("Collection of objects needed for PW VC over MPLS PSN configuration.")

cpwVcMplsOutboundGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 1, 2)
)
cpwVcMplsOutboundGroup.setObjects(
      *(("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundIndexNext"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundLsrXcIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundTunnelIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundTunnelInstance"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundTunnelLclLSR"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundTunnelPeerLSR"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundIfIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundRowStatus"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundStorageType"))
)
if mibBuilder.loadTexts:
    cpwVcMplsOutboundGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsOutboundGroup.setDescription("Collection of objects needed for outbound association of VC and MPLS tunnel.")

cpwVcMplsInboundGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 1, 3)
)
cpwVcMplsInboundGroup.setObjects(
      *(("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundIndexNext"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundLsrXcIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundTunnelIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundTunnelInstance"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundTunnelLclLSR"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundTunnelPeerLSR"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundIfIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundRowStatus"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundStorageType"))
)
if mibBuilder.loadTexts:
    cpwVcMplsInboundGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsInboundGroup.setDescription("Collection of objects needed for inbound association of VC and MPLS tunnel. This group is mandatory if strict mode is implemented.")

cpwVcMplsMappingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 1, 4)
)
cpwVcMplsMappingGroup.setObjects(
      *(("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsNonTeMappingVcIndex"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsTeMappingVcIndex"))
)
if mibBuilder.loadTexts:
    cpwVcMplsMappingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMplsMappingGroup.setDescription("Collection of objects used for mapping of tunnels and VC labels to VC index.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cpwMplsModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 107, 2, 2, 1)
)
cpwMplsModuleCompliance.setObjects(
      *(("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsGroup"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsOutboundGroup"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsMappingGroup"),
        ("CISCO-IETF-PW-MPLS-MIB", "cpwVcMplsInboundGroup"))
)
if mibBuilder.loadTexts:
    cpwMplsModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwMplsModuleCompliance.setDescription("The compliance statement for agent that support PW over MPLS PSN operation.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PW-MPLS-MIB",
    **{"cpwVcMplsMIB": cpwVcMplsMIB,
       "cpwVcMplsNotifications": cpwVcMplsNotifications,
       "cpwVcMplsNotifyPrefix": cpwVcMplsNotifyPrefix,
       "cpwVcMplsObjects": cpwVcMplsObjects,
       "cpwVcMplsTable": cpwVcMplsTable,
       "cpwVcMplsEntry": cpwVcMplsEntry,
       "cpwVcMplsMplsType": cpwVcMplsMplsType,
       "cpwVcMplsExpBitsMode": cpwVcMplsExpBitsMode,
       "cpwVcMplsExpBits": cpwVcMplsExpBits,
       "cpwVcMplsTtl": cpwVcMplsTtl,
       "cpwVcMplsLocalLdpID": cpwVcMplsLocalLdpID,
       "cpwVcMplsLocalLdpEntityID": cpwVcMplsLocalLdpEntityID,
       "cpwVcMplsPeerLdpID": cpwVcMplsPeerLdpID,
       "cpwVcMplsStorageType": cpwVcMplsStorageType,
       "cpwVcMplsOutboundIndexNext": cpwVcMplsOutboundIndexNext,
       "cpwVcMplsOutboundTable": cpwVcMplsOutboundTable,
       "cpwVcMplsOutboundEntry": cpwVcMplsOutboundEntry,
       "cpwVcMplsOutboundIndex": cpwVcMplsOutboundIndex,
       "cpwVcMplsOutboundLsrXcIndex": cpwVcMplsOutboundLsrXcIndex,
       "cpwVcMplsOutboundTunnelIndex": cpwVcMplsOutboundTunnelIndex,
       "cpwVcMplsOutboundTunnelInstance": cpwVcMplsOutboundTunnelInstance,
       "cpwVcMplsOutboundTunnelLclLSR": cpwVcMplsOutboundTunnelLclLSR,
       "cpwVcMplsOutboundTunnelPeerLSR": cpwVcMplsOutboundTunnelPeerLSR,
       "cpwVcMplsOutboundIfIndex": cpwVcMplsOutboundIfIndex,
       "cpwVcMplsOutboundRowStatus": cpwVcMplsOutboundRowStatus,
       "cpwVcMplsOutboundStorageType": cpwVcMplsOutboundStorageType,
       "cpwVcMplsInboundIndexNext": cpwVcMplsInboundIndexNext,
       "cpwVcMplsInboundTable": cpwVcMplsInboundTable,
       "cpwVcMplsInboundEntry": cpwVcMplsInboundEntry,
       "cpwVcMplsInboundIndex": cpwVcMplsInboundIndex,
       "cpwVcMplsInboundLsrXcIndex": cpwVcMplsInboundLsrXcIndex,
       "cpwVcMplsInboundTunnelIndex": cpwVcMplsInboundTunnelIndex,
       "cpwVcMplsInboundTunnelInstance": cpwVcMplsInboundTunnelInstance,
       "cpwVcMplsInboundTunnelLclLSR": cpwVcMplsInboundTunnelLclLSR,
       "cpwVcMplsInboundTunnelPeerLSR": cpwVcMplsInboundTunnelPeerLSR,
       "cpwVcMplsInboundIfIndex": cpwVcMplsInboundIfIndex,
       "cpwVcMplsInboundRowStatus": cpwVcMplsInboundRowStatus,
       "cpwVcMplsInboundStorageType": cpwVcMplsInboundStorageType,
       "cpwVcMplsNonTeMappingTable": cpwVcMplsNonTeMappingTable,
       "cpwVcMplsNonTeMappingEntry": cpwVcMplsNonTeMappingEntry,
       "cpwVcMplsNonTeMappingTunnelDirection": cpwVcMplsNonTeMappingTunnelDirection,
       "cpwVcMplsNonTeMappingXcTunnelIndex": cpwVcMplsNonTeMappingXcTunnelIndex,
       "cpwVcMplsNonTeMappingIfIndex": cpwVcMplsNonTeMappingIfIndex,
       "cpwVcMplsNonTeMappingVcIndex": cpwVcMplsNonTeMappingVcIndex,
       "cpwVcMplsTeMappingTable": cpwVcMplsTeMappingTable,
       "cpwVcMplsTeMappingEntry": cpwVcMplsTeMappingEntry,
       "cpwVcMplsTeMappingTunnelDirection": cpwVcMplsTeMappingTunnelDirection,
       "cpwVcMplsTeMappingTunnelIndex": cpwVcMplsTeMappingTunnelIndex,
       "cpwVcMplsTeMappingTunnelInstance": cpwVcMplsTeMappingTunnelInstance,
       "cpwVcMplsTeMappingTunnelPeerLsrID": cpwVcMplsTeMappingTunnelPeerLsrID,
       "cpwVcMplsTeMappingTunnelLocalLsrID": cpwVcMplsTeMappingTunnelLocalLsrID,
       "cpwVcMplsTeMappingVcIndex": cpwVcMplsTeMappingVcIndex,
       "cpwVcMplsConformance": cpwVcMplsConformance,
       "cpwVcMplsGroups": cpwVcMplsGroups,
       "cpwVcMplsGroup": cpwVcMplsGroup,
       "cpwVcMplsOutboundGroup": cpwVcMplsOutboundGroup,
       "cpwVcMplsInboundGroup": cpwVcMplsInboundGroup,
       "cpwVcMplsMappingGroup": cpwVcMplsMappingGroup,
       "cpwVcMplsCompliances": cpwVcMplsCompliances,
       "cpwMplsModuleCompliance": cpwMplsModuleCompliance}
)
