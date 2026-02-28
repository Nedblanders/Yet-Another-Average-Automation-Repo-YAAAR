# SNMP MIB module (CISCO-CEF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CEF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:47 2026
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

(CefAdjLinkType,
 CefAdjacencySource,
 CefAdminStatus,
 CefCCAction,
 CefCCStatus,
 CefCCType,
 CefFailureReason,
 CefForwardingElementSpecialType,
 CefIpVersion,
 CefMplsLabelList,
 CefOperStatus,
 CefPathType,
 CefPrefixSearchState) = mibBuilder.importSymbols(
    "CISCO-CEF-TC",
    "CefAdjLinkType",
    "CefAdjacencySource",
    "CefAdminStatus",
    "CefCCAction",
    "CefCCStatus",
    "CefCCType",
    "CefFailureReason",
    "CefForwardingElementSpecialType",
    "CefIpVersion",
    "CefMplsLabelList",
    "CefOperStatus",
    "CefPathType",
    "CefPrefixSearchState")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "entPhysicalIndex")

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

(MplsVpnId,) = mibBuilder.importSymbols(
    "MPLS-VPN-MIB",
    "MplsVpnId")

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
 TextualConvention,
 TestAndIncr,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCefMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492)
)
if mibBuilder.loadTexts:
    ciscoCefMIB.setRevisions(
        ("2006-01-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCefMIB.setLastUpdated("200601300000Z")
if mibBuilder.loadTexts:
    ciscoCefMIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoCefMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-cef@cisco.com")
if mibBuilder.loadTexts:
    ciscoCefMIB.setDescription("Cisco Express Forwarding (CEF) describes a high speed switching mechanism that a router uses to forward packets from the inbound to the outbound interface. CEF uses two sets of data structures or tables, which it stores in router memory: Forwarding information base (FIB) - Describes a database of information used to make forwarding decisions. It is conceptually similar to a routing table or route-cache, although its implementation is different. Adjacency - Two nodes in the network are said to be adjacent if they can reach each other via a single hop across a link layer. CEF path is a valid route to reach to a destination IP prefix. Multiple paths may exist out of a router to the same destination prefix. CEF Load balancing capability share the traffic to the destination IP prefix over all the active paths. After obtaining the prefix in the CEF table with the longest match, output forwarding follows the chain of forwarding elements. Forwarding element (FE) may process the packet, forward the packet, drop or punt the packet or it may also pass the packet to the next forwarding element in the chain for further processing. Forwarding Elements are of various types but this MIB only represents the forwarding elements of adjacency and label types. Hence a forwarding element chain will be represented as a list of labels and adjacency. The adjacency may point to a forwarding element list again, if it is not the last forwarding element in this chain. For the simplest IP forwarding case, the prefix entry will point at an adjacency forwarding element. The IP adjacency processing function will apply the output features, add the encapsulation (performing any required fixups), and may send the packet out. If loadbalancing is configured, the prefix entry will point to lists of forwarding elements. One of these lists will be selected to forward the packet. Each forwarding element list dictates which of a set of possible packet transformations to apply on the way to the same neighbour. The following diagram represents relationship between three of the core tables in this MIB module. cefPrefixTable cefFESelectionTable +---------------+ points +--------------+ | | | | a set +----> | | | | | |---------------| of FE | |--------------| | | | | Selection | | | | | | |---------------| Entries | |--------------| | | | |------------+ | |<----+ |---------------| |--------------| | | | +--------------| | | | | | +---------------+ | +--------------+ | | | points to an | adjacency entry | | | | cefAdjTable | | +---------------+ may point | +->| | | | to a set | |---------------| of FE | | | | | Selection | |---------------| Entries | | | | |----------------+ |---------------| | | +---------------+ Some of the Cisco series routers (e.g. 7500 & 12000) support distributed CEF (dCEF), in which the line cards (LCs) make the packet forwarding decisions using locally stored copies of the same Forwarding information base (FIB) and adjacency tables as the Routing Processor (RP). Inter-Process Communication (IPC) is the protocol used by routers that support distributed packet forwarding. CEF updates are encoded as external Data Representation (XDR) information elements inside IPC messages. This MIB reflects the distributed nature of CEF, e.g. CEF has different instances running on the RP and the line cards. There may be instances of inconsistency between the CEF forwarding databases(i.e between CEF forwarding database on line cards and the CEF forwarding database on the RP). CEF consistency checkers (CC) detects this inconsistency. When two databases are compared by a consistency checker, a set of records from the first (master) database is looked up in the second (slave). There are two types of consistency checkers, active and passive. Active consistency checkers are invoked in response to some stimulus, i.e. when a packet cannot be forwarded because the prefix is not in the forwarding table or in response to a Management Station request. Passive consistency checkers operate in the background, scanning portions of the databases on a periodic basis. The full-scan checkers are active consistency checkers which are invoked in response to a Management Station Request. If 64-bit counter objects in this MIB are supported, then their associated 32-bit counter objects must also be supported. The 32-bit counters will report the low 32-bits of the associated 64-bit counter count (e.g., cefPrefixPkts will report the least significant 32 bits of cefPrefixHCPkts). The same rule should be applied for the 64-bit gauge objects and their assocaited 32-bit gauge objects. If 64-bit counters in this MIB are not supported, then an agent MUST NOT instantiate the corresponding objects with an incorrect value; rather, it MUST respond with the appropriate error/exception condition (e.g., noSuchInstance or noSuchName). Counters related to CEF accounting (e.g., cefPrefixPkts) MUST NOT be instantiated if the corresponding accounting method has been disabled. This MIB allows configuration and monitoring of CEF related objects.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCefMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCefMIBNotifs = _CiscoCefMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 0)
)
_CiscoCefMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCefMIBObjects = _CiscoCefMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1)
)
_CefFIB_ObjectIdentity = ObjectIdentity
cefFIB = _CefFIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1)
)
_CefFIBSummary_ObjectIdentity = ObjectIdentity
cefFIBSummary = _CefFIBSummary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 1)
)
_CefFIBSummaryTable_Object = MibTable
cefFIBSummaryTable = _CefFIBSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cefFIBSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cefFIBSummaryTable.setDescription("This table contains the summary information for the cefPrefixTable.")
_CefFIBSummaryEntry_Object = MibTableRow
cefFIBSummaryEntry = _CefFIBSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 1, 1, 1)
)
cefFIBSummaryEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
)
if mibBuilder.loadTexts:
    cefFIBSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefFIBSummaryEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the FIB summary related attributes for the managed entity. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefFIBIpVersion_Type = CefIpVersion
_CefFIBIpVersion_Object = MibTableColumn
cefFIBIpVersion = _CefFIBIpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 1, 1, 1, 1),
    _CefFIBIpVersion_Type()
)
cefFIBIpVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefFIBIpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cefFIBIpVersion.setDescription("The version of IP forwarding.")
_CefFIBSummaryFwdPrefixes_Type = Unsigned32
_CefFIBSummaryFwdPrefixes_Object = MibTableColumn
cefFIBSummaryFwdPrefixes = _CefFIBSummaryFwdPrefixes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 1, 1, 1, 2),
    _CefFIBSummaryFwdPrefixes_Type()
)
cefFIBSummaryFwdPrefixes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFIBSummaryFwdPrefixes.setStatus("current")
if mibBuilder.loadTexts:
    cefFIBSummaryFwdPrefixes.setDescription("Total number of forwarding Prefixes in FIB for the IP version specified by cefFIBIpVersion object.")
_CefPrefixTable_Object = MibTable
cefPrefixTable = _CefPrefixTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cefPrefixTable.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixTable.setDescription("A list of CEF forwarding prefixes.")
_CefPrefixEntry_Object = MibTableRow
cefPrefixEntry = _CefPrefixEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1)
)
cefPrefixEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefPrefixType"),
    (0, "CISCO-CEF-MIB", "cefPrefixAddr"),
    (0, "CISCO-CEF-MIB", "cefPrefixLen"),
)
if mibBuilder.loadTexts:
    cefPrefixEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the forwarding prefix attributes. CEF prefix based non-recursive stats are maintained in internal and external buckets (depending upon the value of cefIntNonrecursiveAccouting object in the CefIntEntry). entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefPrefixType_Type = InetAddressType
_CefPrefixType_Object = MibTableColumn
cefPrefixType = _CefPrefixType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 1),
    _CefPrefixType_Type()
)
cefPrefixType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefPrefixType.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixType.setDescription("The Network Prefix Type. This object specifies the address type used for cefPrefixAddr. Prefix entries are only valid for the address type of ipv4(1) and ipv6(2).")
_CefPrefixAddr_Type = InetAddress
_CefPrefixAddr_Object = MibTableColumn
cefPrefixAddr = _CefPrefixAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 2),
    _CefPrefixAddr_Type()
)
cefPrefixAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefPrefixAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixAddr.setDescription("The Network Prefix Address. The type of this address is determined by the value of the cefPrefixType object. This object is a Prefix Address containing the prefix with length specified by cefPrefixLen. Any bits beyond the length specified by cefPrefixLen are zeroed.")
_CefPrefixLen_Type = InetAddressPrefixLength
_CefPrefixLen_Object = MibTableColumn
cefPrefixLen = _CefPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 3),
    _CefPrefixLen_Type()
)
cefPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixLen.setDescription("Length in bits of the FIB Address prefix.")
_CefPrefixForwardingInfo_Type = SnmpAdminString
_CefPrefixForwardingInfo_Object = MibTableColumn
cefPrefixForwardingInfo = _CefPrefixForwardingInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 4),
    _CefPrefixForwardingInfo_Type()
)
cefPrefixForwardingInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixForwardingInfo.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixForwardingInfo.setDescription("This object indicates the associated forwarding element selection entries in cefFESelectionTable. The value of this object is index value (cefFESelectionName) of cefFESelectionTable.")
_CefPrefixPkts_Type = Counter32
_CefPrefixPkts_Object = MibTableColumn
cefPrefixPkts = _CefPrefixPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 5),
    _CefPrefixPkts_Type()
)
cefPrefixPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefPrefixPkts.setDescription("If CEF accounting is set to enable per prefix accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'perPrefix' accounting), then this object represents the number of packets switched to this prefix.")
_CefPrefixHCPkts_Type = Counter64
_CefPrefixHCPkts_Object = MibTableColumn
cefPrefixHCPkts = _CefPrefixHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 6),
    _CefPrefixHCPkts_Type()
)
cefPrefixHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixHCPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefPrefixHCPkts.setDescription("If CEF accounting is set to enable per prefix accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'perPrefix' accounting), then this object represents the number of packets switched to this prefix. This object is a 64-bit version of cefPrefixPkts.")
_CefPrefixBytes_Type = Counter32
_CefPrefixBytes_Object = MibTableColumn
cefPrefixBytes = _CefPrefixBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 7),
    _CefPrefixBytes_Type()
)
cefPrefixBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefPrefixBytes.setDescription("If CEF accounting is set to enable per prefix accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'perPrefix' accounting), then this object represents the number of bytes switched to this prefix.")
_CefPrefixHCBytes_Type = Counter64
_CefPrefixHCBytes_Object = MibTableColumn
cefPrefixHCBytes = _CefPrefixHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 8),
    _CefPrefixHCBytes_Type()
)
cefPrefixHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixHCBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefPrefixHCBytes.setDescription("If CEF accounting is set to enable per prefix accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'perPrefix' accounting), then this object represents the number of bytes switched to this prefix. This object is a 64-bit version of cefPrefixBytes.")
_CefPrefixInternalNRPkts_Type = Counter32
_CefPrefixInternalNRPkts_Object = MibTableColumn
cefPrefixInternalNRPkts = _CefPrefixInternalNRPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 9),
    _CefPrefixInternalNRPkts_Type()
)
cefPrefixInternalNRPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixInternalNRPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixInternalNRPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefPrefixInternalNRPkts.setDescription("If CEF accounting is set to enable non-recursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive packets in the internal bucket switched using this prefix.")
_CefPrefixInternalNRHCPkts_Type = Counter64
_CefPrefixInternalNRHCPkts_Object = MibTableColumn
cefPrefixInternalNRHCPkts = _CefPrefixInternalNRHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 10),
    _CefPrefixInternalNRHCPkts_Type()
)
cefPrefixInternalNRHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixInternalNRHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixInternalNRHCPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefPrefixInternalNRHCPkts.setDescription("If CEF accounting is set to enable non-recursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive packets in the internal bucket switched using this prefix. This object is a 64-bit version of cefPrefixInternalNRPkts.")
_CefPrefixInternalNRBytes_Type = Counter32
_CefPrefixInternalNRBytes_Object = MibTableColumn
cefPrefixInternalNRBytes = _CefPrefixInternalNRBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 11),
    _CefPrefixInternalNRBytes_Type()
)
cefPrefixInternalNRBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixInternalNRBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixInternalNRBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefPrefixInternalNRBytes.setDescription("If CEF accounting is set to enable nonRecursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive bytes in the internal bucket switched using this prefix.")
_CefPrefixInternalNRHCBytes_Type = Counter64
_CefPrefixInternalNRHCBytes_Object = MibTableColumn
cefPrefixInternalNRHCBytes = _CefPrefixInternalNRHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 12),
    _CefPrefixInternalNRHCBytes_Type()
)
cefPrefixInternalNRHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixInternalNRHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixInternalNRHCBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefPrefixInternalNRHCBytes.setDescription("If CEF accounting is set to enable nonRecursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive bytes in the internal bucket switched using this prefix. This object is a 64-bit version of cefPrefixInternalNRBytes.")
_CefPrefixExternalNRPkts_Type = Counter32
_CefPrefixExternalNRPkts_Object = MibTableColumn
cefPrefixExternalNRPkts = _CefPrefixExternalNRPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 13),
    _CefPrefixExternalNRPkts_Type()
)
cefPrefixExternalNRPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixExternalNRPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixExternalNRPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefPrefixExternalNRPkts.setDescription("If CEF accounting is set to enable non-recursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive packets in the external bucket switched using this prefix.")
_CefPrefixExternalNRHCPkts_Type = Counter64
_CefPrefixExternalNRHCPkts_Object = MibTableColumn
cefPrefixExternalNRHCPkts = _CefPrefixExternalNRHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 14),
    _CefPrefixExternalNRHCPkts_Type()
)
cefPrefixExternalNRHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixExternalNRHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixExternalNRHCPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefPrefixExternalNRHCPkts.setDescription("If CEF accounting is set to enable non-recursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive packets in the external bucket switched using this prefix. This object is a 64-bit version of cefPrefixExternalNRPkts.")
_CefPrefixExternalNRBytes_Type = Counter32
_CefPrefixExternalNRBytes_Object = MibTableColumn
cefPrefixExternalNRBytes = _CefPrefixExternalNRBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 15),
    _CefPrefixExternalNRBytes_Type()
)
cefPrefixExternalNRBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixExternalNRBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixExternalNRBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefPrefixExternalNRBytes.setDescription("If CEF accounting is set to enable nonRecursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive bytes in the external bucket switched using this prefix.")
_CefPrefixExternalNRHCBytes_Type = Counter64
_CefPrefixExternalNRHCBytes_Object = MibTableColumn
cefPrefixExternalNRHCBytes = _CefPrefixExternalNRHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 2, 1, 16),
    _CefPrefixExternalNRHCBytes_Type()
)
cefPrefixExternalNRHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPrefixExternalNRHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefPrefixExternalNRHCBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefPrefixExternalNRHCBytes.setDescription("If CEF accounting is set to enable nonRecursive accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'nonRecursive' accounting), then this object represents the number of non-recursive bytes in the external bucket switched using this prefix. This object is a 64-bit version of cefPrefixExternalNRBytes.")
_CefLMPrefixSpinLock_Type = TestAndIncr
_CefLMPrefixSpinLock_Object = MibScalar
cefLMPrefixSpinLock = _CefLMPrefixSpinLock_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 3),
    _CefLMPrefixSpinLock_Type()
)
cefLMPrefixSpinLock.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefLMPrefixSpinLock.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixSpinLock.setDescription("An advisory lock used to allow cooperating SNMP Command Generator applications to coordinate their use of the Set operation in creating Longest Match Prefix Entries in cefLMPrefixTable. When creating a new longest prefix match entry, the value of cefLMPrefixSpinLock should be retrieved. The destination address should be determined to be unique by the SNMP Command Generator application by consulting the cefLMPrefixTable. Finally, the longest prefix entry may be created (Set), including the advisory lock. If another SNMP Command Generator application has altered the longest prefix entry in the meantime, then the spin lock's value will have changed, and so this creation will fail because it will specify the wrong value for the spin lock. Since this is an advisory lock, the use of this lock is not enforced, but not using this lock may lead to conflict with the another SNMP command responder application which may also be acting on the cefLMPrefixTable.")
_CefLMPrefixTable_Object = MibTable
cefLMPrefixTable = _CefLMPrefixTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cefLMPrefixTable.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixTable.setDescription("A table of Longest Match Prefix Query requests. Generator application should utilize the cefLMPrefixSpinLock to try to avoid collisions. See DESCRIPTION clause of cefLMPrefixSpinLock.")
_CefLMPrefixEntry_Object = MibTableRow
cefLMPrefixEntry = _CefLMPrefixEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1)
)
cefLMPrefixEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefLMPrefixDestAddrType"),
    (0, "CISCO-CEF-MIB", "cefLMPrefixDestAddr"),
)
if mibBuilder.loadTexts:
    cefLMPrefixEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixEntry.setDescription("If CEF is enabled on the managed device, then each entry represents a longest Match Prefix request. A management station wishing to get the longest Match prefix for a given destination address should create the associate instance of the row status. The row status should be set to active(1) to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo(4). Once the request completes, the management station should retrieve the values of the objects of interest, and should then delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completion. Entries are lost after an agent restart. I.e. to find out the longest prefix match for destination address of A.B.C.D on entity whose entityPhysicalIndex is 1, the Management station will create an entry in cefLMPrefixTable with cefLMPrefixRowStatus.1(entPhysicalIndex).1(ipv4).A.B.C.D set to createAndGo(4). Management Station may query the value of objects cefLMPrefix and cefLMPrefixLen to find out the corresponding prefix entry from the cefPrefixTable once the value of cefLMPrefixState is set to matchFound(2). entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF. ")
_CefLMPrefixDestAddrType_Type = InetAddressType
_CefLMPrefixDestAddrType_Object = MibTableColumn
cefLMPrefixDestAddrType = _CefLMPrefixDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1, 1),
    _CefLMPrefixDestAddrType_Type()
)
cefLMPrefixDestAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefLMPrefixDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixDestAddrType.setDescription("The Destination Address Type. This object specifies the address type used for cefLMPrefixDestAddr. Longest Match Prefix entries are only valid for the address type of ipv4(1) and ipv6(2).")
_CefLMPrefixDestAddr_Type = InetAddress
_CefLMPrefixDestAddr_Object = MibTableColumn
cefLMPrefixDestAddr = _CefLMPrefixDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1, 2),
    _CefLMPrefixDestAddr_Type()
)
cefLMPrefixDestAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefLMPrefixDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixDestAddr.setDescription("The Destination Address. The type of this address is determined by the value of the cefLMPrefixDestAddrType object.")
_CefLMPrefixState_Type = CefPrefixSearchState
_CefLMPrefixState_Object = MibTableColumn
cefLMPrefixState = _CefLMPrefixState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1, 3),
    _CefLMPrefixState_Type()
)
cefLMPrefixState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefLMPrefixState.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixState.setDescription("Indicates the state of this prefix search request.")
_CefLMPrefixAddr_Type = InetAddress
_CefLMPrefixAddr_Object = MibTableColumn
cefLMPrefixAddr = _CefLMPrefixAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1, 4),
    _CefLMPrefixAddr_Type()
)
cefLMPrefixAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefLMPrefixAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixAddr.setDescription("The Network Prefix Address. Index to the cefPrefixTable. The type of this address is determined by the value of the cefLMPrefixDestAddrType object.")
_CefLMPrefixLen_Type = InetAddressPrefixLength
_CefLMPrefixLen_Object = MibTableColumn
cefLMPrefixLen = _CefLMPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1, 5),
    _CefLMPrefixLen_Type()
)
cefLMPrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefLMPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixLen.setDescription("The Network Prefix Length. Index to the cefPrefixTable.")
_CefLMPrefixRowStatus_Type = RowStatus
_CefLMPrefixRowStatus_Object = MibTableColumn
cefLMPrefixRowStatus = _CefLMPrefixRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 4, 1, 6),
    _CefLMPrefixRowStatus_Type()
)
cefLMPrefixRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cefLMPrefixRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefLMPrefixRowStatus.setDescription("The status of this table entry. Once the entry status is set to active(1), the associated entry cannot be modified until the request completes (cefLMPrefixState transitions to matchFound(2) or noMatchFound(3)). Once the longest match request has been created (i.e. the cefLMPrefixRowStatus has been made active), the entry cannot be modified - the only operation possible after this is to delete the row.")
_CefPathTable_Object = MibTable
cefPathTable = _CefPathTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cefPathTable.setStatus("current")
if mibBuilder.loadTexts:
    cefPathTable.setDescription("CEF prefix path is a valid route to reach to a destination IP prefix. Multiple paths may exist out of a router to the same destination prefix. This table specify lists of CEF paths.")
_CefPathEntry_Object = MibTableRow
cefPathEntry = _CefPathEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5, 1)
)
cefPathEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefPrefixType"),
    (0, "CISCO-CEF-MIB", "cefPrefixAddr"),
    (0, "CISCO-CEF-MIB", "cefPrefixLen"),
    (0, "CISCO-CEF-MIB", "cefPathId"),
)
if mibBuilder.loadTexts:
    cefPathEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefPathEntry.setDescription("If CEF is enabled on the Managed device, each entry contain a CEF prefix path. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")


class _CefPathId_Type(Integer32):
    """Custom type cefPathId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CefPathId_Type.__name__ = "Integer32"
_CefPathId_Object = MibTableColumn
cefPathId = _CefPathId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5, 1, 1),
    _CefPathId_Type()
)
cefPathId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefPathId.setStatus("current")
if mibBuilder.loadTexts:
    cefPathId.setDescription("The locally arbitrary, but unique identifier associated with this prefix path entry.")
_CefPathType_Type = CefPathType
_CefPathType_Object = MibTableColumn
cefPathType = _CefPathType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5, 1, 2),
    _CefPathType_Type()
)
cefPathType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPathType.setStatus("current")
if mibBuilder.loadTexts:
    cefPathType.setDescription("Type for this CEF Path.")
_CefPathInterface_Type = InterfaceIndexOrZero
_CefPathInterface_Object = MibTableColumn
cefPathInterface = _CefPathInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5, 1, 3),
    _CefPathInterface_Type()
)
cefPathInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPathInterface.setStatus("current")
if mibBuilder.loadTexts:
    cefPathInterface.setDescription("Interface associated with this CEF path. A value of zero for this object will indicate that no interface is associated with this path entry.")
_CefPathNextHopAddr_Type = InetAddress
_CefPathNextHopAddr_Object = MibTableColumn
cefPathNextHopAddr = _CefPathNextHopAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5, 1, 4),
    _CefPathNextHopAddr_Type()
)
cefPathNextHopAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPathNextHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefPathNextHopAddr.setDescription("Next hop address associated with this CEF path. The value of this object is only relevant for attached next hop and recursive next hop path types (when the object cefPathType is set to attachedNexthop(4) or recursiveNexthop(5)). and will be set to zero for other path types. The type of this address is determined by the value of the cefPrefixType object.")
_CefPathRecurseVrfName_Type = MplsVpnId
_CefPathRecurseVrfName_Object = MibTableColumn
cefPathRecurseVrfName = _CefPathRecurseVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 1, 5, 1, 5),
    _CefPathRecurseVrfName_Type()
)
cefPathRecurseVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPathRecurseVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cefPathRecurseVrfName.setDescription("The recursive vrf name associated with this path. The value of this object is only relevant for recursive next hop path types (when the object cefPathType is set to recursiveNexthop(5)), and '0x00' will be returned for other path types.")
_CefAdj_ObjectIdentity = ObjectIdentity
cefAdj = _CefAdj_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2)
)
_CefAdjSummary_ObjectIdentity = ObjectIdentity
cefAdjSummary = _CefAdjSummary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1)
)
_CefAdjSummaryTable_Object = MibTable
cefAdjSummaryTable = _CefAdjSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cefAdjSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryTable.setDescription("This table contains the summary information for the cefAdjTable.")
_CefAdjSummaryEntry_Object = MibTableRow
cefAdjSummaryEntry = _CefAdjSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1, 1)
)
cefAdjSummaryEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefAdjSummaryLinkType"),
)
if mibBuilder.loadTexts:
    cefAdjSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the CEF Adjacency summary related attributes for the Managed entity. A row exists for each adjacency link type. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefAdjSummaryLinkType_Type = CefAdjLinkType
_CefAdjSummaryLinkType_Object = MibTableColumn
cefAdjSummaryLinkType = _CefAdjSummaryLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1, 1, 1),
    _CefAdjSummaryLinkType_Type()
)
cefAdjSummaryLinkType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefAdjSummaryLinkType.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryLinkType.setDescription("The link type of the adjacency.")
_CefAdjSummaryComplete_Type = Unsigned32
_CefAdjSummaryComplete_Object = MibTableColumn
cefAdjSummaryComplete = _CefAdjSummaryComplete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1, 1, 2),
    _CefAdjSummaryComplete_Type()
)
cefAdjSummaryComplete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjSummaryComplete.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryComplete.setDescription("The total number of complete adjacencies. The total number of adjacencies which can be used to switch traffic to a neighbour.")
_CefAdjSummaryIncomplete_Type = Unsigned32
_CefAdjSummaryIncomplete_Object = MibTableColumn
cefAdjSummaryIncomplete = _CefAdjSummaryIncomplete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1, 1, 3),
    _CefAdjSummaryIncomplete_Type()
)
cefAdjSummaryIncomplete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjSummaryIncomplete.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryIncomplete.setDescription("The total number of incomplete adjacencies. The total number of adjacencies which cannot be used to switch traffic in their current state.")
_CefAdjSummaryFixup_Type = Unsigned32
_CefAdjSummaryFixup_Object = MibTableColumn
cefAdjSummaryFixup = _CefAdjSummaryFixup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1, 1, 4),
    _CefAdjSummaryFixup_Type()
)
cefAdjSummaryFixup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjSummaryFixup.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryFixup.setDescription("The total number of adjacencies for which the Layer 2 encapsulation string (header) may be updated (fixed up) at packet switch time.")
_CefAdjSummaryRedirect_Type = Unsigned32
_CefAdjSummaryRedirect_Object = MibTableColumn
cefAdjSummaryRedirect = _CefAdjSummaryRedirect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 1, 1, 1, 5),
    _CefAdjSummaryRedirect_Type()
)
cefAdjSummaryRedirect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjSummaryRedirect.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSummaryRedirect.setReference("1. Internet Architecture Extensions for Shared Media, RFC 1620, May 1994.")
if mibBuilder.loadTexts:
    cefAdjSummaryRedirect.setDescription("The total number of adjacencies for which ip redirect (or icmp redirection) is enabled. The value of this object is only relevant for ipv4 and ipv6 link type (when the index object cefAdjSummaryLinkType value is ipv4(1) or ipv6(2)) and will be set to zero for other link types. ")
_CefAdjTable_Object = MibTable
cefAdjTable = _CefAdjTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cefAdjTable.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjTable.setDescription("A list of CEF adjacencies.")
_CefAdjEntry_Object = MibTableRow
cefAdjEntry = _CefAdjEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1)
)
cefAdjEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CEF-MIB", "cefAdjNextHopAddrType"),
    (0, "CISCO-CEF-MIB", "cefAdjNextHopAddr"),
    (0, "CISCO-CEF-MIB", "cefAdjConnId"),
    (0, "CISCO-CEF-MIB", "cefAdjSummaryLinkType"),
)
if mibBuilder.loadTexts:
    cefAdjEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the adjacency attributes. Adjacency entries may exist for all the interfaces on which packets can be switched out of the device. The interface is instantiated by ifIndex. Therefore, the interface index must have been assigned, according to the applicable procedures, before it can be meaningfully used. Generally, this means that the interface must exist. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefAdjNextHopAddrType_Type = InetAddressType
_CefAdjNextHopAddrType_Object = MibTableColumn
cefAdjNextHopAddrType = _CefAdjNextHopAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 1),
    _CefAdjNextHopAddrType_Type()
)
cefAdjNextHopAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefAdjNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjNextHopAddrType.setDescription("Address type for the cefAdjNextHopAddr. This object specifies the address type used for cefAdjNextHopAddr. Adjacency entries are only valid for the address type of ipv4(1) and ipv6(2).")
_CefAdjNextHopAddr_Type = InetAddress
_CefAdjNextHopAddr_Object = MibTableColumn
cefAdjNextHopAddr = _CefAdjNextHopAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 2),
    _CefAdjNextHopAddr_Type()
)
cefAdjNextHopAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefAdjNextHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjNextHopAddr.setDescription("The next Hop address for this adjacency. The type of this address is determined by the value of the cefAdjNextHopAddrType object.")


class _CefAdjConnId_Type(Unsigned32):
    """Custom type cefAdjConnId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CefAdjConnId_Type.__name__ = "Unsigned32"
_CefAdjConnId_Object = MibTableColumn
cefAdjConnId = _CefAdjConnId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 3),
    _CefAdjConnId_Type()
)
cefAdjConnId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefAdjConnId.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjConnId.setDescription("In cases where cefLinkType, interface and the next hop address are not able to uniquely define an adjacency entry (e.g. ATM and Frame Relay Bundles), this object is a unique identifier to differentiate between these adjacency entries. In all the other cases the value of this index object will be 0.")
_CefAdjSource_Type = CefAdjacencySource
_CefAdjSource_Object = MibTableColumn
cefAdjSource = _CefAdjSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 4),
    _CefAdjSource_Type()
)
cefAdjSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjSource.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjSource.setDescription("If the adjacency is created because some neighbour discovery mechanism has discovered a neighbour and all the information required to build a frame header to encapsulate traffic to the neighbour is available then the source of adjacency is set to the mechanism by which the adjacency is learned.")
_CefAdjEncap_Type = SnmpAdminString
_CefAdjEncap_Object = MibTableColumn
cefAdjEncap = _CefAdjEncap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 5),
    _CefAdjEncap_Type()
)
cefAdjEncap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjEncap.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjEncap.setDescription("The layer 2 encapsulation string to be used for sending the packet out using this adjacency.")
_CefAdjFixup_Type = SnmpAdminString
_CefAdjFixup_Object = MibTableColumn
cefAdjFixup = _CefAdjFixup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 6),
    _CefAdjFixup_Type()
)
cefAdjFixup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjFixup.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjFixup.setDescription("For the cases, where the encapsulation string is decided at packet switch time, the adjacency encapsulation string specified by object cefAdjEncap require a fixup. I.e. for the adjacencies out of IP Tunnels, the string prepended is an IP header which has fields which can only be setup at packet switch time. The value of this object represent the kind of fixup applied to the packet. If the encapsulation string doesn't require any fixup, then the value of this object will be of zero length.")


class _CefAdjMTU_Type(Unsigned32):
    """Custom type cefAdjMTU based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CefAdjMTU_Type.__name__ = "Unsigned32"
_CefAdjMTU_Object = MibTableColumn
cefAdjMTU = _CefAdjMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 7),
    _CefAdjMTU_Type()
)
cefAdjMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjMTU.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjMTU.setUnits("bytes")
if mibBuilder.loadTexts:
    cefAdjMTU.setDescription("The Layer 3 MTU which can be transmitted using this adjacency.")
_CefAdjForwardingInfo_Type = SnmpAdminString
_CefAdjForwardingInfo_Object = MibTableColumn
cefAdjForwardingInfo = _CefAdjForwardingInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 8),
    _CefAdjForwardingInfo_Type()
)
cefAdjForwardingInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjForwardingInfo.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjForwardingInfo.setDescription("This object selects a forwarding info entry defined in the cefFESelectionTable. The selected target is defined by an entry in the cefFESelectionTable whose index value (cefFESelectionName) is equal to this object. The value of this object will be of zero length if this adjacency entry is the last forwarding element in the forwarding path.")
_CefAdjPkts_Type = Counter32
_CefAdjPkts_Object = MibTableColumn
cefAdjPkts = _CefAdjPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 9),
    _CefAdjPkts_Type()
)
cefAdjPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefAdjPkts.setDescription("Number of pkts transmitted using this adjacency.")
_CefAdjHCPkts_Type = Counter64
_CefAdjHCPkts_Object = MibTableColumn
cefAdjHCPkts = _CefAdjHCPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 10),
    _CefAdjHCPkts_Type()
)
cefAdjHCPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjHCPkts.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjHCPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cefAdjHCPkts.setDescription("Number of pkts transmitted using this adjacency. This object is a 64-bit version of cefAdjPkts.")
_CefAdjBytes_Type = Counter32
_CefAdjBytes_Object = MibTableColumn
cefAdjBytes = _CefAdjBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 11),
    _CefAdjBytes_Type()
)
cefAdjBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefAdjBytes.setDescription("Number of bytes transmitted using this adjacency.")
_CefAdjHCBytes_Type = Counter64
_CefAdjHCBytes_Object = MibTableColumn
cefAdjHCBytes = _CefAdjHCBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 2, 2, 1, 12),
    _CefAdjHCBytes_Type()
)
cefAdjHCBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefAdjHCBytes.setStatus("current")
if mibBuilder.loadTexts:
    cefAdjHCBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cefAdjHCBytes.setDescription("Number of bytes transmitted using this adjacency. This object is a 64-bit version of cefAdjBytes.")
_CefFE_ObjectIdentity = ObjectIdentity
cefFE = _CefFE_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3)
)
_CefFESelectionTable_Object = MibTable
cefFESelectionTable = _CefFESelectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cefFESelectionTable.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionTable.setDescription("A list of forwarding element selection entries.")
_CefFESelectionEntry_Object = MibTableRow
cefFESelectionEntry = _CefFESelectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1)
)
cefFESelectionEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFESelectionName"),
    (0, "CISCO-CEF-MIB", "cefFESelectionId"),
)
if mibBuilder.loadTexts:
    cefFESelectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionEntry.setDescription("If CEF is enabled on the Managed device, each entry contain a CEF forwarding element selection list. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")


class _CefFESelectionName_Type(SnmpAdminString):
    """Custom type cefFESelectionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CefFESelectionName_Type.__name__ = "SnmpAdminString"
_CefFESelectionName_Object = MibTableColumn
cefFESelectionName = _CefFESelectionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 1),
    _CefFESelectionName_Type()
)
cefFESelectionName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefFESelectionName.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionName.setDescription("The locally arbitrary, but unique identifier used to select a set of forwarding element lists.")


class _CefFESelectionId_Type(Integer32):
    """Custom type cefFESelectionId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CefFESelectionId_Type.__name__ = "Integer32"
_CefFESelectionId_Object = MibTableColumn
cefFESelectionId = _CefFESelectionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 2),
    _CefFESelectionId_Type()
)
cefFESelectionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefFESelectionId.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionId.setDescription("Secondary index to identify a forwarding elements List in this Table.")
_CefFESelectionSpecial_Type = CefForwardingElementSpecialType
_CefFESelectionSpecial_Object = MibTableColumn
cefFESelectionSpecial = _CefFESelectionSpecial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 3),
    _CefFESelectionSpecial_Type()
)
cefFESelectionSpecial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionSpecial.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionSpecial.setDescription("Special processing for a destination is indicated through the use of special forwarding element. If the forwarding element list contains the special forwarding element, then this object represents the type of special forwarding element.")
_CefFESelectionLabels_Type = CefMplsLabelList
_CefFESelectionLabels_Object = MibTableColumn
cefFESelectionLabels = _CefFESelectionLabels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 4),
    _CefFESelectionLabels_Type()
)
cefFESelectionLabels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionLabels.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionLabels.setDescription("This object represent the MPLS Labels associated with this forwarding Element List. The value of this object will be irrelevant and will be set to zero length if the forwarding element list doesn't contain a label forwarding element. A zero length label list will indicate that there is no label forwarding element associated with this selection entry.")
_CefFESelectionAdjLinkType_Type = CefAdjLinkType
_CefFESelectionAdjLinkType_Object = MibTableColumn
cefFESelectionAdjLinkType = _CefFESelectionAdjLinkType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 5),
    _CefFESelectionAdjLinkType_Type()
)
cefFESelectionAdjLinkType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionAdjLinkType.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionAdjLinkType.setDescription("This object represent the link type for the adjacency associated with this forwarding Element List. The value of this object will be irrelevant and will be set to unknown(5) if the forwarding element list doesn't contain an adjacency forwarding element.")
_CefFESelectionAdjInterface_Type = InterfaceIndexOrZero
_CefFESelectionAdjInterface_Object = MibTableColumn
cefFESelectionAdjInterface = _CefFESelectionAdjInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 6),
    _CefFESelectionAdjInterface_Type()
)
cefFESelectionAdjInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionAdjInterface.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionAdjInterface.setDescription("This object represent the interface for the adjacency associated with this forwarding Element List. The value of this object will be irrelevant and will be set to zero if the forwarding element list doesn't contain an adjacency forwarding element.")
_CefFESelectionAdjNextHopAddrType_Type = InetAddressType
_CefFESelectionAdjNextHopAddrType_Object = MibTableColumn
cefFESelectionAdjNextHopAddrType = _CefFESelectionAdjNextHopAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 7),
    _CefFESelectionAdjNextHopAddrType_Type()
)
cefFESelectionAdjNextHopAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionAdjNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionAdjNextHopAddrType.setDescription("This object represent the next hop address type for the adjacency associated with this forwarding Element List. The value of this object will be irrelevant and will be set to unknown(0) if the forwarding element list doesn't contain an adjacency forwarding element.")
_CefFESelectionAdjNextHopAddr_Type = InetAddress
_CefFESelectionAdjNextHopAddr_Object = MibTableColumn
cefFESelectionAdjNextHopAddr = _CefFESelectionAdjNextHopAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 8),
    _CefFESelectionAdjNextHopAddr_Type()
)
cefFESelectionAdjNextHopAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionAdjNextHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionAdjNextHopAddr.setDescription("This object represent the next hop address for the adjacency associated with this forwarding Element List. The value of this object will be irrelevant and will be set to zero if the forwarding element list doesn't contain an adjacency forwarding element.")


class _CefFESelectionAdjConnId_Type(Unsigned32):
    """Custom type cefFESelectionAdjConnId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CefFESelectionAdjConnId_Type.__name__ = "Unsigned32"
_CefFESelectionAdjConnId_Object = MibTableColumn
cefFESelectionAdjConnId = _CefFESelectionAdjConnId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 9),
    _CefFESelectionAdjConnId_Type()
)
cefFESelectionAdjConnId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionAdjConnId.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionAdjConnId.setDescription("This object represent the connection id for the adjacency associated with this forwarding Element List. The value of this object will be irrelevant and will be set to zero if the forwarding element list doesn't contain an adjacency forwarding element. In cases where cefFESelectionAdjLinkType, interface and the next hop address are not able to uniquely define an adjacency entry (e.g. ATM and Frame Relay Bundles), this object is a unique identifier to differentiate between these adjacency entries.")
_CefFESelectionVrfName_Type = MplsVpnId
_CefFESelectionVrfName_Object = MibTableColumn
cefFESelectionVrfName = _CefFESelectionVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 10),
    _CefFESelectionVrfName_Type()
)
cefFESelectionVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionVrfName.setDescription("This object represent the Vrf name for the lookup associated with this forwarding Element List. The value of this object will be irrelevant and will be set to a string containing the single octet 0x00 if the forwarding element list doesn't contain a lookup forwarding element.")


class _CefFESelectionWeight_Type(Unsigned32):
    """Custom type cefFESelectionWeight based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CefFESelectionWeight_Type.__name__ = "Unsigned32"
_CefFESelectionWeight_Object = MibTableColumn
cefFESelectionWeight = _CefFESelectionWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 3, 1, 1, 11),
    _CefFESelectionWeight_Type()
)
cefFESelectionWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefFESelectionWeight.setStatus("current")
if mibBuilder.loadTexts:
    cefFESelectionWeight.setDescription("This object represent the weighting for load balancing between multiple Forwarding Element Lists. The value of this object will be zero if load balancing is associated with this selection entry.")
_CefGlobal_ObjectIdentity = ObjectIdentity
cefGlobal = _CefGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4)
)
_CefCfgTable_Object = MibTable
cefCfgTable = _CefCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cefCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgTable.setDescription("This table contains global config parameter of CEF on the Managed device.")
_CefCfgEntry_Object = MibTableRow
cefCfgEntry = _CefCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1)
)
cefCfgEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
)
if mibBuilder.loadTexts:
    cefCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgEntry.setDescription("If the Managed device supports CEF, each entry contains the CEF config parameter for the managed entity. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefCfgAdminState_Type = CefAdminStatus
_CefCfgAdminState_Object = MibTableColumn
cefCfgAdminState = _CefCfgAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 1),
    _CefCfgAdminState_Type()
)
cefCfgAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgAdminState.setDescription("The desired state of CEF.")
_CefCfgOperState_Type = CefOperStatus
_CefCfgOperState_Object = MibTableColumn
cefCfgOperState = _CefCfgOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 2),
    _CefCfgOperState_Type()
)
cefCfgOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCfgOperState.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgOperState.setDescription("The current operational state of CEF. If the cefCfgAdminState is disabled(2), then cefOperState will eventually go to the down(2) state unless some error has occurred. If cefCfgAdminState is changed to enabled(1) then cefCfgOperState should change to up(1) only if the CEF entity is ready to forward the packets using Cisco Express Forwarding (CEF) else it should remain in the down(2) state. The up(1) state for this object indicates that CEF entity is forwarding the packet using Cisco Express Forwarding.")
_CefCfgDistributionAdminState_Type = CefAdminStatus
_CefCfgDistributionAdminState_Object = MibTableColumn
cefCfgDistributionAdminState = _CefCfgDistributionAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 3),
    _CefCfgDistributionAdminState_Type()
)
cefCfgDistributionAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgDistributionAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgDistributionAdminState.setDescription("The desired state of CEF distribution.")
_CefCfgDistributionOperState_Type = CefOperStatus
_CefCfgDistributionOperState_Object = MibTableColumn
cefCfgDistributionOperState = _CefCfgDistributionOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 4),
    _CefCfgDistributionOperState_Type()
)
cefCfgDistributionOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCfgDistributionOperState.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgDistributionOperState.setDescription("The current operational state of CEF distribution. If the cefCfgDistributionAdminState is disabled(2), then cefDistributionOperState will eventually go to the down(2) state unless some error has occurred. If cefCfgDistributionAdminState is changed to enabled(1) then cefCfgDistributionOperState should change to up(1) only if the CEF entity is ready to forward the packets using Distributed Cisco Express Forwarding (dCEF) else it should remain in the down(2) state. The up(1) state for this object indicates that CEF entity is forwarding the packet using Distributed Cisco Express Forwarding.")


class _CefCfgAccountingMap_Type(Bits):
    """Custom type cefCfgAccountingMap based on Bits"""
    namedValues = NamedValues(
        *(("nonRecursive", 0),
          ("perPrefix", 1),
          ("prefixLength", 2))
    )

_CefCfgAccountingMap_Type.__name__ = "Bits"
_CefCfgAccountingMap_Object = MibTableColumn
cefCfgAccountingMap = _CefCfgAccountingMap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 5),
    _CefCfgAccountingMap_Type()
)
cefCfgAccountingMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgAccountingMap.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgAccountingMap.setDescription("This object represents a bitmap of network accounting options. CEF network accounting is disabled by default. CEF network accounting can be enabled by selecting one or more of the following CEF accounting option for the value of this object. nonRecursive(0): enables accounting through nonrecursive prefixes. perPrefix(1): enables the collection of the numbers of pkts and bytes express forwarded to a destination (prefix) prefixLength(2): enables accounting through prefixlength. Once the accounting is enabled, the corresponding stats can be retrieved from the cefPrefixTable and cefStatsPrefixLenTable. ")


class _CefCfgLoadSharingAlgorithm_Type(Integer32):
    """Custom type cefCfgLoadSharingAlgorithm based on Integer32"""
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
          ("original", 2),
          ("tunnel", 3),
          ("universal", 4))
    )


_CefCfgLoadSharingAlgorithm_Type.__name__ = "Integer32"
_CefCfgLoadSharingAlgorithm_Object = MibTableColumn
cefCfgLoadSharingAlgorithm = _CefCfgLoadSharingAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 6),
    _CefCfgLoadSharingAlgorithm_Type()
)
cefCfgLoadSharingAlgorithm.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgLoadSharingAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgLoadSharingAlgorithm.setDescription("Indicates the CEF Load balancing algorithm. Setting this object to none(1) will disable the Load sharing for the specified entry. CEF load balancing can be enabled by setting this object to one of following Algorithms: original(2) : This algorithm is based on a source and destination hash tunnel(3) : This algorithm is used in tunnels environments or in environments where there are only a few source universal(4) : This algorithm uses a source and destination and ID hash If the value of this object is set to 'tunnel' or 'universal', then the FIXED ID for these algorithms may be specified by the managed object cefLoadSharingID. ")


class _CefCfgLoadSharingID_Type(Unsigned32):
    """Custom type cefCfgLoadSharingID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 4294967295),
    )


_CefCfgLoadSharingID_Type.__name__ = "Unsigned32"
_CefCfgLoadSharingID_Object = MibTableColumn
cefCfgLoadSharingID = _CefCfgLoadSharingID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 7),
    _CefCfgLoadSharingID_Type()
)
cefCfgLoadSharingID.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgLoadSharingID.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgLoadSharingID.setDescription("The Fixed ID associated with the managed object cefCfgLoadSharingAlgorithm. The hash of this object value may be used by the Load Sharing Algorithm. The value of this object is not relevant and will be set to zero if the value of managed object cefCfgLoadSharingAlgorithm is set to none(1) or original(2). The default value of this object is calculated by the device at the time of initialization.")
_CefCfgTrafficStatsLoadInterval_Type = Unsigned32
_CefCfgTrafficStatsLoadInterval_Object = MibTableColumn
cefCfgTrafficStatsLoadInterval = _CefCfgTrafficStatsLoadInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 8),
    _CefCfgTrafficStatsLoadInterval_Type()
)
cefCfgTrafficStatsLoadInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgTrafficStatsLoadInterval.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgTrafficStatsLoadInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cefCfgTrafficStatsLoadInterval.setDescription("The interval time over which the CEF traffic statistics are collected.")


class _CefCfgTrafficStatsUpdateRate_Type(Unsigned32):
    """Custom type cefCfgTrafficStatsUpdateRate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 65535),
    )


_CefCfgTrafficStatsUpdateRate_Type.__name__ = "Unsigned32"
_CefCfgTrafficStatsUpdateRate_Object = MibTableColumn
cefCfgTrafficStatsUpdateRate = _CefCfgTrafficStatsUpdateRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 1, 1, 9),
    _CefCfgTrafficStatsUpdateRate_Type()
)
cefCfgTrafficStatsUpdateRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCfgTrafficStatsUpdateRate.setStatus("current")
if mibBuilder.loadTexts:
    cefCfgTrafficStatsUpdateRate.setUnits("seconds")
if mibBuilder.loadTexts:
    cefCfgTrafficStatsUpdateRate.setDescription("The frequency with which the line card sends the traffic load statistics to the Router Processor. Setting the value of this object to 0 will disable the CEF traffic statistics collection.")
_CefResourceTable_Object = MibTable
cefResourceTable = _CefResourceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cefResourceTable.setStatus("current")
if mibBuilder.loadTexts:
    cefResourceTable.setDescription("This table contains global resource information of CEF on the Managed device.")
_CefResourceEntry_Object = MibTableRow
cefResourceEntry = _CefResourceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 2, 1)
)
cefResourceEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefResourceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefResourceEntry.setDescription("If the Managed device supports CEF, each entry contains the CEF Resource parameters for the managed entity. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefResourceMemoryUsed_Type = Gauge32
_CefResourceMemoryUsed_Object = MibTableColumn
cefResourceMemoryUsed = _CefResourceMemoryUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 2, 1, 1),
    _CefResourceMemoryUsed_Type()
)
cefResourceMemoryUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefResourceMemoryUsed.setStatus("current")
if mibBuilder.loadTexts:
    cefResourceMemoryUsed.setUnits("bytes")
if mibBuilder.loadTexts:
    cefResourceMemoryUsed.setDescription("Indicates the number of bytes from the Processor Memory Pool that are currently in use by CEF on the managed entity.")
_CefResourceFailureReason_Type = CefFailureReason
_CefResourceFailureReason_Object = MibTableColumn
cefResourceFailureReason = _CefResourceFailureReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 4, 2, 1, 2),
    _CefResourceFailureReason_Type()
)
cefResourceFailureReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefResourceFailureReason.setStatus("current")
if mibBuilder.loadTexts:
    cefResourceFailureReason.setDescription("The CEF resource failure reason which may lead to CEF being disabled on the managed entity.")
_CefInterface_ObjectIdentity = ObjectIdentity
cefInterface = _CefInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 5)
)
_CefIntTable_Object = MibTable
cefIntTable = _CefIntTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cefIntTable.setStatus("current")
if mibBuilder.loadTexts:
    cefIntTable.setDescription("This Table contains interface specific information of CEF on the Managed device.")
_CefIntEntry_Object = MibTableRow
cefIntEntry = _CefIntEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 5, 1, 1)
)
cefIntEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cefIntEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefIntEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the CEF attributes associated with an interface. The interface is instantiated by ifIndex. Therefore, the interface index must have been assigned, according to the applicable procedures, before it can be meaningfully used. Generally, this means that the interface must exist. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")


class _CefIntSwitchingState_Type(Integer32):
    """Custom type cefIntSwitchingState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("cefEnabled", 1),
          ("distCefEnabled", 2),
          ("cefDisabled", 3))
    )


_CefIntSwitchingState_Type.__name__ = "Integer32"
_CefIntSwitchingState_Object = MibTableColumn
cefIntSwitchingState = _CefIntSwitchingState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 5, 1, 1, 1),
    _CefIntSwitchingState_Type()
)
cefIntSwitchingState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefIntSwitchingState.setStatus("current")
if mibBuilder.loadTexts:
    cefIntSwitchingState.setDescription("The CEF switching State for the interface. If CEF is enabled but distributed CEF(dCEF) is disabled then CEF is in cefEnabled(1) state. If distributed CEF is enabled, then CEF is in distCefEnabled(2) state. The cefDisabled(3) state indicates that CEF is disabled. The CEF switching state is only applicable to the received packet on the interface.")


class _CefIntLoadSharing_Type(Integer32):
    """Custom type cefIntLoadSharing based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("perPacket", 1),
          ("perDestination", 2))
    )


_CefIntLoadSharing_Type.__name__ = "Integer32"
_CefIntLoadSharing_Object = MibTableColumn
cefIntLoadSharing = _CefIntLoadSharing_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 5, 1, 1, 2),
    _CefIntLoadSharing_Type()
)
cefIntLoadSharing.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefIntLoadSharing.setStatus("current")
if mibBuilder.loadTexts:
    cefIntLoadSharing.setDescription("The status of load sharing on the interface. perPacket(1) : Router to send data packets over successive equal-cost paths without regard to individual hosts or user sessions. perDestination(2) : Router to use multiple, equal-cost paths to achieve load sharing Load sharing is enabled by default for an interface when CEF is enabled.")


class _CefIntNonrecursiveAccouting_Type(Integer32):
    """Custom type cefIntNonrecursiveAccouting based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internal", 1),
          ("external", 2))
    )


_CefIntNonrecursiveAccouting_Type.__name__ = "Integer32"
_CefIntNonrecursiveAccouting_Object = MibTableColumn
cefIntNonrecursiveAccouting = _CefIntNonrecursiveAccouting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 5, 1, 1, 3),
    _CefIntNonrecursiveAccouting_Type()
)
cefIntNonrecursiveAccouting.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefIntNonrecursiveAccouting.setStatus("current")
if mibBuilder.loadTexts:
    cefIntNonrecursiveAccouting.setDescription("The CEF accounting mode for the interface. CEF prefix based non-recursive accounting on an interface can be configured to store the stats for non-recursive prefixes in a internal or external bucket. internal(1) : Count input traffic in the nonrecursive internal bucket external(2) : Count input traffic in the nonrecursive external bucket The value of this object will only be effective if value of the object cefAccountingMap is set to enable nonRecursive(1) accounting.")
_CefPeer_ObjectIdentity = ObjectIdentity
cefPeer = _CefPeer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6)
)
_CefPeerTable_Object = MibTable
cefPeerTable = _CefPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cefPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerTable.setDescription("Entity acting as RP (Routing Processor) keeps the CEF states for the line card entities and communicates with the line card entities using XDR. This Table contains the CEF information related to peer entities on the managed device.")
_CefPeerEntry_Object = MibTableRow
cefPeerEntry = _CefPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 1, 1)
)
cefPeerEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "entPeerPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the CEF related attributes associated with a CEF peer entity. entPhysicalIndex and entPeerPhysicalIndex are also indexes for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_EntPeerPhysicalIndex_Type = PhysicalIndex
_EntPeerPhysicalIndex_Object = MibTableColumn
entPeerPhysicalIndex = _EntPeerPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 1, 1, 1),
    _EntPeerPhysicalIndex_Type()
)
entPeerPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    entPeerPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    entPeerPhysicalIndex.setDescription("The entity index for the CEF peer entity. Only the entities of 'module' entPhysicalClass are included here.")


class _CefPeerOperState_Type(Integer32):
    """Custom type cefPeerOperState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("peerDisabled", 1),
          ("peerUp", 2),
          ("peerHold", 3))
    )


_CefPeerOperState_Type.__name__ = "Integer32"
_CefPeerOperState_Object = MibTableColumn
cefPeerOperState = _CefPeerOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 1, 1, 2),
    _CefPeerOperState_Type()
)
cefPeerOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPeerOperState.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerOperState.setDescription("The current CEF operational state of the CEF peer entity. Cef peer entity oper state will be peerDisabled(1) in the following condition: : Cef Peer entity encounters fatal error i.e. resource allocation failure, ipc failure etc : When a reload/delete request is received from the Cef Peer Entity Once the peer entity is up and no fatal error is encountered, then the value of this object will transits to the peerUp(3) state. If the Cef Peer entity is in held stage, then the value of this object will be peerHold(3). Cef peer entity can only transit to peerDisabled(1) state from the peerHold(3) state.")
_CefPeerNumberOfResets_Type = Counter32
_CefPeerNumberOfResets_Object = MibTableColumn
cefPeerNumberOfResets = _CefPeerNumberOfResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 1, 1, 3),
    _CefPeerNumberOfResets_Type()
)
cefPeerNumberOfResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPeerNumberOfResets.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerNumberOfResets.setDescription("Number of times the session with CEF peer entity has been reset.")
_CefPeerFIBTable_Object = MibTable
cefPeerFIBTable = _CefPeerFIBTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cefPeerFIBTable.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerFIBTable.setDescription("Entity acting as RP (Routing Processor) keep the CEF FIB states for the line card entities and communicate with the line card entities using XDR. This Table contains the CEF FIB State related to peer entities on the managed device.")
_CefPeerFIBEntry_Object = MibTableRow
cefPeerFIBEntry = _CefPeerFIBEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 2, 1)
)
cefPeerFIBEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "entPeerPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
)
if mibBuilder.loadTexts:
    cefPeerFIBEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerFIBEntry.setDescription("If CEF is enabled on the Managed device, each entry contains the CEF FIB State associated a CEF peer entity. entPhysicalIndex and entPeerPhysicalIndex are also indexes for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")


class _CefPeerFIBOperState_Type(Integer32):
    """Custom type cefPeerFIBOperState based on Integer32"""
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
        *(("peerFIBDown", 1),
          ("peerFIBUp", 2),
          ("peerFIBReloadRequest", 3),
          ("peerFIBReloading", 4),
          ("peerFIBSynced", 5))
    )


_CefPeerFIBOperState_Type.__name__ = "Integer32"
_CefPeerFIBOperState_Object = MibTableColumn
cefPeerFIBOperState = _CefPeerFIBOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 6, 2, 1, 1),
    _CefPeerFIBOperState_Type()
)
cefPeerFIBOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefPeerFIBOperState.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerFIBOperState.setDescription("The current CEF FIB Operational State for the CEF peer entity. ")
_CefCC_ObjectIdentity = ObjectIdentity
cefCC = _CefCC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7)
)
_CefCCGlobalTable_Object = MibTable
cefCCGlobalTable = _CefCCGlobalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cefCCGlobalTable.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalTable.setDescription("This table contains CEF consistency checker (CC) global parameters for the managed device.")
_CefCCGlobalEntry_Object = MibTableRow
cefCCGlobalEntry = _CefCCGlobalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1)
)
cefCCGlobalEntry.setIndexNames(
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
)
if mibBuilder.loadTexts:
    cefCCGlobalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalEntry.setDescription("If the managed device supports CEF, each entry contains the global consistency checker parameter for the managed device. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device.")
_CefCCGlobalAutoRepairEnabled_Type = TruthValue
_CefCCGlobalAutoRepairEnabled_Object = MibTableColumn
cefCCGlobalAutoRepairEnabled = _CefCCGlobalAutoRepairEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1, 1),
    _CefCCGlobalAutoRepairEnabled_Type()
)
cefCCGlobalAutoRepairEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairEnabled.setDescription("Once an inconsistency has been detected, CEF has the ability to repair the problem. This object indicates the status of auto-repair function for the consistency checkers.")
_CefCCGlobalAutoRepairDelay_Type = Unsigned32
_CefCCGlobalAutoRepairDelay_Object = MibTableColumn
cefCCGlobalAutoRepairDelay = _CefCCGlobalAutoRepairDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1, 2),
    _CefCCGlobalAutoRepairDelay_Type()
)
cefCCGlobalAutoRepairDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairDelay.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairDelay.setDescription("Indiactes how long the consistency checker waits to fix an inconsistency. The value of this object has no effect when the value of object cefCCGlobalAutoRepairEnabled is 'false'.")
_CefCCGlobalAutoRepairHoldDown_Type = Unsigned32
_CefCCGlobalAutoRepairHoldDown_Object = MibTableColumn
cefCCGlobalAutoRepairHoldDown = _CefCCGlobalAutoRepairHoldDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1, 3),
    _CefCCGlobalAutoRepairHoldDown_Type()
)
cefCCGlobalAutoRepairHoldDown.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairHoldDown.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairHoldDown.setUnits("seconds")
if mibBuilder.loadTexts:
    cefCCGlobalAutoRepairHoldDown.setDescription("Indicates how long the consistency checker waits to re-enable auto-repair after auto-repair runs. The value of this object has no effect when the value of object cefCCGlobalAutoRepairEnabled is 'false'.")
_CefCCGlobalErrorMsgEnabled_Type = TruthValue
_CefCCGlobalErrorMsgEnabled_Object = MibTableColumn
cefCCGlobalErrorMsgEnabled = _CefCCGlobalErrorMsgEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1, 4),
    _CefCCGlobalErrorMsgEnabled_Type()
)
cefCCGlobalErrorMsgEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCGlobalErrorMsgEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalErrorMsgEnabled.setDescription("Enables the consistency checker to generate an error message when it detects an inconsistency.")


class _CefCCGlobalFullScanAction_Type(CefCCAction):
    """Custom type cefCCGlobalFullScanAction based on CefCCAction"""
    defaultValue = 3


_CefCCGlobalFullScanAction_Type.__name__ = "CefCCAction"
_CefCCGlobalFullScanAction_Object = MibTableColumn
cefCCGlobalFullScanAction = _CefCCGlobalFullScanAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1, 5),
    _CefCCGlobalFullScanAction_Type()
)
cefCCGlobalFullScanAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCGlobalFullScanAction.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalFullScanAction.setDescription("Setting the value of this object to ccActionStart(1) will start the full scan consistency checkers. The Management station should poll the cefCCGlobalFullScanStatus object to get the state of full-scan operation. Once the full-scan operation completes (value of cefCCGlobalFullScanStatus object is ccStatusDone(3)), the Management station should retrieve the values of the related stats object from the cefCCTypeTable. Setting the value of this object to ccActionAbort(2) will abort the full-scan operation. The value of this object can't be set to ccActionStart(1), if the value of object cefCCGlobalFullScanStatus is ccStatusRunning(2). The value of this object will be set to cefActionNone(1) when the full scan consistency checkers have never been activated. A Management Station cannot set the value of this object to cefActionNone(1).")
_CefCCGlobalFullScanStatus_Type = CefCCStatus
_CefCCGlobalFullScanStatus_Object = MibTableColumn
cefCCGlobalFullScanStatus = _CefCCGlobalFullScanStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 1, 1, 6),
    _CefCCGlobalFullScanStatus_Type()
)
cefCCGlobalFullScanStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCCGlobalFullScanStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefCCGlobalFullScanStatus.setDescription("Indicates the status of the full scan consistency checker request.")
_CefCCTypeTable_Object = MibTable
cefCCTypeTable = _CefCCTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cefCCTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cefCCTypeTable.setDescription("This table contains CEF consistency checker types specific parameters on the managed device. All detected inconsistency are signaled to the Management Station via cefInconsistencyDetection notification. ")
_CefCCTypeEntry_Object = MibTableRow
cefCCTypeEntry = _CefCCTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1)
)
cefCCTypeEntry.setIndexNames(
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
    (0, "CISCO-CEF-MIB", "cefCCType"),
)
if mibBuilder.loadTexts:
    cefCCTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefCCTypeEntry.setDescription("If the managed device supports CEF, each entry contains the consistency checker statistics for a consistency checker type. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device.")
_CefCCType_Type = CefCCType
_CefCCType_Object = MibTableColumn
cefCCType = _CefCCType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 1),
    _CefCCType_Type()
)
cefCCType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefCCType.setStatus("current")
if mibBuilder.loadTexts:
    cefCCType.setDescription("Type of the consistency checker.")
_CefCCEnabled_Type = TruthValue
_CefCCEnabled_Object = MibTableColumn
cefCCEnabled = _CefCCEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 2),
    _CefCCEnabled_Type()
)
cefCCEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cefCCEnabled.setDescription("Enables the passive consistency checker. Passive consistency checkers are disabled by default. Full-scan consistency checkers are always enabled. An attempt to set this object to 'false' for an active consistency checker will result in 'wrongValue' error.")
_CefCCCount_Type = Unsigned32
_CefCCCount_Object = MibTableColumn
cefCCCount = _CefCCCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 3),
    _CefCCCount_Type()
)
cefCCCount.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCCount.setStatus("current")
if mibBuilder.loadTexts:
    cefCCCount.setDescription("The maximum number of prefixes to check per scan. The default value for this object depends upon the consistency checker type. The value of this object will be irrelevant for some of the consistency checkers and will be set to 0. A Management Station cannot set the value of this object to 0.")
_CefCCPeriod_Type = Unsigned32
_CefCCPeriod_Object = MibTableColumn
cefCCPeriod = _CefCCPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 4),
    _CefCCPeriod_Type()
)
cefCCPeriod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefCCPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cefCCPeriod.setUnits("seconds")
if mibBuilder.loadTexts:
    cefCCPeriod.setDescription("The period between scans for the consistency checker.")
_CefCCQueriesSent_Type = Counter32
_CefCCQueriesSent_Object = MibTableColumn
cefCCQueriesSent = _CefCCQueriesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 5),
    _CefCCQueriesSent_Type()
)
cefCCQueriesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCCQueriesSent.setStatus("current")
if mibBuilder.loadTexts:
    cefCCQueriesSent.setDescription("Number of prefix consistency queries sent to CEF forwarding databases by this consistency checker.")
_CefCCQueriesIgnored_Type = Counter32
_CefCCQueriesIgnored_Object = MibTableColumn
cefCCQueriesIgnored = _CefCCQueriesIgnored_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 6),
    _CefCCQueriesIgnored_Type()
)
cefCCQueriesIgnored.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCCQueriesIgnored.setStatus("current")
if mibBuilder.loadTexts:
    cefCCQueriesIgnored.setDescription("Number of prefix consistency queries for which the consistency checks were not performed by this consistency checker. This may be because of some internal error or resource failure.")
_CefCCQueriesChecked_Type = Counter32
_CefCCQueriesChecked_Object = MibTableColumn
cefCCQueriesChecked = _CefCCQueriesChecked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 7),
    _CefCCQueriesChecked_Type()
)
cefCCQueriesChecked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCCQueriesChecked.setStatus("current")
if mibBuilder.loadTexts:
    cefCCQueriesChecked.setDescription("Number of prefix consistency queries processed by this consistency checker.")
_CefCCQueriesIterated_Type = Counter32
_CefCCQueriesIterated_Object = MibTableColumn
cefCCQueriesIterated = _CefCCQueriesIterated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 2, 1, 8),
    _CefCCQueriesIterated_Type()
)
cefCCQueriesIterated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefCCQueriesIterated.setStatus("current")
if mibBuilder.loadTexts:
    cefCCQueriesIterated.setDescription("Number of prefix consistency queries iterated back to the master database by this consistency checker.")
_CefInconsistencyRecordTable_Object = MibTable
cefInconsistencyRecordTable = _CefInconsistencyRecordTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cefInconsistencyRecordTable.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyRecordTable.setDescription("This table contains CEF inconsistency records.")
_CefInconsistencyRecordEntry_Object = MibTableRow
cefInconsistencyRecordEntry = _CefInconsistencyRecordEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1)
)
cefInconsistencyRecordEntry.setIndexNames(
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
    (0, "CISCO-CEF-MIB", "cefInconsistencyRecId"),
)
if mibBuilder.loadTexts:
    cefInconsistencyRecordEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyRecordEntry.setDescription("If the managed device supports CEF, each entry contains the inconsistency record.")


class _CefInconsistencyRecId_Type(Integer32):
    """Custom type cefInconsistencyRecId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CefInconsistencyRecId_Type.__name__ = "Integer32"
_CefInconsistencyRecId_Object = MibTableColumn
cefInconsistencyRecId = _CefInconsistencyRecId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 1),
    _CefInconsistencyRecId_Type()
)
cefInconsistencyRecId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefInconsistencyRecId.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyRecId.setDescription("The locally arbitrary, but unique identifier associated with this inconsistency record entry.")
_CefInconsistencyPrefixType_Type = InetAddressType
_CefInconsistencyPrefixType_Object = MibTableColumn
cefInconsistencyPrefixType = _CefInconsistencyPrefixType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 2),
    _CefInconsistencyPrefixType_Type()
)
cefInconsistencyPrefixType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyPrefixType.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyPrefixType.setDescription("The network prefix type associated with this inconsistency record.")
_CefInconsistencyPrefixAddr_Type = InetAddress
_CefInconsistencyPrefixAddr_Object = MibTableColumn
cefInconsistencyPrefixAddr = _CefInconsistencyPrefixAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 3),
    _CefInconsistencyPrefixAddr_Type()
)
cefInconsistencyPrefixAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyPrefixAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyPrefixAddr.setDescription("The network prefix address associated with this inconsistency record. The type of this address is determined by the value of the cefInconsistencyPrefixType object.")
_CefInconsistencyPrefixLen_Type = InetAddressPrefixLength
_CefInconsistencyPrefixLen_Object = MibTableColumn
cefInconsistencyPrefixLen = _CefInconsistencyPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 4),
    _CefInconsistencyPrefixLen_Type()
)
cefInconsistencyPrefixLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyPrefixLen.setDescription("Length in bits of the inconsistency address prefix.")
_CefInconsistencyVrfName_Type = MplsVpnId
_CefInconsistencyVrfName_Object = MibTableColumn
cefInconsistencyVrfName = _CefInconsistencyVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 5),
    _CefInconsistencyVrfName_Type()
)
cefInconsistencyVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyVrfName.setDescription("Vrf name associated with this inconsistency record.")
_CefInconsistencyCCType_Type = CefCCType
_CefInconsistencyCCType_Object = MibTableColumn
cefInconsistencyCCType = _CefInconsistencyCCType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 6),
    _CefInconsistencyCCType_Type()
)
cefInconsistencyCCType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyCCType.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyCCType.setDescription("The type of consistency checker who generated this inconsistency record.")
_CefInconsistencyEntity_Type = EntPhysicalIndexOrZero
_CefInconsistencyEntity_Object = MibTableColumn
cefInconsistencyEntity = _CefInconsistencyEntity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 7),
    _CefInconsistencyEntity_Type()
)
cefInconsistencyEntity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyEntity.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyEntity.setDescription("The entity for which this inconsistency record was generated. The value of this object will be irrelevant and will be set to 0 when the inconsisency record is applicable for all the entities.")


class _CefInconsistencyReason_Type(Integer32):
    """Custom type cefInconsistencyReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("missing", 1),
          ("checksumErr", 2),
          ("unknown", 3))
    )


_CefInconsistencyReason_Type.__name__ = "Integer32"
_CefInconsistencyReason_Object = MibTableColumn
cefInconsistencyReason = _CefInconsistencyReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 3, 1, 8),
    _CefInconsistencyReason_Type()
)
cefInconsistencyReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyReason.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyReason.setDescription("The reason for generating this inconsistency record. missing(1): the prefix is missing checksumErr(2): checksum error was found unknown(3): reason is unknown ")
_EntLastInconsistencyDetectTime_Type = TimeStamp
_EntLastInconsistencyDetectTime_Object = MibScalar
entLastInconsistencyDetectTime = _EntLastInconsistencyDetectTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 4),
    _EntLastInconsistencyDetectTime_Type()
)
entLastInconsistencyDetectTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    entLastInconsistencyDetectTime.setStatus("current")
if mibBuilder.loadTexts:
    entLastInconsistencyDetectTime.setDescription("The value of sysUpTime at the time an inconsistency is detecetd.")


class _CefInconsistencyReset_Type(CefCCAction):
    """Custom type cefInconsistencyReset based on CefCCAction"""
    defaultValue = 3


_CefInconsistencyReset_Type.__name__ = "CefCCAction"
_CefInconsistencyReset_Object = MibScalar
cefInconsistencyReset = _CefInconsistencyReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 5),
    _CefInconsistencyReset_Type()
)
cefInconsistencyReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefInconsistencyReset.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyReset.setDescription("Setting the value of this object to ccActionStart(1) will reset all the active consistency checkers. The Management station should poll the cefInconsistencyResetStatus object to get the state of inconsistency reset operation. This operation once started, cannot be aborted. Hence, the value of this object cannot be set to ccActionAbort(2). The value of this object can't be set to ccActionStart(1), if the value of object cefInconsistencyResetStatus is ccStatusRunning(2). ")
_CefInconsistencyResetStatus_Type = CefCCStatus
_CefInconsistencyResetStatus_Object = MibScalar
cefInconsistencyResetStatus = _CefInconsistencyResetStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 7, 6),
    _CefInconsistencyResetStatus_Type()
)
cefInconsistencyResetStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefInconsistencyResetStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyResetStatus.setDescription("Indicates the status of the consistency reset request.")
_CefStats_ObjectIdentity = ObjectIdentity
cefStats = _CefStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8)
)
_CefStatsPrefixLenTable_Object = MibTable
cefStatsPrefixLenTable = _CefStatsPrefixLenTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cefStatsPrefixLenTable.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixLenTable.setDescription("This table specifies the CEF stats based on the Prefix Length.")
_CefStatsPrefixLenEntry_Object = MibTableRow
cefStatsPrefixLenEntry = _CefStatsPrefixLenEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1)
)
cefStatsPrefixLenEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
    (0, "CISCO-CEF-MIB", "cefStatsPrefixLen"),
)
if mibBuilder.loadTexts:
    cefStatsPrefixLenEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixLenEntry.setDescription("If CEF is enabled on the Managed device and if CEF accounting is set to enable prefix length based accounting (value of cefCfgAccountingMap object in the cefCfgEntry is set to enable 'prefixLength' accounting), each entry contains the traffic statistics for a prefix length. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")
_CefStatsPrefixLen_Type = InetAddressPrefixLength
_CefStatsPrefixLen_Object = MibTableColumn
cefStatsPrefixLen = _CefStatsPrefixLen_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 1),
    _CefStatsPrefixLen_Type()
)
cefStatsPrefixLen.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefStatsPrefixLen.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixLen.setDescription("Length in bits of the Destination IP prefix. As 0.0.0.0/0 is a valid prefix, hence 0 is a valid prefix length.")
_CefStatsPrefixQueries_Type = Counter32
_CefStatsPrefixQueries_Object = MibTableColumn
cefStatsPrefixQueries = _CefStatsPrefixQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 2),
    _CefStatsPrefixQueries_Type()
)
cefStatsPrefixQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixQueries.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixQueries.setDescription("Number of queries received in the FIB database for the specified IP prefix length.")
_CefStatsPrefixHCQueries_Type = Counter64
_CefStatsPrefixHCQueries_Object = MibTableColumn
cefStatsPrefixHCQueries = _CefStatsPrefixHCQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 3),
    _CefStatsPrefixHCQueries_Type()
)
cefStatsPrefixHCQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixHCQueries.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixHCQueries.setDescription("Number of queries received in the FIB database for the specified IP prefix length. This object is a 64-bit version of cefStatsPrefixQueries.")
_CefStatsPrefixInserts_Type = Counter32
_CefStatsPrefixInserts_Object = MibTableColumn
cefStatsPrefixInserts = _CefStatsPrefixInserts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 4),
    _CefStatsPrefixInserts_Type()
)
cefStatsPrefixInserts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixInserts.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixInserts.setDescription("Number of insert operations performed to the FIB database for the specified IP prefix length.")
_CefStatsPrefixHCInserts_Type = Counter64
_CefStatsPrefixHCInserts_Object = MibTableColumn
cefStatsPrefixHCInserts = _CefStatsPrefixHCInserts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 5),
    _CefStatsPrefixHCInserts_Type()
)
cefStatsPrefixHCInserts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixHCInserts.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixHCInserts.setDescription("Number of insert operations performed to the FIB database for the specified IP prefix length. This object is a 64-bit version of cefStatsPrefixInsert.")
_CefStatsPrefixDeletes_Type = Counter32
_CefStatsPrefixDeletes_Object = MibTableColumn
cefStatsPrefixDeletes = _CefStatsPrefixDeletes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 6),
    _CefStatsPrefixDeletes_Type()
)
cefStatsPrefixDeletes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixDeletes.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixDeletes.setDescription("Number of delete operations performed to the FIB database for the specified IP prefix length.")
_CefStatsPrefixHCDeletes_Type = Counter64
_CefStatsPrefixHCDeletes_Object = MibTableColumn
cefStatsPrefixHCDeletes = _CefStatsPrefixHCDeletes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 7),
    _CefStatsPrefixHCDeletes_Type()
)
cefStatsPrefixHCDeletes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixHCDeletes.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixHCDeletes.setDescription("Number of delete operations performed to the FIB database for the specified IP prefix length. This object is a 64-bit version of cefStatsPrefixDelete.")
_CefStatsPrefixElements_Type = Gauge32
_CefStatsPrefixElements_Object = MibTableColumn
cefStatsPrefixElements = _CefStatsPrefixElements_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 8),
    _CefStatsPrefixElements_Type()
)
cefStatsPrefixElements.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixElements.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixElements.setDescription("Total number of elements in the FIB database for the specified IP prefix length.")
_CefStatsPrefixHCElements_Type = CounterBasedGauge64
_CefStatsPrefixHCElements_Object = MibTableColumn
cefStatsPrefixHCElements = _CefStatsPrefixHCElements_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 1, 1, 9),
    _CefStatsPrefixHCElements_Type()
)
cefStatsPrefixHCElements.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefStatsPrefixHCElements.setStatus("current")
if mibBuilder.loadTexts:
    cefStatsPrefixHCElements.setDescription("Total number of elements in the FIB database for the specified IP prefix length. This object is a 64-bit version of cefStatsPrefixElements.")
_CefSwitchingStatsTable_Object = MibTable
cefSwitchingStatsTable = _CefSwitchingStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2)
)
if mibBuilder.loadTexts:
    cefSwitchingStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingStatsTable.setDescription("This table specifies the CEF switch stats.")
_CefSwitchingStatsEntry_Object = MibTableRow
cefSwitchingStatsEntry = _CefSwitchingStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1)
)
cefSwitchingStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CEF-MIB", "cefFIBIpVersion"),
    (0, "CISCO-CEF-MIB", "cefSwitchingIndex"),
)
if mibBuilder.loadTexts:
    cefSwitchingStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingStatsEntry.setDescription("If CEF is enabled on the Managed device, each entry specifies the switching stats. A row may exist for each IP version type (v4 and v6) depending upon the IP version supported on the device. entPhysicalIndex is also an index for this table which represents entities of 'module' entPhysicalClass which are capable of running CEF.")


class _CefSwitchingIndex_Type(Integer32):
    """Custom type cefSwitchingIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CefSwitchingIndex_Type.__name__ = "Integer32"
_CefSwitchingIndex_Object = MibTableColumn
cefSwitchingIndex = _CefSwitchingIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 1),
    _CefSwitchingIndex_Type()
)
cefSwitchingIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefSwitchingIndex.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingIndex.setDescription("The locally arbitrary, but unique identifier associated with this switching stats entry.")


class _CefSwitchingPath_Type(SnmpAdminString):
    """Custom type cefSwitchingPath based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CefSwitchingPath_Type.__name__ = "SnmpAdminString"
_CefSwitchingPath_Object = MibTableColumn
cefSwitchingPath = _CefSwitchingPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 2),
    _CefSwitchingPath_Type()
)
cefSwitchingPath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingPath.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingPath.setDescription("Switch path where the feature was executed. Available switch paths are platform-dependent. Following are the examples of switching paths: RIB : switching with CEF assistance Low-end switching (LES) : CEF switch path PAS : CEF turbo switch path. ")
_CefSwitchingDrop_Type = Counter32
_CefSwitchingDrop_Object = MibTableColumn
cefSwitchingDrop = _CefSwitchingDrop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 3),
    _CefSwitchingDrop_Type()
)
cefSwitchingDrop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingDrop.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingDrop.setUnits("packets")
if mibBuilder.loadTexts:
    cefSwitchingDrop.setDescription("Number of packets dropped by CEF.")
_CefSwitchingHCDrop_Type = Counter64
_CefSwitchingHCDrop_Object = MibTableColumn
cefSwitchingHCDrop = _CefSwitchingHCDrop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 4),
    _CefSwitchingHCDrop_Type()
)
cefSwitchingHCDrop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingHCDrop.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingHCDrop.setUnits("packets")
if mibBuilder.loadTexts:
    cefSwitchingHCDrop.setDescription("Number of packets dropped by CEF. This object is a 64-bit version of cefSwitchingDrop.")
_CefSwitchingPunt_Type = Counter32
_CefSwitchingPunt_Object = MibTableColumn
cefSwitchingPunt = _CefSwitchingPunt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 5),
    _CefSwitchingPunt_Type()
)
cefSwitchingPunt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingPunt.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingPunt.setUnits("packets")
if mibBuilder.loadTexts:
    cefSwitchingPunt.setDescription("Number of packets that could not be switched in the normal path and were punted to the next-fastest switching vector.")
_CefSwitchingHCPunt_Type = Counter64
_CefSwitchingHCPunt_Object = MibTableColumn
cefSwitchingHCPunt = _CefSwitchingHCPunt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 6),
    _CefSwitchingHCPunt_Type()
)
cefSwitchingHCPunt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingHCPunt.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingHCPunt.setUnits("packets")
if mibBuilder.loadTexts:
    cefSwitchingHCPunt.setDescription("Number of packets that could not be switched in the normal path and were punted to the next-fastest switching vector. This object is a 64-bit version of cefSwitchingPunt.")
_CefSwitchingPunt2Host_Type = Counter32
_CefSwitchingPunt2Host_Object = MibTableColumn
cefSwitchingPunt2Host = _CefSwitchingPunt2Host_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 7),
    _CefSwitchingPunt2Host_Type()
)
cefSwitchingPunt2Host.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingPunt2Host.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingPunt2Host.setUnits("packets")
if mibBuilder.loadTexts:
    cefSwitchingPunt2Host.setDescription("Number of packets that could not be switched in the normal path and were punted to the host (process switching path). For most of the switching paths, the value of this object may be similar to cefSwitchingPunt.")
_CefSwitchingHCPunt2Host_Type = Counter64
_CefSwitchingHCPunt2Host_Object = MibTableColumn
cefSwitchingHCPunt2Host = _CefSwitchingHCPunt2Host_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 8, 2, 1, 8),
    _CefSwitchingHCPunt2Host_Type()
)
cefSwitchingHCPunt2Host.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefSwitchingHCPunt2Host.setStatus("current")
if mibBuilder.loadTexts:
    cefSwitchingHCPunt2Host.setUnits("packets")
if mibBuilder.loadTexts:
    cefSwitchingHCPunt2Host.setDescription("Number of packets that could not be switched in the normal path and were punted to the host (process switching path). For most of the switching paths, the value of this object may be similar to cefSwitchingPunt. This object is a 64-bit version of cefSwitchingPunt2Host.")
_CefNotifCntl_ObjectIdentity = ObjectIdentity
cefNotifCntl = _CefNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 9)
)
_CefResourceFailureNotifEnable_Type = TruthValue
_CefResourceFailureNotifEnable_Object = MibScalar
cefResourceFailureNotifEnable = _CefResourceFailureNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 9, 1),
    _CefResourceFailureNotifEnable_Type()
)
cefResourceFailureNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefResourceFailureNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cefResourceFailureNotifEnable.setDescription("Indicates whether or not a notification should be generated on the detection of CEF resource Failure.")
_CefPeerStateChangeNotifEnable_Type = TruthValue
_CefPeerStateChangeNotifEnable_Object = MibScalar
cefPeerStateChangeNotifEnable = _CefPeerStateChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 9, 2),
    _CefPeerStateChangeNotifEnable_Type()
)
cefPeerStateChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefPeerStateChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerStateChangeNotifEnable.setDescription("Indicates whether or not a notification should be generated on the detection of CEF peer state change.")
_CefPeerFIBStateChangeNotifEnable_Type = TruthValue
_CefPeerFIBStateChangeNotifEnable_Object = MibScalar
cefPeerFIBStateChangeNotifEnable = _CefPeerFIBStateChangeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 9, 3),
    _CefPeerFIBStateChangeNotifEnable_Type()
)
cefPeerFIBStateChangeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefPeerFIBStateChangeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cefPeerFIBStateChangeNotifEnable.setDescription("Indicates whether or not a notification should be generated on the detection of CEF FIB peer state change.")


class _CefNotifThrottlingInterval_Type(Integer32):
    """Custom type cefNotifThrottlingInterval based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(1, 3600),
    )


_CefNotifThrottlingInterval_Type.__name__ = "Integer32"
_CefNotifThrottlingInterval_Object = MibScalar
cefNotifThrottlingInterval = _CefNotifThrottlingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 9, 4),
    _CefNotifThrottlingInterval_Type()
)
cefNotifThrottlingInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefNotifThrottlingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cefNotifThrottlingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cefNotifThrottlingInterval.setDescription("This object controls the generation of the cefInconsistencyDetection notification. If this object has a value of zero, then the throttle control is disabled. If this object has a non-zero value, then the agent must not generate more than one cefInconsistencyDetection 'notification-event' in the indicated period, where a 'notification-event' is the transmission of a single trap or inform PDU to a list of notification destinations. If additional inconsistency is detected within the throttling period, then notification-events for these inconsistencies should be suppressed by the agent until the current throttling period expires. At the end of a throttling period, one notification-event should be generated if any inconsistency was detected since the start of the throttling period. In such a case, another throttling period is started right away. An NMS should periodically poll cefInconsistencyRecordTable to detect any missed cefInconsistencyDetection notification-events, e.g., due to throttling or transmission loss. If cefNotifThrottlingInterval notification generation is enabled, the suggested default throttling period is 60 seconds, but generation of the cefInconsistencyDetection notification should be disabled by default. If the agent is capable of storing non-volatile configuration, then the value of this object must be restored after a re-initialization of the management system. The actual transmission of notifications is controlled via the MIB modules in RFC 3413.")
_CefInconsistencyNotifEnable_Type = TruthValue
_CefInconsistencyNotifEnable_Object = MibScalar
cefInconsistencyNotifEnable = _CefInconsistencyNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 1, 9, 5),
    _CefInconsistencyNotifEnable_Type()
)
cefInconsistencyNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefInconsistencyNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cefInconsistencyNotifEnable.setDescription("Indicates whether cefInconsistencyDetection notification should be generated for this managed device.")
_CiscoCefMIBConform_ObjectIdentity = ObjectIdentity
ciscoCefMIBConform = _CiscoCefMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2)
)
_CefMIBGroups_ObjectIdentity = ObjectIdentity
cefMIBGroups = _CefMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 1)
)
_CefMIBCompliances_ObjectIdentity = ObjectIdentity
cefMIBCompliances = _CefMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 2)
)

# Managed Objects groups

cefGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 1, 1)
)
cefGroup.setObjects(
      *(("CISCO-CEF-MIB", "cefFIBSummaryFwdPrefixes"),
        ("CISCO-CEF-MIB", "cefPrefixForwardingInfo"),
        ("CISCO-CEF-MIB", "cefPrefixPkts"),
        ("CISCO-CEF-MIB", "cefPrefixBytes"),
        ("CISCO-CEF-MIB", "cefPrefixInternalNRPkts"),
        ("CISCO-CEF-MIB", "cefPrefixInternalNRBytes"),
        ("CISCO-CEF-MIB", "cefPrefixExternalNRPkts"),
        ("CISCO-CEF-MIB", "cefPrefixExternalNRBytes"),
        ("CISCO-CEF-MIB", "cefLMPrefixSpinLock"),
        ("CISCO-CEF-MIB", "cefLMPrefixState"),
        ("CISCO-CEF-MIB", "cefLMPrefixAddr"),
        ("CISCO-CEF-MIB", "cefLMPrefixLen"),
        ("CISCO-CEF-MIB", "cefLMPrefixRowStatus"),
        ("CISCO-CEF-MIB", "cefPathType"),
        ("CISCO-CEF-MIB", "cefPathInterface"),
        ("CISCO-CEF-MIB", "cefPathNextHopAddr"),
        ("CISCO-CEF-MIB", "cefPathRecurseVrfName"),
        ("CISCO-CEF-MIB", "cefAdjSummaryComplete"),
        ("CISCO-CEF-MIB", "cefAdjSummaryIncomplete"),
        ("CISCO-CEF-MIB", "cefAdjSummaryFixup"),
        ("CISCO-CEF-MIB", "cefAdjSummaryRedirect"),
        ("CISCO-CEF-MIB", "cefAdjSource"),
        ("CISCO-CEF-MIB", "cefAdjEncap"),
        ("CISCO-CEF-MIB", "cefAdjFixup"),
        ("CISCO-CEF-MIB", "cefAdjMTU"),
        ("CISCO-CEF-MIB", "cefAdjForwardingInfo"),
        ("CISCO-CEF-MIB", "cefAdjPkts"),
        ("CISCO-CEF-MIB", "cefAdjBytes"),
        ("CISCO-CEF-MIB", "cefFESelectionSpecial"),
        ("CISCO-CEF-MIB", "cefFESelectionLabels"),
        ("CISCO-CEF-MIB", "cefFESelectionAdjLinkType"),
        ("CISCO-CEF-MIB", "cefFESelectionAdjInterface"),
        ("CISCO-CEF-MIB", "cefFESelectionAdjNextHopAddrType"),
        ("CISCO-CEF-MIB", "cefFESelectionAdjNextHopAddr"),
        ("CISCO-CEF-MIB", "cefFESelectionAdjConnId"),
        ("CISCO-CEF-MIB", "cefFESelectionVrfName"),
        ("CISCO-CEF-MIB", "cefFESelectionWeight"),
        ("CISCO-CEF-MIB", "cefCfgAdminState"),
        ("CISCO-CEF-MIB", "cefCfgOperState"),
        ("CISCO-CEF-MIB", "cefCfgAccountingMap"),
        ("CISCO-CEF-MIB", "cefCfgLoadSharingAlgorithm"),
        ("CISCO-CEF-MIB", "cefCfgLoadSharingID"),
        ("CISCO-CEF-MIB", "cefCfgTrafficStatsLoadInterval"),
        ("CISCO-CEF-MIB", "cefCfgTrafficStatsUpdateRate"),
        ("CISCO-CEF-MIB", "cefResourceMemoryUsed"),
        ("CISCO-CEF-MIB", "cefResourceFailureReason"),
        ("CISCO-CEF-MIB", "cefIntSwitchingState"),
        ("CISCO-CEF-MIB", "cefIntLoadSharing"),
        ("CISCO-CEF-MIB", "cefIntNonrecursiveAccouting"),
        ("CISCO-CEF-MIB", "cefStatsPrefixQueries"),
        ("CISCO-CEF-MIB", "cefStatsPrefixInserts"),
        ("CISCO-CEF-MIB", "cefStatsPrefixDeletes"),
        ("CISCO-CEF-MIB", "cefStatsPrefixElements"),
        ("CISCO-CEF-MIB", "cefSwitchingPath"),
        ("CISCO-CEF-MIB", "cefSwitchingDrop"),
        ("CISCO-CEF-MIB", "cefSwitchingPunt"),
        ("CISCO-CEF-MIB", "cefSwitchingPunt2Host"))
)
if mibBuilder.loadTexts:
    cefGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefGroup.setDescription("This group consists of all the managed objects which are applicable to CEF irrespective of the value of object cefDistributionOperState.")

cefDistributedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 1, 2)
)
cefDistributedGroup.setObjects(
      *(("CISCO-CEF-MIB", "cefCfgDistributionAdminState"),
        ("CISCO-CEF-MIB", "cefCfgDistributionOperState"),
        ("CISCO-CEF-MIB", "cefPeerOperState"),
        ("CISCO-CEF-MIB", "cefPeerNumberOfResets"),
        ("CISCO-CEF-MIB", "cefPeerFIBOperState"),
        ("CISCO-CEF-MIB", "cefCCGlobalAutoRepairEnabled"),
        ("CISCO-CEF-MIB", "cefCCGlobalAutoRepairDelay"),
        ("CISCO-CEF-MIB", "cefCCGlobalAutoRepairHoldDown"),
        ("CISCO-CEF-MIB", "cefCCGlobalErrorMsgEnabled"),
        ("CISCO-CEF-MIB", "cefCCGlobalFullScanStatus"),
        ("CISCO-CEF-MIB", "cefCCGlobalFullScanAction"),
        ("CISCO-CEF-MIB", "cefCCEnabled"),
        ("CISCO-CEF-MIB", "cefCCCount"),
        ("CISCO-CEF-MIB", "cefCCPeriod"),
        ("CISCO-CEF-MIB", "cefCCQueriesSent"),
        ("CISCO-CEF-MIB", "cefCCQueriesIgnored"),
        ("CISCO-CEF-MIB", "cefCCQueriesChecked"),
        ("CISCO-CEF-MIB", "cefCCQueriesIterated"),
        ("CISCO-CEF-MIB", "entLastInconsistencyDetectTime"),
        ("CISCO-CEF-MIB", "cefInconsistencyPrefixType"),
        ("CISCO-CEF-MIB", "cefInconsistencyPrefixAddr"),
        ("CISCO-CEF-MIB", "cefInconsistencyPrefixLen"),
        ("CISCO-CEF-MIB", "cefInconsistencyVrfName"),
        ("CISCO-CEF-MIB", "cefInconsistencyCCType"),
        ("CISCO-CEF-MIB", "cefInconsistencyEntity"),
        ("CISCO-CEF-MIB", "cefInconsistencyReason"),
        ("CISCO-CEF-MIB", "cefInconsistencyReset"),
        ("CISCO-CEF-MIB", "cefInconsistencyResetStatus"))
)
if mibBuilder.loadTexts:
    cefDistributedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefDistributedGroup.setDescription("This group consists of all the Managed objects which are only applicable to CEF is the value of object cefDistributionOperState is 'up'.")

cefHCStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 1, 3)
)
cefHCStatsGroup.setObjects(
      *(("CISCO-CEF-MIB", "cefPrefixHCPkts"),
        ("CISCO-CEF-MIB", "cefPrefixHCBytes"),
        ("CISCO-CEF-MIB", "cefPrefixInternalNRHCPkts"),
        ("CISCO-CEF-MIB", "cefPrefixInternalNRHCBytes"),
        ("CISCO-CEF-MIB", "cefPrefixExternalNRHCPkts"),
        ("CISCO-CEF-MIB", "cefPrefixExternalNRHCBytes"),
        ("CISCO-CEF-MIB", "cefAdjHCPkts"),
        ("CISCO-CEF-MIB", "cefAdjHCBytes"),
        ("CISCO-CEF-MIB", "cefStatsPrefixHCQueries"),
        ("CISCO-CEF-MIB", "cefStatsPrefixHCInserts"),
        ("CISCO-CEF-MIB", "cefStatsPrefixHCDeletes"),
        ("CISCO-CEF-MIB", "cefStatsPrefixHCElements"),
        ("CISCO-CEF-MIB", "cefSwitchingHCDrop"),
        ("CISCO-CEF-MIB", "cefSwitchingHCPunt"),
        ("CISCO-CEF-MIB", "cefSwitchingHCPunt2Host"))
)
if mibBuilder.loadTexts:
    cefHCStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefHCStatsGroup.setDescription("This group consists of all the 64-bit counter objects which are applicable to CEF irrespective of the value of object cefDistributionOperState.")

cefNotifCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 1, 5)
)
cefNotifCntlGroup.setObjects(
      *(("CISCO-CEF-MIB", "cefResourceFailureNotifEnable"),
        ("CISCO-CEF-MIB", "cefPeerStateChangeNotifEnable"),
        ("CISCO-CEF-MIB", "cefPeerFIBStateChangeNotifEnable"),
        ("CISCO-CEF-MIB", "cefNotifThrottlingInterval"),
        ("CISCO-CEF-MIB", "cefInconsistencyNotifEnable"))
)
if mibBuilder.loadTexts:
    cefNotifCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefNotifCntlGroup.setDescription("This group of objects controls the sending of CEF Notifications.")


# Notification objects

cefResourceFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 0, 1)
)
cefResourceFailure.setObjects(
    ("CISCO-CEF-MIB", "cefResourceFailureReason")
)
if mibBuilder.loadTexts:
    cefResourceFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefResourceFailure.setDescription("A cefResourceFailure notification is generated when CEF resource failure on the managed entity is detected. The reason for this failure is indicated by cefResourcefFailureReason.")

cefPeerStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 0, 2)
)
cefPeerStateChange.setObjects(
    ("CISCO-CEF-MIB", "cefPeerOperState")
)
if mibBuilder.loadTexts:
    cefPeerStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefPeerStateChange.setDescription("A cefPeerStateChange notification is generated if change in cefPeerOperState is detected for the peer entity.")

cefPeerFIBStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 0, 3)
)
cefPeerFIBStateChange.setObjects(
    ("CISCO-CEF-MIB", "cefPeerFIBOperState")
)
if mibBuilder.loadTexts:
    cefPeerFIBStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefPeerFIBStateChange.setDescription("A cefPeerFIBStateChange notification is generated if change in cefPeerFIBOperState is detected for the peer entity.")

cefInconsistencyDetection = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 0, 4)
)
cefInconsistencyDetection.setObjects(
    ("CISCO-CEF-MIB", "entLastInconsistencyDetectTime")
)
if mibBuilder.loadTexts:
    cefInconsistencyDetection.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefInconsistencyDetection.setDescription("A cefInconsistencyDetection notification is generated when CEF consistency checkers detects an inconsistent prefix in one of the CEF forwarding databases. Note that the generation of cefInconsistencyDetection notifications is throttled by the agent, as specified by the 'cefNotifThrottlingInterval' object.")


# Notifications groups

cefNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 1, 6)
)
cefNotificationGroup.setObjects(
      *(("CISCO-CEF-MIB", "cefResourceFailure"),
        ("CISCO-CEF-MIB", "cefPeerStateChange"),
        ("CISCO-CEF-MIB", "cefPeerFIBStateChange"),
        ("CISCO-CEF-MIB", "cefInconsistencyDetection"))
)
if mibBuilder.loadTexts:
    cefNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefNotificationGroup.setDescription("This group contains the notifications for the CEF MIB.")


# Agent capabilities


# Module compliance

cefMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 492, 2, 2, 1)
)
cefMIBCompliance.setObjects(
      *(("CISCO-CEF-MIB", "cefGroup"),
        ("CISCO-CEF-MIB", "cefNotifCntlGroup"),
        ("CISCO-CEF-MIB", "cefNotificationGroup"),
        ("CISCO-CEF-MIB", "cefDistributedGroup"),
        ("CISCO-CEF-MIB", "cefHCStatsGroup"))
)
if mibBuilder.loadTexts:
    cefMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefMIBCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CEF-MIB",
    **{"ciscoCefMIB": ciscoCefMIB,
       "ciscoCefMIBNotifs": ciscoCefMIBNotifs,
       "cefResourceFailure": cefResourceFailure,
       "cefPeerStateChange": cefPeerStateChange,
       "cefPeerFIBStateChange": cefPeerFIBStateChange,
       "cefInconsistencyDetection": cefInconsistencyDetection,
       "ciscoCefMIBObjects": ciscoCefMIBObjects,
       "cefFIB": cefFIB,
       "cefFIBSummary": cefFIBSummary,
       "cefFIBSummaryTable": cefFIBSummaryTable,
       "cefFIBSummaryEntry": cefFIBSummaryEntry,
       "cefFIBIpVersion": cefFIBIpVersion,
       "cefFIBSummaryFwdPrefixes": cefFIBSummaryFwdPrefixes,
       "cefPrefixTable": cefPrefixTable,
       "cefPrefixEntry": cefPrefixEntry,
       "cefPrefixType": cefPrefixType,
       "cefPrefixAddr": cefPrefixAddr,
       "cefPrefixLen": cefPrefixLen,
       "cefPrefixForwardingInfo": cefPrefixForwardingInfo,
       "cefPrefixPkts": cefPrefixPkts,
       "cefPrefixHCPkts": cefPrefixHCPkts,
       "cefPrefixBytes": cefPrefixBytes,
       "cefPrefixHCBytes": cefPrefixHCBytes,
       "cefPrefixInternalNRPkts": cefPrefixInternalNRPkts,
       "cefPrefixInternalNRHCPkts": cefPrefixInternalNRHCPkts,
       "cefPrefixInternalNRBytes": cefPrefixInternalNRBytes,
       "cefPrefixInternalNRHCBytes": cefPrefixInternalNRHCBytes,
       "cefPrefixExternalNRPkts": cefPrefixExternalNRPkts,
       "cefPrefixExternalNRHCPkts": cefPrefixExternalNRHCPkts,
       "cefPrefixExternalNRBytes": cefPrefixExternalNRBytes,
       "cefPrefixExternalNRHCBytes": cefPrefixExternalNRHCBytes,
       "cefLMPrefixSpinLock": cefLMPrefixSpinLock,
       "cefLMPrefixTable": cefLMPrefixTable,
       "cefLMPrefixEntry": cefLMPrefixEntry,
       "cefLMPrefixDestAddrType": cefLMPrefixDestAddrType,
       "cefLMPrefixDestAddr": cefLMPrefixDestAddr,
       "cefLMPrefixState": cefLMPrefixState,
       "cefLMPrefixAddr": cefLMPrefixAddr,
       "cefLMPrefixLen": cefLMPrefixLen,
       "cefLMPrefixRowStatus": cefLMPrefixRowStatus,
       "cefPathTable": cefPathTable,
       "cefPathEntry": cefPathEntry,
       "cefPathId": cefPathId,
       "cefPathType": cefPathType,
       "cefPathInterface": cefPathInterface,
       "cefPathNextHopAddr": cefPathNextHopAddr,
       "cefPathRecurseVrfName": cefPathRecurseVrfName,
       "cefAdj": cefAdj,
       "cefAdjSummary": cefAdjSummary,
       "cefAdjSummaryTable": cefAdjSummaryTable,
       "cefAdjSummaryEntry": cefAdjSummaryEntry,
       "cefAdjSummaryLinkType": cefAdjSummaryLinkType,
       "cefAdjSummaryComplete": cefAdjSummaryComplete,
       "cefAdjSummaryIncomplete": cefAdjSummaryIncomplete,
       "cefAdjSummaryFixup": cefAdjSummaryFixup,
       "cefAdjSummaryRedirect": cefAdjSummaryRedirect,
       "cefAdjTable": cefAdjTable,
       "cefAdjEntry": cefAdjEntry,
       "cefAdjNextHopAddrType": cefAdjNextHopAddrType,
       "cefAdjNextHopAddr": cefAdjNextHopAddr,
       "cefAdjConnId": cefAdjConnId,
       "cefAdjSource": cefAdjSource,
       "cefAdjEncap": cefAdjEncap,
       "cefAdjFixup": cefAdjFixup,
       "cefAdjMTU": cefAdjMTU,
       "cefAdjForwardingInfo": cefAdjForwardingInfo,
       "cefAdjPkts": cefAdjPkts,
       "cefAdjHCPkts": cefAdjHCPkts,
       "cefAdjBytes": cefAdjBytes,
       "cefAdjHCBytes": cefAdjHCBytes,
       "cefFE": cefFE,
       "cefFESelectionTable": cefFESelectionTable,
       "cefFESelectionEntry": cefFESelectionEntry,
       "cefFESelectionName": cefFESelectionName,
       "cefFESelectionId": cefFESelectionId,
       "cefFESelectionSpecial": cefFESelectionSpecial,
       "cefFESelectionLabels": cefFESelectionLabels,
       "cefFESelectionAdjLinkType": cefFESelectionAdjLinkType,
       "cefFESelectionAdjInterface": cefFESelectionAdjInterface,
       "cefFESelectionAdjNextHopAddrType": cefFESelectionAdjNextHopAddrType,
       "cefFESelectionAdjNextHopAddr": cefFESelectionAdjNextHopAddr,
       "cefFESelectionAdjConnId": cefFESelectionAdjConnId,
       "cefFESelectionVrfName": cefFESelectionVrfName,
       "cefFESelectionWeight": cefFESelectionWeight,
       "cefGlobal": cefGlobal,
       "cefCfgTable": cefCfgTable,
       "cefCfgEntry": cefCfgEntry,
       "cefCfgAdminState": cefCfgAdminState,
       "cefCfgOperState": cefCfgOperState,
       "cefCfgDistributionAdminState": cefCfgDistributionAdminState,
       "cefCfgDistributionOperState": cefCfgDistributionOperState,
       "cefCfgAccountingMap": cefCfgAccountingMap,
       "cefCfgLoadSharingAlgorithm": cefCfgLoadSharingAlgorithm,
       "cefCfgLoadSharingID": cefCfgLoadSharingID,
       "cefCfgTrafficStatsLoadInterval": cefCfgTrafficStatsLoadInterval,
       "cefCfgTrafficStatsUpdateRate": cefCfgTrafficStatsUpdateRate,
       "cefResourceTable": cefResourceTable,
       "cefResourceEntry": cefResourceEntry,
       "cefResourceMemoryUsed": cefResourceMemoryUsed,
       "cefResourceFailureReason": cefResourceFailureReason,
       "cefInterface": cefInterface,
       "cefIntTable": cefIntTable,
       "cefIntEntry": cefIntEntry,
       "cefIntSwitchingState": cefIntSwitchingState,
       "cefIntLoadSharing": cefIntLoadSharing,
       "cefIntNonrecursiveAccouting": cefIntNonrecursiveAccouting,
       "cefPeer": cefPeer,
       "cefPeerTable": cefPeerTable,
       "cefPeerEntry": cefPeerEntry,
       "entPeerPhysicalIndex": entPeerPhysicalIndex,
       "cefPeerOperState": cefPeerOperState,
       "cefPeerNumberOfResets": cefPeerNumberOfResets,
       "cefPeerFIBTable": cefPeerFIBTable,
       "cefPeerFIBEntry": cefPeerFIBEntry,
       "cefPeerFIBOperState": cefPeerFIBOperState,
       "cefCC": cefCC,
       "cefCCGlobalTable": cefCCGlobalTable,
       "cefCCGlobalEntry": cefCCGlobalEntry,
       "cefCCGlobalAutoRepairEnabled": cefCCGlobalAutoRepairEnabled,
       "cefCCGlobalAutoRepairDelay": cefCCGlobalAutoRepairDelay,
       "cefCCGlobalAutoRepairHoldDown": cefCCGlobalAutoRepairHoldDown,
       "cefCCGlobalErrorMsgEnabled": cefCCGlobalErrorMsgEnabled,
       "cefCCGlobalFullScanAction": cefCCGlobalFullScanAction,
       "cefCCGlobalFullScanStatus": cefCCGlobalFullScanStatus,
       "cefCCTypeTable": cefCCTypeTable,
       "cefCCTypeEntry": cefCCTypeEntry,
       "cefCCType": cefCCType,
       "cefCCEnabled": cefCCEnabled,
       "cefCCCount": cefCCCount,
       "cefCCPeriod": cefCCPeriod,
       "cefCCQueriesSent": cefCCQueriesSent,
       "cefCCQueriesIgnored": cefCCQueriesIgnored,
       "cefCCQueriesChecked": cefCCQueriesChecked,
       "cefCCQueriesIterated": cefCCQueriesIterated,
       "cefInconsistencyRecordTable": cefInconsistencyRecordTable,
       "cefInconsistencyRecordEntry": cefInconsistencyRecordEntry,
       "cefInconsistencyRecId": cefInconsistencyRecId,
       "cefInconsistencyPrefixType": cefInconsistencyPrefixType,
       "cefInconsistencyPrefixAddr": cefInconsistencyPrefixAddr,
       "cefInconsistencyPrefixLen": cefInconsistencyPrefixLen,
       "cefInconsistencyVrfName": cefInconsistencyVrfName,
       "cefInconsistencyCCType": cefInconsistencyCCType,
       "cefInconsistencyEntity": cefInconsistencyEntity,
       "cefInconsistencyReason": cefInconsistencyReason,
       "entLastInconsistencyDetectTime": entLastInconsistencyDetectTime,
       "cefInconsistencyReset": cefInconsistencyReset,
       "cefInconsistencyResetStatus": cefInconsistencyResetStatus,
       "cefStats": cefStats,
       "cefStatsPrefixLenTable": cefStatsPrefixLenTable,
       "cefStatsPrefixLenEntry": cefStatsPrefixLenEntry,
       "cefStatsPrefixLen": cefStatsPrefixLen,
       "cefStatsPrefixQueries": cefStatsPrefixQueries,
       "cefStatsPrefixHCQueries": cefStatsPrefixHCQueries,
       "cefStatsPrefixInserts": cefStatsPrefixInserts,
       "cefStatsPrefixHCInserts": cefStatsPrefixHCInserts,
       "cefStatsPrefixDeletes": cefStatsPrefixDeletes,
       "cefStatsPrefixHCDeletes": cefStatsPrefixHCDeletes,
       "cefStatsPrefixElements": cefStatsPrefixElements,
       "cefStatsPrefixHCElements": cefStatsPrefixHCElements,
       "cefSwitchingStatsTable": cefSwitchingStatsTable,
       "cefSwitchingStatsEntry": cefSwitchingStatsEntry,
       "cefSwitchingIndex": cefSwitchingIndex,
       "cefSwitchingPath": cefSwitchingPath,
       "cefSwitchingDrop": cefSwitchingDrop,
       "cefSwitchingHCDrop": cefSwitchingHCDrop,
       "cefSwitchingPunt": cefSwitchingPunt,
       "cefSwitchingHCPunt": cefSwitchingHCPunt,
       "cefSwitchingPunt2Host": cefSwitchingPunt2Host,
       "cefSwitchingHCPunt2Host": cefSwitchingHCPunt2Host,
       "cefNotifCntl": cefNotifCntl,
       "cefResourceFailureNotifEnable": cefResourceFailureNotifEnable,
       "cefPeerStateChangeNotifEnable": cefPeerStateChangeNotifEnable,
       "cefPeerFIBStateChangeNotifEnable": cefPeerFIBStateChangeNotifEnable,
       "cefNotifThrottlingInterval": cefNotifThrottlingInterval,
       "cefInconsistencyNotifEnable": cefInconsistencyNotifEnable,
       "ciscoCefMIBConform": ciscoCefMIBConform,
       "cefMIBGroups": cefMIBGroups,
       "cefGroup": cefGroup,
       "cefDistributedGroup": cefDistributedGroup,
       "cefHCStatsGroup": cefHCStatsGroup,
       "cefNotifCntlGroup": cefNotifCntlGroup,
       "cefNotificationGroup": cefNotificationGroup,
       "cefMIBCompliances": cefMIBCompliances,
       "cefMIBCompliance": cefMIBCompliance}
)
