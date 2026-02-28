# SNMP MIB module (CISCO-IETF-MPLS-TE-EXT-STD-03-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-MPLS-TE-EXT-STD-03-MIB.my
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

(CMplsGlobalId,
 CMplsIccId,
 CMplsLocalId,
 CMplsNodeId) = mibBuilder.importSymbols(
    "CISCO-MPLS-TC-EXT-STD-MIB",
    "CMplsGlobalId",
    "CMplsIccId",
    "CMplsLocalId",
    "CMplsNodeId")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(MplsTunnelIndex,
 MplsTunnelInstanceIndex,
 mplsStdMIB) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "MplsTunnelIndex",
    "MplsTunnelInstanceIndex",
    "mplsStdMIB")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

cmplsTeExtStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 146)
)
if mibBuilder.loadTexts:
    cmplsTeExtStdMIB.setRevisions(
        ("2012-04-08 00:00",)
    )
if mibBuilder.loadTexts:
    cmplsTeExtStdMIB.setLastUpdated("201206060000Z")
if mibBuilder.loadTexts:
    cmplsTeExtStdMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    cmplsTeExtStdMIB.setContactInfo("Venkatesan Mahalingam Dell Inc, 350 Holger way, San Jose, CA, USA Email: venkat.mahalingams@gmail.com Kannan KV Sampath Aricent, India Email: Kannan.Sampath@aricent.com Sam Aldrin Huawei Technologies 2330 Central Express Way, Santa Clara, CA 95051, USA Email: aldrin.ietf@gmail.com Thomas D. Nadeau Juniper Networks 10 Technology Park Drive, Westford, MA 01886 Email: tnadeau@juniper.net")
if mibBuilder.loadTexts:
    cmplsTeExtStdMIB.setDescription("Copyright (c) 2012 IETF Trust and the persons identified as the document authors. All rights reserved. This MIB module contains generic object definitions for MPLS Traffic Engineering in transport networks.This module is a cisco-ized version of the IETF draft: draft-ietf-mpls-tp-te-mib-03")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmplsTeExtNotifications_ObjectIdentity = ObjectIdentity
cmplsTeExtNotifications = _CmplsTeExtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 0)
)
_CmplsTeExtObjects_ObjectIdentity = ObjectIdentity
cmplsTeExtObjects = _CmplsTeExtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1)
)
_CmplsNodeConfigTable_Object = MibTable
cmplsNodeConfigTable = _CmplsNodeConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1)
)
if mibBuilder.loadTexts:
    cmplsNodeConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigTable.setDescription("This table allows the administrator to map a node or LSR Identifier (IP compatible [Global_Node_ID] or ICC) with a local identifier. This table is created to reuse the existing mplsTunnelTable for MPLS based transport network tunnels also. Since the MPLS tunnel's Ingress/Egress LSR identifiers' size (Unsigned32) value is not compatible for MPLS-TP tunnel i.e. Global_Node_Id of size 8 bytes and ICC of size 6 bytes, there exists a need to map the Global_Node_ID or ICC with the local identifier of size 4 bytes (Unsigned32) value in order to index (Ingress/Egress LSR identifier) the existing mplsTunnelTable.")
_CmplsNodeConfigEntry_Object = MibTableRow
cmplsNodeConfigEntry = _CmplsNodeConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1)
)
cmplsNodeConfigEntry.setIndexNames(
    (0, "CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigLocalId"),
)
if mibBuilder.loadTexts:
    cmplsNodeConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigEntry.setDescription("An entry in this table represents a mapping identification for the operator or service provider with node or LSR. As per [RFC6370], this mapping is represented as Global_Node_ID or ICC. Note: Each entry in this table should have a unique Global_ID and Node_ID combination.")
_CmplsNodeConfigLocalId_Type = CMplsLocalId
_CmplsNodeConfigLocalId_Object = MibTableColumn
cmplsNodeConfigLocalId = _CmplsNodeConfigLocalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1, 1),
    _CmplsNodeConfigLocalId_Type()
)
cmplsNodeConfigLocalId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsNodeConfigLocalId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigLocalId.setDescription("This object allows the administrator to assign a unique local identifier to map Global_Node_ID or ICC.")
_CmplsNodeConfigGlobalId_Type = CMplsGlobalId
_CmplsNodeConfigGlobalId_Object = MibTableColumn
cmplsNodeConfigGlobalId = _CmplsNodeConfigGlobalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1, 2),
    _CmplsNodeConfigGlobalId_Type()
)
cmplsNodeConfigGlobalId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsNodeConfigGlobalId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigGlobalId.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsNodeConfigGlobalId.setDescription("This object indicates the Global Operator Identifier. This object value should be zero when mplsNodeConfigIccId is configured with non-null value.")
_CmplsNodeConfigNodeId_Type = CMplsNodeId
_CmplsNodeConfigNodeId_Object = MibTableColumn
cmplsNodeConfigNodeId = _CmplsNodeConfigNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1, 3),
    _CmplsNodeConfigNodeId_Type()
)
cmplsNodeConfigNodeId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsNodeConfigNodeId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigNodeId.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsNodeConfigNodeId.setDescription("This object indicates the Node_ID within the operator. This object value should be zero when mplsNodeConfigIccId is configured with non-null value.")
_CmplsNodeConfigIccId_Type = CMplsIccId
_CmplsNodeConfigIccId_Object = MibTableColumn
cmplsNodeConfigIccId = _CmplsNodeConfigIccId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1, 4),
    _CmplsNodeConfigIccId_Type()
)
cmplsNodeConfigIccId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsNodeConfigIccId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigIccId.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsNodeConfigIccId.setDescription("This object allows the operator or service provider to configure a unique MPLS-TP ITU-T Carrier Code (ICC) either for Ingress ID or Egress ID. This object value should be zero when mplsNodeConfigGlobalId and mplsNodeConfigNodeId are assigned with non-zero value.")
_CmplsNodeConfigRowStatus_Type = RowStatus
_CmplsNodeConfigRowStatus_Object = MibTableColumn
cmplsNodeConfigRowStatus = _CmplsNodeConfigRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1, 5),
    _CmplsNodeConfigRowStatus_Type()
)
cmplsNodeConfigRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsNodeConfigRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigRowStatus.setDescription("This object allows the administrator to create, modify, and/or delete a row in this table.")


class _CmplsNodeConfigStorageType_Type(StorageType):
    """Custom type cmplsNodeConfigStorageType based on StorageType"""
    defaultValue = 2


_CmplsNodeConfigStorageType_Type.__name__ = "StorageType"
_CmplsNodeConfigStorageType_Object = MibTableColumn
cmplsNodeConfigStorageType = _CmplsNodeConfigStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 1, 1, 6),
    _CmplsNodeConfigStorageType_Type()
)
cmplsNodeConfigStorageType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsNodeConfigStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeConfigStorageType.setDescription("This variable indicates the storage type for this object. Conceptual rows having the value 'permanent' need not allow write-access to any columnar objects in the row.")
_CmplsNodeIpMapTable_Object = MibTable
cmplsNodeIpMapTable = _CmplsNodeIpMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 2)
)
if mibBuilder.loadTexts:
    cmplsNodeIpMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIpMapTable.setDescription("This read-only table allows the administrator to retrieve the local identifier for a given Global_Node_ID in an IP compatible operator environment. This table MAY be used in on-demand and/or proactive OAM operations to get the Ingress/Egress LSR identifier (Local Identifier) from Src-Global_Node_ID or Dst-Global_Node_ID and the Ingress and Egress LSR identifiers are used to retrieve the tunnel entry. This table returns nothing when the associated entry is not defined in mplsNodeConfigTable.")
_CmplsNodeIpMapEntry_Object = MibTableRow
cmplsNodeIpMapEntry = _CmplsNodeIpMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 2, 1)
)
cmplsNodeIpMapEntry.setIndexNames(
    (0, "CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeIpMapGlobalId"),
    (0, "CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeIpMapNodeId"),
)
if mibBuilder.loadTexts:
    cmplsNodeIpMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIpMapEntry.setDescription("An entry in this table represents a mapping of Global_Node_ID with the local identifier. An entry in this table is created automatically when the Local identifier is associated with Global_ID and Node_Id in the mplsNodeConfigTable. Note: Each entry in this table should have a unique Global_ID and Node_ID combination.")
_CmplsNodeIpMapGlobalId_Type = CMplsGlobalId
_CmplsNodeIpMapGlobalId_Object = MibTableColumn
cmplsNodeIpMapGlobalId = _CmplsNodeIpMapGlobalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 2, 1, 1),
    _CmplsNodeIpMapGlobalId_Type()
)
cmplsNodeIpMapGlobalId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsNodeIpMapGlobalId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIpMapGlobalId.setDescription("This object indicates the Global_ID.")
_CmplsNodeIpMapNodeId_Type = CMplsNodeId
_CmplsNodeIpMapNodeId_Object = MibTableColumn
cmplsNodeIpMapNodeId = _CmplsNodeIpMapNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 2, 1, 2),
    _CmplsNodeIpMapNodeId_Type()
)
cmplsNodeIpMapNodeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsNodeIpMapNodeId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIpMapNodeId.setDescription("This object indicates the Node_ID within the operator.")
_CmplsNodeIpMapLocalId_Type = CMplsLocalId
_CmplsNodeIpMapLocalId_Object = MibTableColumn
cmplsNodeIpMapLocalId = _CmplsNodeIpMapLocalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 2, 1, 3),
    _CmplsNodeIpMapLocalId_Type()
)
cmplsNodeIpMapLocalId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsNodeIpMapLocalId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIpMapLocalId.setDescription("This object contains an IP compatible local identifier which is defined in mplsNodeConfigTable.")
_CmplsNodeIccMapTable_Object = MibTable
cmplsNodeIccMapTable = _CmplsNodeIccMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 3)
)
if mibBuilder.loadTexts:
    cmplsNodeIccMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIccMapTable.setDescription("This read-only table allows the administrator to retrieve the local identifier for a given ICC operator in an ICC operator environment. This table MAY be used in on-demand and/or proactive OAM operations to get the Ingress/Egress LSR identifier (Local Identifier) from Src-ICC or Dst-ICC and the Ingress and Egress LSR identifiers are used to retrieve the tunnel entry. This table returns nothing when the associated entry is not defined in mplsNodeConfigTable.")
_CmplsNodeIccMapEntry_Object = MibTableRow
cmplsNodeIccMapEntry = _CmplsNodeIccMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 3, 1)
)
cmplsNodeIccMapEntry.setIndexNames(
    (0, "CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeIccMapIccId"),
)
if mibBuilder.loadTexts:
    cmplsNodeIccMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIccMapEntry.setDescription("An entry in this table represents a mapping of ICC with the local identifier. An entry in this table is created automatically when the Local identifier is associated with ICC in the mplsNodeConfigTable.")
_CmplsNodeIccMapIccId_Type = CMplsIccId
_CmplsNodeIccMapIccId_Object = MibTableColumn
cmplsNodeIccMapIccId = _CmplsNodeIccMapIccId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 3, 1, 1),
    _CmplsNodeIccMapIccId_Type()
)
cmplsNodeIccMapIccId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmplsNodeIccMapIccId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIccMapIccId.setDescription("This object allows the operator or service provider to configure a unique MPLS-TP ITU-T Carrier Code (ICC) either for Ingress or Egress LSR ID. The ICC is a string of one to six characters, each character being either alphabetic (i.e. A-Z) or numeric (i.e. 0-9) characters. Alphabetic characters in the ICC should be represented with upper case letters.")
_CmplsNodeIccMapLocalId_Type = CMplsLocalId
_CmplsNodeIccMapLocalId_Object = MibTableColumn
cmplsNodeIccMapLocalId = _CmplsNodeIccMapLocalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 3, 1, 2),
    _CmplsNodeIccMapLocalId_Type()
)
cmplsNodeIccMapLocalId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsNodeIccMapLocalId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeIccMapLocalId.setDescription("This object contains an ICC based local identifier which is defined in mplsNodeConfigTable.")
_CmplsTunnelExtTable_Object = MibTable
cmplsTunnelExtTable = _CmplsTunnelExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4)
)
if mibBuilder.loadTexts:
    cmplsTunnelExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtTable.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsTunnelExtTable.setDescription("This table represents MPLS-TP specific extensions to mplsTunnelTable. As per MPLS-TP Identifiers [RFC6370], LSP_ID for IP based co-routed bidirectional tunnel, A1-{Global_ID::Node_ID::Tunnel_Num}::Z9-{Global_ID:: Node_ID::Tunnel_Num}::LSP_Num LSP_ID for IP based associated bidirectional tunnel, A1-{Global_ID::Node_ID::Tunnel_Num::LSP_Num}:: Z9-{Global_ID::Node_ID::Tunnel_Num::LSP_Num} mplsTunnelTable is reused for forming the LSP_ID as follows, Source Tunnel_Num is mapped with mplsTunnelIndex, Source Node_ID is mapped with mplsTunnelIngressLSRId, Destination Node_ID is mapped with mplsTunnelEgressLSRId LSP_Num is mapped with mplsTunnelInstance. Source Global_Node_ID and/or ICC and Destination Global_Node_ID and/or ICC are maintained in the mplsNodeConfigTable and mplsNodeConfigLocalId is used to create an entry in mplsTunnelTable.")
_CmplsTunnelExtEntry_Object = MibTableRow
cmplsTunnelExtEntry = _CmplsTunnelExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4, 1)
)
cmplsTunnelExtEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsTunnelExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtEntry.setDescription("An entry in this table represents MPLS-TP specific additional tunnel configurations.")


class _CmplsTunnelOppositeDirPtr_Type(RowPointer):
    """Custom type cmplsTunnelOppositeDirPtr based on RowPointer"""
    defaultValue = (0, 0)


_CmplsTunnelOppositeDirPtr_Type.__name__ = "RowPointer"
_CmplsTunnelOppositeDirPtr_Object = MibTableColumn
cmplsTunnelOppositeDirPtr = _CmplsTunnelOppositeDirPtr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4, 1, 1),
    _CmplsTunnelOppositeDirPtr_Type()
)
cmplsTunnelOppositeDirPtr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTunnelOppositeDirPtr.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelOppositeDirPtr.setDescription("This object is applicable only for the bidirectional tunnel that has the forward and reverse LSPs in the same tunnel or in the different tunnels. This object holds the opposite direction tunnel entry if the bidirectional tunnel is setup by configuring two tunnel entries in mplsTunnelTable. The value of zeroDotZero indicates single tunnel entry is used for bidirectional tunnel setup.")


class _CmplsTunnelExtOppositeDirTnlValid_Type(TruthValue):
    """Custom type cmplsTunnelExtOppositeDirTnlValid based on TruthValue"""
    defaultValue = 2


_CmplsTunnelExtOppositeDirTnlValid_Type.__name__ = "TruthValue"
_CmplsTunnelExtOppositeDirTnlValid_Object = MibTableColumn
cmplsTunnelExtOppositeDirTnlValid = _CmplsTunnelExtOppositeDirTnlValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4, 1, 2),
    _CmplsTunnelExtOppositeDirTnlValid_Type()
)
cmplsTunnelExtOppositeDirTnlValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTunnelExtOppositeDirTnlValid.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtOppositeDirTnlValid.setDescription("Denotes whether or not this tunnel uses mplsTunnelOppositeDirPtr for identifying the opposite direction tunnel information. Note that if this variable is set to true then the mplsTunnelOppositeDirPtr should point to the first accessible row of the opposite direction tunnel.")
_CmplsTunnelExtDestTnlIndex_Type = MplsTunnelIndex
_CmplsTunnelExtDestTnlIndex_Object = MibTableColumn
cmplsTunnelExtDestTnlIndex = _CmplsTunnelExtDestTnlIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4, 1, 3),
    _CmplsTunnelExtDestTnlIndex_Type()
)
cmplsTunnelExtDestTnlIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTunnelExtDestTnlIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtDestTnlIndex.setDescription("This object is applicable only for the bidirectional tunnel that has the forward and reverse LSPs in the same tunnel or in the different tunnels. This object holds the same value as that of the mplsTunnelIndex of mplsTunnelEntry if the forward and reverse LSPs are in the same tunnel. Otherwise, this object holds the value of the other direction associated LSP's mplsTunnelIndex from a different tunnel. The values of this object and the mplsTunnelExtDestTnlLspIndex object together can be used to identify an opposite direction LSP i.e. if the mplsTunnelIndex and mplsTunnelInstance hold the value for forward LSP, this object and mplsTunnelExtDestTnlLspIndex can be used to retrieve the reverse direction LSP and vice versa. This object and mplsTunnelExtDestTnlLspIndex values provide the first two indices of tunnel entry and the remaining indices can be derived as follows, if both the forward and reverse LSPs are present in the same tunnel, the opposite direction LSP's Ingress and Egress Identifier will be same for both the LSPs, else the Ingress and Egress Identifiers should be swapped in order to index the other direction tunnel.")
_CmplsTunnelExtDestTnlLspIndex_Type = MplsTunnelInstanceIndex
_CmplsTunnelExtDestTnlLspIndex_Object = MibTableColumn
cmplsTunnelExtDestTnlLspIndex = _CmplsTunnelExtDestTnlLspIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4, 1, 4),
    _CmplsTunnelExtDestTnlLspIndex_Type()
)
cmplsTunnelExtDestTnlLspIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTunnelExtDestTnlLspIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtDestTnlLspIndex.setDescription("This object is applicable only for the bidirectional tunnel that has the forward and reverse LSPs in the same tunnel or in the different tunnels. This object should contain different value if both the forward and reverse LSPs present in the same tunnel. This object can contain same value or different values if the forward and reverse LSPs present in the different tunnels.")


class _CmplsTunnelExtDestTnlValid_Type(TruthValue):
    """Custom type cmplsTunnelExtDestTnlValid based on TruthValue"""
    defaultValue = 2


_CmplsTunnelExtDestTnlValid_Type.__name__ = "TruthValue"
_CmplsTunnelExtDestTnlValid_Object = MibTableColumn
cmplsTunnelExtDestTnlValid = _CmplsTunnelExtDestTnlValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 4, 1, 5),
    _CmplsTunnelExtDestTnlValid_Type()
)
cmplsTunnelExtDestTnlValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsTunnelExtDestTnlValid.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtDestTnlValid.setDescription("Denotes whether or not this tunnel uses mplsTunnelExtDestTnlIndex and mplsTunnelExtDestTnlLspIndex for identifying the opposite direction tunnel information. Note that if this variable is set to true then the mplsTunnelExtDestTnlIndex and mplsTunnelExtDestTnlLspIndex objects should have the valid opposite direction tunnel indices.")
_CmplsTunnelReversePerfTable_Object = MibTable
cmplsTunnelReversePerfTable = _CmplsTunnelReversePerfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5)
)
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfTable.setReference("1. Multiprotocol Label Switching (MPLS) Traffic Engineering (TE)Management Information Base (MIB), RFC 3812.")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfTable.setDescription("This table extends the mplsTunnelTable to provide per-tunnel packet performance information for the reverse direction of a bidirectional tunnel. It can be seen as supplementing the mplsTunnelPerfTable, which augments the mplsTunnelTable. For links that do not transport packets, these packet counters cannot be maintained. For such links, attempts to read the objects in this table will return noSuchInstance.")
_CmplsTunnelReversePerfEntry_Object = MibTableRow
cmplsTunnelReversePerfEntry = _CmplsTunnelReversePerfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5, 1)
)
cmplsTunnelReversePerfEntry.setIndexNames(
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIndex"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelInstance"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelIngressLSRId"),
    (0, "MPLS-TE-STD-MIB", "mplsTunnelEgressLSRId"),
)
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfEntry.setDescription("An entry in this table is created by the LSR for every bidirectional MPLS tunnel where packets are visible to the LSR.")
_CmplsTunnelReversePerfPackets_Type = Counter32
_CmplsTunnelReversePerfPackets_Object = MibTableColumn
cmplsTunnelReversePerfPackets = _CmplsTunnelReversePerfPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5, 1, 1),
    _CmplsTunnelReversePerfPackets_Type()
)
cmplsTunnelReversePerfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfPackets.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfPackets.setDescription("Number of packets forwarded on the tunnel in the reverse direction if it is bidirectional. This object represents the 32-bit value of the least significant part of the 64-bit value if both mplsTunnelReversePerfHCPackets and this object are returned. For links that do not transport packets, this packet counter cannot be maintained. For such links, this value will return noSuchInstance.")
_CmplsTunnelReversePerfHCPackets_Type = Counter64
_CmplsTunnelReversePerfHCPackets_Object = MibTableColumn
cmplsTunnelReversePerfHCPackets = _CmplsTunnelReversePerfHCPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5, 1, 2),
    _CmplsTunnelReversePerfHCPackets_Type()
)
cmplsTunnelReversePerfHCPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfHCPackets.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfHCPackets.setDescription("High-capacity counter for number of packets forwarded on the tunnel in the reverse direction if it is bidirectional. For links that do not transport packets, this packet counter cannot be maintained. For such links, this value will return noSuchInstance.")
_CmplsTunnelReversePerfErrors_Type = Counter32
_CmplsTunnelReversePerfErrors_Object = MibTableColumn
cmplsTunnelReversePerfErrors = _CmplsTunnelReversePerfErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5, 1, 3),
    _CmplsTunnelReversePerfErrors_Type()
)
cmplsTunnelReversePerfErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfErrors.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfErrors.setDescription("Number of errored packets received on the tunnel in the reverse direction if it is bidirectional. For links that do not transport packets, this packet counter cannot be maintained. For such links, this value will return noSuchInstance.")
_CmplsTunnelReversePerfBytes_Type = Counter32
_CmplsTunnelReversePerfBytes_Object = MibTableColumn
cmplsTunnelReversePerfBytes = _CmplsTunnelReversePerfBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5, 1, 4),
    _CmplsTunnelReversePerfBytes_Type()
)
cmplsTunnelReversePerfBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfBytes.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfBytes.setDescription("Number of bytes forwarded on the tunnel in the reverse direction if it is bidirectional. This object represents the 32-bit value of the least significant part of the 64-bit value if both mplsTunnelReversePerfHCBytes and this object are returned. For links that do not transport packets, this packet counter cannot be maintained. For such links, this value will return noSuchInstance.")
_CmplsTunnelReversePerfHCBytes_Type = Counter64
_CmplsTunnelReversePerfHCBytes_Object = MibTableColumn
cmplsTunnelReversePerfHCBytes = _CmplsTunnelReversePerfHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 1, 5, 1, 5),
    _CmplsTunnelReversePerfHCBytes_Type()
)
cmplsTunnelReversePerfHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelReversePerfHCBytes.setDescription("High-capacity counter for number of bytes forwarded on the tunnel in the reverse direction if it is bidirectional. For links that do not transport packets, this packet counter cannot be maintained. For such links, this value will return noSuchInstance.")
_CmplsTeExtConformance_ObjectIdentity = ObjectIdentity
cmplsTeExtConformance = _CmplsTeExtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2)
)
_CmplsTeExtGroups_ObjectIdentity = ObjectIdentity
cmplsTeExtGroups = _CmplsTeExtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 1)
)
_CmplsTeExtCompliances_ObjectIdentity = ObjectIdentity
cmplsTeExtCompliances = _CmplsTeExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 2)
)

# Managed Objects groups

cmplsTunnelExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 1, 1)
)
cmplsTunnelExtGroup.setObjects(
      *(("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelOppositeDirPtr"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtOppositeDirTnlValid"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtDestTnlIndex"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtDestTnlLspIndex"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtDestTnlValid"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelReversePerfPackets"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelReversePerfHCPackets"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelReversePerfErrors"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelReversePerfBytes"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelReversePerfHCBytes"))
)
if mibBuilder.loadTexts:
    cmplsTunnelExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtGroup.setDescription("Necessary, but not sufficient, set of objects to implement tunnels. In addition, depending on the operating environment, the following groups are mandatory.")

cmplsTunnelExtIpOperatorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 1, 2)
)
cmplsTunnelExtIpOperatorGroup.setObjects(
      *(("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigGlobalId"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigNodeId"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigRowStatus"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigStorageType"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeIpMapLocalId"))
)
if mibBuilder.loadTexts:
    cmplsTunnelExtIpOperatorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtIpOperatorGroup.setDescription("Object(s) needed to implement IP compatible tunnels.")

cmplsTunnelExtIccOperatorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 1, 3)
)
cmplsTunnelExtIccOperatorGroup.setObjects(
      *(("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigIccId"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigRowStatus"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeConfigStorageType"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsNodeIccMapLocalId"))
)
if mibBuilder.loadTexts:
    cmplsTunnelExtIccOperatorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsTunnelExtIccOperatorGroup.setDescription("Object(s) needed to implement ICC based tunnels.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmplsTeExtModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 2, 1)
)
cmplsTeExtModuleFullCompliance.setObjects(
      *(("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtGroup"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtIpOperatorGroup"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtIccOperatorGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeExtModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeExtModuleFullCompliance.setDescription("Compliance statement for agents that provide full support the MPLS-TE-EXT-STD-MIB module.")

cmplsTeExtModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 146, 2, 2, 2)
)
cmplsTeExtModuleReadOnlyCompliance.setObjects(
      *(("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtGroup"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtIpOperatorGroup"),
        ("CISCO-IETF-MPLS-TE-EXT-STD-03-MIB", "cmplsTunnelExtIccOperatorGroup"))
)
if mibBuilder.loadTexts:
    cmplsTeExtModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsTeExtModuleReadOnlyCompliance.setDescription("Compliance statement for agents that provide full support the MPLS-TE-EXT-STD-MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-MPLS-TE-EXT-STD-03-MIB",
    **{"cmplsTeExtStdMIB": cmplsTeExtStdMIB,
       "cmplsTeExtNotifications": cmplsTeExtNotifications,
       "cmplsTeExtObjects": cmplsTeExtObjects,
       "cmplsNodeConfigTable": cmplsNodeConfigTable,
       "cmplsNodeConfigEntry": cmplsNodeConfigEntry,
       "cmplsNodeConfigLocalId": cmplsNodeConfigLocalId,
       "cmplsNodeConfigGlobalId": cmplsNodeConfigGlobalId,
       "cmplsNodeConfigNodeId": cmplsNodeConfigNodeId,
       "cmplsNodeConfigIccId": cmplsNodeConfigIccId,
       "cmplsNodeConfigRowStatus": cmplsNodeConfigRowStatus,
       "cmplsNodeConfigStorageType": cmplsNodeConfigStorageType,
       "cmplsNodeIpMapTable": cmplsNodeIpMapTable,
       "cmplsNodeIpMapEntry": cmplsNodeIpMapEntry,
       "cmplsNodeIpMapGlobalId": cmplsNodeIpMapGlobalId,
       "cmplsNodeIpMapNodeId": cmplsNodeIpMapNodeId,
       "cmplsNodeIpMapLocalId": cmplsNodeIpMapLocalId,
       "cmplsNodeIccMapTable": cmplsNodeIccMapTable,
       "cmplsNodeIccMapEntry": cmplsNodeIccMapEntry,
       "cmplsNodeIccMapIccId": cmplsNodeIccMapIccId,
       "cmplsNodeIccMapLocalId": cmplsNodeIccMapLocalId,
       "cmplsTunnelExtTable": cmplsTunnelExtTable,
       "cmplsTunnelExtEntry": cmplsTunnelExtEntry,
       "cmplsTunnelOppositeDirPtr": cmplsTunnelOppositeDirPtr,
       "cmplsTunnelExtOppositeDirTnlValid": cmplsTunnelExtOppositeDirTnlValid,
       "cmplsTunnelExtDestTnlIndex": cmplsTunnelExtDestTnlIndex,
       "cmplsTunnelExtDestTnlLspIndex": cmplsTunnelExtDestTnlLspIndex,
       "cmplsTunnelExtDestTnlValid": cmplsTunnelExtDestTnlValid,
       "cmplsTunnelReversePerfTable": cmplsTunnelReversePerfTable,
       "cmplsTunnelReversePerfEntry": cmplsTunnelReversePerfEntry,
       "cmplsTunnelReversePerfPackets": cmplsTunnelReversePerfPackets,
       "cmplsTunnelReversePerfHCPackets": cmplsTunnelReversePerfHCPackets,
       "cmplsTunnelReversePerfErrors": cmplsTunnelReversePerfErrors,
       "cmplsTunnelReversePerfBytes": cmplsTunnelReversePerfBytes,
       "cmplsTunnelReversePerfHCBytes": cmplsTunnelReversePerfHCBytes,
       "cmplsTeExtConformance": cmplsTeExtConformance,
       "cmplsTeExtGroups": cmplsTeExtGroups,
       "cmplsTunnelExtGroup": cmplsTunnelExtGroup,
       "cmplsTunnelExtIpOperatorGroup": cmplsTunnelExtIpOperatorGroup,
       "cmplsTunnelExtIccOperatorGroup": cmplsTunnelExtIccOperatorGroup,
       "cmplsTeExtCompliances": cmplsTeExtCompliances,
       "cmplsTeExtModuleFullCompliance": cmplsTeExtModuleFullCompliance,
       "cmplsTeExtModuleReadOnlyCompliance": cmplsTeExtModuleReadOnlyCompliance}
)
