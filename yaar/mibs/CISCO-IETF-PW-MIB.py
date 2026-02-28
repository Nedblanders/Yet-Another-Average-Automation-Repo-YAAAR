# SNMP MIB module (CISCO-IETF-PW-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PW-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:39 2026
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

(CpwGroupID,
 CpwOperStatus,
 CpwVcIDType,
 CpwVcIndexType,
 CpwVcType) = mibBuilder.importSymbols(
    "CISCO-IETF-PW-TC-MIB",
    "CpwGroupID",
    "CpwOperStatus",
    "CpwVcIDType",
    "CpwVcIndexType",
    "CpwVcType")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

cpwVcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 106)
)
if mibBuilder.loadTexts:
    cpwVcMIB.setRevisions(
        ("2004-03-17 12:00",
         "2003-02-26 12:00",
         "2002-05-26 12:00",
         "2002-01-30 12:00",
         "2001-11-07 12:00",
         "2001-07-11 12:00")
    )
if mibBuilder.loadTexts:
    cpwVcMIB.setLastUpdated("200403171200Z")
if mibBuilder.loadTexts:
    cpwVcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cpwVcMIB.setContactInfo(" Thomas D. Nadeau Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01824 Tel: +1-978-497-3051 Email: tnadeau@cisco.com MPLS MIB Development Team Postal: Cisco Systems, Inc. 250 Apollo Drive Chelmsford, MA 01924 Tel: +1-978-497-3989 Email: ch-mpls-mib-dev@cisco.com ")
if mibBuilder.loadTexts:
    cpwVcMIB.setDescription("This MIB contains managed object definitions for Pseudo Wire operation as in: Pate, P., et al, <draft-ietf-pwe3- framework>, Xiao, X., et al, <draft-ietf-pwe3- requirements>, Martini, L., et al, <draft-martini- l2circuit-trans-mpls>, and Martini, L., et al, <draft-martini-l2circuit-encap-mpls>. The indexes for this MIB are also used to index the PSN- specific tables and the VC-specific tables. The VC Type dictates which VC-specific MIB to use. For example, a 'cep' VC Type requires the use the configuration and status tables within the CEP-MIB. This MIB enable the use of any underlying packet switched network (PSN). Specific tables for the MPLS PSN is currently defined in a separate CISCO-IETF-PW-MPLS-MIB. Tables to support other PSNs (IP, L2TP for example) will be added to this MIB in future revisions. At the time of publication of this version, there are no PWE3 WG documents for all features and objects in this MIB, and the MIB is therefore subject to change based on the WG progress.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CpwVcObjects_ObjectIdentity = ObjectIdentity
cpwVcObjects = _CpwVcObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1)
)
_CpwVcIndexNext_Type = Unsigned32
_CpwVcIndexNext_Object = MibScalar
cpwVcIndexNext = _CpwVcIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 1),
    _CpwVcIndexNext_Type()
)
cpwVcIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIndexNext.setDescription("This object contains an appropriate value to be used for cpwVcIndex when creating entries in the cpwVcTable. The value 0 indicates that no unassigned entries are available. To obtain the value of cpwVcIndex for a new entry in the cpwVcTable, the manager issues a management protocol retrieval operation to obtain the current value of cpwVcIndex. After each retrieval operation, the agent should modify the value to reflect the next unassigned index. After a manager retrieves a value the agent will determine through its local policy when this index value will be made available for reuse.")
_CpwVcTable_Object = MibTable
cpwVcTable = _CpwVcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2)
)
if mibBuilder.loadTexts:
    cpwVcTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcTable.setDescription("This table specifies information for connecting various emulated services to various tunnel type.")
_CpwVcEntry_Object = MibTableRow
cpwVcEntry = _CpwVcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1)
)
cpwVcEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcEntry.setDescription("A row in this table represents an emulated virtual connection (VC) across a packet network. It is indexed by cpwVcIndex, which uniquely identifying a singular connection. ")
_CpwVcIndex_Type = CpwVcIndexType
_CpwVcIndex_Object = MibTableColumn
cpwVcIndex = _CpwVcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 1),
    _CpwVcIndex_Type()
)
cpwVcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIndex.setDescription("Index for the conceptual row identifying a VC within this PW Emulation VC table.")
_CpwVcType_Type = CpwVcType
_CpwVcType_Object = MibTableColumn
cpwVcType = _CpwVcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 2),
    _CpwVcType_Type()
)
cpwVcType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcType.setDescription("This value indicate the service to be carried over this VC. Note: the exact set of VC types is yet to be worked out by the WG. ")


class _CpwVcOwner_Type(Integer32):
    """Custom type cpwVcOwner based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("maintenanceProtocol", 2),
          ("other", 3))
    )


_CpwVcOwner_Type.__name__ = "Integer32"
_CpwVcOwner_Object = MibTableColumn
cpwVcOwner = _CpwVcOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 3),
    _CpwVcOwner_Type()
)
cpwVcOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcOwner.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcOwner.setDescription("Set by the operator to indicate the protocol responsible for establishing this VC. Value 'manual' is used in all cases where no maintenance protocol (PW signaling) is used to set-up the VC, i.e. require configuration of entries in the VC tables including VC labels, etc. The value 'maintenanceProtocol' is used in case of standard signaling of the VC for the specific PSN, for example LDP for MPLS PSN as specified in <draft- draft-martini- l2circuit-trans-mpls> or L2TP control protocol. Value 'other' is used for other types of signaling.")


class _CpwVcPsnType_Type(Integer32):
    """Custom type cpwVcPsnType based on Integer32"""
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
        *(("mpls", 1),
          ("l2tp", 2),
          ("ip", 3),
          ("mplsOverIp", 4),
          ("gre", 5),
          ("other", 6))
    )


_CpwVcPsnType_Type.__name__ = "Integer32"
_CpwVcPsnType_Object = MibTableColumn
cpwVcPsnType = _CpwVcPsnType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 4),
    _CpwVcPsnType_Type()
)
cpwVcPsnType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcPsnType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPsnType.setDescription("Set by the operator to indicate the PSN type on which this VC will be carried. Based on this object, the relevant PSN table entries are created in the in the PSN specific MIB modules. For example, if mpls(1) is defined, the agent create an entry in cpwVcMplsTable, which further define the MPLS PSN configuration. Note: the exact set of PSN types is yet to be worked out by the WG. ")


class _CpwVcSetUpPriority_Type(Integer32):
    """Custom type cpwVcSetUpPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CpwVcSetUpPriority_Type.__name__ = "Integer32"
_CpwVcSetUpPriority_Object = MibTableColumn
cpwVcSetUpPriority = _CpwVcSetUpPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 5),
    _CpwVcSetUpPriority_Type()
)
cpwVcSetUpPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcSetUpPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcSetUpPriority.setDescription("This object define the relative set-up priority of the VC in a lowest-to-highest fashion, where 0 is the highest priority. VCs with the same priority are treated with equal priority. Dropped VC will be set 'dormant' (as indicated in cpwVcOperStatus). This value is significant if there are competing resources between VCs and the implementation support this feature. If not supported or not relevant, the value of zero MUST be used.")


class _CpwVcHoldingPriority_Type(Integer32):
    """Custom type cpwVcHoldingPriority based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CpwVcHoldingPriority_Type.__name__ = "Integer32"
_CpwVcHoldingPriority_Object = MibTableColumn
cpwVcHoldingPriority = _CpwVcHoldingPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 6),
    _CpwVcHoldingPriority_Type()
)
cpwVcHoldingPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcHoldingPriority.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcHoldingPriority.setDescription("This object define the relative holding priority of the VC in a lowest-to-highest fashion, where 0 is the highest priority. VCs with the same priority are treated with equal priority. Dropped VC will be set 'dormant' (as indicated in cpwVcOperStatus). This value is significant if there are competing resources between VCs and the implementation support this feature. If not supported or not relevant, the value of zero MUST be used.")


class _CpwVcInboundMode_Type(Integer32):
    """Custom type cpwVcInboundMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loose", 1),
          ("strict", 2))
    )


_CpwVcInboundMode_Type.__name__ = "Integer32"
_CpwVcInboundMode_Object = MibTableColumn
cpwVcInboundMode = _CpwVcInboundMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 7),
    _CpwVcInboundMode_Type()
)
cpwVcInboundMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcInboundMode.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcInboundMode.setDescription("This object is used to enable greater security for implementation that use per platform VC label space. In strict mode, packets coming from the PSN are accepted only from tunnels that are associated to the same VC via the inbound tunnel table in the case of MPLS, or as identified by the source IP address in case of L2TP or IP PSN. The entries in the inbound tunnel table are either explicitly configured or implicitly known by the maintenance protocol used for VC set-up. If such association is not known, not configured or not desired, loose mode should be configured, and the node should accept the packet based on the VC label only regardless of the outer tunnel used to carry the VC.")


class _CpwVcPeerAddrType_Type(InetAddressType):
    """Custom type cpwVcPeerAddrType based on InetAddressType"""
    defaultValue = 1


_CpwVcPeerAddrType_Type.__name__ = "InetAddressType"
_CpwVcPeerAddrType_Object = MibTableColumn
cpwVcPeerAddrType = _CpwVcPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 8),
    _CpwVcPeerAddrType_Type()
)
cpwVcPeerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerAddrType.setDescription("Denotes the address type of the peer node maintenance protocol (signaling) address if PW maintenance protocol is used for the VC creation. It should be set to 'unknown' if PE/PW maintenance protocol is not used, i.e. cpwVcOwner is set to 'manual'. ")
_CpwVcPeerAddr_Type = InetAddress
_CpwVcPeerAddr_Object = MibTableColumn
cpwVcPeerAddr = _CpwVcPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 9),
    _CpwVcPeerAddr_Type()
)
cpwVcPeerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerAddr.setDescription("This object contains the value of of the peer node address of the PW/PE maintenance protocol entity. This object should contain a value of 0 if not relevant (manual configuration of the VC).")
_CpwVcID_Type = CpwVcIDType
_CpwVcID_Object = MibTableColumn
cpwVcID = _CpwVcID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 10),
    _CpwVcID_Type()
)
cpwVcID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcID.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls>. and So, et al, <draft-so-pwe3-ethernet>. Note: as specified in l2circuit-trans: It is REQUIRED to assign the same VC ID, and VC type for a given circuit in both directions.")
if mibBuilder.loadTexts:
    cpwVcID.setDescription("Used in the outgoing VC ID field within the 'Virtual Circuit FEC Element' when LDP signaling is used or PW ID AVP for L2TP.")
_CpwVcLocalGroupID_Type = CpwGroupID
_CpwVcLocalGroupID_Object = MibTableColumn
cpwVcLocalGroupID = _CpwVcLocalGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 11),
    _CpwVcLocalGroupID_Type()
)
cpwVcLocalGroupID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcLocalGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcLocalGroupID.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet.txt>.")
if mibBuilder.loadTexts:
    cpwVcLocalGroupID.setDescription("Used in the Group ID field sent to the peer PWES within the maintenance protocol used for VC setup, zero if not used.")


class _CpwVcControlWord_Type(TruthValue):
    """Custom type cpwVcControlWord based on TruthValue"""
    defaultValue = 2


_CpwVcControlWord_Type.__name__ = "TruthValue"
_CpwVcControlWord_Object = MibTableColumn
cpwVcControlWord = _CpwVcControlWord_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 12),
    _CpwVcControlWord_Type()
)
cpwVcControlWord.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcControlWord.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcControlWord.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls>")
if mibBuilder.loadTexts:
    cpwVcControlWord.setDescription("Define if the control word will be sent with each packet by the local node.")


class _CpwVcLocalIfMtu_Type(Unsigned32):
    """Custom type cpwVcLocalIfMtu based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CpwVcLocalIfMtu_Type.__name__ = "Unsigned32"
_CpwVcLocalIfMtu_Object = MibTableColumn
cpwVcLocalIfMtu = _CpwVcLocalIfMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 13),
    _CpwVcLocalIfMtu_Type()
)
cpwVcLocalIfMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcLocalIfMtu.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcLocalIfMtu.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet>.")
if mibBuilder.loadTexts:
    cpwVcLocalIfMtu.setDescription("If not equal zero, the optional IfMtu object in the maintenance protocol will be sent with this value, representing the locally supported MTU size over the interface (or the virtual interface) associated with the VC.")


class _CpwVcLocalIfString_Type(TruthValue):
    """Custom type cpwVcLocalIfString based on TruthValue"""
    defaultValue = 2


_CpwVcLocalIfString_Type.__name__ = "TruthValue"
_CpwVcLocalIfString_Object = MibTableColumn
cpwVcLocalIfString = _CpwVcLocalIfString_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 14),
    _CpwVcLocalIfString_Type()
)
cpwVcLocalIfString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcLocalIfString.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcLocalIfString.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet.txt>.")
if mibBuilder.loadTexts:
    cpwVcLocalIfString.setDescription("Each VC is associated to an interface (or a virtual interface) in the ifTable of the node as part of the service configuration. This object defines if the maintenance protocol will send the interface's name as appears on the ifTable in the name object as part of the maintenance protocol. If set to false, the optional element will not be sent.")
_CpwVcRemoteGroupID_Type = CpwGroupID
_CpwVcRemoteGroupID_Object = MibTableColumn
cpwVcRemoteGroupID = _CpwVcRemoteGroupID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 15),
    _CpwVcRemoteGroupID_Type()
)
cpwVcRemoteGroupID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcRemoteGroupID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcRemoteGroupID.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet.txt>.")
if mibBuilder.loadTexts:
    cpwVcRemoteGroupID.setDescription("Obtained from the Group ID field as received via the maintenance protocol used for VC setup, zero if not used. Value of 0xFFFF shall be used if the object is yet to be defined by the VC maintenance protocol.")


class _CpwVcRemoteControlWord_Type(Integer32):
    """Custom type cpwVcRemoteControlWord based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noControlWord", 1),
          ("withControlWord", 2),
          ("notYetKnown", 3))
    )


_CpwVcRemoteControlWord_Type.__name__ = "Integer32"
_CpwVcRemoteControlWord_Object = MibTableColumn
cpwVcRemoteControlWord = _CpwVcRemoteControlWord_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 16),
    _CpwVcRemoteControlWord_Type()
)
cpwVcRemoteControlWord.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcRemoteControlWord.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcRemoteControlWord.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet.txt>.")
if mibBuilder.loadTexts:
    cpwVcRemoteControlWord.setDescription("If maintenance protocol is used for VC establishment, this parameter indicates the received status of the control word usage, i.e. if packets will be received with control word or not. The value of 'notYetKnown' is used while the maintenance protocol has not yet received the indication from the remote node. In manual configuration of the VC this parameters indicate to the local node what is the expected encapsulation for the received packets. ")
_CpwVcRemoteIfMtu_Type = Unsigned32
_CpwVcRemoteIfMtu_Object = MibTableColumn
cpwVcRemoteIfMtu = _CpwVcRemoteIfMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 17),
    _CpwVcRemoteIfMtu_Type()
)
cpwVcRemoteIfMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcRemoteIfMtu.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcRemoteIfMtu.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet.txt>.")
if mibBuilder.loadTexts:
    cpwVcRemoteIfMtu.setDescription("The remote interface MTU as (optionally) received from the remote node via the maintenance protocol. Should be zero if this parameter is not available or not used.")


class _CpwVcRemoteIfString_Type(SnmpAdminString):
    """Custom type cpwVcRemoteIfString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 80),
    )


_CpwVcRemoteIfString_Type.__name__ = "SnmpAdminString"
_CpwVcRemoteIfString_Object = MibTableColumn
cpwVcRemoteIfString = _CpwVcRemoteIfString_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 18),
    _CpwVcRemoteIfString_Type()
)
cpwVcRemoteIfString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcRemoteIfString.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcRemoteIfString.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> and So, et al, <draft-so-pwe3-ethernet>.")
if mibBuilder.loadTexts:
    cpwVcRemoteIfString.setDescription("Indicate the interface description string as received by the maintenance protocol, MUST be NULL string if not applicable or not known yet.")
_CpwVcOutboundVcLabel_Type = Unsigned32
_CpwVcOutboundVcLabel_Object = MibTableColumn
cpwVcOutboundVcLabel = _CpwVcOutboundVcLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 19),
    _CpwVcOutboundVcLabel_Type()
)
cpwVcOutboundVcLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcOutboundVcLabel.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcOutboundVcLabel.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> Townsley, et al, <draft-ietf-l2tpext-l2tp-base.txt>")
if mibBuilder.loadTexts:
    cpwVcOutboundVcLabel.setDescription("The VC label used in the outbound direction (i.e. toward the PSN). It may be set up manually if owner is 'manual' or automatically otherwise. Examples: For MPLS PSN, it represents the 20 bits of VC tag, for L2TP it represent the 32 bits Session ID. If the label is not yet known (signaling in process), the object should return a value of 0xFFFF.")
_CpwVcInboundVcLabel_Type = Unsigned32
_CpwVcInboundVcLabel_Object = MibTableColumn
cpwVcInboundVcLabel = _CpwVcInboundVcLabel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 20),
    _CpwVcInboundVcLabel_Type()
)
cpwVcInboundVcLabel.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcInboundVcLabel.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcInboundVcLabel.setReference("Martini, et al, <draft-martini-l2circuit-trans-mpls> Townsley, et al, <draft-ietf-l2tpext-l2tp-base.txt>")
if mibBuilder.loadTexts:
    cpwVcInboundVcLabel.setDescription("The VC label used in the inbound direction (i.e. packets received from the PSN. It may be set up manually if owner is 'manual' or automatically otherwise. Examples: For MPLS PSN, it represents the 20 bits of VC tag, for L2TP it represent the 32 bits Session ID. If the label is not yet known (signaling in process), the object should return a value of 0xFFFF.")
_CpwVcName_Type = SnmpAdminString
_CpwVcName_Object = MibTableColumn
cpwVcName = _CpwVcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 21),
    _CpwVcName_Type()
)
cpwVcName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcName.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcName.setDescription("The canonical name assigned to the VC.")
_CpwVcDescr_Type = SnmpAdminString
_CpwVcDescr_Object = MibTableColumn
cpwVcDescr = _CpwVcDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 22),
    _CpwVcDescr_Type()
)
cpwVcDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcDescr.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcDescr.setDescription("A textual string containing information about the VC. If there is no description this object contains a zero length string.")
_CpwVcCreateTime_Type = TimeStamp
_CpwVcCreateTime_Object = MibTableColumn
cpwVcCreateTime = _CpwVcCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 23),
    _CpwVcCreateTime_Type()
)
cpwVcCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcCreateTime.setDescription("System time when this VC was created.")
_CpwVcUpTime_Type = TimeTicks
_CpwVcUpTime_Object = MibTableColumn
cpwVcUpTime = _CpwVcUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 24),
    _CpwVcUpTime_Type()
)
cpwVcUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcUpTime.setDescription("Number of consecutive ticks this VC has been 'up' in both directions together (i.e. 'up' is observed in cpwVcOperStatus.)")


class _CpwVcAdminStatus_Type(Integer32):
    """Custom type cpwVcAdminStatus based on Integer32"""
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


_CpwVcAdminStatus_Type.__name__ = "Integer32"
_CpwVcAdminStatus_Object = MibTableColumn
cpwVcAdminStatus = _CpwVcAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 25),
    _CpwVcAdminStatus_Type()
)
cpwVcAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcAdminStatus.setDescription("The desired operational status of this VC.")
_CpwVcOperStatus_Type = CpwOperStatus
_CpwVcOperStatus_Object = MibTableColumn
cpwVcOperStatus = _CpwVcOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 26),
    _CpwVcOperStatus_Type()
)
cpwVcOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcOperStatus.setDescription("Indicates the actual combined operational status of this VC. It is 'up' if both cpwVcInboundOperStatus and cpwVcOutboundOperStatus are in 'up' state. For all other values, if the VCs in both directions are of the same value it reflects that value, otherwise it is set to the most severe status out of the two statuses. The order of severance from most severe to less severe is: unknown, notPresent, down, lowerLayerDown, dormant, testing, up. The operator may consult the per direction OperStatus for fault isolation per direction.")
_CpwVcInboundOperStatus_Type = CpwOperStatus
_CpwVcInboundOperStatus_Object = MibTableColumn
cpwVcInboundOperStatus = _CpwVcInboundOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 27),
    _CpwVcInboundOperStatus_Type()
)
cpwVcInboundOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcInboundOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcInboundOperStatus.setDescription("Indicates the actual operational status of this VC in the inbound direction. - down: if PW signaling has not yet finished, or indications available at the service level indicate that the VC is not passing packets. - testing: if AdminStatus at the VC level is set to test. - dormant: The VC is not available because of the required resources are occupied VC with higher priority VCs . - notPresent: Some component is missing to accomplish the set up of the VC. - lowerLayerDown: The underlying PSN is not in OperStatus 'up'. ")
_CpwVcOutboundOperStatus_Type = CpwOperStatus
_CpwVcOutboundOperStatus_Object = MibTableColumn
cpwVcOutboundOperStatus = _CpwVcOutboundOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 28),
    _CpwVcOutboundOperStatus_Type()
)
cpwVcOutboundOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcOutboundOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcOutboundOperStatus.setDescription("Indicates the actual operational status of this VC in the outbound direction - down: if PW signaling has not yet finished, or indications available at the service level indicate that the VC is not passing packets. - testing: if AdminStatus at the VC level is set to test. - dormant: The VC is not available because of the required resources are occupied VC with higher priority VCs . - notPresent: Some component is missing to accomplish the set up of the VC. - lowerLayerDown: The underlying PSN is not in OperStatus 'up'. ")


class _CpwVcTimeElapsed_Type(Integer32):
    """Custom type cpwVcTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 900),
    )


_CpwVcTimeElapsed_Type.__name__ = "Integer32"
_CpwVcTimeElapsed_Object = MibTableColumn
cpwVcTimeElapsed = _CpwVcTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 29),
    _CpwVcTimeElapsed_Type()
)
cpwVcTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcTimeElapsed.setDescription("The number of seconds, including partial seconds, that have elapsed since the beginning of the current measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _CpwVcValidIntervals_Type(Integer32):
    """Custom type cpwVcValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CpwVcValidIntervals_Type.__name__ = "Integer32"
_CpwVcValidIntervals_Object = MibTableColumn
cpwVcValidIntervals = _CpwVcValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 30),
    _CpwVcValidIntervals_Type()
)
cpwVcValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcValidIntervals.setDescription("The number of previous 15-minute intervals for which data was collected. An agent with PW capability must be capable of supporting at least n intervals. The minimum value of n is 4, The default of n is 32 and the maximum value of n is 96. The value will be <n> unless the measurement was (re-) started within the last (<n>*15) minutes, in which case the value will be the number of complete 15 minute intervals for which the agent has at least some data. In certain cases (e.g., in the case where the agent is a proxy) it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available. ")
_CpwVcRowStatus_Type = RowStatus
_CpwVcRowStatus_Object = MibTableColumn
cpwVcRowStatus = _CpwVcRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 31),
    _CpwVcRowStatus_Type()
)
cpwVcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcRowStatus.setDescription("For creating, modifying, and deleting this row.")
_CpwVcStorageType_Type = StorageType
_CpwVcStorageType_Object = MibTableColumn
cpwVcStorageType = _CpwVcStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 2, 1, 32),
    _CpwVcStorageType_Type()
)
cpwVcStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpwVcStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcStorageType.setDescription("This variable indicates the storage type for this object.")
_CpwVcPerfCurrentTable_Object = MibTable
cpwVcPerfCurrentTable = _CpwVcPerfCurrentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 3)
)
if mibBuilder.loadTexts:
    cpwVcPerfCurrentTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentTable.setDescription("This table provides per-VC performance information for the current interval.")
_CpwVcPerfCurrentEntry_Object = MibTableRow
cpwVcPerfCurrentEntry = _CpwVcPerfCurrentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 3, 1)
)
cpwVcPerfCurrentEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcPerfCurrentEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentEntry.setDescription("An entry in this table is created by the agent for every VC.")
_CpwVcPerfCurrentInHCPackets_Type = Counter64
_CpwVcPerfCurrentInHCPackets_Object = MibTableColumn
cpwVcPerfCurrentInHCPackets = _CpwVcPerfCurrentInHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 3, 1, 1),
    _CpwVcPerfCurrentInHCPackets_Type()
)
cpwVcPerfCurrentInHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentInHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentInHCPackets.setDescription("High capacity counter for number of packets received by the VC (from the PSN) in the current 15 minute interval.")
_CpwVcPerfCurrentInHCBytes_Type = Counter64
_CpwVcPerfCurrentInHCBytes_Object = MibTableColumn
cpwVcPerfCurrentInHCBytes = _CpwVcPerfCurrentInHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 3, 1, 2),
    _CpwVcPerfCurrentInHCBytes_Type()
)
cpwVcPerfCurrentInHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentInHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentInHCBytes.setDescription("High capacity counter for number of bytes received by the VC (from the PSN) in the current 15 minute interval.")
_CpwVcPerfCurrentOutHCPackets_Type = Counter64
_CpwVcPerfCurrentOutHCPackets_Object = MibTableColumn
cpwVcPerfCurrentOutHCPackets = _CpwVcPerfCurrentOutHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 3, 1, 3),
    _CpwVcPerfCurrentOutHCPackets_Type()
)
cpwVcPerfCurrentOutHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentOutHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentOutHCPackets.setDescription("High capacity counter for number of packets forwarded by the VC (to the PSN) in the current 15 minute interval.")
_CpwVcPerfCurrentOutHCBytes_Type = Counter64
_CpwVcPerfCurrentOutHCBytes_Object = MibTableColumn
cpwVcPerfCurrentOutHCBytes = _CpwVcPerfCurrentOutHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 3, 1, 4),
    _CpwVcPerfCurrentOutHCBytes_Type()
)
cpwVcPerfCurrentOutHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentOutHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfCurrentOutHCBytes.setDescription("High capacity counter for number of bytes forwarded by the VC (to the PSN) in the current 15 minute interval.")
_CpwVcPerfIntervalTable_Object = MibTable
cpwVcPerfIntervalTable = _CpwVcPerfIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4)
)
if mibBuilder.loadTexts:
    cpwVcPerfIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalTable.setDescription("This table provides per-VC performance information for each interval.")
_CpwVcPerfIntervalEntry_Object = MibTableRow
cpwVcPerfIntervalEntry = _CpwVcPerfIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1)
)
cpwVcPerfIntervalEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcPerfIntervalNumber"),
)
if mibBuilder.loadTexts:
    cpwVcPerfIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalEntry.setDescription("An entry in this table is created agent for every VC.")


class _CpwVcPerfIntervalNumber_Type(Integer32):
    """Custom type cpwVcPerfIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CpwVcPerfIntervalNumber_Type.__name__ = "Integer32"
_CpwVcPerfIntervalNumber_Object = MibTableColumn
cpwVcPerfIntervalNumber = _CpwVcPerfIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 1),
    _CpwVcPerfIntervalNumber_Type()
)
cpwVcPerfIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalNumber.setReference("Tesink, K. 'Definitions of Managed Objects for the SONET/SDH Interface Type', RFC 2558")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalNumber.setDescription("A number N, between 1 and 96, which identifies the interval for which the set of statistics is available. The interval identified by 1 is the most recently completed 15 minute interval, and the interval identified by N is the interval immediately preceding the one identified by N-1. The minimum range of N is 1 through 4. The default range is 1 to 32. The maximum range of N is 1 through 96. ")
_CpwVcPerfIntervalValidData_Type = TruthValue
_CpwVcPerfIntervalValidData_Object = MibTableColumn
cpwVcPerfIntervalValidData = _CpwVcPerfIntervalValidData_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 2),
    _CpwVcPerfIntervalValidData_Type()
)
cpwVcPerfIntervalValidData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalValidData.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalValidData.setDescription("This variable indicates if the data for this interval is valid.")
_CpwVcPerfIntervalTimeElapsed_Type = Integer32
_CpwVcPerfIntervalTimeElapsed_Object = MibTableColumn
cpwVcPerfIntervalTimeElapsed = _CpwVcPerfIntervalTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 3),
    _CpwVcPerfIntervalTimeElapsed_Type()
)
cpwVcPerfIntervalTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalTimeElapsed.setDescription("The duration of a particular interval in seconds. Adjustments in the system's time-of-day clock, may cause the interval to be greater or less than the normal value. Therefore this actual interval value is provided.")
_CpwVcPerfIntervalInHCPackets_Type = Counter64
_CpwVcPerfIntervalInHCPackets_Object = MibTableColumn
cpwVcPerfIntervalInHCPackets = _CpwVcPerfIntervalInHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 4),
    _CpwVcPerfIntervalInHCPackets_Type()
)
cpwVcPerfIntervalInHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalInHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalInHCPackets.setDescription("High capacity counter for number of packets received by the VC (from the PSN) in a particular 15-minute interval.")
_CpwVcPerfIntervalInHCBytes_Type = Counter64
_CpwVcPerfIntervalInHCBytes_Object = MibTableColumn
cpwVcPerfIntervalInHCBytes = _CpwVcPerfIntervalInHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 5),
    _CpwVcPerfIntervalInHCBytes_Type()
)
cpwVcPerfIntervalInHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalInHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalInHCBytes.setDescription("High capacity counter for number of bytes received by the VC (from the PSN) in a particular 15-minute interval.")
_CpwVcPerfIntervalOutHCPackets_Type = Counter64
_CpwVcPerfIntervalOutHCPackets_Object = MibTableColumn
cpwVcPerfIntervalOutHCPackets = _CpwVcPerfIntervalOutHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 6),
    _CpwVcPerfIntervalOutHCPackets_Type()
)
cpwVcPerfIntervalOutHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalOutHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalOutHCPackets.setDescription("High capacity counter for number of packets forwarded by the VC (to the PSN) in a particular 15-minute interval.")
_CpwVcPerfIntervalOutHCBytes_Type = Counter64
_CpwVcPerfIntervalOutHCBytes_Object = MibTableColumn
cpwVcPerfIntervalOutHCBytes = _CpwVcPerfIntervalOutHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 4, 1, 7),
    _CpwVcPerfIntervalOutHCBytes_Type()
)
cpwVcPerfIntervalOutHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalOutHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfIntervalOutHCBytes.setDescription("High capacity counter for number of bytes forwarded by the VC (to the PSN) in a particular 15-minute interval.")
_CpwVcPerfTotalTable_Object = MibTable
cpwVcPerfTotalTable = _CpwVcPerfTotalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5)
)
if mibBuilder.loadTexts:
    cpwVcPerfTotalTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalTable.setDescription("This table provides per-VC Performance information from VC start time.")
_CpwVcPerfTotalEntry_Object = MibTableRow
cpwVcPerfTotalEntry = _CpwVcPerfTotalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5, 1)
)
cpwVcPerfTotalEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcPerfTotalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalEntry.setDescription("An entry in this table is created agent for every VC.")
_CpwVcPerfTotalInHCPackets_Type = Counter64
_CpwVcPerfTotalInHCPackets_Object = MibTableColumn
cpwVcPerfTotalInHCPackets = _CpwVcPerfTotalInHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5, 1, 1),
    _CpwVcPerfTotalInHCPackets_Type()
)
cpwVcPerfTotalInHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfTotalInHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalInHCPackets.setDescription("High capacity counter for number of packets received by the VC (from the PSN).")
_CpwVcPerfTotalInHCBytes_Type = Counter64
_CpwVcPerfTotalInHCBytes_Object = MibTableColumn
cpwVcPerfTotalInHCBytes = _CpwVcPerfTotalInHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5, 1, 2),
    _CpwVcPerfTotalInHCBytes_Type()
)
cpwVcPerfTotalInHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfTotalInHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalInHCBytes.setDescription("High capacity counter for number of bytes received by the VC (from the PSN).")
_CpwVcPerfTotalOutHCPackets_Type = Counter64
_CpwVcPerfTotalOutHCPackets_Object = MibTableColumn
cpwVcPerfTotalOutHCPackets = _CpwVcPerfTotalOutHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5, 1, 3),
    _CpwVcPerfTotalOutHCPackets_Type()
)
cpwVcPerfTotalOutHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfTotalOutHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalOutHCPackets.setDescription("High capacity counter for number of packets forwarded by the VC (to the PSN).")
_CpwVcPerfTotalOutHCBytes_Type = Counter64
_CpwVcPerfTotalOutHCBytes_Object = MibTableColumn
cpwVcPerfTotalOutHCBytes = _CpwVcPerfTotalOutHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5, 1, 4),
    _CpwVcPerfTotalOutHCBytes_Type()
)
cpwVcPerfTotalOutHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfTotalOutHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalOutHCBytes.setDescription("High capacity counter for number of bytes forwarded by the VC (to the PSN).")
_CpwVcPerfTotalDiscontinuityTime_Type = TimeStamp
_CpwVcPerfTotalDiscontinuityTime_Object = MibTableColumn
cpwVcPerfTotalDiscontinuityTime = _CpwVcPerfTotalDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 5, 1, 5),
    _CpwVcPerfTotalDiscontinuityTime_Type()
)
cpwVcPerfTotalDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfTotalDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this row Counter32 or Counter64 suffered a discontinuity. If no such discontinuities have occurred since the last re- initialization of the local management subsystem, then this object contains a zero value.")
_CpwVcPerfTotalErrorPackets_Type = Counter64
_CpwVcPerfTotalErrorPackets_Object = MibScalar
cpwVcPerfTotalErrorPackets = _CpwVcPerfTotalErrorPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 6),
    _CpwVcPerfTotalErrorPackets_Type()
)
cpwVcPerfTotalErrorPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPerfTotalErrorPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPerfTotalErrorPackets.setDescription("Counter for number of error at VC level processing, for example packets received with unknown VC label.")
_CpwVcIdMappingTable_Object = MibTable
cpwVcIdMappingTable = _CpwVcIdMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7)
)
if mibBuilder.loadTexts:
    cpwVcIdMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingTable.setDescription("This table provides reverse mapping of the existing VCs based on vc type and VC ID ordering. This table is typically useful for EMS ordered query of existing VCs.")
_CpwVcIdMappingEntry_Object = MibTableRow
cpwVcIdMappingEntry = _CpwVcIdMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7, 1)
)
cpwVcIdMappingEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcIdMappingVcType"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcIdMappingVcID"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcIdMappingPeerAddrType"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcIdMappingPeerAddr"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcIdMappingVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcIdMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingEntry.setDescription("An entry in this table is created by the agent for every VC configured by the cpwVcTable.")
_CpwVcIdMappingVcType_Type = CpwVcType
_CpwVcIdMappingVcType_Object = MibTableColumn
cpwVcIdMappingVcType = _CpwVcIdMappingVcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7, 1, 1),
    _CpwVcIdMappingVcType_Type()
)
cpwVcIdMappingVcType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcIdMappingVcType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingVcType.setDescription("The VC type (indicate the service) of this VC.")
_CpwVcIdMappingVcID_Type = CpwVcIDType
_CpwVcIdMappingVcID_Object = MibTableColumn
cpwVcIdMappingVcID = _CpwVcIdMappingVcID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7, 1, 2),
    _CpwVcIdMappingVcID_Type()
)
cpwVcIdMappingVcID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcIdMappingVcID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingVcID.setDescription("The VC ID of this VC. Zero if the VC is configured manually.")
_CpwVcIdMappingPeerAddrType_Type = InetAddressType
_CpwVcIdMappingPeerAddrType_Object = MibTableColumn
cpwVcIdMappingPeerAddrType = _CpwVcIdMappingPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7, 1, 3),
    _CpwVcIdMappingPeerAddrType_Type()
)
cpwVcIdMappingPeerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcIdMappingPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingPeerAddrType.setDescription("IP address type of the peer node.")
_CpwVcIdMappingPeerAddr_Type = InetAddress
_CpwVcIdMappingPeerAddr_Object = MibTableColumn
cpwVcIdMappingPeerAddr = _CpwVcIdMappingPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7, 1, 4),
    _CpwVcIdMappingPeerAddr_Type()
)
cpwVcIdMappingPeerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcIdMappingPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingPeerAddr.setDescription("IP address type of the peer node.")
_CpwVcIdMappingVcIndex_Type = CpwVcIndexType
_CpwVcIdMappingVcIndex_Object = MibTableColumn
cpwVcIdMappingVcIndex = _CpwVcIdMappingVcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 7, 1, 5),
    _CpwVcIdMappingVcIndex_Type()
)
cpwVcIdMappingVcIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcIdMappingVcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcIdMappingVcIndex.setDescription("The value that represent the VC in the cpwVcTable.")
_CpwVcPeerMappingTable_Object = MibTable
cpwVcPeerMappingTable = _CpwVcPeerMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8)
)
if mibBuilder.loadTexts:
    cpwVcPeerMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingTable.setDescription("This table provides reverse mapping of the existing VCs based on vc type and VC ID ordering. This table is typically useful for EMS ordered query of existing VCs.")
_CpwVcPeerMappingEntry_Object = MibTableRow
cpwVcPeerMappingEntry = _CpwVcPeerMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8, 1)
)
cpwVcPeerMappingEntry.setIndexNames(
    (0, "CISCO-IETF-PW-MIB", "cpwVcPeerMappingPeerAddrType"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcPeerMappingPeerAddr"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcPeerMappingVcType"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcPeerMappingVcID"),
    (0, "CISCO-IETF-PW-MIB", "cpwVcPeerMappingVcIndex"),
)
if mibBuilder.loadTexts:
    cpwVcPeerMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingEntry.setDescription("An entry in this table is created by the agent for every VC configured in cpwVcTable.")
_CpwVcPeerMappingPeerAddrType_Type = InetAddressType
_CpwVcPeerMappingPeerAddrType_Object = MibTableColumn
cpwVcPeerMappingPeerAddrType = _CpwVcPeerMappingPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8, 1, 1),
    _CpwVcPeerMappingPeerAddrType_Type()
)
cpwVcPeerMappingPeerAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcPeerMappingPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingPeerAddrType.setDescription("IP address type of the peer node.")
_CpwVcPeerMappingPeerAddr_Type = InetAddress
_CpwVcPeerMappingPeerAddr_Object = MibTableColumn
cpwVcPeerMappingPeerAddr = _CpwVcPeerMappingPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8, 1, 2),
    _CpwVcPeerMappingPeerAddr_Type()
)
cpwVcPeerMappingPeerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcPeerMappingPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingPeerAddr.setDescription("IP address type of the peer node.")
_CpwVcPeerMappingVcType_Type = CpwVcType
_CpwVcPeerMappingVcType_Object = MibTableColumn
cpwVcPeerMappingVcType = _CpwVcPeerMappingVcType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8, 1, 3),
    _CpwVcPeerMappingVcType_Type()
)
cpwVcPeerMappingVcType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcPeerMappingVcType.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingVcType.setDescription("The VC type (indicate the service) of this VC.")
_CpwVcPeerMappingVcID_Type = CpwVcIDType
_CpwVcPeerMappingVcID_Object = MibTableColumn
cpwVcPeerMappingVcID = _CpwVcPeerMappingVcID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8, 1, 4),
    _CpwVcPeerMappingVcID_Type()
)
cpwVcPeerMappingVcID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpwVcPeerMappingVcID.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingVcID.setDescription("The VC ID of this VC. Zero if the VC is configured manually.")
_CpwVcPeerMappingVcIndex_Type = CpwVcIndexType
_CpwVcPeerMappingVcIndex_Object = MibTableColumn
cpwVcPeerMappingVcIndex = _CpwVcPeerMappingVcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 8, 1, 5),
    _CpwVcPeerMappingVcIndex_Type()
)
cpwVcPeerMappingVcIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpwVcPeerMappingVcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeerMappingVcIndex.setDescription("The value that represent the VC in the cpwVcTable.")


class _CpwVcUpDownNotifEnable_Type(TruthValue):
    """Custom type cpwVcUpDownNotifEnable based on TruthValue"""
    defaultValue = 2


_CpwVcUpDownNotifEnable_Type.__name__ = "TruthValue"
_CpwVcUpDownNotifEnable_Object = MibScalar
cpwVcUpDownNotifEnable = _CpwVcUpDownNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 9),
    _CpwVcUpDownNotifEnable_Type()
)
cpwVcUpDownNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcUpDownNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcUpDownNotifEnable.setReference("See also RFC3413 for explanation that notifications are under the ultimate control of the MIB modules in this document.")
if mibBuilder.loadTexts:
    cpwVcUpDownNotifEnable.setDescription("If this object is set to true(1), then it enables the emission of cpwVcUp and cpwVcDown notifications; otherwise these notifications are not emitted.")
_CpwVcNotifRate_Type = Unsigned32
_CpwVcNotifRate_Object = MibScalar
cpwVcNotifRate = _CpwVcNotifRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 1, 10),
    _CpwVcNotifRate_Type()
)
cpwVcNotifRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpwVcNotifRate.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcNotifRate.setDescription("This object defines the maximum number of PW VC notifications that can be emitted from the device per second.")
_CpwVcNotifications_ObjectIdentity = ObjectIdentity
cpwVcNotifications = _CpwVcNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 2)
)
_CpwVcConformance_ObjectIdentity = ObjectIdentity
cpwVcConformance = _CpwVcConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3)
)
_CpwVcGroups_ObjectIdentity = ObjectIdentity
cpwVcGroups = _CpwVcGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 1)
)
_CpwVcCompliances_ObjectIdentity = ObjectIdentity
cpwVcCompliances = _CpwVcCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 2)
)

# Managed Objects groups

cpwVcGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 1, 1)
)
cpwVcGroup.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcIndexNext"),
        ("CISCO-IETF-PW-MIB", "cpwVcType"),
        ("CISCO-IETF-PW-MIB", "cpwVcOwner"),
        ("CISCO-IETF-PW-MIB", "cpwVcPsnType"),
        ("CISCO-IETF-PW-MIB", "cpwVcSetUpPriority"),
        ("CISCO-IETF-PW-MIB", "cpwVcHoldingPriority"),
        ("CISCO-IETF-PW-MIB", "cpwVcInboundMode"),
        ("CISCO-IETF-PW-MIB", "cpwVcPeerAddrType"),
        ("CISCO-IETF-PW-MIB", "cpwVcPeerAddr"),
        ("CISCO-IETF-PW-MIB", "cpwVcID"),
        ("CISCO-IETF-PW-MIB", "cpwVcLocalGroupID"),
        ("CISCO-IETF-PW-MIB", "cpwVcControlWord"),
        ("CISCO-IETF-PW-MIB", "cpwVcLocalIfMtu"),
        ("CISCO-IETF-PW-MIB", "cpwVcLocalIfString"),
        ("CISCO-IETF-PW-MIB", "cpwVcRemoteGroupID"),
        ("CISCO-IETF-PW-MIB", "cpwVcRemoteControlWord"),
        ("CISCO-IETF-PW-MIB", "cpwVcRemoteIfMtu"),
        ("CISCO-IETF-PW-MIB", "cpwVcRemoteIfString"),
        ("CISCO-IETF-PW-MIB", "cpwVcOutboundVcLabel"),
        ("CISCO-IETF-PW-MIB", "cpwVcInboundVcLabel"),
        ("CISCO-IETF-PW-MIB", "cpwVcName"),
        ("CISCO-IETF-PW-MIB", "cpwVcDescr"),
        ("CISCO-IETF-PW-MIB", "cpwVcCreateTime"),
        ("CISCO-IETF-PW-MIB", "cpwVcUpTime"),
        ("CISCO-IETF-PW-MIB", "cpwVcAdminStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcOperStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcOutboundOperStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcInboundOperStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcTimeElapsed"),
        ("CISCO-IETF-PW-MIB", "cpwVcValidIntervals"),
        ("CISCO-IETF-PW-MIB", "cpwVcRowStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcStorageType"),
        ("CISCO-IETF-PW-MIB", "cpwVcUpDownNotifEnable"),
        ("CISCO-IETF-PW-MIB", "cpwVcNotifRate"))
)
if mibBuilder.loadTexts:
    cpwVcGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcGroup.setDescription("Collection of objects needed for PW VC configuration.")

cpwVcPeformanceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 1, 2)
)
cpwVcPeformanceGroup.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcPerfCurrentInHCPackets"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfCurrentInHCBytes"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfCurrentOutHCPackets"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfCurrentOutHCBytes"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfIntervalValidData"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfIntervalTimeElapsed"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfIntervalInHCPackets"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfIntervalInHCBytes"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfIntervalOutHCPackets"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfIntervalOutHCBytes"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfTotalInHCPackets"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfTotalInHCBytes"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfTotalOutHCPackets"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfTotalOutHCBytes"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfTotalDiscontinuityTime"),
        ("CISCO-IETF-PW-MIB", "cpwVcPerfTotalErrorPackets"))
)
if mibBuilder.loadTexts:
    cpwVcPeformanceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcPeformanceGroup.setDescription("Collection of objects needed for PW VC performance.")

cpwVcMappingTablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 1, 3)
)
cpwVcMappingTablesGroup.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcIdMappingVcIndex"),
        ("CISCO-IETF-PW-MIB", "cpwVcPeerMappingVcIndex"))
)
if mibBuilder.loadTexts:
    cpwVcMappingTablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpwVcMappingTablesGroup.setDescription("Collection of objects contained in the reverse mapping tables.")


# Notification objects

cpwVcDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 2, 1)
)
cpwVcDown.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcOperStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcOperStatus"))
)
if mibBuilder.loadTexts:
    cpwVcDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwVcDown.setDescription("This notification is generated when the cpwVcOperStatus object for one or more contiguous entries in cpwVcTable are about to enter the down(2) state from some other state. The included values of cpwVcOperStatus MUST all be set equal to this down(2) state. The two instances of cpwVcOperStatus in this notification indicate the range of indexes that are affected. Note that all the indexes of the two ends of the range can be derived from the instance identifiers of these two objects. For cases where a contiguous range of cross-connects have transitioned into the down(2) state at roughly the same time, the device SHOULD issue a single notification for each range of contiguous indexes in an effort to minimize the emission of a large number of notifications. If a notification has to be issued for just a single cross-connect entry, then the instance identifier (and values) of the two cpwVcOperStatus objects MUST be identical.")

cpwVcUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 2, 2)
)
cpwVcUp.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcOperStatus"),
        ("CISCO-IETF-PW-MIB", "cpwVcOperStatus"))
)
if mibBuilder.loadTexts:
    cpwVcUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwVcUp.setDescription("This notification is generated when the cpwVcOperStatus object for one or more contiguous entries in cpwVcTable are about to enter the up(1) state from some other state. The included values of cpwVcOperStatus MUST both be set equal to this new state (i.e: up(1)). The two instances of cpwVcOperStatus in this notification indicate the range of indexes that are affected. Note that all the indexes of the two ends of the range can be derived from the instance identifiers of these two objects. For cases where a contiguous range of cross-connects have transitioned into the up(1) state at roughly the same time, the device SHOULD issue a single notification for each range of contiguous indexes in an effort to minimize the emission of a large number of notifications. If a notification has to be issued for just a single cross-connect entry, then the instance identifier (and values) of the two cpwVcOperStatus objects MUST be the identical.")


# Notifications groups

cpwVcNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 1, 4)
)
cpwVcNotificationsGroup.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcUp"),
        ("CISCO-IETF-PW-MIB", "cpwVcDown"))
)
if mibBuilder.loadTexts:
    cpwVcNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwVcNotificationsGroup.setDescription("Set of notifications implemented in this module. None is mandatory.")


# Agent capabilities


# Module compliance

cpwModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 106, 3, 2, 1)
)
cpwModuleCompliance.setObjects(
      *(("CISCO-IETF-PW-MIB", "cpwVcGroup"),
        ("CISCO-IETF-PW-MIB", "cpwVcPeformanceGroup"))
)
if mibBuilder.loadTexts:
    cpwModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpwModuleCompliance.setDescription("The compliance statement for agent that support PW operation.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PW-MIB",
    **{"cpwVcMIB": cpwVcMIB,
       "cpwVcObjects": cpwVcObjects,
       "cpwVcIndexNext": cpwVcIndexNext,
       "cpwVcTable": cpwVcTable,
       "cpwVcEntry": cpwVcEntry,
       "cpwVcIndex": cpwVcIndex,
       "cpwVcType": cpwVcType,
       "cpwVcOwner": cpwVcOwner,
       "cpwVcPsnType": cpwVcPsnType,
       "cpwVcSetUpPriority": cpwVcSetUpPriority,
       "cpwVcHoldingPriority": cpwVcHoldingPriority,
       "cpwVcInboundMode": cpwVcInboundMode,
       "cpwVcPeerAddrType": cpwVcPeerAddrType,
       "cpwVcPeerAddr": cpwVcPeerAddr,
       "cpwVcID": cpwVcID,
       "cpwVcLocalGroupID": cpwVcLocalGroupID,
       "cpwVcControlWord": cpwVcControlWord,
       "cpwVcLocalIfMtu": cpwVcLocalIfMtu,
       "cpwVcLocalIfString": cpwVcLocalIfString,
       "cpwVcRemoteGroupID": cpwVcRemoteGroupID,
       "cpwVcRemoteControlWord": cpwVcRemoteControlWord,
       "cpwVcRemoteIfMtu": cpwVcRemoteIfMtu,
       "cpwVcRemoteIfString": cpwVcRemoteIfString,
       "cpwVcOutboundVcLabel": cpwVcOutboundVcLabel,
       "cpwVcInboundVcLabel": cpwVcInboundVcLabel,
       "cpwVcName": cpwVcName,
       "cpwVcDescr": cpwVcDescr,
       "cpwVcCreateTime": cpwVcCreateTime,
       "cpwVcUpTime": cpwVcUpTime,
       "cpwVcAdminStatus": cpwVcAdminStatus,
       "cpwVcOperStatus": cpwVcOperStatus,
       "cpwVcInboundOperStatus": cpwVcInboundOperStatus,
       "cpwVcOutboundOperStatus": cpwVcOutboundOperStatus,
       "cpwVcTimeElapsed": cpwVcTimeElapsed,
       "cpwVcValidIntervals": cpwVcValidIntervals,
       "cpwVcRowStatus": cpwVcRowStatus,
       "cpwVcStorageType": cpwVcStorageType,
       "cpwVcPerfCurrentTable": cpwVcPerfCurrentTable,
       "cpwVcPerfCurrentEntry": cpwVcPerfCurrentEntry,
       "cpwVcPerfCurrentInHCPackets": cpwVcPerfCurrentInHCPackets,
       "cpwVcPerfCurrentInHCBytes": cpwVcPerfCurrentInHCBytes,
       "cpwVcPerfCurrentOutHCPackets": cpwVcPerfCurrentOutHCPackets,
       "cpwVcPerfCurrentOutHCBytes": cpwVcPerfCurrentOutHCBytes,
       "cpwVcPerfIntervalTable": cpwVcPerfIntervalTable,
       "cpwVcPerfIntervalEntry": cpwVcPerfIntervalEntry,
       "cpwVcPerfIntervalNumber": cpwVcPerfIntervalNumber,
       "cpwVcPerfIntervalValidData": cpwVcPerfIntervalValidData,
       "cpwVcPerfIntervalTimeElapsed": cpwVcPerfIntervalTimeElapsed,
       "cpwVcPerfIntervalInHCPackets": cpwVcPerfIntervalInHCPackets,
       "cpwVcPerfIntervalInHCBytes": cpwVcPerfIntervalInHCBytes,
       "cpwVcPerfIntervalOutHCPackets": cpwVcPerfIntervalOutHCPackets,
       "cpwVcPerfIntervalOutHCBytes": cpwVcPerfIntervalOutHCBytes,
       "cpwVcPerfTotalTable": cpwVcPerfTotalTable,
       "cpwVcPerfTotalEntry": cpwVcPerfTotalEntry,
       "cpwVcPerfTotalInHCPackets": cpwVcPerfTotalInHCPackets,
       "cpwVcPerfTotalInHCBytes": cpwVcPerfTotalInHCBytes,
       "cpwVcPerfTotalOutHCPackets": cpwVcPerfTotalOutHCPackets,
       "cpwVcPerfTotalOutHCBytes": cpwVcPerfTotalOutHCBytes,
       "cpwVcPerfTotalDiscontinuityTime": cpwVcPerfTotalDiscontinuityTime,
       "cpwVcPerfTotalErrorPackets": cpwVcPerfTotalErrorPackets,
       "cpwVcIdMappingTable": cpwVcIdMappingTable,
       "cpwVcIdMappingEntry": cpwVcIdMappingEntry,
       "cpwVcIdMappingVcType": cpwVcIdMappingVcType,
       "cpwVcIdMappingVcID": cpwVcIdMappingVcID,
       "cpwVcIdMappingPeerAddrType": cpwVcIdMappingPeerAddrType,
       "cpwVcIdMappingPeerAddr": cpwVcIdMappingPeerAddr,
       "cpwVcIdMappingVcIndex": cpwVcIdMappingVcIndex,
       "cpwVcPeerMappingTable": cpwVcPeerMappingTable,
       "cpwVcPeerMappingEntry": cpwVcPeerMappingEntry,
       "cpwVcPeerMappingPeerAddrType": cpwVcPeerMappingPeerAddrType,
       "cpwVcPeerMappingPeerAddr": cpwVcPeerMappingPeerAddr,
       "cpwVcPeerMappingVcType": cpwVcPeerMappingVcType,
       "cpwVcPeerMappingVcID": cpwVcPeerMappingVcID,
       "cpwVcPeerMappingVcIndex": cpwVcPeerMappingVcIndex,
       "cpwVcUpDownNotifEnable": cpwVcUpDownNotifEnable,
       "cpwVcNotifRate": cpwVcNotifRate,
       "cpwVcNotifications": cpwVcNotifications,
       "cpwVcDown": cpwVcDown,
       "cpwVcUp": cpwVcUp,
       "cpwVcConformance": cpwVcConformance,
       "cpwVcGroups": cpwVcGroups,
       "cpwVcGroup": cpwVcGroup,
       "cpwVcPeformanceGroup": cpwVcPeformanceGroup,
       "cpwVcMappingTablesGroup": cpwVcMappingTablesGroup,
       "cpwVcNotificationsGroup": cpwVcNotificationsGroup,
       "cpwVcCompliances": cpwVcCompliances,
       "cpwModuleCompliance": cpwModuleCompliance}
)
