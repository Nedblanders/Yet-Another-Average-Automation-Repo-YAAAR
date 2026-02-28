# SNMP MIB module (CISCO-SWITCH-ENGINE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SWITCH-ENGINE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:59 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoNetworkProtocol,
 CiscoPort) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoNetworkProtocol",
    "CiscoPort")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(InterfaceIndexOrZero,
 OwnerString,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "OwnerString",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoSwitchEngineMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97)
)
if mibBuilder.loadTexts:
    ciscoSwitchEngineMIB.setRevisions(
        ("2024-01-09 00:00",
         "2021-08-01 00:00",
         "2020-05-26 00:00",
         "2020-03-06 00:00",
         "2019-07-11 00:00",
         "2018-06-20 00:00",
         "2017-12-07 00:00",
         "2013-02-13 00:00",
         "2012-03-12 00:00",
         "2010-12-17 00:00",
         "2008-11-11 00:00",
         "2008-01-29 00:00",
         "2005-09-16 00:00",
         "2005-04-12 00:00",
         "2004-11-15 00:00",
         "2004-06-09 00:00",
         "2003-11-07 00:00",
         "2003-08-20 00:00",
         "2003-06-10 00:00",
         "2003-05-06 00:00",
         "2003-02-21 00:00",
         "2002-08-05 00:00",
         "2002-02-07 00:00",
         "2001-10-26 00:00",
         "2001-09-13 00:00",
         "2001-05-16 00:00",
         "2001-03-09 00:00",
         "2000-06-23 00:00",
         "2000-01-31 11:30",
         "1999-12-09 11:30",
         "1998-06-24 11:30",
         "1998-05-28 11:30")
    )
if mibBuilder.loadTexts:
    ciscoSwitchEngineMIB.setLastUpdated("202401090000Z")
if mibBuilder.loadTexts:
    ciscoSwitchEngineMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoSwitchEngineMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSwitchEngineMIB.setDescription("This MIB module defines management objects for Cisco Layer 2/3 switches. These devices may either have a single (central) switching engine entity or may consist of multiple (distributed) switching engine entities which are inter-connected via a common 'switching fabric'. In the central switching engine model, all the physical ports in the system are handled by the only switching engine in the system. In the distributed switching model, each switching engine will handle a set of 'local' physical ports and when necessary, packets are also switched between switching engines over the switching fabric. Cisco L2/L3 switching devices use regular routers to assist them in learning packet 'flows' by observing how a router routes a candidate flow. A flow is some combination of source network address, destination network address and the transport port numbers, as applicable. Once a flow is established (learned), all traffic belonging to that flow will be switched at Layer 3 by the switch engine, effectively bypassing the router, until the flow has been 'aged' out. Most Cisco L2/L3 switching devices employ built-in (internal) router module(s) for integrating Layer 3 switching with Layer 2 forwarding. However, they can also learn 'flows' through other physically-separate (external) Cisco routers that are connected to the switch-engine through the network.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoGauge64(TextualConvention, Counter64):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This TC describes an object with a nonnegative integer value that may increase or decrease, with a maximum value of 2^64-1."


class ControlStatus(TextualConvention, Integer32):
    status = "current"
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

    if mibBuilder.loadTexts:
        description = "This TC describes the current status of a controlled object value."


class McastGroupIp(TextualConvention, IpAddress):
    status = "current"
    displayHint = "1d.1d.1d.1d"
    if mibBuilder.loadTexts:
        description = "This TC specifies an multicast group IP address, a class D IP address with the first byte in the range of 224 to 239."


class FlowAddressComponent(TextualConvention, OctetString):
    status = "current"
    displayHint = "1x:"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(6, 6),
        ValueSizeConstraint(10, 10),
    )

    if mibBuilder.loadTexts:
        description = "Represents a network layer address. The length and format of the address is protocol dependent as follows: ip 6 octets first 4 octets are the IP address in network order last 2 bytes is the transport's port number. ipx 10 octets first 4 octets are the net number last 6 octets are the host number"


# MIB Managed Objects in the order of their OIDs

_CseMIBObjects_ObjectIdentity = ObjectIdentity
cseMIBObjects = _CseMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1)
)
_CseL2Objects_ObjectIdentity = ObjectIdentity
cseL2Objects = _CseL2Objects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1)
)
_CseL2StatsTable_Object = MibTable
cseL2StatsTable = _CseL2StatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cseL2StatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cseL2StatsTable.setDescription("A table containing switching engine's L2 statistics counters.")
_CseL2StatsEntry_Object = MibTableRow
cseL2StatsEntry = _CseL2StatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1)
)
cseL2StatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseL2StatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseL2StatsEntry.setDescription("A conceptual row containing L2 statistics maintained by a switching engine (identified by entPhysicalIndex). Each switching engine managed by this MIB module has an entry in this table.")
_CseL2ForwardedLocalPkts_Type = Counter32
_CseL2ForwardedLocalPkts_Object = MibTableColumn
cseL2ForwardedLocalPkts = _CseL2ForwardedLocalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 1),
    _CseL2ForwardedLocalPkts_Type()
)
cseL2ForwardedLocalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2ForwardedLocalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2ForwardedLocalPkts.setDescription("Number of packets received from ports local to this switching engine and forwarded at layer 2.")
_CseL2ForwardedLocalOctets_Type = Counter64
_CseL2ForwardedLocalOctets_Object = MibTableColumn
cseL2ForwardedLocalOctets = _CseL2ForwardedLocalOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 2),
    _CseL2ForwardedLocalOctets_Type()
)
cseL2ForwardedLocalOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2ForwardedLocalOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseL2ForwardedLocalOctets.setDescription("Number of octets in the packets received from ports local to this switching engine and forwarded at layer 2.")
_CseL2ForwardedTotalPkts_Type = Counter32
_CseL2ForwardedTotalPkts_Object = MibTableColumn
cseL2ForwardedTotalPkts = _CseL2ForwardedTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 3),
    _CseL2ForwardedTotalPkts_Type()
)
cseL2ForwardedTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2ForwardedTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2ForwardedTotalPkts.setDescription("Total number of packets received from all sources (local and over the fabric) and forwarded at layer 2 by this switching engine.")
_CseL2NewAddressLearns_Type = Counter32
_CseL2NewAddressLearns_Object = MibTableColumn
cseL2NewAddressLearns = _CseL2NewAddressLearns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 4),
    _CseL2NewAddressLearns_Type()
)
cseL2NewAddressLearns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2NewAddressLearns.setStatus("current")
if mibBuilder.loadTexts:
    cseL2NewAddressLearns.setDescription("Number of new MAC addresses learned by the switching engine.")
_CseL2AddrLearnFailures_Type = Counter32
_CseL2AddrLearnFailures_Object = MibTableColumn
cseL2AddrLearnFailures = _CseL2AddrLearnFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 5),
    _CseL2AddrLearnFailures_Type()
)
cseL2AddrLearnFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2AddrLearnFailures.setStatus("current")
if mibBuilder.loadTexts:
    cseL2AddrLearnFailures.setDescription("Number of MAC addresses failed to be learned because the L2 forwarding address table was full. If the value keeps increasing, the network topology should be reconfigured.")
_CseL2DstAddrLookupMisses_Type = Counter32
_CseL2DstAddrLookupMisses_Object = MibTableColumn
cseL2DstAddrLookupMisses = _CseL2DstAddrLookupMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 6),
    _CseL2DstAddrLookupMisses_Type()
)
cseL2DstAddrLookupMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2DstAddrLookupMisses.setStatus("current")
if mibBuilder.loadTexts:
    cseL2DstAddrLookupMisses.setDescription("Number of misses during destination MAC address table lookups. A few misses happen normally. Large numbers of misses occur as a result of cseL2AddrLearnFailures.")
_CseL2IpPkts_Type = Counter32
_CseL2IpPkts_Object = MibTableColumn
cseL2IpPkts = _CseL2IpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 7),
    _CseL2IpPkts_Type()
)
cseL2IpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2IpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2IpPkts.setDescription("Number of packets belonging to the IP family received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2IpxPkts_Type = Counter32
_CseL2IpxPkts_Object = MibTableColumn
cseL2IpxPkts = _CseL2IpxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 8),
    _CseL2IpxPkts_Type()
)
cseL2IpxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2IpxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2IpxPkts.setDescription("Number of packets belonging to the IPX family received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2AssignedProtoPkts_Type = Counter32
_CseL2AssignedProtoPkts_Object = MibTableColumn
cseL2AssignedProtoPkts = _CseL2AssignedProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 9),
    _CseL2AssignedProtoPkts_Type()
)
cseL2AssignedProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2AssignedProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2AssignedProtoPkts.setDescription("Number of packets belonging to an assigned group of network protocols (typically AppleTalk, DecNet and Vines) received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2OtherProtoPkts_Type = Counter32
_CseL2OtherProtoPkts_Object = MibTableColumn
cseL2OtherProtoPkts = _CseL2OtherProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 1, 1, 10),
    _CseL2OtherProtoPkts_Type()
)
cseL2OtherProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2OtherProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2OtherProtoPkts.setDescription("Number of packets belonging to all other protocol families, received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2StatsHCTable_Object = MibTable
cseL2StatsHCTable = _CseL2StatsHCTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cseL2StatsHCTable.setStatus("current")
if mibBuilder.loadTexts:
    cseL2StatsHCTable.setDescription("Contains the High Capacity L2 Statistics extensions to the cseL2StatsTable.")
_CseL2StatsHCEntry_Object = MibTableRow
cseL2StatsHCEntry = _CseL2StatsHCEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1)
)
cseL2StatsHCEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseL2StatsHCEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseL2StatsHCEntry.setDescription("Contains the High Capacity L2 Statistics extensions to cseL2StatsEntry. These objects will be created by the agent for all cseL2StatsEntries it deems appropriate.")
_CseL2HCOverflowForwardedLocalPkts_Type = Counter32
_CseL2HCOverflowForwardedLocalPkts_Object = MibTableColumn
cseL2HCOverflowForwardedLocalPkts = _CseL2HCOverflowForwardedLocalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 1),
    _CseL2HCOverflowForwardedLocalPkts_Type()
)
cseL2HCOverflowForwardedLocalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOverflowForwardedLocalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOverflowForwardedLocalPkts.setDescription("The number of times the associated cseL2ForwardedLocalPkts counter has overflowed.")
_CseL2HCForwardedLocalPkts_Type = Counter64
_CseL2HCForwardedLocalPkts_Object = MibTableColumn
cseL2HCForwardedLocalPkts = _CseL2HCForwardedLocalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 2),
    _CseL2HCForwardedLocalPkts_Type()
)
cseL2HCForwardedLocalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCForwardedLocalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCForwardedLocalPkts.setDescription("Number of packets received from ports local to this switching engine and forwarded at layer 2.")
_CseL2HCOverflowForwardedTotalPkts_Type = Counter32
_CseL2HCOverflowForwardedTotalPkts_Object = MibTableColumn
cseL2HCOverflowForwardedTotalPkts = _CseL2HCOverflowForwardedTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 3),
    _CseL2HCOverflowForwardedTotalPkts_Type()
)
cseL2HCOverflowForwardedTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOverflowForwardedTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOverflowForwardedTotalPkts.setDescription("The number of times the associated cseL2ForwardeTotalPkts counter has overflowed.")
_CseL2HCForwardedTotalPkts_Type = Counter64
_CseL2HCForwardedTotalPkts_Object = MibTableColumn
cseL2HCForwardedTotalPkts = _CseL2HCForwardedTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 4),
    _CseL2HCForwardedTotalPkts_Type()
)
cseL2HCForwardedTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCForwardedTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCForwardedTotalPkts.setDescription("Total number of packets received from all sources (local and over the fabric) and forwarded at layer 2 by this switching engine.")
_CseL2HCOverflowIpPkts_Type = Counter32
_CseL2HCOverflowIpPkts_Object = MibTableColumn
cseL2HCOverflowIpPkts = _CseL2HCOverflowIpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 5),
    _CseL2HCOverflowIpPkts_Type()
)
cseL2HCOverflowIpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOverflowIpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOverflowIpPkts.setDescription("The number of times the associated cseL2IpPkts counter has overflowed.")
_CseL2HCIpPkts_Type = Counter64
_CseL2HCIpPkts_Object = MibTableColumn
cseL2HCIpPkts = _CseL2HCIpPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 6),
    _CseL2HCIpPkts_Type()
)
cseL2HCIpPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCIpPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCIpPkts.setDescription("Number of packets belonging to the IP family received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2HCOverflowIpxPkts_Type = Counter32
_CseL2HCOverflowIpxPkts_Object = MibTableColumn
cseL2HCOverflowIpxPkts = _CseL2HCOverflowIpxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 7),
    _CseL2HCOverflowIpxPkts_Type()
)
cseL2HCOverflowIpxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOverflowIpxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOverflowIpxPkts.setDescription("The number of times the associated cseL2IpxPkts counter has overflowed.")
_CseL2HCIpxPkts_Type = Counter64
_CseL2HCIpxPkts_Object = MibTableColumn
cseL2HCIpxPkts = _CseL2HCIpxPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 8),
    _CseL2HCIpxPkts_Type()
)
cseL2HCIpxPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCIpxPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCIpxPkts.setDescription("Number of packets belonging to the IPX family received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2HCOverflowAssignedProtoPkts_Type = Counter32
_CseL2HCOverflowAssignedProtoPkts_Object = MibTableColumn
cseL2HCOverflowAssignedProtoPkts = _CseL2HCOverflowAssignedProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 9),
    _CseL2HCOverflowAssignedProtoPkts_Type()
)
cseL2HCOverflowAssignedProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOverflowAssignedProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOverflowAssignedProtoPkts.setDescription("The number of times the associated cseL2HCAssignedProtoPkts counter has overflowed.")
_CseL2HCAssignedProtoPkts_Type = Counter64
_CseL2HCAssignedProtoPkts_Object = MibTableColumn
cseL2HCAssignedProtoPkts = _CseL2HCAssignedProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 10),
    _CseL2HCAssignedProtoPkts_Type()
)
cseL2HCAssignedProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCAssignedProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCAssignedProtoPkts.setDescription("Number of packets belonging to an assigned group of network protocols (typically AppleTalk, DecNet and Vines) received by this switching engine from all sources. This value includes L3 switched packets.")
_CseL2HCOverflowOtherProtoPkts_Type = Counter32
_CseL2HCOverflowOtherProtoPkts_Object = MibTableColumn
cseL2HCOverflowOtherProtoPkts = _CseL2HCOverflowOtherProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 11),
    _CseL2HCOverflowOtherProtoPkts_Type()
)
cseL2HCOverflowOtherProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOverflowOtherProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOverflowOtherProtoPkts.setDescription("The number of times the associated cseL2HCOtherProtoPkts counter has overflowed.")
_CseL2HCOtherProtoPkts_Type = Counter64
_CseL2HCOtherProtoPkts_Object = MibTableColumn
cseL2HCOtherProtoPkts = _CseL2HCOtherProtoPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 1, 2, 1, 12),
    _CseL2HCOtherProtoPkts_Type()
)
cseL2HCOtherProtoPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL2HCOtherProtoPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL2HCOtherProtoPkts.setDescription("Number of packets belonging to all other protocol families, received by this switching engine from all sources. This value includes L3 switched packets.")
_CseFlow_ObjectIdentity = ObjectIdentity
cseFlow = _CseFlow_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2)
)


class _CseFlowEstablishedAgingTime_Type(Integer32):
    """Custom type cseFlowEstablishedAgingTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CseFlowEstablishedAgingTime_Type.__name__ = "Integer32"
_CseFlowEstablishedAgingTime_Object = MibScalar
cseFlowEstablishedAgingTime = _CseFlowEstablishedAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 1),
    _CseFlowEstablishedAgingTime_Type()
)
cseFlowEstablishedAgingTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowEstablishedAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowEstablishedAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowEstablishedAgingTime.setDescription("The adminstrative aging time for IP established flows. The default value for this object is implementation specific. If the cseFlowEstablishedAgingTime is not configured to the appropriate value, it will be adjusted to the closest value. The corresponding operational object, taken effect on the a device, is cseFlowOperIPEstablishedAgingTime.")
_CseFlowFastAgingTime_Type = Unsigned32
_CseFlowFastAgingTime_Object = MibScalar
cseFlowFastAgingTime = _CseFlowFastAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 2),
    _CseFlowFastAgingTime_Type()
)
cseFlowFastAgingTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowFastAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowFastAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowFastAgingTime.setDescription("The administrative fast aging time for the established flow entries, that have less number of packets than the value set in the cseFlowFastAgePktThreshold, switched within this time. Setting to value of 0 turns off fast aging. The default value for this object is implementation specific. If the cseFlowFastAgingTime is not configured to the appropriate value, it will be adjusted to the closest value. The corresponding operational object, taken effect on the device, is cseFlowOperFastAgingTime.")
_CseFlowFastAgePktThreshold_Type = Unsigned32
_CseFlowFastAgePktThreshold_Object = MibScalar
cseFlowFastAgePktThreshold = _CseFlowFastAgePktThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 3),
    _CseFlowFastAgePktThreshold_Type()
)
cseFlowFastAgePktThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowFastAgePktThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowFastAgePktThreshold.setUnits("packets")
if mibBuilder.loadTexts:
    cseFlowFastAgePktThreshold.setDescription("The administrative packet threshold setting for the cseFlowFastAgingTime. The default for Fast Aging Packet Threshold is 0, i.e. no packets switched within the time set in cseFlowFastAgingTime, after an L3 flow was established. If the cseFlowFastAgingTime is not configured to the appropriate value, it will be adjusted to the closest value. The corresponding operational object, taken effect on the device, is cseFlowOperFastAgePktThreshold.")
_CseRouterTable_Object = MibTable
cseRouterTable = _CseRouterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cseRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterTable.setDescription("A table containing information about all routers that are discovered by the switch, including internal and external routers.")
_CseRouterEntry_Object = MibTableRow
cseRouterEntry = _CseRouterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4, 1)
)
cseRouterEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseRouterIndex"),
)
if mibBuilder.loadTexts:
    cseRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterEntry.setDescription("A conceptual row in the cseRouterTable containing information about a router. A row appears either directly through dynamic learning or indirectly through management configuration (via SNMP,by creating an entry in the cseStaticExtRouterTable or via CLI).")
_CseRouterIndex_Type = IpAddress
_CseRouterIndex_Object = MibTableColumn
cseRouterIndex = _CseRouterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4, 1, 1),
    _CseRouterIndex_Type()
)
cseRouterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseRouterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterIndex.setDescription("The router's IP address which is used to uniquely identify it for L3 flows.")


class _CseRouterFlowMask_Type(Integer32):
    """Custom type cseRouterFlowMask based on Integer32"""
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
        *(("dstOnly", 1),
          ("srcDst", 2),
          ("fullFlow", 3),
          ("notApplicable", 4),
          ("srcDstVlan", 5))
    )


_CseRouterFlowMask_Type.__name__ = "Integer32"
_CseRouterFlowMask_Object = MibTableColumn
cseRouterFlowMask = _CseRouterFlowMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4, 1, 2),
    _CseRouterFlowMask_Type()
)
cseRouterFlowMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseRouterFlowMask.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterFlowMask.setDescription("The IP type of mask configured for the router represented by this row. Each flow known to the switching engine has a mask which is applied to all packets in order to compare them to that flow. Each hardware-learned flow has the mask configured for the router which logically forwards that flow.")
_CseRouterName_Type = DisplayString
_CseRouterName_Object = MibTableColumn
cseRouterName = _CseRouterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4, 1, 3),
    _CseRouterName_Type()
)
cseRouterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseRouterName.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterName.setDescription("DNS name (if available) of the router.")
_CseRouterStatic_Type = TruthValue
_CseRouterStatic_Object = MibTableColumn
cseRouterStatic = _CseRouterStatic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4, 1, 4),
    _CseRouterStatic_Type()
)
cseRouterStatic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseRouterStatic.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterStatic.setDescription("If the value of the object is true, this router was configured via SNMP or CLI. Otherwise, this router was learned automatically.")


class _CseRouterIpxFlowMask_Type(Integer32):
    """Custom type cseRouterIpxFlowMask based on Integer32"""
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
        *(("dstOnly", 1),
          ("srcDst", 2),
          ("fullFlow", 3),
          ("notApplicable", 4))
    )


_CseRouterIpxFlowMask_Type.__name__ = "Integer32"
_CseRouterIpxFlowMask_Object = MibTableColumn
cseRouterIpxFlowMask = _CseRouterIpxFlowMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 4, 1, 5),
    _CseRouterIpxFlowMask_Type()
)
cseRouterIpxFlowMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseRouterIpxFlowMask.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterIpxFlowMask.setDescription("The IPX type of mask configured for the router represented by this row. Each flow known to the switching engine has a mask which is applied to all packets in order to compare them to that flow. Each hardware-learned flow has the mask configured for the router which logically forwards that flow.")
_CseStaticExtRouterTable_Object = MibTable
cseStaticExtRouterTable = _CseStaticExtRouterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cseStaticExtRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticExtRouterTable.setDescription("A table of external routers which are enabled for Layer 3 IP switching by the switching engine. This table may contain routers that have not yet been discovered by the device.")
_CseStaticExtRouterEntry_Object = MibTableRow
cseStaticExtRouterEntry = _CseStaticExtRouterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 5, 1)
)
cseStaticExtRouterEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseRouterIndex"),
)
if mibBuilder.loadTexts:
    cseStaticExtRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticExtRouterEntry.setDescription("A conceptual row in the cseStaticExtRouterTable for enabling an external router to be installed in the switch's router table. The entry is created and deleted by using cseStaticRouterStatus.")
_CseStaticRouterName_Type = DisplayString
_CseStaticRouterName_Object = MibTableColumn
cseStaticRouterName = _CseStaticRouterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 5, 1, 1),
    _CseStaticRouterName_Type()
)
cseStaticRouterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseStaticRouterName.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticRouterName.setDescription("DNS name (if available) of the external router.")
_CseStaticRouterOwner_Type = OwnerString
_CseStaticRouterOwner_Object = MibTableColumn
cseStaticRouterOwner = _CseStaticRouterOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 5, 1, 2),
    _CseStaticRouterOwner_Type()
)
cseStaticRouterOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseStaticRouterOwner.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticRouterOwner.setDescription("String indicating the owner who created the static entry.")
_CseStaticRouterStatus_Type = RowStatus
_CseStaticRouterStatus_Object = MibTableColumn
cseStaticRouterStatus = _CseStaticRouterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 5, 1, 3),
    _CseStaticRouterStatus_Type()
)
cseStaticRouterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseStaticRouterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticRouterStatus.setDescription("Used to manage creation and deletion of rows in this table. Once a row becomes active, values within that row cannot be modified except by deleting and creating the row.")


class _CseStaticRouterType_Type(Bits):
    """Custom type cseStaticRouterType based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("unicast", 0),
          ("multicast", 1))
    )

_CseStaticRouterType_Type.__name__ = "Bits"
_CseStaticRouterType_Object = MibTableColumn
cseStaticRouterType = _CseStaticRouterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 5, 1, 4),
    _CseStaticRouterType_Type()
)
cseStaticRouterType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseStaticRouterType.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticRouterType.setDescription("Indicates if the router is included for unicast switching, or multicast switching, or both.")
_CseRouterVlanTable_Object = MibTable
cseRouterVlanTable = _CseRouterVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cseRouterVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterVlanTable.setDescription("The table listing the MAC address used by routers on particular VLANs.")
_CseRouterVlanEntry_Object = MibTableRow
cseRouterVlanEntry = _CseRouterVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 6, 1)
)
cseRouterVlanEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseRouterIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseRouterMac"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseRouterVlan"),
)
if mibBuilder.loadTexts:
    cseRouterVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterVlanEntry.setDescription("A conceptual row of the cseRouterVlanTable. An entry exists for each known VLAN of each known router.")
_CseRouterMac_Type = MacAddress
_CseRouterMac_Object = MibTableColumn
cseRouterMac = _CseRouterMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 6, 1, 1),
    _CseRouterMac_Type()
)
cseRouterMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseRouterMac.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterMac.setDescription("Mac address used by the router for this VLAN number.")
_CseRouterVlan_Type = VlanIndex
_CseRouterVlan_Object = MibTableColumn
cseRouterVlan = _CseRouterVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 6, 1, 2),
    _CseRouterVlan_Type()
)
cseRouterVlan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseRouterVlan.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterVlan.setDescription("The Vlan number associated with the router's MAC address.")


class _CseRouterProtocol_Type(Bits):
    """Custom type cseRouterProtocol based on Bits"""
    namedValues = NamedValues(
        *(("ip", 0),
          ("ipx", 1))
    )

_CseRouterProtocol_Type.__name__ = "Bits"
_CseRouterProtocol_Object = MibTableColumn
cseRouterProtocol = _CseRouterProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 6, 1, 3),
    _CseRouterProtocol_Type()
)
cseRouterProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseRouterProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterProtocol.setDescription("Indicates which protocols are routed by this router on this VLAN using this Mac address.")
_CseFlowMaxQueries_Type = Unsigned32
_CseFlowMaxQueries_Object = MibScalar
cseFlowMaxQueries = _CseFlowMaxQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 7),
    _CseFlowMaxQueries_Type()
)
cseFlowMaxQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMaxQueries.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMaxQueries.setDescription("Maximum number of query entries allowed to be outstanding at any time, in the cseFlowQueryTable. The typical value for this object is 5.")
_CseFlowQueryTable_Object = MibTable
cseFlowQueryTable = _CseFlowQueryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cseFlowQueryTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryTable.setDescription("A control table used to query the switching engine by specifying retrieval criteria for L3 flows. The resulting data for each instance of a query in this table is returned in the cseFlowDataTable. The maximum number of entries (rows) in this table cannot exceed the value returned by cseFlowMaxQueries.")
_CseFlowQueryEntry_Object = MibTableRow
cseFlowQueryEntry = _CseFlowQueryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1)
)
cseFlowQueryEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryIndex"),
)
if mibBuilder.loadTexts:
    cseFlowQueryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryEntry.setDescription("A conceptual row of the cesFlowQueryTable used to setup retrieval criteria to search for L3 flows on a particular switching engine entity identified by entPhysicalIndex. The actual search is started by setting the value of cseFlowQueryStatus to 'active'. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating the row.")
_CseFlowQueryIndex_Type = Unsigned32
_CseFlowQueryIndex_Object = MibTableColumn
cseFlowQueryIndex = _CseFlowQueryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 1),
    _CseFlowQueryIndex_Type()
)
cseFlowQueryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseFlowQueryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryIndex.setDescription("An arbitrary integer which uniquely identifies the control query among all those specified for the switching engine indicated by entPhysicalIndex.")


class _CseFlowQueryMask_Type(Integer32):
    """Custom type cseFlowQueryMask based on Integer32"""
    defaultValue = 7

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
        *(("dstOnly", 1),
          ("srcOrDst", 2),
          ("srcAndDst", 3),
          ("fullFlow", 4),
          ("ipxDstOnly", 5),
          ("ipxSrcAndDst", 6),
          ("any", 7))
    )


_CseFlowQueryMask_Type.__name__ = "Integer32"
_CseFlowQueryMask_Object = MibTableColumn
cseFlowQueryMask = _CseFlowQueryMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 2),
    _CseFlowQueryMask_Type()
)
cseFlowQueryMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryMask.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryMask.setDescription("Setting each value causes the appropriate action: 'dstOnly' - causes the creation of rows in the cseFlowDataTable corresponding to the current L3 flow information for the absolute destination IP address set in the cseFlowQueryDestination object in this table. If cseFlowQueryDestinationMask is also specified at the same time, it will be applied to the address part of cseFlowQueryDestination. 'srcOrDst' - causes the creation of rows in the cseFlowDataTable corresponding to the current L3 flow information for EITHER of the absolute IP addresses set in the cseFlowQueryDestination or cseFlowQuerySource objects. If either of cseFlowQueryDestinationMask and cseFlowQuerySourceMask objects are also specified at the same time, they will be applied to the respective address parts of cseFlowQueryDestination and cseFlowQuerySource objects. This option is typically used to setup queries for flows on traffic in either directions. 'srcAndDst' - causes the creation of rows in the cseFlowDataTable corresponding to the current L3 flow information for BOTH the absolute IP addresses set in the cseFlowQueryDestination and cseFlowQuerySource objects. If either of cseFlowQueryDestinationMask and cseFlowQuerySourceMask objects are also specified at the same time, they will be applied to the respective address parts of cseFlowQueryDestination and cseFlowQuerySource objects. This option is typically used to setup queries for flows on traffic in one direction only. 'fullFlow' - causes the creation of row(s) in the cseFlowDataTable exactly corresponding to the current L3 flow information for the complete IP flow (including the transport port numbers) set in the cseFlowQueryDestination and cseFlowQuerySource objects. If either of cseFlowQueryDestinationMask and cseFlowQuerySourceMask objects are also specified at the same time, they will be applied to the respective address parts of cseFlowQueryDestination and cseFlowQuerySource objects. This option is typically used to setup queries for flows on traffic for specific (TCP/UDP) port numbers corresponding to standard protocols such as FTP, WWW, TELNET, etc. 'ipxDstOnly' - causes the creation of rows in the cseFlowDataTable corresponding to the current L3 flow information for the absolute destination IPX address set in the cseFlowQueryDestination object in this table. If cseFlowQueryDestinationMask is also specified at the same time, it will be applied to the address part of cseFlowQueryDestination. 'ipxSrcAndDst' - causes the creation of rows in the cseFlowDataTable corresponding to the current L3 flow information for BOTH the absolute IPX addresses set in the cseFlowQueryDestination and cseFlowQuerySource objects. If either of cseFlowQueryDestinationMask and cseFlowQuerySourceMask objects are also specified at the same time, they will be applied to the respective address parts of cseFlowQueryDestination and cseFlowQuerySource objects. 'any' - returns all rows corresponding to all established flow entries in the cseFlowDataTable. Note: 1. The type FlowAddressComponent used for objects cseFlowQuerySource and cseFlowQueryDestination, has the network address part and also the transport port number part, if applicable. 2. The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")


class _CseFlowQueryTransport_Type(Bits):
    """Custom type cseFlowQueryTransport based on Bits"""
    defaultBinValue = "11"

    namedValues = NamedValues(
        *(("udp", 0),
          ("tcp", 1))
    )

_CseFlowQueryTransport_Type.__name__ = "Bits"
_CseFlowQueryTransport_Object = MibTableColumn
cseFlowQueryTransport = _CseFlowQueryTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 3),
    _CseFlowQueryTransport_Type()
)
cseFlowQueryTransport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryTransport.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryTransport.setDescription("The IP transport protocol type specified for this query. Ignored for IPX flow queries. The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")


class _CseFlowQuerySource_Type(FlowAddressComponent):
    """Custom type cseFlowQuerySource based on FlowAddressComponent"""
    defaultHexValue = "000000000000"


_CseFlowQuerySource_Type.__name__ = "FlowAddressComponent"
_CseFlowQuerySource_Object = MibTableColumn
cseFlowQuerySource = _CseFlowQuerySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 4),
    _CseFlowQuerySource_Type()
)
cseFlowQuerySource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQuerySource.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQuerySource.setDescription("The source network address and port (if applicable). The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")


class _CseFlowQuerySourceMask_Type(FlowAddressComponent):
    """Custom type cseFlowQuerySourceMask based on FlowAddressComponent"""
    defaultHexValue = "FFFFFFFFFFFF"


_CseFlowQuerySourceMask_Type.__name__ = "FlowAddressComponent"
_CseFlowQuerySourceMask_Object = MibTableColumn
cseFlowQuerySourceMask = _CseFlowQuerySourceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 5),
    _CseFlowQuerySourceMask_Type()
)
cseFlowQuerySourceMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQuerySourceMask.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQuerySourceMask.setDescription("The source address mask to be applied to the corresponding instance of cseFlowQuerySource. The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")


class _CseFlowQueryDestination_Type(FlowAddressComponent):
    """Custom type cseFlowQueryDestination based on FlowAddressComponent"""
    defaultHexValue = "000000000000"


_CseFlowQueryDestination_Type.__name__ = "FlowAddressComponent"
_CseFlowQueryDestination_Object = MibTableColumn
cseFlowQueryDestination = _CseFlowQueryDestination_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 6),
    _CseFlowQueryDestination_Type()
)
cseFlowQueryDestination.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryDestination.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryDestination.setDescription("The destination network address and port (if applicable). The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")


class _CseFlowQueryDestinationMask_Type(FlowAddressComponent):
    """Custom type cseFlowQueryDestinationMask based on FlowAddressComponent"""
    defaultHexValue = "FFFFFFFFFFFF"


_CseFlowQueryDestinationMask_Type.__name__ = "FlowAddressComponent"
_CseFlowQueryDestinationMask_Object = MibTableColumn
cseFlowQueryDestinationMask = _CseFlowQueryDestinationMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 7),
    _CseFlowQueryDestinationMask_Type()
)
cseFlowQueryDestinationMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryDestinationMask.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryDestinationMask.setDescription("The destination address mask to be applied to the corresponding instance of cseFlowQueryDestination. The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")
_CseFlowQueryRouterIndex_Type = IpAddress
_CseFlowQueryRouterIndex_Object = MibTableColumn
cseFlowQueryRouterIndex = _CseFlowQueryRouterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 8),
    _CseFlowQueryRouterIndex_Type()
)
cseFlowQueryRouterIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryRouterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryRouterIndex.setDescription("Index of the router for which the flows are available. An 'all-zero' IP address indicates that the query is for any router. The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")


class _CseFlowQueryOwner_Type(OwnerString):
    """Custom type cseFlowQueryOwner based on OwnerString"""
    defaultValue = OctetString("")


_CseFlowQueryOwner_Type.__name__ = "OwnerString"
_CseFlowQueryOwner_Object = MibTableColumn
cseFlowQueryOwner = _CseFlowQueryOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 9),
    _CseFlowQueryOwner_Type()
)
cseFlowQueryOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryOwner.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryOwner.setDescription("The manager entity that configured this entry and is therefore using the resources assigned to it.")


class _CseFlowQueryResultingRows_Type(Integer32):
    """Custom type cseFlowQueryResultingRows based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CseFlowQueryResultingRows_Type.__name__ = "Integer32"
_CseFlowQueryResultingRows_Object = MibTableColumn
cseFlowQueryResultingRows = _CseFlowQueryResultingRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 10),
    _CseFlowQueryResultingRows_Type()
)
cseFlowQueryResultingRows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryResultingRows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryResultingRows.setDescription("The result status of the query. Possible values are: -1 - Either the query has not been initiated or the agent is busy processing this query instance. Time to completion of the query processing depends on the complexity of the query and the number of matches that satisfy this query. 0..2147483647 - The search has ended and this is the number of rows in the cseFlowDataTable, resulting from this query.")
_CseFlowQueryResultTotalPkts_Type = CiscoGauge64
_CseFlowQueryResultTotalPkts_Object = MibTableColumn
cseFlowQueryResultTotalPkts = _CseFlowQueryResultTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 11),
    _CseFlowQueryResultTotalPkts_Type()
)
cseFlowQueryResultTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryResultTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryResultTotalPkts.setDescription("The aggregate number of total packets switched by the system on all the flows matching this query. This is a snapshot value and is valid only when the corresponding instance of cseFlowQueryResultingRows is greater than or equal to 0.")
_CseFlowQueryResultTotalOctets_Type = CiscoGauge64
_CseFlowQueryResultTotalOctets_Object = MibTableColumn
cseFlowQueryResultTotalOctets = _CseFlowQueryResultTotalOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 12),
    _CseFlowQueryResultTotalOctets_Type()
)
cseFlowQueryResultTotalOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryResultTotalOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryResultTotalOctets.setDescription("The aggregate number of total octets switched by the system on all the flows matching this query. This is a snapshot value and is valid only when the corresponding instance of cseFlowQueryResultingRows is greater than or equal to 0.")
_CseFlowQueryResultAvgDuration_Type = TimeInterval
_CseFlowQueryResultAvgDuration_Object = MibTableColumn
cseFlowQueryResultAvgDuration = _CseFlowQueryResultAvgDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 13),
    _CseFlowQueryResultAvgDuration_Type()
)
cseFlowQueryResultAvgDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryResultAvgDuration.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryResultAvgDuration.setDescription("The average duration of the flows matching this query. This is a snapshot value and is valid only when the corresponding instance of cseFlowQueryResultingRows is greater than or equal to 0.")
_CseFlowQueryResultAvgIdle_Type = TimeInterval
_CseFlowQueryResultAvgIdle_Object = MibTableColumn
cseFlowQueryResultAvgIdle = _CseFlowQueryResultAvgIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 14),
    _CseFlowQueryResultAvgIdle_Type()
)
cseFlowQueryResultAvgIdle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryResultAvgIdle.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryResultAvgIdle.setDescription("The elapsed time since the flows were last used, averaged over all flows matching this query. This is a snapshot value and is valid only when the corresponding instance of cseFlowQueryResultingRows is greater than or equal to 0.")
_CseFlowQueryStatus_Type = RowStatus
_CseFlowQueryStatus_Object = MibTableColumn
cseFlowQueryStatus = _CseFlowQueryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 15),
    _CseFlowQueryStatus_Type()
)
cseFlowQueryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQueryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryStatus.setDescription("The status object used to manage rows in this table. When set to active(1), the query is initiated. Once initiated, the value may not be modified until the value of cseFlowQueryResultingRows is greater than or equal to 0. However, this object can be set to active(1) only after all the appropriate objects for this query as defined by the value set in the cseFlowQueryMask object, have also been set. Once a row becomes active, values within the row cannot be modified, except by deleting and re-creating it.")
_CseFlowQueryCreateTime_Type = TimeStamp
_CseFlowQueryCreateTime_Object = MibTableColumn
cseFlowQueryCreateTime = _CseFlowQueryCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 16),
    _CseFlowQueryCreateTime_Type()
)
cseFlowQueryCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryCreateTime.setDescription("Time when this query was created.")
_CseFlowQueryTotalFlows_Type = Unsigned32
_CseFlowQueryTotalFlows_Object = MibTableColumn
cseFlowQueryTotalFlows = _CseFlowQueryTotalFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 17),
    _CseFlowQueryTotalFlows_Type()
)
cseFlowQueryTotalFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowQueryTotalFlows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQueryTotalFlows.setDescription("The total number of L3 flows matching the query criterion.")


class _CseFlowQuerySkipNFlows_Type(Integer32):
    """Custom type cseFlowQuerySkipNFlows based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CseFlowQuerySkipNFlows_Type.__name__ = "Integer32"
_CseFlowQuerySkipNFlows_Object = MibTableColumn
cseFlowQuerySkipNFlows = _CseFlowQuerySkipNFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 8, 1, 18),
    _CseFlowQuerySkipNFlows_Type()
)
cseFlowQuerySkipNFlows.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowQuerySkipNFlows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowQuerySkipNFlows.setDescription("The number of searched flows to be skipped before storing any L3 flows in cseFlowDataTable. This object can be used along with cseFloQueryTotalFlows object to skip previously found flows by setting the variable equal to the number of the associated rows in cseFlowDataTable, and only query the remaining flows in the table. Note that due to the dynamical nature of the L3 flows, the queried flows may be missed or repeated by setting this object. The value of this object cannot be modified when the corresponding instance of cseFlowQueryStatus is 'active'.")
_CseFlowDataTable_Object = MibTable
cseFlowDataTable = _CseFlowDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9)
)
if mibBuilder.loadTexts:
    cseFlowDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataTable.setDescription("A table containing L3 flow information corresponding to all the completed queries setup in the cseFlowQueryTable, that were initiated on the switch engine(s).")
_CseFlowDataEntry_Object = MibTableRow
cseFlowDataEntry = _CseFlowDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1)
)
cseFlowDataEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowDataIndex"),
)
if mibBuilder.loadTexts:
    cseFlowDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataEntry.setDescription("A conceptual row of the cseFlowDataTable used to return information about one of the L3 flows which matched the search criteria set by the cseFlowQueryMask object in the corresponding instance of the cseFlowQueryTable.")
_CseFlowDataIndex_Type = Unsigned32
_CseFlowDataIndex_Object = MibTableColumn
cseFlowDataIndex = _CseFlowDataIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 1),
    _CseFlowDataIndex_Type()
)
cseFlowDataIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseFlowDataIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataIndex.setDescription("A number to uniquely identify a result entry that matches a particular query for a specific switching engine.")
_CseFlowDataSrcMac_Type = MacAddress
_CseFlowDataSrcMac_Object = MibTableColumn
cseFlowDataSrcMac = _CseFlowDataSrcMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 2),
    _CseFlowDataSrcMac_Type()
)
cseFlowDataSrcMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataSrcMac.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataSrcMac.setDescription("Source Mac Address of the router's outgoing interface.")
_CseFlowDataDstMac_Type = MacAddress
_CseFlowDataDstMac_Object = MibTableColumn
cseFlowDataDstMac = _CseFlowDataDstMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 3),
    _CseFlowDataDstMac_Type()
)
cseFlowDataDstMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataDstMac.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataDstMac.setDescription("Destination Mac Address used to forward the packets in this flow.")
_CseFlowDataStaticFlow_Type = TruthValue
_CseFlowDataStaticFlow_Object = MibTableColumn
cseFlowDataStaticFlow = _CseFlowDataStaticFlow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 4),
    _CseFlowDataStaticFlow_Type()
)
cseFlowDataStaticFlow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataStaticFlow.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataStaticFlow.setDescription("Indicates whether this flow was software-installed.")


class _CseFlowDataEncapType_Type(Integer32):
    """Custom type cseFlowDataEncapType based on Integer32"""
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
        *(("ipArpa", 1),
          ("ipxEthernet", 2),
          ("ipx802raw", 3),
          ("ipx802sap", 4),
          ("ipx802snap", 5),
          ("other", 6))
    )


_CseFlowDataEncapType_Type.__name__ = "Integer32"
_CseFlowDataEncapType_Object = MibTableColumn
cseFlowDataEncapType = _CseFlowDataEncapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 5),
    _CseFlowDataEncapType_Type()
)
cseFlowDataEncapType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataEncapType.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataEncapType.setDescription("Protocol encapsulation type used to forward packets in this flow to their destination.")
_CseFlowDataSource_Type = FlowAddressComponent
_CseFlowDataSource_Object = MibTableColumn
cseFlowDataSource = _CseFlowDataSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 6),
    _CseFlowDataSource_Type()
)
cseFlowDataSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataSource.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataSource.setDescription("The source network address and the port (if appropriate) of this flow.")
_CseFlowDataDestination_Type = FlowAddressComponent
_CseFlowDataDestination_Object = MibTableColumn
cseFlowDataDestination = _CseFlowDataDestination_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 7),
    _CseFlowDataDestination_Type()
)
cseFlowDataDestination.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataDestination.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataDestination.setDescription("The destination network address and port (if appropriate) of this flow.")
_CseFlowDataDestVlan_Type = VlanIndex
_CseFlowDataDestVlan_Object = MibTableColumn
cseFlowDataDestVlan = _CseFlowDataDestVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 8),
    _CseFlowDataDestVlan_Type()
)
cseFlowDataDestVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataDestVlan.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataDestVlan.setDescription("The vlan number on which packets belonging to this flow are forwarded.")


class _CseFlowDataIpQOS_Type(Integer32):
    """Custom type cseFlowDataIpQOS based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CseFlowDataIpQOS_Type.__name__ = "Integer32"
_CseFlowDataIpQOS_Object = MibTableColumn
cseFlowDataIpQOS = _CseFlowDataIpQOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 9),
    _CseFlowDataIpQOS_Type()
)
cseFlowDataIpQOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataIpQOS.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataIpQOS.setDescription("Level of Quality of service for this IP flow. If it is not an IP flow, this object will not be instantiated.")


class _CseFlowDataIpQOSPolicy_Type(Integer32):
    """Custom type cseFlowDataIpQOSPolicy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CseFlowDataIpQOSPolicy_Type.__name__ = "Integer32"
_CseFlowDataIpQOSPolicy_Object = MibTableColumn
cseFlowDataIpQOSPolicy = _CseFlowDataIpQOSPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 10),
    _CseFlowDataIpQOSPolicy_Type()
)
cseFlowDataIpQOSPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataIpQOSPolicy.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataIpQOSPolicy.setDescription("Level of the Quality of service policy for this IP flow. If it is not an IP flow, this object will not be instantiated.")
_CseFlowDataWhenCreated_Type = TimeStamp
_CseFlowDataWhenCreated_Object = MibTableColumn
cseFlowDataWhenCreated = _CseFlowDataWhenCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 11),
    _CseFlowDataWhenCreated_Type()
)
cseFlowDataWhenCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataWhenCreated.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataWhenCreated.setDescription("Time when this flow was created in the switching engine.")
_CseFlowDataLastUsed_Type = TimeStamp
_CseFlowDataLastUsed_Object = MibTableColumn
cseFlowDataLastUsed = _CseFlowDataLastUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 12),
    _CseFlowDataLastUsed_Type()
)
cseFlowDataLastUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataLastUsed.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataLastUsed.setDescription("Time since this flow was last used to forward a packet by the switching engine.")
_CseFlowDataPkts_Type = Gauge32
_CseFlowDataPkts_Object = MibTableColumn
cseFlowDataPkts = _CseFlowDataPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 13),
    _CseFlowDataPkts_Type()
)
cseFlowDataPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataPkts.setDescription("A snapshot value of the number of packets forwarded on this flow at the time of corresponding query.")
_CseFlowDataOctets_Type = CiscoGauge64
_CseFlowDataOctets_Object = MibTableColumn
cseFlowDataOctets = _CseFlowDataOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 9, 1, 14),
    _CseFlowDataOctets_Type()
)
cseFlowDataOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowDataOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowDataOctets.setDescription("A snapshot value of octets forwarded on this flow at the time of corresponding query.")
_CseFlowSwitchControlTable_Object = MibTable
cseFlowSwitchControlTable = _CseFlowSwitchControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 10)
)
if mibBuilder.loadTexts:
    cseFlowSwitchControlTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowSwitchControlTable.setDescription("A table used to control the L3 flow switching operation, per protocol type.")
_CseFlowSwitchControlEntry_Object = MibTableRow
cseFlowSwitchControlEntry = _CseFlowSwitchControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 10, 1)
)
cseFlowSwitchControlEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowSwitchProtocol"),
)
if mibBuilder.loadTexts:
    cseFlowSwitchControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowSwitchControlEntry.setDescription("A conceptual row for the configuration of Flow switching feature for an L3 protocol type.")
_CseFlowSwitchProtocol_Type = CiscoNetworkProtocol
_CseFlowSwitchProtocol_Object = MibTableColumn
cseFlowSwitchProtocol = _CseFlowSwitchProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 10, 1, 1),
    _CseFlowSwitchProtocol_Type()
)
cseFlowSwitchProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseFlowSwitchProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowSwitchProtocol.setDescription("Protocol type for which this row instance. Only ip(1) and ipx(14) values are currently supported.")
_CseFlowSwitchStatus_Type = ControlStatus
_CseFlowSwitchStatus_Object = MibTableColumn
cseFlowSwitchStatus = _CseFlowSwitchStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 10, 1, 2),
    _CseFlowSwitchStatus_Type()
)
cseFlowSwitchStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowSwitchStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowSwitchStatus.setDescription("The current status of the global flow switching capability for the specified L3 protocol type.")
_CseFlowMcastMaxQueries_Type = Unsigned32
_CseFlowMcastMaxQueries_Object = MibScalar
cseFlowMcastMaxQueries = _CseFlowMcastMaxQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 11),
    _CseFlowMcastMaxQueries_Type()
)
cseFlowMcastMaxQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastMaxQueries.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastMaxQueries.setDescription("Maximum number of query entries allowed to be outstanding at any time, in the cseFlowMcastQueryTable. The typical value for this object is 5.")
_CseFlowMcastQueryTable_Object = MibTable
cseFlowMcastQueryTable = _CseFlowMcastQueryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12)
)
if mibBuilder.loadTexts:
    cseFlowMcastQueryTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryTable.setDescription("A control table used to query the switching engine by specifying retrieval criteria for IP multicast L3 flows. Each row instance in the table represents a query with its parameters. The resulting data for each instance of a query in this table is returned in the cseFlowMcastResultTable. The maximum number of entries (rows) in this table cannot exceed the value of cseFlowMcastMaxQueries object. Unlike unicast switched layer 3 flows, an IP multicast switched flow is created and installed by software, and is uniquely identified by flow's source IP address, and multicast group IP address. It is stored with input Vlan ID in the cache entry, so that the packets in the flow will not be replicated and forwarded to the receivers on the same (input) Vlan. Another difference is that all IP multicast hardware switched flows belonging to the same (source, group) are stored only on one switch engine on a Cisco L3 switch with distributed switch engines, whereas unicast flows identified by certain criterion may resident on multiple switch engines in the system.")
_CseFlowMcastQueryEntry_Object = MibTableRow
cseFlowMcastQueryEntry = _CseFlowMcastQueryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1)
)
cseFlowMcastQueryEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryIndex"),
)
if mibBuilder.loadTexts:
    cseFlowMcastQueryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryEntry.setDescription("A conceptual row of the cesMcastFlowQueryTable used to setup retrieval criteria to search for IP multicast L3 flows on all switching engine entities in the device. The actual search is started by setting the value of cseFlowMcastQueryStatus to 'active'. Once a row becomes active, values within the row cannot be modified, without setting the associated RowStatus object to 'notInService' first, or deleting and re-creating the row.")
_CseFlowMcastQueryIndex_Type = Unsigned32
_CseFlowMcastQueryIndex_Object = MibTableColumn
cseFlowMcastQueryIndex = _CseFlowMcastQueryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 1),
    _CseFlowMcastQueryIndex_Type()
)
cseFlowMcastQueryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseFlowMcastQueryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryIndex.setDescription("An arbitrary integer in the range of 1 to cseFlowMcastMaxQueries to identify this control query.")


class _CseFlowMcastQueryMask_Type(Bits):
    """Custom type cseFlowMcastQueryMask based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("source", 0),
          ("group", 1),
          ("vlan", 2),
          ("router", 3),
          ("mvrf", 4),
          ("sourceip", 5),
          ("groupip", 6))
    )

_CseFlowMcastQueryMask_Type.__name__ = "Bits"
_CseFlowMcastQueryMask_Object = MibTableColumn
cseFlowMcastQueryMask = _CseFlowMcastQueryMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 2),
    _CseFlowMcastQueryMask_Type()
)
cseFlowMcastQueryMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryMask.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryMask.setDescription("This object is used to set up the query criterion for the multicast flows of interest. If any one of the defined BITs is set, then the value of the corresponding object in the same row instance will be used for the search. Specifically, if the 'source(0)' BIT is set, then the cseFlowMcastQuerySrc object will be included in the search criterion. If the group(1) BIT is set, then the cseFlowMcastQueryGrp object will be included in the search criterion. If the vlan(2) BIT is set, then the cseFlowMcastQuerySrcVlan object will be included in the search criterion. If the router(3) BIT is set, then the cseFlowMcastQueryRtrIndex object will be included in the search criterion. If the mvrf(4) BIT is set, then the cseFlowMcastQueryMvrf object will be included in the search criterion; If the sourceip(5) BIT is set, then the cseFlowMcastQueryAddrType and cseFlowMcastQuerySource objects will be included in the search criterion. If the groupip(6) BIT is set, then the cseFlowMcastQueryAddrType and cseFlowMcastQueryGroup objects will be included in the search criterion. If the source(0) or group(1) BIT is set, then the sourceip(5) or groupip(6) cannot be set, and vice-versa. If any of the BITs in this variable is cleared, the corresponding parameter object in the same row is treated as a wildcard. When the row is instantiated, the BITs in the variable will be cleared, and none of query parameter objects in this row will be instantiated. This will be considered as a wildcard search for flows on the default Multicast Virtual Private Network (MVPN) routing/forwarding (MVRF) instance. i.e. it will return all rows corresponding to all established multicast flow entries in the default MVRF, in cseFlowMcastResultTable. The address type of this wildcard search will be specified be cseFlowMcastQueryAddrType. It is SNMP managers' responsibility to set certain bits on in this object instance, if necessary, and the corresponding flow parameter variables to the appropriate values in order to setup the desired query criteria. The value of this object can not be altered when the corresponding instance of cseFlowMcastQueryStatus is 'active'.")
_CseFlowMcastQuerySrc_Type = IpAddress
_CseFlowMcastQuerySrc_Object = MibTableColumn
cseFlowMcastQuerySrc = _CseFlowMcastQuerySrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 3),
    _CseFlowMcastQuerySrc_Type()
)
cseFlowMcastQuerySrc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySrc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySrc.setDescription("The source address of the IP multicast layer 3 flows. This object should be instantiated and assigned a proper IP address whenever the 'source' bit of cseFlowMcastQueryMask object in the same row is on. If the 'source' bit is set, and an appropriate IP address is assigned to this object, then only flows with the specified source address will be containing in the result table. If the 'source' bit in the associated cseFlowMcastQueryMask is cleared, this object is ignored during the query, and all flows will be considered regardless of their source IP address. This object is deprecated and replaced by cseFlowMcastQueryAddrType and cseFlowMcastQuerySource.")
_CseFlowMcastQueryGrp_Type = McastGroupIp
_CseFlowMcastQueryGrp_Object = MibTableColumn
cseFlowMcastQueryGrp = _CseFlowMcastQueryGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 4),
    _CseFlowMcastQueryGrp_Type()
)
cseFlowMcastQueryGrp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryGrp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseFlowMcastQueryGrp.setDescription("The IP multicast group address of the queried flows. This object should be instantiated and set whenever the 'group' bit of the associated cseFlowMcastQueryMask object is on. If the 'group' bit is set, and a multicast group address is assigned to the object, only flows with the specified group address will be contained in the result table. If the 'group' bit in the associated cseFlowMcastQueryMask is cleared, this object is ignored during the query, and all flows will be considered regardless of their group address. This object is deprecated and replaced by cseFlowMcastQueryAddrType and cseFlowMcastQueryGroup.")
_CseFlowMcastQuerySrcVlan_Type = VlanIndex
_CseFlowMcastQuerySrcVlan_Object = MibTableColumn
cseFlowMcastQuerySrcVlan = _CseFlowMcastQuerySrcVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 5),
    _CseFlowMcastQuerySrcVlan_Type()
)
cseFlowMcastQuerySrcVlan.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySrcVlan.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySrcVlan.setDescription("The source Vlan ID of the IP multicast layer 3 flows. This object should be instantiated and set whenever the 'vlan' bit of the associated cseFlowMcastQueryMask object is on. If the 'vlan' bit is set, and a Vlan ID is assigned to this object, only flows belonging to that vlan will be contained in the result table. If the 'vlan' bit in the associated cseFlowMcastQueryMask object is cleared, this object is ignored during the query, and all flows will be considered regardless of their vlan IDs.")
_CseFlowMcastQueryRtrIndex_Type = IpAddress
_CseFlowMcastQueryRtrIndex_Object = MibTableColumn
cseFlowMcastQueryRtrIndex = _CseFlowMcastQueryRtrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 6),
    _CseFlowMcastQueryRtrIndex_Type()
)
cseFlowMcastQueryRtrIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryRtrIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryRtrIndex.setDescription("Index of the router for which the multicast flows are available, that is the flows would be replicated and routed by the specified router, should the flows did not get switched. This object should be instantiated and set whenever the 'router' bit of the asociated cseFlowMcastQueryMask object is on. If the 'router' bit is set, and a router's IP address is assigned to this object, then only flows associated with that router will be contained in the result table. If the 'router' bit in the cseFlowMcastQueryMask object is cleared, this object is ignored during the query, and all flows will be considered regardless of the routers being switched.")


class _CseFlowMcastQuerySkipNFlows_Type(Integer32):
    """Custom type cseFlowMcastQuerySkipNFlows based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CseFlowMcastQuerySkipNFlows_Type.__name__ = "Integer32"
_CseFlowMcastQuerySkipNFlows_Object = MibTableColumn
cseFlowMcastQuerySkipNFlows = _CseFlowMcastQuerySkipNFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 7),
    _CseFlowMcastQuerySkipNFlows_Type()
)
cseFlowMcastQuerySkipNFlows.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySkipNFlows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySkipNFlows.setDescription("The number of searched flows to be skipped before storing any multicast flows in cseFlowMcastResultTable. This object can be used along with cseFlowMcastQueryTotalFlows object to skip previously found flows by setting the variable equal to the number of the associated rows in cseFlowMcastResultTable, and only query the remaining flows in the table. Note that due to the dynamical nature of the L3 flows, the queried flows may be missed or repeated by setting this object.")
_CseFlowMcastQueryOwner_Type = OwnerString
_CseFlowMcastQueryOwner_Object = MibTableColumn
cseFlowMcastQueryOwner = _CseFlowMcastQueryOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 8),
    _CseFlowMcastQueryOwner_Type()
)
cseFlowMcastQueryOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryOwner.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryOwner.setDescription("The manager entity that configured this entry and is therefore using the resources assigned to it. It is used to model an administratively assigned name of the owner of a resource. It is recommended that this object have one or more the following information: IP address, management station name, network manager's name, location, or phone number.")


class _CseFlowMcastQueryTotalFlows_Type(Integer32):
    """Custom type cseFlowMcastQueryTotalFlows based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CseFlowMcastQueryTotalFlows_Type.__name__ = "Integer32"
_CseFlowMcastQueryTotalFlows_Object = MibTableColumn
cseFlowMcastQueryTotalFlows = _CseFlowMcastQueryTotalFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 9),
    _CseFlowMcastQueryTotalFlows_Type()
)
cseFlowMcastQueryTotalFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastQueryTotalFlows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryTotalFlows.setDescription("The number of flows matching the query criterion.")


class _CseFlowMcastQueryRows_Type(Integer32):
    """Custom type cseFlowMcastQueryRows based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CseFlowMcastQueryRows_Type.__name__ = "Integer32"
_CseFlowMcastQueryRows_Object = MibTableColumn
cseFlowMcastQueryRows = _CseFlowMcastQueryRows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 10),
    _CseFlowMcastQueryRows_Type()
)
cseFlowMcastQueryRows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastQueryRows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryRows.setDescription("Indicating the status of the query by following values: -1 - Either the query has not been started or the agent is still processing this query instance. It is the default value when the row is instantiated. 0..2147483647 - The search has ended and this is the number of rows in the cseFlowMcastResultTable, resulting from this query.")
_CseFlowMcastQueryStatus_Type = RowStatus
_CseFlowMcastQueryStatus_Object = MibTableColumn
cseFlowMcastQueryStatus = _CseFlowMcastQueryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 11),
    _CseFlowMcastQueryStatus_Type()
)
cseFlowMcastQueryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryStatus.setDescription("The status object used to manage rows in this table. When set to 'active', the query of flows is initiated. This object can be set to active only after all the appropriate objects for this query as defined by the bits in the cseFlowMcastQueryMask object, have also been instantiated. The completion of the query is indicated by the value of cseFlowMcastQueryRows as soon as it becomes greater than or equal to 0. Once a row becomes active, values within the row cannot be modified without setting it to 'notInService' first, or just deleting and re-creating it. To abort a lengthy on-going query, setting this object to 'notInService', or 'destroy' will terminate a search if one is in progress, and cause the associated rows in cseFlowMcastResultTable, if any, to be deleted.")
_CseFlowMcastQueryCreateTime_Type = TimeStamp
_CseFlowMcastQueryCreateTime_Object = MibTableColumn
cseFlowMcastQueryCreateTime = _CseFlowMcastQueryCreateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 12),
    _CseFlowMcastQueryCreateTime_Type()
)
cseFlowMcastQueryCreateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastQueryCreateTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryCreateTime.setDescription("Time when this query was last set to active.")
_CseFlowMcastQueryMvrf_Type = MplsVpnId
_CseFlowMcastQueryMvrf_Object = MibTableColumn
cseFlowMcastQueryMvrf = _CseFlowMcastQueryMvrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 13),
    _CseFlowMcastQueryMvrf_Type()
)
cseFlowMcastQueryMvrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryMvrf.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryMvrf.setDescription("The human-readable name of the Multicast Virtual Private Network (MVPN) routing/forwarding instance (MVRF). When the 'mvrf' bit of cseFlowMcastQueryMask object in the same row is on, an appropriate value should be specified and only flows with the specified MVRF name will be contained in the result table. If the 'mvrf' bit in the associated cseFlowMcastQueryMask is cleared, this object is ignored during the query, and all the flows corresponding to the default MVRF will be considered.")


class _CseFlowMcastQueryAddrType_Type(InetAddressType):
    """Custom type cseFlowMcastQueryAddrType based on InetAddressType"""
    defaultValue = 1


_CseFlowMcastQueryAddrType_Type.__name__ = "InetAddressType"
_CseFlowMcastQueryAddrType_Object = MibTableColumn
cseFlowMcastQueryAddrType = _CseFlowMcastQueryAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 14),
    _CseFlowMcastQueryAddrType_Type()
)
cseFlowMcastQueryAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryAddrType.setDescription("The Internet address type for this multicast search query.")


class _CseFlowMcastQuerySource_Type(InetAddress):
    """Custom type cseFlowMcastQuerySource based on InetAddress"""
    defaultHexValue = "00000000"


_CseFlowMcastQuerySource_Type.__name__ = "InetAddress"
_CseFlowMcastQuerySource_Object = MibTableColumn
cseFlowMcastQuerySource = _CseFlowMcastQuerySource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 15),
    _CseFlowMcastQuerySource_Type()
)
cseFlowMcastQuerySource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySource.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQuerySource.setDescription("The source Internet address of the IP multicast layer 3 flows. When the 'sourceip' bit of cseFlowMcastQueryMask cseFlowMcastQueryMask object in the same row is on, an appropriate value should be specified and only flows with the specified source address will be contained in the result table. If the 'sourceip' bit in the associated cseFlowMcastQueryMask is cleared, this object is ignored during the query, and all flows will be considered regardless of their source address. The type of this address is determined by the value of the cseFlowMcastQueryAddrType object. The default value of this object is all zeros.")


class _CseFlowMcastQueryGroup_Type(InetAddress):
    """Custom type cseFlowMcastQueryGroup based on InetAddress"""
    defaultHexValue = "00000000"


_CseFlowMcastQueryGroup_Type.__name__ = "InetAddress"
_CseFlowMcastQueryGroup_Object = MibTableColumn
cseFlowMcastQueryGroup = _CseFlowMcastQueryGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 12, 1, 16),
    _CseFlowMcastQueryGroup_Type()
)
cseFlowMcastQueryGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowMcastQueryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastQueryGroup.setDescription("The multicast group Internet address of the queried flows. When the 'mvrf' bit of cseFlowMcastQueryMask object in the same row is on, an appropriate value should be specified and only flows with the specified group address will be contained in the result table. If the 'groupip' bit in the associated cseFlowMcastQueryMask is cleared, this object is ignored during the query, and all flows will be considered regardless of their group address. The type of this address is determined by the value of the cseFlowMcastQueryAddrType object. The default value of this object is all zeros.")
_CseFlowMcastResultTable_Object = MibTable
cseFlowMcastResultTable = _CseFlowMcastResultTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13)
)
if mibBuilder.loadTexts:
    cseFlowMcastResultTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultTable.setDescription("A table containing current IP multicast flow information corresponding to all the completed queries set up in the cseFlowMcastQueryTable, that were initiated on the switch engine(s). The query result will not become available until the current search completes.")
_CseFlowMcastResultEntry_Object = MibTableRow
cseFlowMcastResultEntry = _CseFlowMcastResultEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1)
)
cseFlowMcastResultEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryIndex"),
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultIndex"),
)
if mibBuilder.loadTexts:
    cseFlowMcastResultEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultEntry.setDescription("A conceptual row of cseFlowMcastResultTable, containing information about an IP multicast layer 3 flow that matchs the search criteria set in the corresponding row of cseFlowMcastQueryTable. This row instance is indexed by the query index (cseFlowMcastQueryIndex), the switch engine entity (entPhysicalIndex), and data entry index (cseFlowMcastResultIndex). The value of entPhysicalIndex object is assigned by Entity-MIB, and uniquely identifies a switching engine on which the IP multicast flow is stored.")


class _CseFlowMcastResultIndex_Type(Integer32):
    """Custom type cseFlowMcastResultIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CseFlowMcastResultIndex_Type.__name__ = "Integer32"
_CseFlowMcastResultIndex_Object = MibTableColumn
cseFlowMcastResultIndex = _CseFlowMcastResultIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 1),
    _CseFlowMcastResultIndex_Type()
)
cseFlowMcastResultIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseFlowMcastResultIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultIndex.setDescription("A positive integer which uniquely identify a result entry on a specific switching engine matching a particular query.")
_CseFlowMcastResultGrp_Type = McastGroupIp
_CseFlowMcastResultGrp_Object = MibTableColumn
cseFlowMcastResultGrp = _CseFlowMcastResultGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 2),
    _CseFlowMcastResultGrp_Type()
)
cseFlowMcastResultGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultGrp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseFlowMcastResultGrp.setDescription("The multicast group IP address of the multicast layer 3 flow. This object is deprecated and replaced by cseFlowMcastResultAddrType and cseFlowMcastResultGroup.")
_CseFlowMcastResultSrc_Type = IpAddress
_CseFlowMcastResultSrc_Object = MibTableColumn
cseFlowMcastResultSrc = _CseFlowMcastResultSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 3),
    _CseFlowMcastResultSrc_Type()
)
cseFlowMcastResultSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultSrc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseFlowMcastResultSrc.setDescription("The source address of the multicast layer 3 flow. This object is deprecated and replaced by cseFlowMcastResultAddrType and cseFlowMcastResultSource.")
_CseFlowMcastResultSrcVlan_Type = VlanIndex
_CseFlowMcastResultSrcVlan_Object = MibTableColumn
cseFlowMcastResultSrcVlan = _CseFlowMcastResultSrcVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 4),
    _CseFlowMcastResultSrcVlan_Type()
)
cseFlowMcastResultSrcVlan.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultSrcVlan.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultSrcVlan.setDescription("The source Vlan ID of the IP multicast layer 3 flow.")
_CseFlowMcastResultRtrIp_Type = IpAddress
_CseFlowMcastResultRtrIp_Object = MibTableColumn
cseFlowMcastResultRtrIp = _CseFlowMcastResultRtrIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 5),
    _CseFlowMcastResultRtrIp_Type()
)
cseFlowMcastResultRtrIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultRtrIp.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultRtrIp.setDescription("The interface IP address of the router this multicast flow is switching for. Since IP multicast flows can only be established for a router's trunk ports, it is the primary IP address of the router's trunk link that connects to the switch.")
_CseFlowMcastResultRtrMac_Type = MacAddress
_CseFlowMcastResultRtrMac_Object = MibTableColumn
cseFlowMcastResultRtrMac = _CseFlowMcastResultRtrMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 6),
    _CseFlowMcastResultRtrMac_Type()
)
cseFlowMcastResultRtrMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultRtrMac.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultRtrMac.setDescription("The default MAC address of the router the multicast flow is switching for. Different multicast flows switching different ports of the same router will have the identical value of this object.")
_CseFlowMcastResultCreatedTS_Type = TimeStamp
_CseFlowMcastResultCreatedTS_Object = MibTableColumn
cseFlowMcastResultCreatedTS = _CseFlowMcastResultCreatedTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 7),
    _CseFlowMcastResultCreatedTS_Type()
)
cseFlowMcastResultCreatedTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultCreatedTS.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultCreatedTS.setDescription("Time when the IP multicast flow was created.")
_CseFlowMcastResultLastUsedTS_Type = TimeStamp
_CseFlowMcastResultLastUsedTS_Object = MibTableColumn
cseFlowMcastResultLastUsedTS = _CseFlowMcastResultLastUsedTS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 8),
    _CseFlowMcastResultLastUsedTS_Type()
)
cseFlowMcastResultLastUsedTS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultLastUsedTS.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultLastUsedTS.setDescription("Time when this IP multicast flow was last used.")
_CseFlowMcastResultPkts_Type = Counter64
_CseFlowMcastResultPkts_Object = MibTableColumn
cseFlowMcastResultPkts = _CseFlowMcastResultPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 9),
    _CseFlowMcastResultPkts_Type()
)
cseFlowMcastResultPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultPkts.setDescription("The total number of multicast traffic packets forwarded for this flow (replicated packets are not counted).")
_CseFlowMcastResultOctets_Type = Counter64
_CseFlowMcastResultOctets_Object = MibTableColumn
cseFlowMcastResultOctets = _CseFlowMcastResultOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 10),
    _CseFlowMcastResultOctets_Type()
)
cseFlowMcastResultOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultOctets.setDescription("The total number of multicast traffic octets forwarded for this flow (replicated packets are not counted).")


class _CseFlowMcastResultDstVlans_Type(OctetString):
    """Custom type cseFlowMcastResultDstVlans based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CseFlowMcastResultDstVlans_Type.__name__ = "OctetString"
_CseFlowMcastResultDstVlans_Object = MibTableColumn
cseFlowMcastResultDstVlans = _CseFlowMcastResultDstVlans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 11),
    _CseFlowMcastResultDstVlans_Type()
)
cseFlowMcastResultDstVlans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans.setDescription("A string of octets containing one bit per VLAN. Each octet within the value of this object specifies a set of eight VLANs, e.g. the first octet corresponding to VLANs with VlanIndex values of 0 through 7, the second octet to VLANs 8 through 15, etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN, thus each vlan is represented by a single bit within the octet. The bits in this object will be set to '1' if the corresponding Vlans are in the out-going interface (vlan) list of the IP multicast flow described by this row instance.")


class _CseFlowMcastResultDstVlans2k_Type(OctetString):
    """Custom type cseFlowMcastResultDstVlans2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CseFlowMcastResultDstVlans2k_Type.__name__ = "OctetString"
_CseFlowMcastResultDstVlans2k_Object = MibTableColumn
cseFlowMcastResultDstVlans2k = _CseFlowMcastResultDstVlans2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 12),
    _CseFlowMcastResultDstVlans2k_Type()
)
cseFlowMcastResultDstVlans2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans2k.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans2k.setDescription("A string of octets containing one bit per VLAN, with VlanIndex values of 1024 through 2047,with each octet within the value of this object specifies a set of eight VLANs, e.g. the first octet corresponding to VLANs with VlanIndex values of 1024 through 1031, the second octet to VLANs 1032 through 1039 etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN, thus each vlan is represented by a single bit within the octet. The bits in this object will be set to '1' if the corresponding Vlans are in the out-going interface (vlan) list of the IP multicast flow described by this row instance.")


class _CseFlowMcastResultDstVlans3k_Type(OctetString):
    """Custom type cseFlowMcastResultDstVlans3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CseFlowMcastResultDstVlans3k_Type.__name__ = "OctetString"
_CseFlowMcastResultDstVlans3k_Object = MibTableColumn
cseFlowMcastResultDstVlans3k = _CseFlowMcastResultDstVlans3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 13),
    _CseFlowMcastResultDstVlans3k_Type()
)
cseFlowMcastResultDstVlans3k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans3k.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans3k.setDescription("A string of octets containing one bit per VLAN. With VlanIndex values of 2048 through 3071 with each octet within the value of this object specifies a set of eight VLANs, e.g. the first octet corresponding to VLANs with VlanIndex values of 2048 through 2055, the second octet to VLANs 2056 through 2063 etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN, thus each vlan is represented by a single bit within the octet. The bits in this object will be set to '1' if the corresponding Vlans are in the out-going interface (vlan) list of the IP multicast flow described by this row instance.")


class _CseFlowMcastResultDstVlans4k_Type(OctetString):
    """Custom type cseFlowMcastResultDstVlans4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CseFlowMcastResultDstVlans4k_Type.__name__ = "OctetString"
_CseFlowMcastResultDstVlans4k_Object = MibTableColumn
cseFlowMcastResultDstVlans4k = _CseFlowMcastResultDstVlans4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 14),
    _CseFlowMcastResultDstVlans4k_Type()
)
cseFlowMcastResultDstVlans4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans4k.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultDstVlans4k.setDescription("A string of octets containing one bit per VLAN. With VlanIndex values of 3072 through 4095, with each octet within the value of this object specifies a set of eight VLANs, e.g. the first octet corresponding to VLANs with VlanIndex values of 3072 through 3079 the second octet to VLANs 3080 through 3087 etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN, thus each vlan is represented by a single bit within the octet. The bits in this object will be set to '1' if the corresponding Vlans are in the out-going interface (vlan) list of the IP multicast flow described by this row instance.")
_CseFlowMcastResultMvrf_Type = MplsVpnId
_CseFlowMcastResultMvrf_Object = MibTableColumn
cseFlowMcastResultMvrf = _CseFlowMcastResultMvrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 15),
    _CseFlowMcastResultMvrf_Type()
)
cseFlowMcastResultMvrf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultMvrf.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultMvrf.setDescription("The MVRF to which this flow belongs to.")
_CseFlowMcastResultAddrType_Type = InetAddressType
_CseFlowMcastResultAddrType_Object = MibTableColumn
cseFlowMcastResultAddrType = _CseFlowMcastResultAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 16),
    _CseFlowMcastResultAddrType_Type()
)
cseFlowMcastResultAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultAddrType.setDescription("The Internet address type of cseFlowMcastResultGroup and cseFlowMcastResultSource.")
_CseFlowMcastResultGroup_Type = InetAddress
_CseFlowMcastResultGroup_Object = MibTableColumn
cseFlowMcastResultGroup = _CseFlowMcastResultGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 17),
    _CseFlowMcastResultGroup_Type()
)
cseFlowMcastResultGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultGroup.setDescription("The multicast group IP address of the multicast layer 3 flow.")
_CseFlowMcastResultSource_Type = InetAddress
_CseFlowMcastResultSource_Object = MibTableColumn
cseFlowMcastResultSource = _CseFlowMcastResultSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 18),
    _CseFlowMcastResultSource_Type()
)
cseFlowMcastResultSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultSource.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultSource.setDescription("The source address of the multicast layer 3 flow.")


class _CseFlowMcastResultFlowType_Type(Integer32):
    """Custom type cseFlowMcastResultFlowType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("rpfMfd", 2),
          ("partialSC", 3))
    )


_CseFlowMcastResultFlowType_Type.__name__ = "Integer32"
_CseFlowMcastResultFlowType_Object = MibTableColumn
cseFlowMcastResultFlowType = _CseFlowMcastResultFlowType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 19),
    _CseFlowMcastResultFlowType_Type()
)
cseFlowMcastResultFlowType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultFlowType.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultFlowType.setDescription("Indicates the type of multicast layer 3 flow. other - Multicast flow type is none of the followoing. rpfMfd - This flow is a RPF MFD flow. partial - This flow is a partial shortcut flow.")


class _CseFlowMcastResultHFlag1k2k_Type(OctetString):
    """Custom type cseFlowMcastResultHFlag1k2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CseFlowMcastResultHFlag1k2k_Type.__name__ = "OctetString"
_CseFlowMcastResultHFlag1k2k_Object = MibTableColumn
cseFlowMcastResultHFlag1k2k = _CseFlowMcastResultHFlag1k2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 20),
    _CseFlowMcastResultHFlag1k2k_Type()
)
cseFlowMcastResultHFlag1k2k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultHFlag1k2k.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultHFlag1k2k.setDescription("A string of octets containing one bit per out-going interface (VLAN) with VlanIndex values of 0 through 2047. Each octet within the value of this object specifies a set of eight VLANs, e.g. the first octet corresponding to VLANs with VlanIndex values of 0 through 7, the second octet to VLANs 8 through 15, etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN, thus each vlan is represented by a single bit within the octet. The bits in this object will be set to '1' if the multicast layer 3 flow described by this row instance is hardware switched on the corresponding VLAN. If the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value of zero.")


class _CseFlowMcastResultHFlag3k4k_Type(OctetString):
    """Custom type cseFlowMcastResultHFlag3k4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CseFlowMcastResultHFlag3k4k_Type.__name__ = "OctetString"
_CseFlowMcastResultHFlag3k4k_Object = MibTableColumn
cseFlowMcastResultHFlag3k4k = _CseFlowMcastResultHFlag3k4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 13, 1, 21),
    _CseFlowMcastResultHFlag3k4k_Type()
)
cseFlowMcastResultHFlag3k4k.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowMcastResultHFlag3k4k.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastResultHFlag3k4k.setDescription("A string of octets containing one bit per out-going interface (VLAN) with VlanIndex values of 2048 through 4095. Each octet within the value of this object specifies a set of eight VLANs, e.g. the first octet corresponding to VLANs with VlanIndex values of 2048 through 2055, the second octet to VLANs 2056 through 2063 etc. Within each octet, the most significant bit represents the lowest numbered VLAN, and the least significant bit represents the highest numbered VLAN, thus each vlan is represented by a single bit within the octet. The bits in this object will be set to '1' if the multicast layer 3 flow described by this row instance is hardware switched on the corresponding VLAN. If the length of this string is less than 256 octets, any 'missing' octets are assumed to contain the value of zero.")
_CseFlowMcastSwitchStatus_Type = ControlStatus
_CseFlowMcastSwitchStatus_Object = MibScalar
cseFlowMcastSwitchStatus = _CseFlowMcastSwitchStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 14),
    _CseFlowMcastSwitchStatus_Type()
)
cseFlowMcastSwitchStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowMcastSwitchStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastSwitchStatus.setDescription("The current status of the global IP multicast flow switching capability. When enabled, the switch engine will be able to install multicast flow entries in its L3 forwarding table, and perform hardware assisted switching for the flows.")


class _CseFlowIPXEstablishedAgingTime_Type(Integer32):
    """Custom type cseFlowIPXEstablishedAgingTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CseFlowIPXEstablishedAgingTime_Type.__name__ = "Integer32"
_CseFlowIPXEstablishedAgingTime_Object = MibScalar
cseFlowIPXEstablishedAgingTime = _CseFlowIPXEstablishedAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 15),
    _CseFlowIPXEstablishedAgingTime_Type()
)
cseFlowIPXEstablishedAgingTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowIPXEstablishedAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowIPXEstablishedAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowIPXEstablishedAgingTime.setDescription("The administrative aging time for established IPX flows. The default value for this object is implementation specific. The corresponding operational object is cseFlowOperIPXAgingTime.")
_CseStaticIpxExtRouterTable_Object = MibTable
cseStaticIpxExtRouterTable = _CseStaticIpxExtRouterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 16)
)
if mibBuilder.loadTexts:
    cseStaticIpxExtRouterTable.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticIpxExtRouterTable.setDescription("A table of external routers which are enabled for Layer 3 IPX switching by the switching engine. This table may contain routers that have not yet been discovered by the device.")
_CseStaticIpxExtRouterEntry_Object = MibTableRow
cseStaticIpxExtRouterEntry = _CseStaticIpxExtRouterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 16, 1)
)
cseStaticIpxExtRouterEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseRouterIndex"),
)
if mibBuilder.loadTexts:
    cseStaticIpxExtRouterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticIpxExtRouterEntry.setDescription("A conceptual row in the cseStaticIpxExtRouterTable for enabling an external router to be installed in the switch's router table. The entry is created and deleted by using cseStaticIpxRouterStatus.")
_CseStaticIpxRouterName_Type = DisplayString
_CseStaticIpxRouterName_Object = MibTableColumn
cseStaticIpxRouterName = _CseStaticIpxRouterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 16, 1, 1),
    _CseStaticIpxRouterName_Type()
)
cseStaticIpxRouterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseStaticIpxRouterName.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticIpxRouterName.setDescription("DNS name (if available) of the external router.")
_CseStaticIpxRouterOwner_Type = OwnerString
_CseStaticIpxRouterOwner_Object = MibTableColumn
cseStaticIpxRouterOwner = _CseStaticIpxRouterOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 16, 1, 2),
    _CseStaticIpxRouterOwner_Type()
)
cseStaticIpxRouterOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseStaticIpxRouterOwner.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticIpxRouterOwner.setDescription("String indicating the owner who created the static entry.")
_CseStaticIpxRouterStatus_Type = RowStatus
_CseStaticIpxRouterStatus_Object = MibTableColumn
cseStaticIpxRouterStatus = _CseStaticIpxRouterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 16, 1, 3),
    _CseStaticIpxRouterStatus_Type()
)
cseStaticIpxRouterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseStaticIpxRouterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseStaticIpxRouterStatus.setDescription("Used to manage creation and deletion of rows in this table. Once a row becomes active, values within that row cannot be modified except by deleting and creating the row.")


class _CseFlowOperEstablishedAgingTime_Type(Integer32):
    """Custom type cseFlowOperEstablishedAgingTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CseFlowOperEstablishedAgingTime_Type.__name__ = "Integer32"
_CseFlowOperEstablishedAgingTime_Object = MibScalar
cseFlowOperEstablishedAgingTime = _CseFlowOperEstablishedAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 17),
    _CseFlowOperEstablishedAgingTime_Type()
)
cseFlowOperEstablishedAgingTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowOperEstablishedAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowOperEstablishedAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowOperEstablishedAgingTime.setDescription("The operational aging time for IP established flows.")
_CseFlowOperFastAgingTime_Type = Unsigned32
_CseFlowOperFastAgingTime_Object = MibScalar
cseFlowOperFastAgingTime = _CseFlowOperFastAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 18),
    _CseFlowOperFastAgingTime_Type()
)
cseFlowOperFastAgingTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowOperFastAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowOperFastAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowOperFastAgingTime.setDescription("The operational fast aging time for the established flow entries, that have less number of packets than the value set in the cseFlowOperFastAgePktThreshold,switched within this time.")
_CseFlowOperFastAgePktThreshold_Type = Unsigned32
_CseFlowOperFastAgePktThreshold_Object = MibScalar
cseFlowOperFastAgePktThreshold = _CseFlowOperFastAgePktThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 19),
    _CseFlowOperFastAgePktThreshold_Type()
)
cseFlowOperFastAgePktThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowOperFastAgePktThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowOperFastAgePktThreshold.setUnits("packets")
if mibBuilder.loadTexts:
    cseFlowOperFastAgePktThreshold.setDescription("The operational packet threshold for the cseFlowOperFastAgingTime.")


class _CseFlowOperIPXAgingTime_Type(Integer32):
    """Custom type cseFlowOperIPXAgingTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CseFlowOperIPXAgingTime_Type.__name__ = "Integer32"
_CseFlowOperIPXAgingTime_Object = MibScalar
cseFlowOperIPXAgingTime = _CseFlowOperIPXAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 20),
    _CseFlowOperIPXAgingTime_Type()
)
cseFlowOperIPXAgingTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowOperIPXAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowOperIPXAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowOperIPXAgingTime.setDescription("The operational aging time for established IPX flows.")
_CseBridgedFlowStatsCtrlTable_Object = MibTable
cseBridgedFlowStatsCtrlTable = _CseBridgedFlowStatsCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 21)
)
if mibBuilder.loadTexts:
    cseBridgedFlowStatsCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cseBridgedFlowStatsCtrlTable.setDescription("A table controls the reporting of intra-vlan statistics for bridged flow per vlan. When a vlan is created in a device supporting this table, a corresponding entry of this table will be added.")
_CseBridgedFlowStatsCtrlEntry_Object = MibTableRow
cseBridgedFlowStatsCtrlEntry = _CseBridgedFlowStatsCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 21, 1)
)
cseBridgedFlowStatsCtrlEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseBridgedFlowVlan"),
)
if mibBuilder.loadTexts:
    cseBridgedFlowStatsCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseBridgedFlowStatsCtrlEntry.setDescription("A row instance contains the configuration to enable or disable the reporting of intra-vlan statistics for bridged flow per vlan.")
_CseBridgedFlowVlan_Type = VlanIndex
_CseBridgedFlowVlan_Object = MibTableColumn
cseBridgedFlowVlan = _CseBridgedFlowVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 21, 1, 1),
    _CseBridgedFlowVlan_Type()
)
cseBridgedFlowVlan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseBridgedFlowVlan.setStatus("current")
if mibBuilder.loadTexts:
    cseBridgedFlowVlan.setDescription("Indicates the Vlan number on which the reporting of intra-vlan bridged flow statistics is configured.")


class _CseFlowBridgedFlowStatsEnable_Type(TruthValue):
    """Custom type cseFlowBridgedFlowStatsEnable based on TruthValue"""
    defaultValue = 2


_CseFlowBridgedFlowStatsEnable_Type.__name__ = "TruthValue"
_CseFlowBridgedFlowStatsEnable_Object = MibTableColumn
cseFlowBridgedFlowStatsEnable = _CseFlowBridgedFlowStatsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 21, 1, 2),
    _CseFlowBridgedFlowStatsEnable_Type()
)
cseFlowBridgedFlowStatsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowBridgedFlowStatsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowBridgedFlowStatsEnable.setDescription("Indicates whether intra-vlan bridged flow statistics is enabled. If this object is set to 'true', intra-vlan bridged flow statistics is reported in cseFlowDataTable when a corresponding query is set up in cseFlowQueryTable. If this object is set to 'false', intra-vlan bridged flow statistics is not reported. The default is false.")


class _CseFlowIPFlowMask_Type(Integer32):
    """Custom type cseFlowIPFlowMask based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("dstOnly", 1),
          ("srcDst", 2),
          ("fullFlow", 3),
          ("srcOnly", 4),
          ("intDstSrc", 5),
          ("intFull", 6),
          ("null", 7),
          ("intDstOnly", 8),
          ("intSrcOnly", 9))
    )


_CseFlowIPFlowMask_Type.__name__ = "Integer32"
_CseFlowIPFlowMask_Object = MibScalar
cseFlowIPFlowMask = _CseFlowIPFlowMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 22),
    _CseFlowIPFlowMask_Type()
)
cseFlowIPFlowMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowIPFlowMask.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowIPFlowMask.setDescription("Indicates the flow mask for IP flows. If dstOnly(1) is used, it enables flows based on Layer 3 destination addresses only. If srcDst(2) is used, it enables flows based on both Layer 3 source and destination addresses only. If fullFlow(3) is used, it enables flows based on Layer 4 port numbers in addition to source and destination addresses. If srcOnly(4) is used, it enables flows based on Layer 3 source addresses only. If intDstSrc(5) is used, it enables flows based on source interface in addition to source and destination addresses. If intFull(6) is used, it enables flows based on source interface in addition to Layer 4 port numbers, source and destination addresses. If null(7) is used, no flow will be enabled. If intDstOnly(8) is used, it enables flows based on source interface in addition to the destination addresses. If intSrcOnly(9) is used, it enables flows based on source interface in addition to the source addresses.")


class _CseFlowIPXFlowMask_Type(Integer32):
    """Custom type cseFlowIPXFlowMask based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dstOnly", 1),
          ("srcDst", 2))
    )


_CseFlowIPXFlowMask_Type.__name__ = "Integer32"
_CseFlowIPXFlowMask_Object = MibScalar
cseFlowIPXFlowMask = _CseFlowIPXFlowMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 23),
    _CseFlowIPXFlowMask_Type()
)
cseFlowIPXFlowMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowIPXFlowMask.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowIPXFlowMask.setDescription("Indicates the flow mask for IPX flows. If dstOnly(1) is used, it enables flows based on Layer 3 destination addresses only. If srcDst(2) is used, it enables flows based on both Layer 3 source and destination addresses only.")
_CseFlowLongAgingTime_Type = Unsigned32
_CseFlowLongAgingTime_Object = MibScalar
cseFlowLongAgingTime = _CseFlowLongAgingTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 24),
    _CseFlowLongAgingTime_Type()
)
cseFlowLongAgingTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseFlowLongAgingTime.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowLongAgingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cseFlowLongAgingTime.setDescription("The administrative long aging time for the established flow entries. Setting to value of 0 turns off long aging.")
_CseFlowExcludeTable_Object = MibTable
cseFlowExcludeTable = _CseFlowExcludeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 25)
)
if mibBuilder.loadTexts:
    cseFlowExcludeTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowExcludeTable.setDescription("A table controls the flow creation based on protocol and port number. If a packet matches the protocol and port number specified in this table entries, a flow entry will not be established.")
_CseFlowExcludeEntry_Object = MibTableRow
cseFlowExcludeEntry = _CseFlowExcludeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 25, 1)
)
cseFlowExcludeEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseFlowExcludePort"),
)
if mibBuilder.loadTexts:
    cseFlowExcludeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowExcludeEntry.setDescription("A row instance contains the configuration to enable or disable the establishment of flow entry for matching traffic.")
_CseFlowExcludePort_Type = CiscoPort
_CseFlowExcludePort_Object = MibTableColumn
cseFlowExcludePort = _CseFlowExcludePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 25, 1, 1),
    _CseFlowExcludePort_Type()
)
cseFlowExcludePort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseFlowExcludePort.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowExcludePort.setDescription("Indicates the TCP or UDP port number that matching traffic will be excluded from flow establishment. The value of 0 is not allowed.")


class _CseFlowExcludeProtocol_Type(Integer32):
    """Custom type cseFlowExcludeProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("udp", 1),
          ("tcp", 2),
          ("both", 3))
    )


_CseFlowExcludeProtocol_Type.__name__ = "Integer32"
_CseFlowExcludeProtocol_Object = MibTableColumn
cseFlowExcludeProtocol = _CseFlowExcludeProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 25, 1, 2),
    _CseFlowExcludeProtocol_Type()
)
cseFlowExcludeProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowExcludeProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowExcludeProtocol.setDescription("Indicates the protocol that matching traffic will be excluded from flow establishment.")
_CseFlowExcludeStatus_Type = RowStatus
_CseFlowExcludeStatus_Object = MibTableColumn
cseFlowExcludeStatus = _CseFlowExcludeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 25, 1, 3),
    _CseFlowExcludeStatus_Type()
)
cseFlowExcludeStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseFlowExcludeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowExcludeStatus.setDescription("The status of this conceptual row. New rows are created using 'createAndGo' and deleted using 'destroy'. Once 'active' this object may be set to only 'destroy'. cseFlowExcludeProtocol may be modified at any time (even while the row is active).")
_CseFlowStatsTable_Object = MibTable
cseFlowStatsTable = _CseFlowStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 26)
)
if mibBuilder.loadTexts:
    cseFlowStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowStatsTable.setDescription("A table containing flow statistics information on each switching engine.")
_CseFlowStatsEntry_Object = MibTableRow
cseFlowStatsEntry = _CseFlowStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 26, 1)
)
cseFlowStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseFlowStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowStatsEntry.setDescription("A conceptual row of cseFlowStatsTable, containing flow statistics maintained by a switching engine entity (identified by entPhysicalIndex). Each switching engine managed by this MIB module has an entry in this table.")
_CseFlowTotalFlows_Type = Gauge32
_CseFlowTotalFlows_Object = MibTableColumn
cseFlowTotalFlows = _CseFlowTotalFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 26, 1, 1),
    _CseFlowTotalFlows_Type()
)
cseFlowTotalFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowTotalFlows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowTotalFlows.setDescription("Indicates the total number of flow entries installed in this switching engine.")
_CseFlowTotalIpv4Flows_Type = Gauge32
_CseFlowTotalIpv4Flows_Object = MibTableColumn
cseFlowTotalIpv4Flows = _CseFlowTotalIpv4Flows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 2, 26, 1, 2),
    _CseFlowTotalIpv4Flows_Type()
)
cseFlowTotalIpv4Flows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseFlowTotalIpv4Flows.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowTotalIpv4Flows.setDescription("Indicates the total number of IPv4 flow entries in this switching engine.")
_CseNetflowLS_ObjectIdentity = ObjectIdentity
cseNetflowLS = _CseNetflowLS_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3)
)
_CseNetflowLSExportStatus_Type = ControlStatus
_CseNetflowLSExportStatus_Object = MibScalar
cseNetflowLSExportStatus = _CseNetflowLSExportStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 1),
    _CseNetflowLSExportStatus_Type()
)
cseNetflowLSExportStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportStatus.setDescription("Status of the Netflow LAN Switching data export feature.")
_CseNetflowLSExportHost_Type = DisplayString
_CseNetflowLSExportHost_Object = MibScalar
cseNetflowLSExportHost = _CseNetflowLSExportHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 2),
    _CseNetflowLSExportHost_Type()
)
cseNetflowLSExportHost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportHost.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseNetflowLSExportHost.setDescription("Network(IP) address in dotted decimal format or the DNS hostname of the host to which Netflow LAN switching statistics are exported. This object is deprecated and replaced by cndeCollectorAddress in CISCO-NDE-MIB.")
_CseNetflowLSExportTransportNumber_Type = Unsigned32
_CseNetflowLSExportTransportNumber_Object = MibScalar
cseNetflowLSExportTransportNumber = _CseNetflowLSExportTransportNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 3),
    _CseNetflowLSExportTransportNumber_Type()
)
cseNetflowLSExportTransportNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportTransportNumber.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseNetflowLSExportTransportNumber.setDescription("The transport(UDP) port number to be used for the Netflow LAN switching statistics being exported. This object is deprecated and replaced by cndeCollectorPort in CISCO-NDE-MIB.")
_CseNetflowLSExportDataSource_Type = FlowAddressComponent
_CseNetflowLSExportDataSource_Object = MibScalar
cseNetflowLSExportDataSource = _CseNetflowLSExportDataSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 4),
    _CseNetflowLSExportDataSource_Type()
)
cseNetflowLSExportDataSource.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataSource.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataSource.setDescription("The source network address used as a filter for selecting the flows to which the netflow LAN switching data export feature is applied.")
_CseNetflowLSExportDataSourceMask_Type = FlowAddressComponent
_CseNetflowLSExportDataSourceMask_Object = MibScalar
cseNetflowLSExportDataSourceMask = _CseNetflowLSExportDataSourceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 5),
    _CseNetflowLSExportDataSourceMask_Type()
)
cseNetflowLSExportDataSourceMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataSourceMask.setDescription("The mask to be applied to the corresponding instance of cseNetflowExportDataSource.")
_CseNetflowLSExportDataDest_Type = FlowAddressComponent
_CseNetflowLSExportDataDest_Object = MibScalar
cseNetflowLSExportDataDest = _CseNetflowLSExportDataDest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 6),
    _CseNetflowLSExportDataDest_Type()
)
cseNetflowLSExportDataDest.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataDest.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataDest.setDescription("The destination network address used as a filter for selecting the flows to which the netflow LAN switching data export feature is applied.")
_CseNetflowLSExportDataDestMask_Type = FlowAddressComponent
_CseNetflowLSExportDataDestMask_Object = MibScalar
cseNetflowLSExportDataDestMask = _CseNetflowLSExportDataDestMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 7),
    _CseNetflowLSExportDataDestMask_Type()
)
cseNetflowLSExportDataDestMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataDestMask.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataDestMask.setDescription("The mask to be applied to its corresponding instance of cseNetflowExportDataDest.")


class _CseNetflowLSExportDataProtocol_Type(Integer32):
    """Custom type cseNetflowLSExportDataProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CseNetflowLSExportDataProtocol_Type.__name__ = "Integer32"
_CseNetflowLSExportDataProtocol_Object = MibScalar
cseNetflowLSExportDataProtocol = _CseNetflowLSExportDataProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 8),
    _CseNetflowLSExportDataProtocol_Type()
)
cseNetflowLSExportDataProtocol.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataProtocol.setReference("The protocol value is defined in the RFC 1700.")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataProtocol.setDescription("The protocol used as a filter for selecting the flows to which the netflow LAN switching data export feature is applied.")


class _CseNetflowLSExportDataFilterSelection_Type(Integer32):
    """Custom type cseNetflowLSExportDataFilterSelection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("included", 1),
          ("excluded", 2))
    )


_CseNetflowLSExportDataFilterSelection_Type.__name__ = "Integer32"
_CseNetflowLSExportDataFilterSelection_Object = MibScalar
cseNetflowLSExportDataFilterSelection = _CseNetflowLSExportDataFilterSelection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 9),
    _CseNetflowLSExportDataFilterSelection_Type()
)
cseNetflowLSExportDataFilterSelection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataFilterSelection.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportDataFilterSelection.setDescription("The filter set can be chosen either included(1) or excluded(2) mutually exclusive. If this object is set to included(1) - exports the flows that match cseNetflowLSExportDataSource, cseNetflowLSExportDataSourceMask, cseNetflowLSExportDataDest, cseNetflowLSExportDataDestMask and cseNetflowLSExportDataProtocol. excluded(2) - exports the flows that don't match cseNetflowLSExportDataSource, cseNetflowLSExportDataSourceMask, cseNetflowLSExportDataDest, cseNetflowLSExportDataDestMask and cseNetflowLSExportDataProtocol.")


class _CseNetflowLSExportNDEVersionNumber_Type(Integer32):
    """Custom type cseNetflowLSExportNDEVersionNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CseNetflowLSExportNDEVersionNumber_Type.__name__ = "Integer32"
_CseNetflowLSExportNDEVersionNumber_Object = MibScalar
cseNetflowLSExportNDEVersionNumber = _CseNetflowLSExportNDEVersionNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 10),
    _CseNetflowLSExportNDEVersionNumber_Type()
)
cseNetflowLSExportNDEVersionNumber.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowLSExportNDEVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSExportNDEVersionNumber.setDescription("The netflow data export version number which is supported by the device. The typical value of this object can be 1, 7 or 8.")


class _CseNetflowLSFilterSupport_Type(Integer32):
    """Custom type cseNetflowLSFilterSupport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("single", 1),
          ("multiple", 2))
    )


_CseNetflowLSFilterSupport_Type.__name__ = "Integer32"
_CseNetflowLSFilterSupport_Object = MibScalar
cseNetflowLSFilterSupport = _CseNetflowLSFilterSupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 11),
    _CseNetflowLSFilterSupport_Type()
)
cseNetflowLSFilterSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseNetflowLSFilterSupport.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterSupport.setDescription("Indicates whether this device supports single filter or multiple filters. single - use objects in cseNDESingleFilterGroupRev1 to configure NDE filtering paramaters. multiple - use objects in cseNDEMultipleFiltersGroup to configure NDE filtering paramaters.")
_CseNetflowLSFilterTable_Object = MibTable
cseNetflowLSFilterTable = _CseNetflowLSFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12)
)
if mibBuilder.loadTexts:
    cseNetflowLSFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterTable.setDescription("A Table containing Netflow Data Export filtering configuration.")
_CseNetflowLSFilterEntry_Object = MibTableRow
cseNetflowLSFilterEntry = _CseNetflowLSFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1)
)
cseNetflowLSFilterEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterIndex"),
)
if mibBuilder.loadTexts:
    cseNetflowLSFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterEntry.setDescription("A conceptutal row in the cseNetflowLSFilterTable, representing a NDE filter configuration.")
_CseNetflowLSFilterIndex_Type = Unsigned32
_CseNetflowLSFilterIndex_Object = MibTableColumn
cseNetflowLSFilterIndex = _CseNetflowLSFilterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 1),
    _CseNetflowLSFilterIndex_Type()
)
cseNetflowLSFilterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseNetflowLSFilterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterIndex.setDescription("An arbitrary integer which uniquely identifies the filter")


class _CseNetflowLSFilterDataSource_Type(FlowAddressComponent):
    """Custom type cseNetflowLSFilterDataSource based on FlowAddressComponent"""
    defaultHexValue = "000000000000"


_CseNetflowLSFilterDataSource_Type.__name__ = "FlowAddressComponent"
_CseNetflowLSFilterDataSource_Object = MibTableColumn
cseNetflowLSFilterDataSource = _CseNetflowLSFilterDataSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 2),
    _CseNetflowLSFilterDataSource_Type()
)
cseNetflowLSFilterDataSource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataSource.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataSource.setDescription("The source network address used as a filter for selecting the flows to which the netflow LAN switching data export feature is applied. If cseNetflowLSNDEFilterDataSource contains all zeros, then the cseNetflowLSNDEFilterDataSource object will not be included in the filtering criterion.")


class _CseNetflowLSFilterDataSourceMask_Type(FlowAddressComponent):
    """Custom type cseNetflowLSFilterDataSourceMask based on FlowAddressComponent"""
    defaultHexValue = "000000000000"


_CseNetflowLSFilterDataSourceMask_Type.__name__ = "FlowAddressComponent"
_CseNetflowLSFilterDataSourceMask_Object = MibTableColumn
cseNetflowLSFilterDataSourceMask = _CseNetflowLSFilterDataSourceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 3),
    _CseNetflowLSFilterDataSourceMask_Type()
)
cseNetflowLSFilterDataSourceMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataSourceMask.setDescription("The mask to be applied to the corresponding instance of cseNetflowExportDataSource. If cseNetflowLSFilterDataSourceMask contains all zeros, then the cseNetflowLSFilterDataSourceMask object will not be included in the filtering criterion.")


class _CseNetflowLSFilterDataDest_Type(FlowAddressComponent):
    """Custom type cseNetflowLSFilterDataDest based on FlowAddressComponent"""
    defaultHexValue = "000000000000"


_CseNetflowLSFilterDataDest_Type.__name__ = "FlowAddressComponent"
_CseNetflowLSFilterDataDest_Object = MibTableColumn
cseNetflowLSFilterDataDest = _CseNetflowLSFilterDataDest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 4),
    _CseNetflowLSFilterDataDest_Type()
)
cseNetflowLSFilterDataDest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataDest.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataDest.setDescription("The destination network address used as a filter for selecting the flows to which the netflow LAN switching data export feature is applied. If cseNetflowLSFilterDataDest contains all zeros, then the cseNetflowLSFilterDataDest object will not be included in the filtering criterion.")


class _CseNetflowLSFilterDataDestMask_Type(FlowAddressComponent):
    """Custom type cseNetflowLSFilterDataDestMask based on FlowAddressComponent"""
    defaultHexValue = "000000000000"


_CseNetflowLSFilterDataDestMask_Type.__name__ = "FlowAddressComponent"
_CseNetflowLSFilterDataDestMask_Object = MibTableColumn
cseNetflowLSFilterDataDestMask = _CseNetflowLSFilterDataDestMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 5),
    _CseNetflowLSFilterDataDestMask_Type()
)
cseNetflowLSFilterDataDestMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataDestMask.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataDestMask.setDescription("The mask to be applied to its corresponding instance of cseNetflowExportDataDest. If cseNetflowLSFilterDataDestMask contains all zeros, then the cseNetflowLSFilterDataDestMask object will not be included in the filtering criterion.")


class _CseNetflowLSFilterDataProtocol_Type(Integer32):
    """Custom type cseNetflowLSFilterDataProtocol based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CseNetflowLSFilterDataProtocol_Type.__name__ = "Integer32"
_CseNetflowLSFilterDataProtocol_Object = MibTableColumn
cseNetflowLSFilterDataProtocol = _CseNetflowLSFilterDataProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 6),
    _CseNetflowLSFilterDataProtocol_Type()
)
cseNetflowLSFilterDataProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterDataProtocol.setDescription("The protocol used as a filter for selecting the flows to which the netflow LAN switching data export feature is applied. The default value is set to 0, to specify that no value has been set. If cseNetflowLSFilterDataProtocol is set to 0, then the cseNetflowLSFilterDataProtocol object will not be included in the filtering criterion.")


class _CseNetflowLSFilterSelection_Type(Integer32):
    """Custom type cseNetflowLSFilterSelection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("included", 1),
          ("excluded", 2))
    )


_CseNetflowLSFilterSelection_Type.__name__ = "Integer32"
_CseNetflowLSFilterSelection_Object = MibTableColumn
cseNetflowLSFilterSelection = _CseNetflowLSFilterSelection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 7),
    _CseNetflowLSFilterSelection_Type()
)
cseNetflowLSFilterSelection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterSelection.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterSelection.setDescription("The filter set can be chosen either included(1) or excluded(2). If this object is set to included(1) - exports the flows that match cseNetflowLSFilterDataSource, cseNetflowLSFilterDataSourceMask, cseNetflowLSFilterDataDest, cseNetflowLSFilterDataDestMask and cseNetflowLSFilterDataProtocol. excluded(2) - exports the flows that don't match cseNetflowLSFilterDataSource, cseNetflowLSFilterDataSourceMask, cseNetflowLSFilterDataDest, cseNetflowLSFilterDataDestMask and cseNetflowLSFilterDataProtocol.")
_CseNetflowLSFilterStatus_Type = RowStatus
_CseNetflowLSFilterStatus_Object = MibTableColumn
cseNetflowLSFilterStatus = _CseNetflowLSFilterStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 12, 1, 8),
    _CseNetflowLSFilterStatus_Type()
)
cseNetflowLSFilterStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseNetflowLSFilterStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowLSFilterStatus.setDescription("The status object used to manage the rows in this table. Once a row becomes active, values within that row cannot be modified except by deleting and creating the row.")


class _CseNetFlowIfIndexEnable_Type(Bits):
    """Custom type cseNetFlowIfIndexEnable based on Bits"""
    namedValues = NamedValues(
        *(("destIfIndex", 0),
          ("srcIfIndex", 1))
    )

_CseNetFlowIfIndexEnable_Type.__name__ = "Bits"
_CseNetFlowIfIndexEnable_Object = MibScalar
cseNetFlowIfIndexEnable = _CseNetFlowIfIndexEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 13),
    _CseNetFlowIfIndexEnable_Type()
)
cseNetFlowIfIndexEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetFlowIfIndexEnable.setStatus("current")
if mibBuilder.loadTexts:
    cseNetFlowIfIndexEnable.setDescription("Indicates whether ifIndex reporting in NDE (Netflow Data Export) is enabled. if bit destIfIndex(0) is on, destination ifIndex reporting in NDE is enabled. if bit srcIfIndex(1) is on, source ifIndex reporting in NDE is enabled.")


class _CseNetflowASInfoExportCtrl_Type(Integer32):
    """Custom type cseNetflowASInfoExportCtrl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("originate", 2),
          ("peer", 3))
    )


_CseNetflowASInfoExportCtrl_Type.__name__ = "Integer32"
_CseNetflowASInfoExportCtrl_Object = MibScalar
cseNetflowASInfoExportCtrl = _CseNetflowASInfoExportCtrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 14),
    _CseNetflowASInfoExportCtrl_Type()
)
cseNetflowASInfoExportCtrl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowASInfoExportCtrl.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowASInfoExportCtrl.setDescription("Indicates whether export of Autonomous System(AS) number information, in the NDE records, is enabled. disable - Disables the export of AS number information. originate - Enables the export of origination AS numbers of source and destination IP addresses. peer - Enables the export of peer AS numbers of source and destination IP addresses.")
_CseNetflowPerVlanIfGlobalEnable_Type = TruthValue
_CseNetflowPerVlanIfGlobalEnable_Object = MibScalar
cseNetflowPerVlanIfGlobalEnable = _CseNetflowPerVlanIfGlobalEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 15),
    _CseNetflowPerVlanIfGlobalEnable_Type()
)
cseNetflowPerVlanIfGlobalEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfGlobalEnable.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfGlobalEnable.setDescription("Indicates whether 'creation of Netflow entries per VLAN interface' feature is enabled at the device level. If this object is set to 'false', netflow entries will be created for all VLANs. If this object is set to 'true', creation of netflow entries can be controlled by cseNetflowPerVlanIfCtrlTable.")
_CseNetflowPerVlanIfCtrlTable_Object = MibTable
cseNetflowPerVlanIfCtrlTable = _CseNetflowPerVlanIfCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 16)
)
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfCtrlTable.setDescription("A table to control netflow entry creation for each VLAN. When a VLAN is created, a corresponding entry is added to this table.")
_CseNetflowPerVlanIfCtrlEntry_Object = MibTableRow
cseNetflowPerVlanIfCtrlEntry = _CseNetflowPerVlanIfCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 16, 1)
)
cseNetflowPerVlanIfCtrlEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseNetflowPerVlanIfCtrlVlan"),
)
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfCtrlEntry.setDescription("An entry containing the configuration to enable or disable netflow entry creation for each VLAN.")
_CseNetflowPerVlanIfCtrlVlan_Type = VlanIndex
_CseNetflowPerVlanIfCtrlVlan_Object = MibTableColumn
cseNetflowPerVlanIfCtrlVlan = _CseNetflowPerVlanIfCtrlVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 16, 1, 1),
    _CseNetflowPerVlanIfCtrlVlan_Type()
)
cseNetflowPerVlanIfCtrlVlan.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfCtrlVlan.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfCtrlVlan.setDescription("Indicates the VLAN number on which creation of netflow entries is configured.")
_CseNetflowPerVlanIfEnable_Type = TruthValue
_CseNetflowPerVlanIfEnable_Object = MibTableColumn
cseNetflowPerVlanIfEnable = _CseNetflowPerVlanIfEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 3, 16, 1, 2),
    _CseNetflowPerVlanIfEnable_Type()
)
cseNetflowPerVlanIfEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfEnable.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfEnable.setDescription("Specifies whether creation of netflow entries is enabled on this VLAN. If this object is set to 'true', the system will create netflow entries for this VLAN. If this object is set to 'false', the system will not create any netflow entries for this VLAN. When the value of cseNetflowPerVlanIfGlobalEnable is 'false', this object will not take effect.")
_CseL3Objects_ObjectIdentity = ObjectIdentity
cseL3Objects = _CseL3Objects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4)
)
_CseL3StatsTable_Object = MibTable
cseL3StatsTable = _CseL3StatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cseL3StatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cseL3StatsTable.setDescription("A table containing L3 statistics information on each switching engine.")
_CseL3StatsEntry_Object = MibTableRow
cseL3StatsEntry = _CseL3StatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1)
)
cseL3StatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseL3StatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseL3StatsEntry.setDescription("A conceptual row of cseL3StatsTable, containing L3 statistics maintained by a switching engine entity (identified by entPhysicalIndex). Each switching engine managed by this MIB module has an entry in this table.")
_CseL3SwitchedTotalPkts_Type = Counter32
_CseL3SwitchedTotalPkts_Object = MibTableColumn
cseL3SwitchedTotalPkts = _CseL3SwitchedTotalPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 1),
    _CseL3SwitchedTotalPkts_Type()
)
cseL3SwitchedTotalPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3SwitchedTotalPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL3SwitchedTotalPkts.setDescription("Total number of packets switched at Layer 3 by this switching engine.")
_CseL3SwitchedTotalOctets_Type = Counter64
_CseL3SwitchedTotalOctets_Object = MibTableColumn
cseL3SwitchedTotalOctets = _CseL3SwitchedTotalOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 2),
    _CseL3SwitchedTotalOctets_Type()
)
cseL3SwitchedTotalOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3SwitchedTotalOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseL3SwitchedTotalOctets.setDescription("Number of octets in the total packets switched at Layer 3 by this switching engine.")
_CseL3CandidateFlowHits_Type = Counter32
_CseL3CandidateFlowHits_Object = MibTableColumn
cseL3CandidateFlowHits = _CseL3CandidateFlowHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 3),
    _CseL3CandidateFlowHits_Type()
)
cseL3CandidateFlowHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3CandidateFlowHits.setStatus("current")
if mibBuilder.loadTexts:
    cseL3CandidateFlowHits.setDescription("Number of L3 Cache hits for the candidate flow entries in this switching engine.")
_CseL3EstablishedFlowHits_Type = Counter32
_CseL3EstablishedFlowHits_Object = MibTableColumn
cseL3EstablishedFlowHits = _CseL3EstablishedFlowHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 4),
    _CseL3EstablishedFlowHits_Type()
)
cseL3EstablishedFlowHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3EstablishedFlowHits.setStatus("current")
if mibBuilder.loadTexts:
    cseL3EstablishedFlowHits.setDescription("Number of L3 Cache hits for established flow entries in this switching engine.")
_CseL3ActiveFlows_Type = Gauge32
_CseL3ActiveFlows_Object = MibTableColumn
cseL3ActiveFlows = _CseL3ActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 5),
    _CseL3ActiveFlows_Type()
)
cseL3ActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3ActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    cseL3ActiveFlows.setDescription("Number of active flows in the Layer 3 flow table of this switching engine.")
_CseL3FlowLearnFailures_Type = Counter32
_CseL3FlowLearnFailures_Object = MibTableColumn
cseL3FlowLearnFailures = _CseL3FlowLearnFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 6),
    _CseL3FlowLearnFailures_Type()
)
cseL3FlowLearnFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3FlowLearnFailures.setStatus("current")
if mibBuilder.loadTexts:
    cseL3FlowLearnFailures.setDescription("Number of flows that failed to be learned because the Layer 3 flow table in this switching engine was full.")
_CseL3IntFlowInvalids_Type = Counter32
_CseL3IntFlowInvalids_Object = MibTableColumn
cseL3IntFlowInvalids = _CseL3IntFlowInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 7),
    _CseL3IntFlowInvalids_Type()
)
cseL3IntFlowInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3IntFlowInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cseL3IntFlowInvalids.setDescription("Number of flow invalidation events received by this switching engine from the internal router(s).")
_CseL3ExtFlowInvalids_Type = Counter32
_CseL3ExtFlowInvalids_Object = MibTableColumn
cseL3ExtFlowInvalids = _CseL3ExtFlowInvalids_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 8),
    _CseL3ExtFlowInvalids_Type()
)
cseL3ExtFlowInvalids.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3ExtFlowInvalids.setStatus("current")
if mibBuilder.loadTexts:
    cseL3ExtFlowInvalids.setDescription("Number of flow invalidation events received by this switching engine from external routers.")
_CseL3SwitchedPktsPerSec_Type = Counter32
_CseL3SwitchedPktsPerSec_Object = MibTableColumn
cseL3SwitchedPktsPerSec = _CseL3SwitchedPktsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 1, 1, 9),
    _CseL3SwitchedPktsPerSec_Type()
)
cseL3SwitchedPktsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3SwitchedPktsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cseL3SwitchedPktsPerSec.setDescription("Number of packets switched per second at Layer 3 by this switching engine.")
_CseL3VlanStatsTable_Object = MibTable
cseL3VlanStatsTable = _CseL3VlanStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cseL3VlanStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanStatsTable.setDescription("A table containing per-VLAN, Layer 3 statistics information per switching engine.")
_CseL3VlanStatsEntry_Object = MibTableRow
cseL3VlanStatsEntry = _CseL3VlanStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1)
)
cseL3VlanStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseL3VlanIndex"),
)
if mibBuilder.loadTexts:
    cseL3VlanStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanStatsEntry.setDescription("A conceptual row of cseL3VlanStatsTable, containing per-VLAN Layer 3 statistics maintained by a switching engine (identified by entPhysicalIndex). An entry exists for each known VLAN for each switching engine.")
_CseL3VlanIndex_Type = VlanIndex
_CseL3VlanIndex_Object = MibTableColumn
cseL3VlanIndex = _CseL3VlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 1),
    _CseL3VlanIndex_Type()
)
cseL3VlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseL3VlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanIndex.setDescription("Vlan number for which the statistics are maintained by this entry.")
_CseL3VlanInPkts_Type = Counter64
_CseL3VlanInPkts_Object = MibTableColumn
cseL3VlanInPkts = _CseL3VlanInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 2),
    _CseL3VlanInPkts_Type()
)
cseL3VlanInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanInPkts.setDescription("Number of packets Layer 3 forwarded from this Vlan to some other VLAN by this switching engine.")
_CseL3VlanInOctets_Type = Counter64
_CseL3VlanInOctets_Object = MibTableColumn
cseL3VlanInOctets = _CseL3VlanInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 3),
    _CseL3VlanInOctets_Type()
)
cseL3VlanInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanInOctets.setDescription("Number of octets in packets Layer-3 forwarded from this Vlan to some other VLAN by this switching engine.")
_CseL3VlanOutPkts_Type = Counter64
_CseL3VlanOutPkts_Object = MibTableColumn
cseL3VlanOutPkts = _CseL3VlanOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 4),
    _CseL3VlanOutPkts_Type()
)
cseL3VlanOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanOutPkts.setDescription("Number of packets Layer-3 forwarded to this Vlan by this switching engine.")
_CseL3VlanOutOctets_Type = Counter64
_CseL3VlanOutOctets_Object = MibTableColumn
cseL3VlanOutOctets = _CseL3VlanOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 5),
    _CseL3VlanOutOctets_Type()
)
cseL3VlanOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanOutOctets.setDescription("Number of octets in packets Layer-3 forwarded to this Vlan by this switching engine.")
_CseL3VlanInUnicastPkts_Type = Counter64
_CseL3VlanInUnicastPkts_Object = MibTableColumn
cseL3VlanInUnicastPkts = _CseL3VlanInUnicastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 6),
    _CseL3VlanInUnicastPkts_Type()
)
cseL3VlanInUnicastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanInUnicastPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanInUnicastPkts.setDescription("Number of unicast packets Layer 3 forwarded from this Vlan to some other VLAN by this switching engine.")
_CseL3VlanInUnicastOctets_Type = Counter64
_CseL3VlanInUnicastOctets_Object = MibTableColumn
cseL3VlanInUnicastOctets = _CseL3VlanInUnicastOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 7),
    _CseL3VlanInUnicastOctets_Type()
)
cseL3VlanInUnicastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanInUnicastOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanInUnicastOctets.setDescription("Number of octets in unicast packets Layer-3 forwarded from this Vlan to some other VLAN by this switching engine.")
_CseL3VlanOutUnicastPkts_Type = Counter64
_CseL3VlanOutUnicastPkts_Object = MibTableColumn
cseL3VlanOutUnicastPkts = _CseL3VlanOutUnicastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 8),
    _CseL3VlanOutUnicastPkts_Type()
)
cseL3VlanOutUnicastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanOutUnicastPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanOutUnicastPkts.setDescription("Number of unicast packets Layer 3 forwarded to this Vlan by this switching engine.")
_CseL3VlanOutUnicastOctets_Type = Counter64
_CseL3VlanOutUnicastOctets_Object = MibTableColumn
cseL3VlanOutUnicastOctets = _CseL3VlanOutUnicastOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 2, 1, 9),
    _CseL3VlanOutUnicastOctets_Type()
)
cseL3VlanOutUnicastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3VlanOutUnicastOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseL3VlanOutUnicastOctets.setDescription("Number of octets in unicast packets Layer-3 forwarded to this Vlan by this switching engine.")
_CseStatsFlowTable_Object = MibTable
cseStatsFlowTable = _CseStatsFlowTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cseStatsFlowTable.setStatus("current")
if mibBuilder.loadTexts:
    cseStatsFlowTable.setDescription("A table of flow statistics per switch engine that is not covered in cseL3StatsTable.")
_CseStatsFlowEntry_Object = MibTableRow
cseStatsFlowEntry = _CseStatsFlowEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    cseStatsFlowEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseStatsFlowEntry.setDescription("A conceptual row about slot based L3 flow statistics.")
_CseStatsFlowAged_Type = Counter32
_CseStatsFlowAged_Object = MibTableColumn
cseStatsFlowAged = _CseStatsFlowAged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 3, 1, 1),
    _CseStatsFlowAged_Type()
)
cseStatsFlowAged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseStatsFlowAged.setStatus("current")
if mibBuilder.loadTexts:
    cseStatsFlowAged.setDescription("Total number of layer 3 flows aged out by hardware. Management applications can control flow aging by setting the value of cseFlowEstablishedAgingTime object.")
_CseStatsFlowPurged_Type = Counter32
_CseStatsFlowPurged_Object = MibTableColumn
cseStatsFlowPurged = _CseStatsFlowPurged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 3, 1, 2),
    _CseStatsFlowPurged_Type()
)
cseStatsFlowPurged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseStatsFlowPurged.setStatus("current")
if mibBuilder.loadTexts:
    cseStatsFlowPurged.setDescription("Total number of layer 3 flows purged by software; it may happen because a router invalidates certain flows, or a router for which flows are being switched has been excluded from cseRouterTable, or access-list has changed, or certain features have been enabled that would purge certain flows (TCP interception, Web cache are examples of such features).")
_CseStatsFlowParityFail_Type = Counter32
_CseStatsFlowParityFail_Object = MibTableColumn
cseStatsFlowParityFail = _CseStatsFlowParityFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 3, 1, 3),
    _CseStatsFlowParityFail_Type()
)
cseStatsFlowParityFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseStatsFlowParityFail.setStatus("current")
if mibBuilder.loadTexts:
    cseStatsFlowParityFail.setDescription("Total number of memory parity errors on accessing flows in the cache pools. It may be due to the internal RAM reading error, not necessarily the corrupted flow data.")
_CseCacheUtilTable_Object = MibTable
cseCacheUtilTable = _CseCacheUtilTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 4)
)
if mibBuilder.loadTexts:
    cseCacheUtilTable.setStatus("current")
if mibBuilder.loadTexts:
    cseCacheUtilTable.setDescription("A table of utilization levels in percentage of cache capacity per switch engine. Each row instance is the current flow utilization information in the cache pool of the corresponding switching engine.")
_CseCacheUtilEntry_Object = MibTableRow
cseCacheUtilEntry = _CseCacheUtilEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 4, 1)
)
cseCacheUtilEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseCacheUtilEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseCacheUtilEntry.setDescription("A row instance represents layer 3 flow utilization of a particular cache pool on a switching engine.")


class _CseCacheUtilization_Type(Gauge32):
    """Custom type cseCacheUtilization based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CseCacheUtilization_Type.__name__ = "Gauge32"
_CseCacheUtilization_Object = MibTableColumn
cseCacheUtilization = _CseCacheUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 4, 1, 1),
    _CseCacheUtilization_Type()
)
cseCacheUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCacheUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cseCacheUtilization.setDescription("Flow utilization level in percentage in this switching engine. It includes the flow entries for both unicast and multicast. The lighter the utilization level, the less risk of dropping flows, i.e. the higher success-rate of flow insertion.")
_CseCacheEntriesCreated_Type = Unsigned32
_CseCacheEntriesCreated_Object = MibTableColumn
cseCacheEntriesCreated = _CseCacheEntriesCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 4, 1, 2),
    _CseCacheEntriesCreated_Type()
)
cseCacheEntriesCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCacheEntriesCreated.setStatus("current")
if mibBuilder.loadTexts:
    cseCacheEntriesCreated.setDescription("This object indicates the total number of flow entries successfully created in this switching engine.")
_CseCacheEntriesFailed_Type = Unsigned32
_CseCacheEntriesFailed_Object = MibTableColumn
cseCacheEntriesFailed = _CseCacheEntriesFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 4, 1, 3),
    _CseCacheEntriesFailed_Type()
)
cseCacheEntriesFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCacheEntriesFailed.setStatus("current")
if mibBuilder.loadTexts:
    cseCacheEntriesFailed.setDescription("This object indicates the number of flow entries which were failed to be created in this switching engine.")
_CseErrorStatsTable_Object = MibTable
cseErrorStatsTable = _CseErrorStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5)
)
if mibBuilder.loadTexts:
    cseErrorStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cseErrorStatsTable.setDescription("A table of IP and IPX error counters per switch engine.")
_CseErrorStatsEntry_Object = MibTableRow
cseErrorStatsEntry = _CseErrorStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5, 1)
)
cseErrorStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseErrorStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseErrorStatsEntry.setDescription("A row instance represents layer-3 IP and IPX error counters on a switching engine.")
_CseIpPlenErrors_Type = Counter64
_CseIpPlenErrors_Object = MibTableColumn
cseIpPlenErrors = _CseIpPlenErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5, 1, 1),
    _CseIpPlenErrors_Type()
)
cseIpPlenErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseIpPlenErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseIpPlenErrors.setDescription("Indicates the number of IP length against physical length errors.")
_CseIpTooShortErrors_Type = Counter64
_CseIpTooShortErrors_Object = MibTableColumn
cseIpTooShortErrors = _CseIpTooShortErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5, 1, 2),
    _CseIpTooShortErrors_Type()
)
cseIpTooShortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseIpTooShortErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseIpTooShortErrors.setDescription("Indicates the number of IP length too short errors.")
_CseIpCheckSumErrors_Type = Counter64
_CseIpCheckSumErrors_Object = MibTableColumn
cseIpCheckSumErrors = _CseIpCheckSumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5, 1, 3),
    _CseIpCheckSumErrors_Type()
)
cseIpCheckSumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseIpCheckSumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseIpCheckSumErrors.setDescription("Indicates the number of IP checksum errors.")
_CseIpxPlenErrors_Type = Counter64
_CseIpxPlenErrors_Object = MibTableColumn
cseIpxPlenErrors = _CseIpxPlenErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5, 1, 4),
    _CseIpxPlenErrors_Type()
)
cseIpxPlenErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseIpxPlenErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseIpxPlenErrors.setDescription("Indicates the number of IPX length against physical length errors.")
_CseIpxTooShortErrors_Type = Counter64
_CseIpxTooShortErrors_Object = MibTableColumn
cseIpxTooShortErrors = _CseIpxTooShortErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 5, 1, 5),
    _CseIpxTooShortErrors_Type()
)
cseIpxTooShortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseIpxTooShortErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseIpxTooShortErrors.setDescription("Indicates the number of IPX length too short errors.")
_CseErrorStatsLCTable_Object = MibTable
cseErrorStatsLCTable = _CseErrorStatsLCTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6)
)
if mibBuilder.loadTexts:
    cseErrorStatsLCTable.setStatus("current")
if mibBuilder.loadTexts:
    cseErrorStatsLCTable.setDescription("A table of IP and IPX error counters per switch engine.")
_CseErrorStatsLCEntry_Object = MibTableRow
cseErrorStatsLCEntry = _CseErrorStatsLCEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6, 1)
)
cseErrorStatsLCEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cseErrorStatsLCEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseErrorStatsLCEntry.setDescription("A row instance represents layer-3 IP and IPX error counters on a switching engine.")
_CseLCIpPlenErrors_Type = Counter32
_CseLCIpPlenErrors_Object = MibTableColumn
cseLCIpPlenErrors = _CseLCIpPlenErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6, 1, 1),
    _CseLCIpPlenErrors_Type()
)
cseLCIpPlenErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseLCIpPlenErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseLCIpPlenErrors.setDescription("Indicates the number of IP length against physical length errors.")
_CseLCIpTooShortErrors_Type = Counter32
_CseLCIpTooShortErrors_Object = MibTableColumn
cseLCIpTooShortErrors = _CseLCIpTooShortErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6, 1, 2),
    _CseLCIpTooShortErrors_Type()
)
cseLCIpTooShortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseLCIpTooShortErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseLCIpTooShortErrors.setDescription("Indicates the number of IP length too short errors.")
_CseLCIpCheckSumErrors_Type = Counter32
_CseLCIpCheckSumErrors_Object = MibTableColumn
cseLCIpCheckSumErrors = _CseLCIpCheckSumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6, 1, 3),
    _CseLCIpCheckSumErrors_Type()
)
cseLCIpCheckSumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseLCIpCheckSumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseLCIpCheckSumErrors.setDescription("Indicates the number of IP checksum errors.")
_CseLCIpxPlenErrors_Type = Counter32
_CseLCIpxPlenErrors_Object = MibTableColumn
cseLCIpxPlenErrors = _CseLCIpxPlenErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6, 1, 4),
    _CseLCIpxPlenErrors_Type()
)
cseLCIpxPlenErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseLCIpxPlenErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseLCIpxPlenErrors.setDescription("Indicates the number of IPX length against physical length errors.")
_CseLCIpxTooShortErrors_Type = Counter32
_CseLCIpxTooShortErrors_Object = MibTableColumn
cseLCIpxTooShortErrors = _CseLCIpxTooShortErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 6, 1, 5),
    _CseLCIpxTooShortErrors_Type()
)
cseLCIpxTooShortErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseLCIpxTooShortErrors.setStatus("current")
if mibBuilder.loadTexts:
    cseLCIpxTooShortErrors.setDescription("Indicates the number of IPX length too short errors.")
_CseL3SwitchedAggrPktsPerSec_Type = Counter32
_CseL3SwitchedAggrPktsPerSec_Object = MibScalar
cseL3SwitchedAggrPktsPerSec = _CseL3SwitchedAggrPktsPerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 4, 7),
    _CseL3SwitchedAggrPktsPerSec_Type()
)
cseL3SwitchedAggrPktsPerSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseL3SwitchedAggrPktsPerSec.setStatus("current")
if mibBuilder.loadTexts:
    cseL3SwitchedAggrPktsPerSec.setDescription("Number of packets switched per second at Layer 3 by the entire system.")
_CseProtocolFilter_ObjectIdentity = ObjectIdentity
cseProtocolFilter = _CseProtocolFilter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5)
)
_CseProtocolFilterEnable_Type = TruthValue
_CseProtocolFilterEnable_Object = MibScalar
cseProtocolFilterEnable = _CseProtocolFilterEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5, 1),
    _CseProtocolFilterEnable_Type()
)
cseProtocolFilterEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseProtocolFilterEnable.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterEnable.setDescription("Indicates if protocol filtering is enabled in the device.")
_CseProtocolFilterPortTable_Object = MibTable
cseProtocolFilterPortTable = _CseProtocolFilterPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cseProtocolFilterPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterPortTable.setDescription("A table containing the protocol filtering configuration and status information on ports.")
_CseProtocolFilterPortEntry_Object = MibTableRow
cseProtocolFilterPortEntry = _CseProtocolFilterPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5, 2, 1)
)
cseProtocolFilterPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterPortProtocol"),
)
if mibBuilder.loadTexts:
    cseProtocolFilterPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterPortEntry.setDescription("A conceptual row in the cseProtocolFilterPortTable, representing a Protocol filter configuration status information for a particular port (identified by ifIndex) and protocol type.")


class _CseProtocolFilterPortProtocol_Type(Integer32):
    """Custom type cseProtocolFilterPortProtocol based on Integer32"""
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
          ("ipx", 2),
          ("grpProtocols", 3))
    )


_CseProtocolFilterPortProtocol_Type.__name__ = "Integer32"
_CseProtocolFilterPortProtocol_Object = MibTableColumn
cseProtocolFilterPortProtocol = _CseProtocolFilterPortProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5, 2, 1, 1),
    _CseProtocolFilterPortProtocol_Type()
)
cseProtocolFilterPortProtocol.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseProtocolFilterPortProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterPortProtocol.setDescription("The protocol (group) to filter, used here as the secondary index.")


class _CseProtocolFilterPortAdminStatus_Type(Integer32):
    """Custom type cseProtocolFilterPortAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("auto", 3))
    )


_CseProtocolFilterPortAdminStatus_Type.__name__ = "Integer32"
_CseProtocolFilterPortAdminStatus_Object = MibTableColumn
cseProtocolFilterPortAdminStatus = _CseProtocolFilterPortAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5, 2, 1, 2),
    _CseProtocolFilterPortAdminStatus_Type()
)
cseProtocolFilterPortAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseProtocolFilterPortAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterPortAdminStatus.setDescription("An indication of the administrative status of the protocol filtering on this interface. - on(1) indicates that the interface will send and receive the traffic for protocol specified in cseProtocolFilterPortProtocol. - off(2) indicates that the interface will not receive traffic for this protocol, or if this feature is not supported. - auto(3) indicates that the corresponding cseProtocolFilterPortOperStatus will transit to 'on' after receiving one packet of this protocol type.")


class _CseProtocolFilterPortOperStatus_Type(Integer32):
    """Custom type cseProtocolFilterPortOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("notSupported", 3))
    )


_CseProtocolFilterPortOperStatus_Type.__name__ = "Integer32"
_CseProtocolFilterPortOperStatus_Object = MibTableColumn
cseProtocolFilterPortOperStatus = _CseProtocolFilterPortOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 5, 2, 1, 3),
    _CseProtocolFilterPortOperStatus_Type()
)
cseProtocolFilterPortOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseProtocolFilterPortOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterPortOperStatus.setDescription("An indication of the operational status of filtering for this protocol on this interface. - on(1) indicates that the interface will send and receive the protocol traffic. - off(2) indicates that the interface will drop all traffic belonging to this protocol. - notSupported(3) indicates the hardware does not support protocol filtering.")
_CseUcastCache_ObjectIdentity = ObjectIdentity
cseUcastCache = _CseUcastCache_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6)
)
_CseUcastCacheTable_Object = MibTable
cseUcastCacheTable = _CseUcastCacheTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cseUcastCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheTable.setDescription("A control table used to purge certain types of IP/IPX layer 3 unicast flows stored in the cache pool.")
_CseUcastCacheEntry_Object = MibTableRow
cseUcastCacheEntry = _CseUcastCacheEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1)
)
cseUcastCacheEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheIndex"),
)
if mibBuilder.loadTexts:
    cseUcastCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheEntry.setDescription("A conceptual row in the cseUcastCacheTable, used to set up flow clearing criteria. The actual purging is started by setting the value of cseUcastCacheStatus to 'active'. Once a row becomes active, values within the row cannot be modified, except by setting it to 'notInService' first or deleting and re-creating the row.")
_CseUcastCacheIndex_Type = Unsigned32
_CseUcastCacheIndex_Object = MibTableColumn
cseUcastCacheIndex = _CseUcastCacheIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 1),
    _CseUcastCacheIndex_Type()
)
cseUcastCacheIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseUcastCacheIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheIndex.setDescription("An arbitrary integer which uniquely identifies the flow purge contained in this row instance.")


class _CseUcastCacheFlowType_Type(Integer32):
    """Custom type cseUcastCacheFlowType based on Integer32"""
    defaultValue = 1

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
        *(("any", 1),
          ("dstOnly", 2),
          ("srcOrDst", 3),
          ("srcAndDst", 4),
          ("fullFlow", 5),
          ("ipxDstOnly", 6),
          ("ipxSrcAndDst", 7))
    )


_CseUcastCacheFlowType_Type.__name__ = "Integer32"
_CseUcastCacheFlowType_Object = MibTableColumn
cseUcastCacheFlowType = _CseUcastCacheFlowType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 2),
    _CseUcastCacheFlowType_Type()
)
cseUcastCacheFlowType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheFlowType.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheFlowType.setDescription("Setting each value causes the appropriate action: 'dstOnly' - causes purge of flows in the cache whose absolute destination IP addresses match the address part of the value set in the cseUcastCacheDest object. If cseUcastCacheDestMask is also specified at the same time, it will be applied to the address part of cseUcastCacheDest. 'srcOrDst' - causes purge of flows in the cache whose either absolute source or destination IP addresses match the address parts of the values set in cseUcastCacheSource or cseUcastCacheDest. If cseUcastCacheDestMask/cseUcastCacheSrcMask also specified, they will be applied to the address parts of cseUcastCacheSource/ cseUcastCacheDest appropriately. 'srcAndDst' - causes purge of flows in the cache whose both absolute source and destination IP addresses match the address parts of values set in cseUcastCacheSource and cseUcastCacheDest objects. If cseUcastCacheSrcMask and cseUcastCacheDestMask also specified, they will be applied to the address parts of cseUcastCacheSource and cseUcastCacheDest. 'fullFlow' - causes purge of IP flows whose IP addresses and transport port numbers match the values set in cseUcastCacheDest and cseUcastCacheSource objects. If either cseUcastCacheDestMask or cseUcastCacheSrcMask objects have valid values, they will be applied to the respective address parts of cseUcastCacheDest and cseUcastCacheSource objects. This option is typically used to purge flows relevant to specific applications such as FTP, WWW, TELNET, etc. 'ipxDstOnly' - causes purge of IPX flows in the cache whose absolute destination IPX address match the address part of the value set in cseUcastCacheDest object. if cseUcastCacheDestMask holds valid value at the same time, it will be applied to the address part of cseUcastCacheDest. 'ipxSrcAndDst' - causes purge of IPX flows in the cache whose both absolute source and destination IPX addresses match the address parts of the values set in cseUcastCacheSource and cseUcastCacheDest objects. If either of cseUcastCacheSrcMask or cseUcastCacheDestMask have valid values at the same time, they will be applied to the respective address parts of cseUcastCacheSource and cseUcastCacheDest objects. 'any' - causes purge of all established flows currently in the cache. The values of cseUcastCacheDest, cseUcastCacheSource, cseUcastCacheDestMask, cseUcastCacheSrcMask, and cseUcastCacheTransport should be ignored in this case. Note: 1. When the row instance is initialized, the value of this object instance will be set to 'any'. 2. The rest flow parameter variables will not be instantiated until they get set by management applications based on the value of cseUcastCacheFlowType object.")


class _CseUcastCacheTransport_Type(Integer32):
    """Custom type cseUcastCacheTransport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("udp", 1),
          ("tcp", 2))
    )


_CseUcastCacheTransport_Type.__name__ = "Integer32"
_CseUcastCacheTransport_Object = MibTableColumn
cseUcastCacheTransport = _CseUcastCacheTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 3),
    _CseUcastCacheTransport_Type()
)
cseUcastCacheTransport.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheTransport.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheTransport.setDescription("The IP transport protocol type (if applicable) of the specified switched flows to be purged; it will be instantiated if and only if it gets set by the management applications and the value of cseUcastCacheFlowMask is equal to 'fullFlow'. Its value can not be modified when the corresponding instance of cseUcastCacheStatus is 'active'.")
_CseUcastCacheDest_Type = FlowAddressComponent
_CseUcastCacheDest_Object = MibTableColumn
cseUcastCacheDest = _CseUcastCacheDest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 4),
    _CseUcastCacheDest_Type()
)
cseUcastCacheDest.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheDest.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheDest.setDescription("Destination network address and port number (if applicable). The port field is ignored for IPX flows and IP flows if the value of cseUcastCacheFlowMask is not equal to 'fullFlow'. Its value can not be modified when the corresponding instance of cseUcastCacheStatus is 'active'.")
_CseUcastCacheDestMask_Type = FlowAddressComponent
_CseUcastCacheDestMask_Object = MibTableColumn
cseUcastCacheDestMask = _CseUcastCacheDestMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 5),
    _CseUcastCacheDestMask_Type()
)
cseUcastCacheDestMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheDestMask.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheDestMask.setDescription("If instantiated, specified and applicable, the destination address mask will be applied to the value of cseUcastCacheDest in the same row instance. Its value can not be modified when the corresponding instance of cseUcastCacheStatus is 'active'.")
_CseUcastCacheSource_Type = FlowAddressComponent
_CseUcastCacheSource_Object = MibTableColumn
cseUcastCacheSource = _CseUcastCacheSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 6),
    _CseUcastCacheSource_Type()
)
cseUcastCacheSource.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheSource.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheSource.setDescription("Source network address and port number (if applicable). The port field is ignored for IPX flows and IP flows if the value of cseUcastCacheFlowMask is not equal to 'fullFlow'. Its value can not be modified when the corresponding instance of cseUcastCacheStatus is 'active'.")
_CseUcastCacheSrcMask_Type = FlowAddressComponent
_CseUcastCacheSrcMask_Object = MibTableColumn
cseUcastCacheSrcMask = _CseUcastCacheSrcMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 7),
    _CseUcastCacheSrcMask_Type()
)
cseUcastCacheSrcMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheSrcMask.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheSrcMask.setDescription("If instantiated, specified and applicable, the source address mask will be applied to the value of cseUcastCacheSource in the same row instance. Its value can not be modified when the corresponding instance of cseUcastCacheStatus is 'active'.")
_CseUcastCacheRtrIp_Type = IpAddress
_CseUcastCacheRtrIp_Object = MibTableColumn
cseUcastCacheRtrIp = _CseUcastCacheRtrIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 8),
    _CseUcastCacheRtrIp_Type()
)
cseUcastCacheRtrIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheRtrIp.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheRtrIp.setDescription("IP address of the router (internal or external) for which the flows are being switched, and need to be purged. An 'all-zero' value is a wildcard IP address for any router. Its value can not be modified when the corresponding instance of cseUcastCacheStatus is 'active'.")
_CseUcastCacheOwner_Type = OwnerString
_CseUcastCacheOwner_Object = MibTableColumn
cseUcastCacheOwner = _CseUcastCacheOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 9),
    _CseUcastCacheOwner_Type()
)
cseUcastCacheOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheOwner.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheOwner.setDescription("The manager entity that configured this entry and is therefore using the resources assigned to it.")
_CseUcastCacheStatus_Type = RowStatus
_CseUcastCacheStatus_Object = MibTableColumn
cseUcastCacheStatus = _CseUcastCacheStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 10),
    _CseUcastCacheStatus_Type()
)
cseUcastCacheStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseUcastCacheStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheStatus.setDescription("The status object used to manage rows in this table. When set to active(1), the flow purge is initiated, and the value of cseUcastCacheResult object becomes 'purging'. However, this object can be set to active(1) only after all the appropriate objects for this query as defined by the value set in the cseUcastCacheFlowType object, have also been set. Upon the completion of flow purge, the value of cseUcastCacheResult object changes to 'notPurging'. Once a row becomes active, values within the row cannot be modified, except by setting it to 'notInService' first, or deleting and re-creating it.")


class _CseUcastCacheResult_Type(Integer32):
    """Custom type cseUcastCacheResult based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("purging", 1),
          ("notPurging", 2))
    )


_CseUcastCacheResult_Type.__name__ = "Integer32"
_CseUcastCacheResult_Object = MibTableColumn
cseUcastCacheResult = _CseUcastCacheResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 6, 1, 1, 11),
    _CseUcastCacheResult_Type()
)
cseUcastCacheResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseUcastCacheResult.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCacheResult.setDescription("state of the flow purging operation. 'purging' - purging operation is proceeding 'notPurging' - the purging operation completed, or not started yet.")
_CseMcastCache_ObjectIdentity = ObjectIdentity
cseMcastCache = _CseMcastCache_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7)
)
_CseMcastCacheTable_Object = MibTable
cseMcastCacheTable = _CseMcastCacheTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cseMcastCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheTable.setDescription("A control table used to purge specified IP multicast flows from the switch engine.")
_CseMcastCacheEntry_Object = MibTableRow
cseMcastCacheEntry = _CseMcastCacheEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1)
)
cseMcastCacheEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheIndex"),
)
if mibBuilder.loadTexts:
    cseMcastCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheEntry.setDescription("A conceptual row in the cseMcastCacheTable, used to set up flow clearing criteria. The actual purging is started by setting the value of cseMcastCacheStatus to 'active'. Once a row becomes active, values within the row cannot be modified, except by setting it to 'notInService' first, or deleting and re-creating the row.")
_CseMcastCacheIndex_Type = Unsigned32
_CseMcastCacheIndex_Object = MibTableColumn
cseMcastCacheIndex = _CseMcastCacheIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 1),
    _CseMcastCacheIndex_Type()
)
cseMcastCacheIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseMcastCacheIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheIndex.setDescription("An arbitrary integer which uniquely identifies the flow purge contained in the current row instance.")


class _CseMcastCacheFlowType_Type(Integer32):
    """Custom type cseMcastCacheFlowType based on Integer32"""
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
        *(("any", 1),
          ("group", 2),
          ("grpAndSrc", 3))
    )


_CseMcastCacheFlowType_Type.__name__ = "Integer32"
_CseMcastCacheFlowType_Object = MibTableColumn
cseMcastCacheFlowType = _CseMcastCacheFlowType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 2),
    _CseMcastCacheFlowType_Type()
)
cseMcastCacheFlowType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseMcastCacheFlowType.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheFlowType.setDescription("Setting each value causes the appropriate action: 'any' - causes purge of all established IP multicast layer 3 flows in the cache. The value of cseMcastCacheGrp, and cseMcastCacheSrc will be ignored in this case. 'group' - causes purge of flows whose multicast group IP address match the values of cseMcastCacheGrp. 'grpAndSrc' - causes purge of multicast flows whose both group IP address and source Ip address match the values of cseMcastCacheGrp and cseMcastCacheSrc. Note: 1. The instance of this object is initialized to 'any' when the corresponding row instance is being instantiated. 2. Flow parameter variables, cseMcastCacheGrp, cseMcastCacheSrc, cseMcastCacheRtrIp will not be instantiated until they get set by management applications (in such cases, cseMcastCacheFlowType object should be set to a value other than 'any').")
_CseMcastCacheGrp_Type = McastGroupIp
_CseMcastCacheGrp_Object = MibTableColumn
cseMcastCacheGrp = _CseMcastCacheGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 3),
    _CseMcastCacheGrp_Type()
)
cseMcastCacheGrp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseMcastCacheGrp.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheGrp.setDescription("Specifying multicast group IP address of the flows to be cleared. Its value can not be modified when the corresponding instance of cseMcastCacheStatus is 'active'.")
_CseMcastCacheSrc_Type = IpAddress
_CseMcastCacheSrc_Object = MibTableColumn
cseMcastCacheSrc = _CseMcastCacheSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 4),
    _CseMcastCacheSrc_Type()
)
cseMcastCacheSrc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseMcastCacheSrc.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheSrc.setDescription("The source address of the IP multicast flows to be purged. Its value can not be modified when the corresponding instance of cseMcastCacheStatus is 'active'.")
_CseMcastCacheRtrIp_Type = IpAddress
_CseMcastCacheRtrIp_Object = MibTableColumn
cseMcastCacheRtrIp = _CseMcastCacheRtrIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 5),
    _CseMcastCacheRtrIp_Type()
)
cseMcastCacheRtrIp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseMcastCacheRtrIp.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheRtrIp.setDescription("The IP address of the router whose flows are currently being switched, and will be purged. An 'all-zero' value is a wildcard IP address for any router. Its value can not be modified when the corresponding instance of cseMcastCacheStatus is 'active'.")
_CseMcastCacheOwner_Type = OwnerString
_CseMcastCacheOwner_Object = MibTableColumn
cseMcastCacheOwner = _CseMcastCacheOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 6),
    _CseMcastCacheOwner_Type()
)
cseMcastCacheOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseMcastCacheOwner.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheOwner.setDescription("The manager entity that configured this entry and is therefore using the resources assigned to it.")


class _CseMcastCacheResult_Type(Integer32):
    """Custom type cseMcastCacheResult based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("purging", 1),
          ("notPurging", 2))
    )


_CseMcastCacheResult_Type.__name__ = "Integer32"
_CseMcastCacheResult_Object = MibTableColumn
cseMcastCacheResult = _CseMcastCacheResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 7),
    _CseMcastCacheResult_Type()
)
cseMcastCacheResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseMcastCacheResult.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheResult.setDescription("state of the flow purging operation. 'purging' - purging operation is proceeding 'notPurging' - the purging operation completed, or not started yet.")
_CseMcastCacheStatus_Type = RowStatus
_CseMcastCacheStatus_Object = MibTableColumn
cseMcastCacheStatus = _CseMcastCacheStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 7, 1, 1, 8),
    _CseMcastCacheStatus_Type()
)
cseMcastCacheStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cseMcastCacheStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCacheStatus.setDescription("The status object used to manage rows in this table. When set to active(1), the flow purge is initiated, and the value of cseMcastCacheResult object becomes 'purging'. However, this object can be set to active(1) only after all the appropriate objects for this query as defined by the value set in the cseMcastCacheFlowType object, have also been set. Upon the completion of flow purge, the value of cseMcastCacheResult object changes to 'notPurging'. Once a row becomes active, values within the row cannot be modified, except by setting it to 'notInService' first, or deleting and re-creating it.")
_CseCef_ObjectIdentity = ObjectIdentity
cseCef = _CseCef_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8)
)
_CseCefFibTable_Object = MibTable
cseCefFibTable = _CseCefFibTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cseCefFibTable.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibTable.setDescription("This table contains the information stored in the device's forwarding information base (FIB). FIB is a forwarding scheme that utilizes matching pattern to provide optimized lookup for efficient packet forwarding. It contains a forwarding table which consist of matching criteria for incoming traffic as well as information to forward traffic that matched defined criteria.")
_CseCefFibEntry_Object = MibTableRow
cseCefFibEntry = _CseCefFibEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1, 1)
)
cseCefFibEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseCefFibIndex"),
)
if mibBuilder.loadTexts:
    cseCefFibEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibEntry.setDescription("Each row contains the IP address type, the final destination IP address, the final destination IP address mask as well as the FIB entry type.")
_CseCefFibIndex_Type = Unsigned32
_CseCefFibIndex_Object = MibTableColumn
cseCefFibIndex = _CseCefFibIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1, 1, 1),
    _CseCefFibIndex_Type()
)
cseCefFibIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseCefFibIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibIndex.setDescription("The index of this table entry.")
_CseCefFibAddrType_Type = InetAddressType
_CseCefFibAddrType_Object = MibTableColumn
cseCefFibAddrType = _CseCefFibAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1, 1, 2),
    _CseCefFibAddrType_Type()
)
cseCefFibAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefFibAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibAddrType.setDescription("The type of IP address denoted in cseCefFibDestIp and cseCefFibDestIpMask object.")
_CseCefFibDestIp_Type = InetAddress
_CseCefFibDestIp_Object = MibTableColumn
cseCefFibDestIp = _CseCefFibDestIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1, 1, 3),
    _CseCefFibDestIp_Type()
)
cseCefFibDestIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefFibDestIp.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibDestIp.setDescription("The destination IP address specified in IP packet header.")
_CseCefFibDestIpMask_Type = InetAddress
_CseCefFibDestIpMask_Object = MibTableColumn
cseCefFibDestIpMask = _CseCefFibDestIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1, 1, 4),
    _CseCefFibDestIpMask_Type()
)
cseCefFibDestIpMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefFibDestIpMask.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibDestIpMask.setDescription("The specified destination IP address mask.")


class _CseCefFibType_Type(Integer32):
    """Custom type cseCefFibType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("resolved", 2),
          ("bridge", 3),
          ("drop", 4),
          ("connected", 5),
          ("receive", 6),
          ("wildcard", 7),
          ("tunnel", 8),
          ("default", 9))
    )


_CseCefFibType_Type.__name__ = "Integer32"
_CseCefFibType_Object = MibTableColumn
cseCefFibType = _CseCefFibType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 1, 1, 5),
    _CseCefFibType_Type()
)
cseCefFibType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefFibType.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibType.setDescription("Indicates the FIB entry type. other(1) indicates that this FIB entry type is none of the following. resolved(2) indicates that IP traffic matched the destination prefix of this entry is associated with a valid next-hop address. bridge(3) indicates that IP traffic matched the destination prefix of this entry will be forwarded using Layer 2 look up result. drop(4) indicates that IP traffic matched the destination prefix of this entry will be dropped. connected(5) indicates that IP traffic matched the destination prefix of this entry is associated with a connected network. receive(6) indicates that IP traffic matched the destination prefix of this entry will be sent to a router interface. wildcard(7) indicates this FIB entry will match all traffic. tunnel(8) indicates this FIB entry applied to tunneling traffic. default(9) indicates that IP traffic matched the destination prefix of this entry will be forwarded using a default route.")
_CseCefAdjacencyTable_Object = MibTable
cseCefAdjacencyTable = _CseCefAdjacencyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3)
)
if mibBuilder.loadTexts:
    cseCefAdjacencyTable.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyTable.setDescription("This table contains information stored in the device's adjacency table. Entry in this table is linked to entry of cseCefFibTable by its cseCefFibIndex object.")
_CseCefAdjacencyEntry_Object = MibTableRow
cseCefAdjacencyEntry = _CseCefAdjacencyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1)
)
cseCefAdjacencyEntry.setIndexNames(
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseCefFibIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyIndex"),
)
if mibBuilder.loadTexts:
    cseCefAdjacencyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyEntry.setDescription("Each row contains next hop IP address, next-hop Ethernet address, adjacency type, and number of bytes and packets transmitted to each adjacency entry. Next hop encapsulation type and MTU value are also available if supported by the device.")
_CseCefAdjacencyIndex_Type = Unsigned32
_CseCefAdjacencyIndex_Object = MibTableColumn
cseCefAdjacencyIndex = _CseCefAdjacencyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 1),
    _CseCefAdjacencyIndex_Type()
)
cseCefAdjacencyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseCefAdjacencyIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyIndex.setDescription("The adjacency index of this table entry.")
_CseCefAdjacencyAddrType_Type = InetAddressType
_CseCefAdjacencyAddrType_Object = MibTableColumn
cseCefAdjacencyAddrType = _CseCefAdjacencyAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 2),
    _CseCefAdjacencyAddrType_Type()
)
cseCefAdjacencyAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyAddrType.setDescription("The type of IP address denoted in cseCefAdjacencyNextHopIp object.")
_CseCefAdjacencyNextHopIp_Type = InetAddress
_CseCefAdjacencyNextHopIp_Object = MibTableColumn
cseCefAdjacencyNextHopIp = _CseCefAdjacencyNextHopIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 3),
    _CseCefAdjacencyNextHopIp_Type()
)
cseCefAdjacencyNextHopIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyNextHopIp.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyNextHopIp.setDescription("The next hop IP address.")
_CseCefAdjacencyNextHopMac_Type = MacAddress
_CseCefAdjacencyNextHopMac_Object = MibTableColumn
cseCefAdjacencyNextHopMac = _CseCefAdjacencyNextHopMac_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 4),
    _CseCefAdjacencyNextHopMac_Type()
)
cseCefAdjacencyNextHopMac.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyNextHopMac.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyNextHopMac.setDescription("The next hop Ethernet address.")
_CseCefAdjacencyNextHopIfIndex_Type = InterfaceIndexOrZero
_CseCefAdjacencyNextHopIfIndex_Object = MibTableColumn
cseCefAdjacencyNextHopIfIndex = _CseCefAdjacencyNextHopIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 5),
    _CseCefAdjacencyNextHopIfIndex_Type()
)
cseCefAdjacencyNextHopIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyNextHopIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyNextHopIfIndex.setDescription("Indicates the next hop interface ifIndex.")


class _CseCefAdjacencyType_Type(Integer32):
    """Custom type cseCefAdjacencyType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("punt", 2),
          ("glean", 3),
          ("drop", 4),
          ("null", 5),
          ("noRewrite", 6),
          ("forceDrop", 7),
          ("connect", 8),
          ("unresolved", 9),
          ("loopback", 10),
          ("tunnel", 11))
    )


_CseCefAdjacencyType_Type.__name__ = "Integer32"
_CseCefAdjacencyType_Object = MibTableColumn
cseCefAdjacencyType = _CseCefAdjacencyType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 6),
    _CseCefAdjacencyType_Type()
)
cseCefAdjacencyType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyType.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyType.setDescription("Indicates this adjacency entry type. other(1) indicates the adjacency entry type is none of the following. punt(2) indicates entry that sends traffic to the router. glean(3) indicates entry that needs to be gleaned for incoming traffic. drop(4) indicates entry that drops packets. null(5) indicates entry that drops packets destined for the Null0 interface. noRewrite(6) indicates entry that sends traffic to the router when rewrite information is incomplete. forceDrop(7) indicates entry that drop packets due to ARP throttling. connect(8) indicates entry that contains complete rewrite information. unresolved(9) indicates entry that next hop traffic is unresolved. loopback(10) indicates entry that drops packets destined for loopback interface. tunnel(11) indicates entry that next hop traffic is through a tunnel.")
_CseCefAdjacencyPkts_Type = Counter64
_CseCefAdjacencyPkts_Object = MibTableColumn
cseCefAdjacencyPkts = _CseCefAdjacencyPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 7),
    _CseCefAdjacencyPkts_Type()
)
cseCefAdjacencyPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyPkts.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyPkts.setDescription("Indicates the number of Layer 3 packets transmitted to this adjacency entry.")
_CseCefAdjacencyOctets_Type = Counter64
_CseCefAdjacencyOctets_Object = MibTableColumn
cseCefAdjacencyOctets = _CseCefAdjacencyOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 8),
    _CseCefAdjacencyOctets_Type()
)
cseCefAdjacencyOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyOctets.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyOctets.setDescription("Indicates the number of Layer 3 octets transmitted to this adjacency entry.")


class _CseCefAdjacencyEncap_Type(Integer32):
    """Custom type cseCefAdjacencyEncap based on Integer32"""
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
        *(("arpa", 1),
          ("raw", 2),
          ("sap", 3),
          ("snap", 4))
    )


_CseCefAdjacencyEncap_Type.__name__ = "Integer32"
_CseCefAdjacencyEncap_Object = MibTableColumn
cseCefAdjacencyEncap = _CseCefAdjacencyEncap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 9),
    _CseCefAdjacencyEncap_Type()
)
cseCefAdjacencyEncap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyEncap.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyEncap.setDescription("Indicates the next hop destination encapsulation type. arpa(1) indicates that next hop destination used ARPA encapsulation type to forward packets. raw(2) indicates that next hop destination used RAW encapsulation type to forward packets. sap(3) indicates that next hop destination used SAP encapsulation type to forward packets. snap(4) indicates that next hop destination used SNAP encapsulation type to forward packets.")
_CseCefAdjacencyMTU_Type = Unsigned32
_CseCefAdjacencyMTU_Object = MibTableColumn
cseCefAdjacencyMTU = _CseCefAdjacencyMTU_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 8, 3, 1, 10),
    _CseCefAdjacencyMTU_Type()
)
cseCefAdjacencyMTU.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseCefAdjacencyMTU.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyMTU.setDescription("Indicates the next hop destination MTU value.")
_CseTcamUsage_ObjectIdentity = ObjectIdentity
cseTcamUsage = _CseTcamUsage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9)
)
_CseTcamUsageTable_Object = MibTable
cseTcamUsageTable = _CseTcamUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cseTcamUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamUsageTable.setDescription("This table contains the resource usage of TCAM (Ternary Content Addressable Memory) in the device. Not all the resource types denoted by cseTcamResourceType object are supported. If that is the case, the corresponding row for that type will not be instantiated in this table.")
_CseTcamUsageEntry_Object = MibTableRow
cseTcamUsageEntry = _CseTcamUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9, 1, 1)
)
cseTcamUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseTcamResourceType"),
)
if mibBuilder.loadTexts:
    cseTcamUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamUsageEntry.setDescription("Each row contains a short description of the resource type, the total amount of TCAM allocated for that type as well as the amount of allocated resource has been used up.")


class _CseTcamResourceType_Type(Integer32):
    """Custom type cseTcamResourceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              50,
              51,
              52,
              53,
              54,
              55,
              56,
              57,
              58,
              59,
              60,
              61,
              62,
              63,
              64,
              65,
              66,
              67,
              68,
              69,
              70,
              71,
              72,
              73,
              74,
              75,
              76,
              77,
              78,
              79,
              80,
              81,
              82,
              83,
              84,
              85,
              86,
              87,
              88,
              89,
              90,
              91,
              92,
              93,
              94,
              95,
              96,
              97,
              98,
              99,
              100,
              101,
              102,
              103,
              104,
              105,
              106,
              107,
              108,
              109,
              110,
              111,
              112,
              113,
              114,
              115,
              116,
              117,
              118,
              119,
              120,
              121,
              122,
              123,
              124,
              125,
              126,
              127,
              128,
              129,
              130,
              131,
              132,
              133,
              134,
              135,
              136,
              137,
              138,
              139,
              140,
              141,
              142,
              143,
              144,
              145,
              146,
              147,
              148,
              149,
              150,
              151,
              152,
              153,
              154,
              155,
              156,
              157,
              158,
              159,
              160,
              161,
              162,
              163,
              164,
              165,
              166,
              167,
              168,
              169,
              170,
              171,
              172,
              173,
              174,
              175,
              176,
              177,
              178,
              179,
              180,
              181,
              182,
              183,
              184,
              185,
              186,
              187,
              188,
              189,
              190,
              191,
              192,
              193,
              194,
              195,
              196,
              197,
              198,
              199,
              200,
              201,
              202,
              203,
              204,
              205,
              206,
              207,
              208,
              209,
              210,
              211,
              212,
              213,
              214,
              215,
              216,
              217,
              218,
              219,
              220,
              221,
              222,
              223,
              224,
              225,
              226,
              227,
              228,
              229,
              230,
              231,
              232,
              233,
              234,
              235,
              236,
              237,
              238,
              239,
              240,
              241,
              242,
              243,
              244,
              245,
              246,
              247,
              248,
              249,
              250,
              251,
              252,
              253,
              254,
              255,
              256,
              257,
              258,
              259,
              260,
              261,
              262,
              263,
              264,
              265,
              266,
              267,
              268,
              269,
              270,
              271,
              272,
              273,
              274,
              275,
              276,
              277,
              278,
              279,
              280,
              281,
              282,
              283,
              284,
              285,
              286,
              287,
              288,
              289,
              290,
              291,
              292,
              293,
              294,
              295,
              296,
              297,
              298,
              299,
              300,
              301,
              302,
              303,
              304,
              305,
              306,
              307,
              308,
              309,
              310,
              311,
              312,
              313,
              314,
              315,
              316,
              317,
              318,
              319,
              320,
              321,
              322,
              323,
              324,
              325,
              326,
              327,
              328,
              329)
        )
    )
    namedValues = NamedValues(
        *(("aclStorageMask", 1),
          ("aclStorageValue", 2),
          ("aclDynamicStorageMask", 3),
          ("aclDynamicStorageValue", 4),
          ("qosStorageMask", 5),
          ("qosStorageValue", 6),
          ("qosDynamicStorageMask", 7),
          ("qosDynamicStorageValue", 8),
          ("l4PortOperator", 9),
          ("interfaceMapping", 10),
          ("ingressInterfaceMapping", 11),
          ("egressInterfaceMapping", 12),
          ("louSource", 13),
          ("louDestination", 14),
          ("andOr", 15),
          ("orAnd", 16),
          ("aclAdjacency", 17),
          ("aclHighStorageMask", 18),
          ("aclHighStorageValue", 19),
          ("aclLowStorageMask", 20),
          ("aclLowStorageValue", 21),
          ("qosHighStorageMask", 22),
          ("qosHighStorageValue", 23),
          ("qosLowStorageMask", 24),
          ("qosLowStorageValue", 25),
          ("sgacl", 26),
          ("accounting", 27),
          ("ipv6Ext", 28),
          ("ethertype", 29),
          ("destInfo", 30),
          ("dgtSgtRegion", 31),
          ("anyAnyRegion", 32),
          ("tcamALabel", 33),
          ("tcamBLabel", 34),
          ("destInfoIn", 35),
          ("destInfoOut", 36),
          ("tcam0Bank0", 37),
          ("tcam0Bank1", 38),
          ("tcam1Bank0", 39),
          ("tcam1Bank1", 40),
          ("tcam0Aggregate", 41),
          ("tcam1Aggregate", 42),
          ("bank0Aggregate", 43),
          ("bank1Aggregate", 44),
          ("lou", 45),
          ("bothLouOperands", 46),
          ("singleLouOperands", 47),
          ("louL4SourcePort", 48),
          ("louL4DstPort", 49),
          ("louL3PacketLength", 50),
          ("louIpTos", 51),
          ("louIpDscp", 52),
          ("louIpPrecedence", 53),
          ("louIpTtl", 54),
          ("tcpFlags", 55),
          ("l4DynamicProtocolCam", 56),
          ("macEtypeOrProtoCam", 57),
          ("nonL4OpLabelsTcam0", 58),
          ("nonL4OpLabelsTcam1", 59),
          ("l4OpLabelTcam0", 60),
          ("l4OpLabelTcam1", 61),
          ("ingressDestInfoTable", 62),
          ("egressDestInfoTable", 63),
          ("ingressTcam", 64),
          ("ingressIpv6Tcam", 65),
          ("ingressLou", 66),
          ("ingressBothLouOperands", 67),
          ("ingressSingleLouOperands", 68),
          ("ingressLouL4SourcePort", 69),
          ("ingressLouL4DstPort", 70),
          ("ingressLouL3PacketLength", 71),
          ("ingressLouL3Ttl", 72),
          ("ingressLouL2Ttl", 73),
          ("ingressTcpFlags", 74),
          ("egressTcam", 75),
          ("egressIpv6Tcam", 76),
          ("egressLou", 77),
          ("egressBothLouOperands", 78),
          ("egressSingleLouOperands", 79),
          ("egressLouL4SourcePort", 80),
          ("egressLouL4DstPort", 81),
          ("egressLouL3PacketLength", 82),
          ("egressLouL3Ttl", 83),
          ("egressLouL2Ttl", 84),
          ("egressTcpFlags", 85),
          ("l4OpLabelTcam2", 86),
          ("l4OpLabelTcam3", 87),
          ("l4OpLabelTcam4", 88),
          ("l4OpLabelTcam5", 89),
          ("l4OpLabelTcam6", 90),
          ("l4OpLabelTcam7", 91),
          ("l4OpLabelTcam8", 92),
          ("l4OpLabelTcam9", 93),
          ("l4OpLabelTcam10", 94),
          ("l4OpLabelTcam11", 95),
          ("l4OpLabelTcam12", 96),
          ("l4OpLabelTcam13", 97),
          ("l4OpLabelTcam14", 98),
          ("l4OpLabelTcam15", 99),
          ("l4OpLabelTcam16", 100),
          ("l4OpLabelTcam17", 101),
          ("l4OpLabelTcam18", 102),
          ("l4OpLabelTcam19", 103),
          ("ingressPacl", 104),
          ("ingressVacl", 105),
          ("ingressRacl", 106),
          ("ingressRbacl", 107),
          ("ingressNbm", 108),
          ("ingressL2Qos", 109),
          ("ingressL3VlanQos", 110),
          ("ingressSup", 111),
          ("ingressL2SpanAcl", 112),
          ("ingressL3VlanSpanAcl", 113),
          ("ingressFstat", 114),
          ("ingressLatency", 115),
          ("span", 116),
          ("nat", 117),
          ("egressVacl", 118),
          ("egressRacl", 119),
          ("egressRbacl", 120),
          ("egressSup", 121),
          ("egressL2Qos", 122),
          ("egressL3VlanQos", 123),
          ("netflowAnalyticsFilterTcam", 124),
          ("ingressNetflowL3", 125),
          ("ingressNetflowL2", 126),
          ("featureVxLanOam", 127),
          ("featureBfd", 128),
          ("featureDhcpSnoop", 129),
          ("ingressRedirect", 130),
          ("featureDhcpV6Relay", 131),
          ("featureArpSnoop", 132),
          ("featureDhcpSnoopFhs", 133),
          ("featureDhcpVaclFhs", 134),
          ("featureDhcpSisf", 135),
          ("egressSystem", 136),
          ("rplusEgressSystem", 137),
          ("supSystem", 138),
          ("rplusSupSystem", 139),
          ("fmSupSystem", 140),
          ("supCopp", 141),
          ("rplusSupCopp", 142),
          ("supCoppReasonCode", 143),
          ("ingressIpv4Pacl", 144),
          ("ingressIpv6Pacl", 145),
          ("ingressMacPacl", 146),
          ("ingressFexIpv4Pacl", 147),
          ("ingressFexIpv6Pacl", 148),
          ("ingressFexMacPacl", 149),
          ("ingressIpv4PortQos", 150),
          ("ingressIpv4PortQosLite", 151),
          ("ingressIpv6PortQos", 152),
          ("ingressMacPortQos", 153),
          ("ingressIpv4FexPortQos", 154),
          ("ingressIpv4FexPortQosLite", 155),
          ("ingressIpv6FexPortQos", 156),
          ("ingressMacFexPortQos", 157),
          ("ingressIpv4Vacl", 158),
          ("ingressIpv6Vacl", 159),
          ("ingressMacVacl", 160),
          ("ingressIpv4VlanQos", 161),
          ("ingressIpv4VlanQosLite", 162),
          ("ingressIpv6VlanQos", 163),
          ("ingressMacVlanQos", 164),
          ("ingressIpv4Racl", 165),
          ("ingressIpv6Racl", 166),
          ("ingressIpv4L3Qos", 167),
          ("ingressIPv4L3QosLite", 168),
          ("ingressIPv6L3Qos", 169),
          ("ingressMacL3Qos", 170),
          ("ingressFlowCounters", 171),
          ("ingressSviCounters", 172),
          ("egressIpv4Vacl", 173),
          ("egressIpv6Vacl", 174),
          ("egressMacVacl", 175),
          ("egressIpv4Qos", 176),
          ("egressIpv4QosLite", 177),
          ("egressIpv6Qos", 178),
          ("egressMacQos", 179),
          ("rplusIngressEgressIpv4Qos", 180),
          ("redirect", 181),
          ("rplusIngressEgressIpv4QosLite", 182),
          ("rplusIngressEgressIpv6Qos", 183),
          ("rplusIngressEgressMacQos", 184),
          ("egressIpv4Racl", 185),
          ("egressIpv6Racl", 186),
          ("egressFlowCounters", 187),
          ("ingressNsIpv4PortQos", 188),
          ("ingressNsIpv6PortQos", 189),
          ("ingressNsMacPortQos", 190),
          ("ingressNsIpv4VlanQos", 191),
          ("ingressNsIpv6VlanQos", 192),
          ("ingressNsMacVlanQos", 193),
          ("ingressNsIpv4L3Qos", 194),
          ("ingressNsIpv6L3Qos", 195),
          ("vpcConvergence", 196),
          ("ipsgSmacIpBindingTable", 197),
          ("openflowAcl", 198),
          ("openflowIpv6Acl", 199),
          ("ingressEtherAcl", 200),
          ("mplsFeature", 201),
          ("ingressIpv4Qos", 202),
          ("ingressIpv6Qos", 203),
          ("ipv6Sup", 204),
          ("ingressIpv4Pbr", 205),
          ("ingressIpv6Pbr", 206),
          ("ingressIpv4PaclDoubleWide", 207),
          ("arpAcl", 208),
          ("sflowNorthstarAcl", 209),
          ("mcastBidir", 210),
          ("redirectTunnel", 211),
          ("ingressFcoeCounters", 212),
          ("egressFcoeCounters", 213),
          ("spanSflowCombined", 214),
          ("mcastPerformance", 215),
          ("fhs", 216),
          ("openflowLiteAcl", 217),
          ("ipv6DestCompression", 218),
          ("ingressIpv4RaclLite", 219),
          ("ipv6SrcCompression", 220),
          ("ipv4RaclSpanUdf", 221),
          ("ingressIpv4PortQosIntraTcamLite", 222),
          ("ingressIpv4L3QosIntraTcamLite", 223),
          ("ingressIpv4VlanQosIntraTcamLite", 224),
          ("ipv4PaclSpanUdf", 225),
          ("coppSystem", 226),
          ("ingressIpv4PaclLite", 227),
          ("ingressIpv4VaclLite", 228),
          ("vxLanXConnect", 229),
          ("dot1X", 230),
          ("dot1XMultiAuth", 231),
          ("ingressPaclAll", 232),
          ("ingressRaclAll", 233),
          ("ingressVaclAll", 234),
          ("ingressMacPqos", 235),
          ("ingressIpv4Pqos", 236),
          ("ingressIpv6Pqos", 237),
          ("ingressPqos", 238),
          ("ingressMacVqos", 239),
          ("ingressIpv4Vqos", 240),
          ("ingressIpv6Vqos", 241),
          ("ingressVqosAll", 242),
          ("ingressIpv4L3qos", 243),
          ("ingressIpv6L3qos", 244),
          ("ingressL3qosAll", 245),
          ("ingressCopp", 246),
          ("ingressMacSpan", 247),
          ("ingressIpv4Span", 248),
          ("ingressSpan", 249),
          ("ingressSpanAll", 250),
          ("egressRaclAll", 251),
          ("egressVaclAll", 252),
          ("egressMacPortQos", 253),
          ("egressIpv4PortQos", 254),
          ("egressIv6PortQos", 255),
          ("egressPortQos", 256),
          ("egressMacVlanQos", 257),
          ("egressIpv4VlanQos", 258),
          ("egressIpv6VlanQos", 259),
          ("egressVlanQos", 260),
          ("egressIpv4L3Qos", 261),
          ("egressIpv6L3Qos", 262),
          ("egressL3QosAll", 263),
          ("egressMacSpan", 264),
          ("egressIpv4Span", 265),
          ("egressIpv6Span", 266),
          ("egressSpanAll", 267),
          ("dhcp", 268),
          ("labelLblA", 269),
          ("labelLblB", 270),
          ("labelLblD", 271),
          ("labelLblE", 272),
          ("labelLblF", 273),
          ("labelLblG", 274),
          ("labelLblH", 275),
          ("labelLblI", 276),
          ("labelLblK", 277),
          ("ingressSupAll", 278),
          ("egressSupAll", 279),
          ("ingressVlanSpan", 280),
          ("ingressNetflow", 281),
          ("ingressCntAcl", 282),
          ("egressCntAcl", 283),
          ("ingressHwTelemetry", 284),
          ("labelLblAv1", 285),
          ("labelLblBv1", 286),
          ("labelLblCv1", 287),
          ("labelLblDv1", 288),
          ("labelLblEv1", 289),
          ("labelLblFv1", 290),
          ("labelLblGv1", 291),
          ("labelLblHv1", 292),
          ("labelLblIv1", 293),
          ("labelLblJv1", 294),
          ("labelLblKv1", 295),
          ("labelLblLv1", 296),
          ("labelLblMv1", 297),
          ("labelLblNv1", 298),
          ("labelLblOv1", 299),
          ("labelLblPv1", 300),
          ("labelLblQv1", 301),
          ("labelLblRv1", 302),
          ("ingressNetflowAnalytics", 303),
          ("ingressNatOutside", 304),
          ("ingressNatInside", 305),
          ("ingressL2L3QosAll", 306),
          ("natRewriteTable", 307),
          ("tcpAwareNat", 308),
          ("ingressNetflowSvi", 309),
          ("ingressIpv6Span", 310),
          ("ingressFlowPathTracerIpv4", 311),
          ("ingressFlowPathTracerIpv6", 312),
          ("analyticsFilterTcam", 313),
          ("egressNetflow", 314),
          ("egressNetflowL2", 315),
          ("egressNetflowSvi", 316),
          ("labelLblAHv1", 317),
          ("labelLblAIv1", 318),
          ("IngressAnalyticsL2V4", 319),
          ("IngressAnalyticsL2V6", 320),
          ("IngressAnalyticsL3V4", 321),
          ("IngressAnalyticsL3V6", 322),
          ("IngressAnalyticsMAC", 323),
          ("EgressAnalyticsL3V4", 324),
          ("EgressAnalyticsL3V6", 325),
          ("ingressSvcRedirP1v4", 326),
          ("ingressSvcRedirP1v6", 327),
          ("ingressSvcRedirP2v4", 328),
          ("ingressSvcRedirP2v6", 329))
    )


_CseTcamResourceType_Type.__name__ = "Integer32"
_CseTcamResourceType_Object = MibTableColumn
cseTcamResourceType = _CseTcamResourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9, 1, 1, 1),
    _CseTcamResourceType_Type()
)
cseTcamResourceType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseTcamResourceType.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamResourceType.setDescription("The resource type which take up TCAM space. aclStorageMask(1) indicates that TCAM space is allocated to store ACL masks. aclStorageValue(2) indicates that TCAM space is allocated to store ACL value. aclDynamicStorageMask(3) indicates that TCAM space is allocated to dynamically store ACL masks. aclDynamicStorageValue(4) indicates that TCAM space is allocated to dynamically store ACL values. qosStorageMask(5) indicates that TCAM space is allocated to store QoS masks. qosStorageValue(6) indicates that TCAM space is allocated to store QoS value. qosDynamicStorageMask(7) indicates that TCAM space is allocated to dynamically store QoS masks. qosDynamicStorageValue(8) indicates that TCAM space is allocated to dynamically store QoS values. l4PortOperator(9) indicates that TCAM space is allocated for layer 4 port operators purpose. interfaceMapping(10) indicates that TCAM space is allocated for interface mapping purpose. ingressInterfaceMapping(11) indicates that TCAM space is allocated for ingress interface mapping purpose. egressInterfaceMapping(12) indicates that TCAM space is allocated for egress interface mapping purpose. louSource(13) indicates that TCAM space is allocated as source LOUs (Logical Operation Unit). louDestination(14) indicates that TCAM space is allocated as destination LOUs. andOr(15) indicates that TCAM space is allocated for ANDOR purpose. orAnd(16) indicates that TCAM space is allocated for ORAND purpose. aclAdjacency(17) indicates that TCAM space is allocated for ACL adjacency purpose. aclHighStorageMask(18) indicates that high bank TCAM space is allocated to store ACL masks. aclHighStorageValue(19) indicates that high bank TCAM space is allocated to store ACL value. aclLowStorageMask(20) indicates that low bank TCAM space is allocated to store ACL masks. aclLowStorageValue(21) indicates that low bank TCAM space is allocated to store ACL values. qosHighStorageMask(22) indicates that high bank TCAM space is allocated to store QoS masks. qosHighStorageValue(23) indicates that high bank TCAM space is allocated to store QoS value. qosLowStorageMask(24) indicates that low bank TCAM space is allocated to store QoS masks. qosLowStorageValue(25) indicates that low bank TCAM space is allocated to store QoS values. sgacl(26) indicates that TCAM space is allocated for SGACL (Security Group Access Control List) purpose. accounting(27) indicates that TCAM space is allocated for accounting purpose such as AS (Autonomous System) based accounting, classification based accounting. ipv6Ext(28) indicates that TCAM space is allocated for IPv6 Extended Header lookup purpose. ethertype(29) indicates that TCAM space is allocated for layer2 ethertype lookup purpose. destInfo(30) indicates that TCAM space is allocated for destination information lookup purpose. dgtSgtRegion(31) indicates that TCAM space is allocated for specific SGT (Secutiry Group Tag), DGT (Destination Group Tag) pairs. anyAnyRegion(32) indicates that TCAM space is allocated for SGT (Secutiry Group Tag), DGT (Destination Group Tag) pairs with one or both of them as ANY. tcamALabel(33) indicates that TCAM space is allocated for labels used by TCAM A entries. tcamBLabel(34) indicates that TCAM space is allocated for labels used by TCAM B entries. destInfoIn(35) indicates that TCAM space is allocated for destination information table for IFE (Ingress Forwarding Engine) ACL redirects. destInfoOut(36) indicates that TCAM space is allocated for destination information table for OFE (Output/Egress Forwarding Engine) ACL redirects. tcam0Bank0(37) indicates that TCAM space is allocated for TCAM 0 Bank 0. tcam0Bank1(38) indicates that TCAM space is allocated for TCAM 0 Bank 1. tcam1Bank0(39) indicates that TCAM space is allocated for TCAM 1 Bank 0. tcam1Bank1(40) indicates that TCAM space is allocated for TCAM 1 Bank 1. tcam0Aggregate(41) indicates that TCAM space is allocated for the aggregate of Bank 0 and Bank 1 on TCAM 0. tcam1Aggregate(42) indicates that TCAM space is allocated for the aggregate of Bank 0 and Bank 1 on TCAM 1. bank0Aggregate(43) indicates that TCAM space is allocated for the aggregate of TCAM 0 and TCAM 1 for Bank 0. bank1Aggregate(44) indicates that TCAM space is allocated for the aggregate of TCAM 0 and TCAM 1 for Bank 1. lou(45) indicates that TCAM space is allocated for LOUs (Logical Operation Unit). bothLouOperands(46) indicates that TCAM space is allocated for LOUs with both operands. singleLouOperands(47) indicates that TCAM space is allocated for LOUs with single operands. louL4SourcePort(48) indicates that TCAM space is allocated for LOUs with L4 source port in comparison. louL4DstPort(49) indicates that TCAM space is allocated for LOUs with L4 destination port in comparison. louL3PacketLength(50) indicates that TCAM space is allocated for LOUs with L3 Length in comparison. louIpTos(51) indicates that TCAM space is allocated for LOUs with IP ToS (Type of Service) in comparison. louIpDscp(52) indicates that TCAM space is allocated for LOUs with IP DSCP (Differentiated Services Code Point) in comparison. louIpPrecedence(53) indicates that TCAM space is allocated for LOUs with IP Precedence in comparison. louIpTtl(54) indicates that TCAM space is allocated for LOUs with IP TTL in comparison. tcpFlags(55) indicates that TCAM space is allocated for TCP Flags. l4DynamicProtocolCam(56) indicates that TCAM space is allocated for L4 Dynamic Protocol CAM. macEtypeOrProtoCam(57) indicates that TCAM space is allocated for MAC Etype or Protocol CAM. nonL4OpLabelsTcam0(58) indicates that TCAM space is allocated for labels without using any L4 operator resources like LOUs or TCP Flags for TCAM 0. nonL4OpLabelsTcam1(59) indicates that TCAM space is allocated for labels without using any L4 operator resources like LOUs or TCP Flags for TCAM 1. l4OpLabelTcam0(60) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 0. l4OpLabelTcam1(61) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 1. ingressDestInfoTable(62) indicates that TCAM space is allocated for Ingress Destination Info Table. egressDestInfoTable(63) indicates that TCAM space is allocated for Egress Destination Info Table. ingressTcam(64) indicates that ingress TCAM resource utilization. ingressIpv6Tcam(65) indicates that ingress TCAM space is allocated for IPv6 compression. ingressLou(66) indicates that ingress TCAM space is allocated for LOUs (Logical Operation Unit). ingressBothLouOperands(67) indicates that ingress TCAM space is allocated for LOUs with both operands. ingressSingleLouOperands(68) indicates that ingress TCAM space is allocated for LOUs with single operands. ingressLouL4SourcePort(69) indicates that ingress TCAM space is allocated for LOUs with L4 source port in comparison. ingressLouL4DstPort(70) indicates that ingress TCAM space is allocated for LOUs with L4 destination port in comparison. ingressLouL3PacketLength(71) indicates that ingress TCAM space is allocated for LOUs with L3 Length in comparison. ingressLouL3Ttl(72) indicates that ingress TCAM space is allocated for LOUs with L3 TTL in comparison. ingressLouL2Ttl(73) indicates that ingress TCAM space is allocated for LOUs with L2 TTL in comparison. ingressTcpFlags(74) indicates that ingress TCAM space is allocated for TCP Flags. egressTcam(75) indicates that egress TCAM resource utilization. egressIpv6Tcam(76) indicates that egress TCAM space is allocated for IPv6 compression. egressLou(77)indicates that egress TCAM space is allocated for LOUs (Logical Operation Unit). egressBothLouOperands(78) indicates that egress TCAM space is allocated for LOUs with both operands. egressSingleLouOperands(79) indicates that egress TCAM space is allocated for LOUs with single operands. egressLouL4SourcePort(80) indicates that egress TCAM space is allocated for LOUs with L4 source port in comparison. egressLouL4DstPort(81) indicates that egress TCAM space is allocated for LOUs with L4 destination port in comparison. egressLouL3PacketLength(82) indicates that egress TCAM space is allocated for LOUs with L3 Length in comparison. egressLouL3Ttl(83) indicates that egress TCAM space is allocated for the LOUs with L3 TTL in comparison. egressLouL2Ttl(84) indicates that egress TCAM space is allocated for LOUs with L2 TTL in comparison. egressTcpFlags(85) indicates that egress TCAM space is allocated for TCP Flags. l4OpLabelTcam2(86) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 2. l4OpLabelTcam3(87) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 3. l4OpLabelTcam4(88) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 4. l4OpLabelTcam5(89) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 5. l4OpLabelTcam6(90) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 6. l4OpLabelTcam7(91) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 7. l4OpLabelTcam8(92) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 8. l4OpLabelTcam9(93) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 9. l4OpLabelTcam10(94) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 10. l4OpLabelTcam11(95) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 11. l4OpLabelTcam12(96) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 12. l4OpLabelTcam13(97) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 13. l4OpLabelTcam14(98) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 14. l4OpLabelTcam15(99) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 15. l4OpLabelTcam16(100) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 16. l4OpLabelTcam17(101) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 17. l4OpLabelTcam18(102) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 18. l4OpLabelTcam19(103) indicates that TCAM space is allocated for labels using any L4 operator resources like LOUs or TCP Flags for TCAM 19. ingressPacl(104) indicates that ingress TCAM space is allocated for PACL. ingressVacl(105) indicates that ingress TCAM space is allocated for VACL. ingressRacl(106) indicates that ingress TCAM space is allocated for RACL. ingressRbacl(107) indicates that ingress TCAM space is allocated for RBACL. ingressNbm(108) indicates that ingress TCAM space is allocated for NBM. ingressL2Qos(109) indicates that ingress TCAM space is allocated for L2 QoS. ingressL3VlanQos(110) indicates that ingress TCAM space is allocated for L3/VLAN QOS. ingressSup(111) indicates that ingress TCAM space is allocated for SUP. ingressL2SpanAcl(112) indicates that ingress TCAM space is allocated for L2 SPAN ACL. ingressL3VlanSpanAcl(113) indicates that ingress TCAM space is allocated for L3/VLAN SPAN ACL. ingressFstat(114) indicates that ingress TCAM space is allocated for FSTAT. ingressLatency(115) indicates that ingress TCAM space is allocated for LATENCY. span(116) indicates that TCAM space is allocated for SPAN. nat(117) indicates that TCAM space is allocated for NAT. egressVacl(118) indicates that egress TCAM space is allocated for VACL. egressRacl(119) indicates that egress TCAM space is allocated for RACL. egressRbacl(120) indicates that egress TCAM space is allocated for RBACL. egressSup(121) indicates that egress TCAM space is allocated for SUP. egressL2Qos(122) indicates that egress TCAM space is allocated for L2 QoS. egressL3VlanQos(123) indicates that egress TCAM space is allocated for L3/VLAN QoS. netflowAnalyticsFilterTcam(124) indicates that TCAM space is allocated for Netflow/Analytics Filter. ingressNetflowL3(125) indicates that ingress TCAM space is allocated for L3 Netflow. ingressNetflowL2(126) indicates that ingress TCAM space is allocated for L2 Netflow. featureVxLanOam(127) indicates that TCAM space is allocated for Feature VxLAN OAM. featureBfd(128) indicates that TCAM space is allocated for Feature BFD. featureDhcpSnoop(129) indicates that TCAM space is allocated for Feature DHCP SNOOP. ingressRedirect(130) indicates that TCAM space is allocated for ingress REDIRECT. featureDhcpV6Relay(131) indicates that TCAM space is allocated for Feature DHCPv6 RELAY. featureArpSnoop(132) indicates that TCAM space is allocated for Feature ARP SNOOP. featureDhcpSnoopFhs(133) indicates that TCAM space is allocated for Feature DHCP SNOOP FHS. featureDhcpVaclFhs(134) indicates that TCAM space is allocated for Feature DHCP VACL FHS. featureDhcpSisf(135) indicates that TCAM space is allocated for Feature DHCP SISF. egressSystem(136) indicates that egress TCAM space is allocated for System. rplusEgressSystem(137) indicates that TCAM space is allocated for RPLUS Egress System. supSystem(138) indicates that TCAM space is allocated for SUP System. rplusSupSystem(139) indicates that TCAM space is allocated for RPLUS SUP System. fmSupSystem(140) indicates that TCAM space is allocated for FM SUP System. supCopp(141) indicates that TCAM space is allocated for SUP COPP. rplusSupCopp(142) indicates that TCAM space is allocated for RPLUS SUP COPP. supCoppReasonCode(143) indicates that TCAM space is allocated for SUP COPP Reason Code. ingressIpv4Pacl(144) indicates that ingress TCAM space is allocated for IPv4 PACL. ingressIpv6Pacl(145) indicates that ingress TCAM space is allocated for IPv6 PACL. ingressMacPacl(146) indicates that ingress TCAM space is allocated for MAC PACL. ingressFexIpv4Pacl(147) indicates that ingress TCAM space is allocated for Fex IPv4 PACL. ingressFexIpv6Pacl(148) indicates that ingress TCAM space is allocated for Ingress Fex IPv6 PACL. ingressFexMacPacl(149) indicates that ingress TCAM space is allocated for Ingress Fex MAC PACL. ingressIpv4PortQos(150) indicates that ingress TCAM space is allocated for IPv4 Port QoS. ingressIpv4PortQosLite(151) indicates that ingress TCAM space is allocated for IPv4 Port QoS (Lite). ingressIpv6PortQos(152) indicates that ingress TCAM space is allocated for IPv6 Port QoS. ingressMacPortQos(153) indicates that ingress TCAM space is allocated for MAC Port QoS. ingressIpv4FexPortQos(154) indicates that ingress TCAM space is allocated for IPv4 FEX Port QoS. ingressIpv4FexPortQosLite(155) indicates that ingress TCAM space is allocated for IPv4 FEX Port QoS (Lite). ingressIpv6FexPortQos(156) indicates that ingress TCAM space is allocated for IPv6 FEX Port QoS. ingressMacFexPortQos(157) indicates that ingress TCAM space is allocated for MAC FEX Port QoS. ingressIpv4Vacl(158) indicates that ingress TCAM space is allocated for IPv4 VACL. ingressIpv6Vacl(159) indicates that ingress TCAM space is allocated for IPv6 VACL. ingressMacVacl(160) indicates that ingress TCAM space is allocated for MAC VACL. ingressIpv4VlanQos(161) indicates that ingress TCAM space is allocated for IPv4 VLAN QoS. ingressIpv4VlanQosLite(162) indicates that ingress TCAM space is allocated for IPv4 VLAN QoS (Lite). ingressIpv6VlanQos(163) indicates that ingress TCAM space is allocated for IPv6 VLAN QoS. ingressMacVlanQos(164) indicates that ingress TCAM space is allocated for MAC VLAN QoS. ingressIpv4Racl(165) indicates that ingress TCAM space is allocated for IPv4 RACL. ingressIpv6Racl(166) indicates that ingress TCAM space is allocated for IPv6 RACL. ingressIpv4L3Qos(167) indicates that ingress TCAM space is allocated for IPv4 L3 QoS. ingressIPv4L3QosLite(168) indicates that ingress TCAM space is allocated for IPv4 L3 QoS (Lite). ingressIPv6L3Qos(169) indicates that ingress TCAM space is allocated for IPv6 L3 QoS. ingressMacL3Qos(170) indicates that ingress TCAM space is allocated for MAC L3 QoS. ingressFlowCounters(171) indicates that TCAM space is allocated for ingress Flow Counters. ingressSviCounters(172) indicates that TCAM space is allocated for Ingress SVI Counters. egressIpv4Vacl(173) indicates that egress TCAM space is allocated for IPv4 VACL. egressIpv6Vacl(174) indicates that egress TCAM space is allocated for IPv6 VACL. egressMacVacl(175) indicates that egress TCAM space is allocated for MAC VACL. egressIpv4Qos(176) indicates that egress TCAM space is allocated for IPv4 QoS. egressIpv4QosLite(177) indicates that egress TCAM space is allocated for IPv4 QoS Lite. egressIpv6Qos(178) indicates that egress TCAM space is allocated for IPv6 QoS. egressMacQos(179) indicates that egress TCAM space is allocated for MAC QoS. rplusIngressEgressIpv4Qos(180) indicates that TCAM space is allocated for RPLUS Ingress/Egress IPv4 QoS. redirect(181) indicates that TCAM space is allocated for Redirect. rplusIngressEgressIpv4QosLite(182) indicates that TCAM space is allocated for RPLUS Ingress/Egress IPv4 QoS Lite. rplusIngressEgressIpv6Qos(183) indicates that TCAM space is allocated for Ingress/Egress IPv6 QoS. rplusIngressEgressMacQos(184) indicates that TCAM space is allocated for Ingress/Egress MAC QoS. egressIpv4Racl(185) indicates that egress TCAM space is allocated for IPv4 RACL. egressIpv6Racl(186) indicates that egress TCAM space is allocated for IPv6 RACL. egressFlowCounters(187) indicates that TCAM space is allocated for Egress Flow Counters. ingressNsIpv4PortQos(188) indicates that ingress TCAM space is allocated for NS IPv4 Port QoS. ingressNsIpv6PortQos(189) indicates that ingress TCAM space is allocated for NS IPv6 Port QoS. ingressNsMTCAM_MIB.myacPortQos(190) indicates that ingress TCAM space is allocated for NS MAC Port QoS. ingressNsIpv4VlanQos(191) indicates that ingress TCAM space is allocated for NS IPv4 VLAN QoS. ingressNsIpv6VlanQos(192) indicates that ingress TCAM space is allocated for NS IPv6 VLAN QoS. ingressNsMacVlanQos(193) indicates that ingress TCAM space is allocated for NS MAC VLAN QoS. ingressNsIpv4L3Qos(194) indicates that ingress TCAM space is allocated for NS IPv4 L3 QoS. ingressNsIpv6L3Qos(195) indicates that ingress TCAM space is allocated for NS IPv6 L3 QoS. vpcConvergence(196) indicates that TCAM space is allocated for VPC Convergence. ipsgSmacIpBindingTable(197) indicates that TCAM space is allocated for IPSG SMAC-IP binding table. openflowAcl(198) indicates that TCAM space is allocated for OPENFLOW ACL. openflowIpv6Acl(199) indicates that TCAM space is allocated for OPENFLOW IPV6 ACL. ingressEtherAcl(200) indicates that ingress TCAM space is allocated for Ether ACL. mplsFeature(201) indicates that TCAM space is allocated for MPLS feature. ingressIpv4Qos(202) indicates that ingress TCAM space is allocated for IPv4 QoS. ingressIpv6Qos(203) indicates that ingress TCAM space is allocated for IPv6 QoS. ipv6Sup(204) indicates that TCAM space is allocated for IPV6 SUP. ingressIpv4Pbr(205) indicates that ingress TCAM space is allocated for IPv4 PBR. ingressIpv6Pbr(206) indicates that ingress TCAM space is allocated for IPv6 PBR. ingressIpv4PaclDoubleWide(207) indicates that ingress TCAM space is allocated for IPv4 PACL DoubleWide. arpAcl(208) indicates that TCAM space is allocated for ARP ACL. sflowNorthstarAcl(209) indicates that TCAM space is allocated for sFlow Northstar ACL. mcastBidir(210) indicates that TCAM space is allocated for mcast bidir. redirectTunnel(211) indicates that TCAM space is allocated for Redirect TUNNEL. ingressFcoeCounters(212) indicates that TCAM space is allocated for Ingress FCoE Counters. egressFcoeCounters(213) indicates that egress TCAM space is allocated for Egress FCoE Counters. spanSflowCombined(214) indicates that TCAM space is allocated for SPAN SFLOW combined. mcastPerformance(215) indicates that TCAM space is allocated for mcast performance. fhs(216) indicates that TCAM space is allocated for FHS. openflowLiteAcl(217) indicates that TCAM space is allocated for OPENFLOW LITE ACL. ipv6DestCompression(218) indicates that TCAM space is allocated for IPv6 Dest Compression. ingressIpv4RaclLite(219) indicates that TCAM space is allocated for Ingress IPv4 RACL Lite. ipv6SrcCompression(220) indicates that TCAM space is allocated for IPv6 Src Compression. ipv4RaclSpanUdf(221) indicates that TCAM space is allocated for IPV4 RACL SPAN UDF. ingressIpv4PortQosIntraTcamLite(222) indicates that TCAM space is allocated for Ingress IPv4 Port QoS (Intra-TCAM Lite). ingressIpv4L3QosIntraTcamLite(223) indicates that TCAM space is allocated for Ingress IPv4 L3 QoS (Intra-TCAM Lite). ingressIpv4VlanQosIntraTcamLite(224) indicates that TCAM space is allocated for Ingress IPv4 VLAN QoS (Intra-TCAM Lite). ipv4PaclSpanUdf(225) indicates that TCAM space is allocated for IPV4 PACL SPAN UDF. coppSystem(226) indicates that TCAM space is allocated for COPP SYSTEM. ingressIpv4PaclLite(227) indicates that TCAM space is allocated for ingress IPv4 PACL lite. ingressIpv4VaclLite(228) indicates that TCAM space is allocated for ingress IPv4 VACL lite. vxLanXConnect(229) indicates that TCAM space is allocated for VxLAN XConnect. dot1X(230) indicates that TCAM space is allocated for DOT1X. dot1XMultiAuth(231) indicates that TCAM space is allocated for DOT1X Multi Auth. ingressPaclAll(232) indicates that TCAM space is allocated for Ingress PACL ALL. ingressRaclAll(233) indicates that TCAM space is allocated for Ingress RACL ALL. ingressVaclAll(234) indicates that TCAM space is allocated for Ingress VACL ALL. ingressMacPqos(235) indicates that TCAM space is allocated for Ingress MAC PQOS. ingressIpv4Pqos(236) indicates that TCAM space is allocated for Ingress IPV4 PQOS. ingressIpv6Pqos(237) indicates that TCAM space is allocated for Ingress IPV6 PQOS. ingressPqos(238) indicates that TCAM space is allocated for Ingress PQOS. ingressMacVqos(239) indicates that TCAM space is allocated for Ingress MAC VQOS. ingressIpv4Vqos(240) indicates that TCAM space is allocated for Ingress IPV4 VQOS. ingressIpv6Vqos(241) indicates that TCAM space is allocated for Ingress IPV6 VQOS. ingressVqosAll(242) indicates that TCAM space is allocated for Ingress VQOS ALL. ingressIpv4L3qos(243) indicates that TCAM space is allocated for Ingress IPV4 L3QOS. ingressIpv6L3qos(244) indicates that TCAM space is allocated for Ingress IPV6 L3QOS. ingressL3qosAll(245) indicates that TCAM space is allocated for Ingress L3QOS ALL. ingressCopp(246) indicates that TCAM space is allocated for Ingress COPP. ingressMacSpan(247) indicates that TCAM space is allocated for Ingress MAC SPAN. ingressIpv4Span(248) indicates that TCAM space is allocated for Ingress IPV4 SPAN. ingressSpan(249) indicates that TCAM space is allocated for Ingress SPAN. ingressSpanAll(250) indicates that TCAM space is allocated for Ingress SPAN ALL. egressRaclAll(251) indicates that TCAM space is allocated for Egress RACL ALL. egressVaclAll(252) indicates that TCAM space is allocated for Egress VACL ALL. egressMacPortQos(253) indicates that TCAM space is allocated for Egress MAC Port QOS. egressIpv4PortQos(254) indicates that TCAM space is allocated for Egress IPV4 Port QOS. egressIv6PortQos(255) indicates that TCAM space is allocated for Egress IPv6 Port QOS. egressPortQos(256) indicates that TCAM space is allocated for Egress Port QOS. egressMacVlanQos(257) indicates that TCAM space is allocated for Egress MAC VLAN QOS. egressIpv4VlanQos(258) indicates that TCAM space is allocated for Egress IPV4 VLAN QOS. egressIpv6VlanQos(259) indicates that TCAM space is allocated for Egress IPV6 VLAN QOS. egressVlanQos(260) indicates that TCAM space is allocated for Egress VLAN QOS. egressIpv4L3Qos(261) indicates that TCAM space is allocated for Egress IPV4 L3 QOS. egressIpv6L3Qos(262) indicates that TCAM space is allocated for Egress IPV6 L3 QOS. egressL3QosAll(263) indicates that TCAM space is allocated for Egress L3 QOS ALL. egressMacSpan(264) indicates that TCAM space is allocated for Egress MAC SPAN. egressIpv4Span(265) indicates that TCAM space is allocated for Egress IPV4 SPAN. egressIpv6Span(266) indicates that TCAM space is allocated for Egress IPV6 SPAN. egressSpanAll(267) indicates that TCAM space is allocated for Egress SPAN ALL. dhcp(268) indicates that TCAM space is allocated for DHCP. labelLblA(269) indicates that TCAM space is allocated for Label LBL A, Ingress-Physical interface-PACL,PQOS. labelLblB(270) indicates that TCAM space is allocated for Label LBL B, Ingress-Logical interface-PACL,PQOS. labelLblD(271) indicates that TCAM space is allocated for Label LBL D, Ingress-Physical interface-RACL,L3QOS. labelLblE(272) indicates that TCAM space is allocated for Label LBL E, Ingress-Logical interface-RACL,L3QOS. labelLblF(273) indicates that TCAM space is allocated for Label LBL F, Egress-Physical interface-RACL,L3QOS. labelLblG(274) indicates that TCAM space is allocated for Label LBL G, Egress-Logical interface-RACL,L3QOS. labelLblH(275) indicates that TCAM space is allocated for Label LBL H, Ingress-VLAN-VACL,VQOS. labelLblI(276) indicates that TCAM space is allocated for Label LBL I, Egress-VLAN-VACL,VQOS. labelLblK(277) indicates that TCAM space is allocated for Label LBL K, Ingress-All interface-DHCP. ingressSupAll(278) indicates that TCAM space is allocated for Ingress SUP ALL. egressSupAll(279) indicates that TCAM space is allocated for Egress SUP ALL. ingressVlanSpan(280) indicates that TCAM space is allocated for Ingress Vlan SPAN. ingressNetflow(281) indicates that TCAM space is allocated for Ingress Netflow. ingressCntAcl(282) indicates that TCAM space is allocated for Ingress CNTACL. egressCntAcl(283) indicates that TCAM space is allocated for Egress CNTACL. ingressHwTelemetry(284) indicates that TCAM space is allocated for Ingress HW-TELEMETRY. labelLblAv1(285) indicates that TCAM space is allocated for Label LBL A. labelLblBv1(286) indicates that TCAM space is allocated for Label LBL B. labelLblCv1(287) indicates that TCAM space is allocated for Label LBL C. labelLblDv1(288) indicates that TCAM space is allocated for Label LBL D. labelLblEv1(289) indicates that TCAM space is allocated for Label LBL E. labelLblFv1(290) indicates that TCAM space is allocated for Label LBL F. labelLblGv1(291) indicates that TCAM space is allocated for Label LBL G. labelLblHv1(292) indicates that TCAM space is allocated for Label LBL H. labelLblIv1(293) indicates that TCAM space is allocated for Label LBL I. labelLblJv1(294) indicates that TCAM space is allocated for Label LBL J. labelLblKv1(295) indicates that TCAM space is allocated for Label LBL K. labelLblLv1(296) indicates that TCAM space is allocated for Label LBL L. labelLblMv1(297) indicates that TCAM space is allocated for Label LBL M. labelLblNv1(298) indicates that TCAM space is allocated for Label LBL N. labelLblOv1(299) indicates that TCAM space is allocated for Label LBL O. labelLblPv1(300) indicates that TCAM space is allocated for Label LBL P. labelLblQv1(301) indicates that TCAM space is allocated for Label LBL Q. labelLblRv1(302) indicates that TCAM space is allocated for Label LBL R. ingressNetflowAnalytics(303) indicates that TCAM space is allocated for Ingress Netflow/Analytics. ingressNatOutside(304) indicates that TCAM space is allocated for Ingress NAT OUTSIDE. ingressNatInside(305) indicates that TCAM space is allocated for Ingress NAT INSIDE. ingressL2L3QosAll(306) indicates that TCAM space is allocated for Ingress L2 L3 QOS ALL. natRewriteTable(307) indicates that TCAM space is allocated for NAT Rewrite Table. tcpAwareNat(308) indicates that TCAM space is allocated for TCP Aware NAT. ingressNetflowSvi(309) indicates that TCAM space is allocated for Ingress Netflow SVI. ingressIpv6Span(310) indicates that TCAM space is allocated for Ingress IPV6 SPAN. ingressFlowPathTracerIpv4(311) indicates that TCAM space is allocated for Ingress Flow Path Tracer IPV4. ingressFlowPathTracerIpv6(312) indicates that TCAM space is allocated for Ingress Flow Path Tracer IPV6. analyticsFilterTcam(313) indicates that TCAM space is allocated for Analytics Filter TCAM. egressNetflow(314) indicates that TCAM space is allocated for Egress Netflow. egressNetflowL2(315) indicates that TCAM space is allocated for Egress Netflow L2. egressNetflowSvi(316) indicates that TCAM space is allocated for Egress Netflow SVI.")
_CseTcamResourceDescr_Type = SnmpAdminString
_CseTcamResourceDescr_Object = MibTableColumn
cseTcamResourceDescr = _CseTcamResourceDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9, 1, 1, 2),
    _CseTcamResourceDescr_Type()
)
cseTcamResourceDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseTcamResourceDescr.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamResourceDescr.setDescription("The short description of the resource type.")
_CseTcamResourceUsed_Type = Unsigned32
_CseTcamResourceUsed_Object = MibTableColumn
cseTcamResourceUsed = _CseTcamResourceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9, 1, 1, 3),
    _CseTcamResourceUsed_Type()
)
cseTcamResourceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseTcamResourceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamResourceUsed.setDescription("The amount of TCAM resource has been used up for this resource type.")
_CseTcamResourceTotal_Type = Unsigned32
_CseTcamResourceTotal_Object = MibTableColumn
cseTcamResourceTotal = _CseTcamResourceTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 9, 1, 1, 4),
    _CseTcamResourceTotal_Type()
)
cseTcamResourceTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseTcamResourceTotal.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamResourceTotal.setDescription("The total amount of TCAM resource is allocated for this resource type.")
_CseMet_ObjectIdentity = ObjectIdentity
cseMet = _CseMet_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10)
)
_CseMetUsageTable_Object = MibTable
cseMetUsageTable = _CseMetUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cseMetUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cseMetUsageTable.setDescription("This table contains the resource usage of MET (Multicast Expansion Table) in the device.")
_CseMetUsageEntry_Object = MibTableRow
cseMetUsageEntry = _CseMetUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10, 1, 1)
)
cseMetUsageEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SWITCH-ENGINE-MIB", "cseMetIndex"),
)
if mibBuilder.loadTexts:
    cseMetUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseMetUsageEntry.setDescription("Each row contains the total number of entries in each MET, the number of free entries in unallocated as well as allocated space of the MET. Each row represents MET data maintained by each module (identified by its entPhysicalIndex) which is capable of this feature.")
_CseMetIndex_Type = Unsigned32
_CseMetIndex_Object = MibTableColumn
cseMetIndex = _CseMetIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10, 1, 1, 1),
    _CseMetIndex_Type()
)
cseMetIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseMetIndex.setStatus("current")
if mibBuilder.loadTexts:
    cseMetIndex.setDescription("A value uniquely identifies a MET in a module.")
_CseMetTotalEntries_Type = Unsigned32
_CseMetTotalEntries_Object = MibTableColumn
cseMetTotalEntries = _CseMetTotalEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10, 1, 1, 2),
    _CseMetTotalEntries_Type()
)
cseMetTotalEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseMetTotalEntries.setStatus("current")
if mibBuilder.loadTexts:
    cseMetTotalEntries.setDescription("The total number of entries in this MET.")
_CseMetUnallocatedSpcFreeEntries_Type = Unsigned32
_CseMetUnallocatedSpcFreeEntries_Object = MibTableColumn
cseMetUnallocatedSpcFreeEntries = _CseMetUnallocatedSpcFreeEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10, 1, 1, 3),
    _CseMetUnallocatedSpcFreeEntries_Type()
)
cseMetUnallocatedSpcFreeEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseMetUnallocatedSpcFreeEntries.setStatus("current")
if mibBuilder.loadTexts:
    cseMetUnallocatedSpcFreeEntries.setDescription("The number of free entries reside in unallocated space of this MET.")
_CseMetAllocatedSpcFreeEntries_Type = Unsigned32
_CseMetAllocatedSpcFreeEntries_Object = MibTableColumn
cseMetAllocatedSpcFreeEntries = _CseMetAllocatedSpcFreeEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 1, 10, 1, 1, 4),
    _CseMetAllocatedSpcFreeEntries_Type()
)
cseMetAllocatedSpcFreeEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseMetAllocatedSpcFreeEntries.setStatus("current")
if mibBuilder.loadTexts:
    cseMetAllocatedSpcFreeEntries.setDescription("The number of free entries reside in allocated space of this MET.")
_CseMIBNotifications_ObjectIdentity = ObjectIdentity
cseMIBNotifications = _CseMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 2)
)
_CseMIBConformance_ObjectIdentity = ObjectIdentity
cseMIBConformance = _CseMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3)
)
_CseMIBCompliances_ObjectIdentity = ObjectIdentity
cseMIBCompliances = _CseMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1)
)
_CseMIBGroups_ObjectIdentity = ObjectIdentity
cseMIBGroups = _CseMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2)
)
cseL3StatsEntry.registerAugmentions(
    ("CISCO-SWITCH-ENGINE-MIB",
     "cseStatsFlowEntry")
)
cseStatsFlowEntry.setIndexNames(*cseL3StatsEntry.getIndexNames())

# Managed Objects groups

cseStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 1)
)
cseStatisticsGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseL2ForwardedLocalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2ForwardedLocalOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2ForwardedTotalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2NewAddressLearns"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2AddrLearnFailures"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2DstAddrLookupMisses"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3SwitchedTotalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3SwitchedTotalOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3CandidateFlowHits"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3EstablishedFlowHits"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3ActiveFlows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3FlowLearnFailures"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3IntFlowInvalids"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3ExtFlowInvalids"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOverflowForwardedLocalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCForwardedLocalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOverflowForwardedTotalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCForwardedTotalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOverflowIpPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCIpPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOverflowIpxPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCIpxPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOverflowAssignedProtoPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCAssignedProtoPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOverflowOtherProtoPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2HCOtherProtoPkts"))
)
if mibBuilder.loadTexts:
    cseStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseStatisticsGroup.setDescription("A collection of objects providing switch engine statistics.")

cseStatisticsGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 2)
)
cseStatisticsGroup2.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatsFlowAged"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatsFlowPurged"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatsFlowParityFail"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCacheUtilization"))
)
if mibBuilder.loadTexts:
    cseStatisticsGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cseStatisticsGroup2.setDescription("A collection of objects providing switch engine statistics on aged/purged flows, and the cache utilizations.")

cseVlanStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 3)
)
cseVlanStatisticsGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanInPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanInOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanOutPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanOutOctets"))
)
if mibBuilder.loadTexts:
    cseVlanStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseVlanStatisticsGroup.setDescription("A collection of objects providing per-vlan switch engine statistics, if supported.")

cseRouterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 4)
)
cseRouterGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseRouterFlowMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterName"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterStatic"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticRouterOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticRouterName"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticRouterType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticRouterStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterIpxFlowMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticIpxRouterOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticIpxRouterName"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStaticIpxRouterStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterProtocol"))
)
if mibBuilder.loadTexts:
    cseRouterGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseRouterGroup.setDescription("A collection of objects providing information on routers which are used to support layer 3 switching in the system.")

cseFlowMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 5)
)
cseFlowMgmtGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowEstablishedAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowFastAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowFastAgePktThreshold"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowIPXEstablishedAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMaxQueries"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryTransport"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQuerySource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQuerySourceMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryDestination"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryDestinationMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryRouterIndex"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultingRows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultTotalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultTotalOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultAvgDuration"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultAvgIdle"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryCreateTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataSrcMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataDstMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataEncapType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataStaticFlow"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataDestination"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataDestVlan"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataIpQOS"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataIpQOSPolicy"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataWhenCreated"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataLastUsed"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowSwitchStatus"))
)
if mibBuilder.loadTexts:
    cseFlowMgmtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseFlowMgmtGroup.setDescription("A collection of objects providing information for determining the L3 flow switching performance in the switching engine. There may be some platform specific limitations when performing a SET on some of these objects. The following are valid for Catalyst 5000 platforms: - cseFlowEstablishedAgingTime has a default value of 256. - cseFlowFastAgePktThreshold can only be set to 1, 3, 7, 15, 31 or 63 packets. If the packet threshold is not configured to one of these values, it will be adjusted to the closest value. - cseFlowFastAgingTime can be set to only values that are multiples of 8 in the range (0..128). If it is set to a value that is not multiple of 8, then the closest value that is a multiple of 8 will take effect. The default value for fast aging time is 32 seconds. (i.e. less than cseFlowFastAgePktThreshold number of packets were switched within 32 seconds after the an L3 flow entry was established). - cseFlowIPXEstablishedAgingTime has a default value of 256. cseFlowMgmtGroup object is superseded by cseFlowMgmtGroupRev1.")

cseNetflowLSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 6)
)
cseNetflowLSGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportHost"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportTransportNumber"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataSourceMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataDest"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataDestMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataProtocol"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataFilterSelection"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportNDEVersionNumber"))
)
if mibBuilder.loadTexts:
    cseNetflowLSGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseNetflowLSGroup.setDescription("A collection of objects providing information on the Netflow LAN switching Data Export feature, if supported. cseNetflowLSGroup object is superseded by cseNDESingleFilterGroupRev1.")

cseProtocolFilterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 7)
)
cseProtocolFilterGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterPortAdminStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterPortOperStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2IpPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2IpxPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2AssignedProtoPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL2OtherProtoPkts"))
)
if mibBuilder.loadTexts:
    cseProtocolFilterGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterGroup.setDescription("A collection of objects providing information on the Protocol filter feature, if supported.")

cseFlowMcastMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 8)
)
cseFlowMcastMgmtGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMaxQueries"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQuerySrc"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryGrp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQuerySrcVlan"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryRtrIndex"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQuerySkipNFlows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryTotalFlows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryRows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryCreateTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultSrc"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultGrp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultSrcVlan"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultRtrIp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultRtrMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultCreatedTS"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultLastUsedTS"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultDstVlans"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastSwitchStatus"))
)
if mibBuilder.loadTexts:
    cseFlowMcastMgmtGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseFlowMcastMgmtGroup.setDescription("A collection of objects for querying IP multicast flows stored in hardware switching cache. cseFlowMcastMgmtGroup object is superseded by cseFlowMcastMgmtGroup1.")

cseUcastCachePurgeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 9)
)
cseUcastCachePurgeGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheFlowType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheTransport"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheDest"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheDestMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheSrcMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheRtrIp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCacheResult"))
)
if mibBuilder.loadTexts:
    cseUcastCachePurgeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseUcastCachePurgeGroup.setDescription("A collection of objects providing IP/IPX unicast flow cache purging function.")

cseMcastCachePurgeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 10)
)
cseMcastCachePurgeGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheFlowType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheGrp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheSrc"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheRtrIp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCacheResult"))
)
if mibBuilder.loadTexts:
    cseMcastCachePurgeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseMcastCachePurgeGroup.setDescription("A collection of objects providing IP multicast flow cache purge function.")

cseFlowMgmtOperStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 11)
)
cseFlowMgmtOperStatusGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowOperEstablishedAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowOperFastAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowOperFastAgePktThreshold"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowOperIPXAgingTime"))
)
if mibBuilder.loadTexts:
    cseFlowMgmtOperStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMgmtOperStatusGroup.setDescription("A collection of objects providing operating status information on aging time for flows used in L3 switching.")

cse4kVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 12)
)
cse4kVlanGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultDstVlans2k"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultDstVlans3k"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultDstVlans4k"))
)
if mibBuilder.loadTexts:
    cse4kVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    cse4kVlanGroup.setDescription("A collection of objects providing information for VLANS with VlanIndex from 1024 to 4095.")

cseNDEMandatoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 13)
)
cseNDEMandatoryGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterSupport"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportNDEVersionNumber"))
)
if mibBuilder.loadTexts:
    cseNDEMandatoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseNDEMandatoryGroup.setDescription("A collection of objects providing information on the type of filter support, status and the version of NDE used.")

cseNDESingleFilterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 14)
)
cseNDESingleFilterGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportHost"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportTransportNumber"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataSourceMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataDest"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataDestMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataProtocol"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataFilterSelection"))
)
if mibBuilder.loadTexts:
    cseNDESingleFilterGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cseNDESingleFilterGroup.setDescription("A collection of objects providing information on the Netflow LAN switching Data Export feature, with a single host and a single filter support. cseNDESingleFilterGroup object is superseded by cseNDESingleFilterGroupRev1.")

cseNDEMultipleFiltersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 15)
)
cseNDEMultipleFiltersGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterDataSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterDataSourceMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterDataDest"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterDataDestMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterDataProtocol"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterSelection"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSFilterStatus"))
)
if mibBuilder.loadTexts:
    cseNDEMultipleFiltersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseNDEMultipleFiltersGroup.setDescription("A collection of objects providing information on the Netflow LAN switching Data Export feature, with multiple filter support.")

cseFlowMgmtGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 16)
)
cseFlowMgmtGroupRev1.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowEstablishedAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowFastAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowFastAgePktThreshold"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowIPXEstablishedAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMaxQueries"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryTransport"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQuerySource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQuerySourceMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryDestination"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryDestinationMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryRouterIndex"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultingRows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultTotalPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultTotalOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultAvgDuration"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryResultAvgIdle"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryCreateTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQueryTotalFlows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataSrcMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataDstMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataEncapType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataStaticFlow"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataDestination"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataDestVlan"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataIpQOS"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataIpQOSPolicy"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataWhenCreated"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataLastUsed"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowDataOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowSwitchStatus"))
)
if mibBuilder.loadTexts:
    cseFlowMgmtGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMgmtGroupRev1.setDescription("A collection of objects providing information for determining the L3 flow switching performance in the switching engine. There may be some platform specific limitations when performing a SET on some of these objects. The following are valid for Catalyst 5000 platforms: - cseFlowEstablishedAgingTime has a default value of 256. - cseFlowFastAgePktThreshold can only be set to 1, 3, 7, 15, 31 or 63 packets. If the packet threshold is not configured to one of these values, it will be adjusted to the closest value. - cseFlowFastAgingTime can be set to only values that are multiples of 8 in the range (0..128). If it is set to a value that is not multiple of 8, then the closest value that is a multiple of 8 will take effect. The default value for fast aging time is 32 seconds. (i.e. less than cseFlowFastAgePktThreshold number of packets were switched within 32 seconds after the an L3 flow entry was established). - cseFlowIPXEstablishedAgingTime has a default value of 256.")

cseL3ErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 17)
)
cseL3ErrorsGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseIpPlenErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseIpTooShortErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseIpCheckSumErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseIpxPlenErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseIpxTooShortErrors"))
)
if mibBuilder.loadTexts:
    cseL3ErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseL3ErrorsGroup.setDescription("A collection of objects providing the IP and IPX error statistics.")

cseBridgedFlowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 18)
)
cseBridgedFlowGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseFlowBridgedFlowStatsEnable")
)
if mibBuilder.loadTexts:
    cseBridgedFlowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseBridgedFlowGroup.setDescription("A collection of objects control the reporting of intra-vlan bridged flow statistics.")

cseVlanStatisticsExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 19)
)
cseVlanStatisticsExtGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanInUnicastPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanInUnicastOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanOutUnicastPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3VlanOutUnicastOctets"))
)
if mibBuilder.loadTexts:
    cseVlanStatisticsExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseVlanStatisticsExtGroup.setDescription("A collection of objects providing additional per-vlan switch engine statistics, if supported.")

cseProtocolFilterExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 20)
)
cseProtocolFilterExtGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterEnable")
)
if mibBuilder.loadTexts:
    cseProtocolFilterExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseProtocolFilterExtGroup.setDescription("A collection of objects providing additional information on the Protocol filter feature, if supported.")

cseFlowMgmtExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 21)
)
cseFlowMgmtExtGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowIPFlowMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowIPXFlowMask"))
)
if mibBuilder.loadTexts:
    cseFlowMgmtExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMgmtExtGroup.setDescription("A collection of objects providing additional information on the L3 flow switching in the switching engine.")

cseFlowMgmtExtGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 22)
)
cseFlowMgmtExtGroup1.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowLongAgingTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowExcludeProtocol"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowExcludeStatus"))
)
if mibBuilder.loadTexts:
    cseFlowMgmtExtGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMgmtExtGroup1.setDescription("A collection of objects providing additional information on the L3 flow switching in the switching engine.")

cseNDEReportGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 23)
)
cseNDEReportGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseNetFlowIfIndexEnable")
)
if mibBuilder.loadTexts:
    cseNDEReportGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseNDEReportGroup.setDescription("A collection of objects providing the configuration on NDE ifIndex report feature.")

cseStatisticsFlowGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 24)
)
cseStatisticsFlowGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseFlowTotalFlows")
)
if mibBuilder.loadTexts:
    cseStatisticsFlowGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseStatisticsFlowGroup.setDescription("A collection of object providing switch engine statistics on total number of installed flows.")

cseFlowMgmtExtGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 25)
)
cseFlowMgmtExtGroup2.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseFlowQuerySkipNFlows")
)
if mibBuilder.loadTexts:
    cseFlowMgmtExtGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMgmtExtGroup2.setDescription("A collection of objects providing additional information on the L3 flow switching in the switching engine.")

cseNDESingleFilterGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 26)
)
cseNDESingleFilterGroupRev1.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataSourceMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataDest"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataDestMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataProtocol"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowLSExportDataFilterSelection"))
)
if mibBuilder.loadTexts:
    cseNDESingleFilterGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cseNDESingleFilterGroupRev1.setDescription("A collection of objects providing information on the Netflow LAN switching Data Export feature, with a single filter support.")

cseCefFibAdjacencyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 27)
)
cseCefFibAdjacencyGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseCefFibAddrType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefFibDestIp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefFibDestIpMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefFibType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyAddrType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyNextHopIp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyNextHopMac"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyNextHopIfIndex"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyOctets"))
)
if mibBuilder.loadTexts:
    cseCefFibAdjacencyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseCefFibAdjacencyGroup.setDescription("A collection of objects providing FIB and adjacency information available in the device.")

cseCefAdjacencyEncapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 28)
)
cseCefAdjacencyEncapGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyEncap")
)
if mibBuilder.loadTexts:
    cseCefAdjacencyEncapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyEncapGroup.setDescription("A collection of object providing adjacency next hop encapsulation information available in the device.")

cseCefAdjacencyMTUGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 29)
)
cseCefAdjacencyMTUGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseCefAdjacencyMTU")
)
if mibBuilder.loadTexts:
    cseCefAdjacencyMTUGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseCefAdjacencyMTUGroup.setDescription("A collection of object providing adjacency next hop MTU information available in the device.")

cseTcamUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 30)
)
cseTcamUsageGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseTcamResourceDescr"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseTcamResourceUsed"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseTcamResourceTotal"))
)
if mibBuilder.loadTexts:
    cseTcamUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseTcamUsageGroup.setDescription("A collection of objects providing the resource usage information on TCAM available in the device.")

cseL3ErrorsLCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 31)
)
cseL3ErrorsLCGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseLCIpPlenErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseLCIpTooShortErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseLCIpCheckSumErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseLCIpxPlenErrors"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseLCIpxTooShortErrors"))
)
if mibBuilder.loadTexts:
    cseL3ErrorsLCGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseL3ErrorsLCGroup.setDescription("A collection of objects providing the IP and IPX error statistics.")

cseNetflowASInfoExportGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 32)
)
cseNetflowASInfoExportGroup.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowASInfoExportCtrl")
)
if mibBuilder.loadTexts:
    cseNetflowASInfoExportGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowASInfoExportGroup.setDescription("A collection of object providing AS number information export control.")

cseNetflowPerVlanIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 33)
)
cseNetflowPerVlanIfGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseNetflowPerVlanIfGlobalEnable"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNetflowPerVlanIfEnable"))
)
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseNetflowPerVlanIfGroup.setDescription("A collection of objects providing control of netflow entry creation per vlan.")

cseMetUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 34)
)
cseMetUsageGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseMetTotalEntries"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMetUnallocatedSpcFreeEntries"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMetAllocatedSpcFreeEntries"))
)
if mibBuilder.loadTexts:
    cseMetUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseMetUsageGroup.setDescription("A collection of objects providing MET utilization information.")

cseFlowMcastMgmtGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 35)
)
cseFlowMcastMgmtGroup1.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMaxQueries"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryMask"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQuerySrcVlan"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQuerySkipNFlows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryOwner"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryTotalFlows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryRows"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryStatus"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryCreateTime"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultSrcVlan"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultCreatedTS"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultLastUsedTS"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultPkts"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultOctets"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultDstVlans"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastSwitchStatus"))
)
if mibBuilder.loadTexts:
    cseFlowMcastMgmtGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastMgmtGroup1.setDescription("A collection of objects for querying IP multicast flows stored in hardware switching cache.")

cseFlowMcastRtrMgmtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 36)
)
cseFlowMcastRtrMgmtGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryRtrIndex"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultRtrIp"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultRtrMac"))
)
if mibBuilder.loadTexts:
    cseFlowMcastRtrMgmtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastRtrMgmtGroup.setDescription("A collection of objects for specifying the router based information while IP multicast flows stored in the hardware switching cache are queried.")

cseFlowMcastMgmtGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 37)
)
cseFlowMcastMgmtGroup2.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryMvrf"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryAddrType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQuerySource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastQueryGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultMvrf"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultAddrType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultSource"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultFlowType"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultHFlag1k2k"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastResultHFlag3k4k"))
)
if mibBuilder.loadTexts:
    cseFlowMcastMgmtGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cseFlowMcastMgmtGroup2.setDescription("A collection of objects for enhanced querying of IP multicast flows stored in hardware switching cache.")

cseCacheStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 38)
)
cseCacheStatisticsGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseCacheEntriesCreated"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCacheEntriesFailed"))
)
if mibBuilder.loadTexts:
    cseCacheStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseCacheStatisticsGroup.setDescription("A collection of objects providing switch engine statistics on the flow cache entries.")

cseL3SwitchedPktsPerSecGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 39)
)
cseL3SwitchedPktsPerSecGroup.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseL3SwitchedPktsPerSec"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3SwitchedAggrPktsPerSec"))
)
if mibBuilder.loadTexts:
    cseL3SwitchedPktsPerSecGroup.setStatus("current")
if mibBuilder.loadTexts:
    cseL3SwitchedPktsPerSecGroup.setDescription("A collection of objects providing switch engine statistics on total number of packets switched per second.")

cseStatisticsFlowGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 2, 40)
)
cseStatisticsFlowGroup1.setObjects(
    ("CISCO-SWITCH-ENGINE-MIB", "cseFlowTotalIpv4Flows")
)
if mibBuilder.loadTexts:
    cseStatisticsFlowGroup1.setStatus("current")
if mibBuilder.loadTexts:
    cseStatisticsFlowGroup1.setDescription("A collection of object providing switch engine statistics on total number of Ipv4 flow entries.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cseMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 1)
)
cseMIBCompliance.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance.setDescription("The compliance statement for the CISCO-SWITCH_ENGINE-MIB MIB.")

cseMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 2)
)
cseMIBCompliance2.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance2.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")

cseMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 3)
)
cseMIBCompliance3.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cse4kVlanGroup"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance3.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")

cseMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 4)
)
cseMIBCompliance4.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cse4kVlanGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMandatoryGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDESingleFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMultipleFiltersGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup2"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance4.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")

cseMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 5)
)
cseMIBCompliance5.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cse4kVlanGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMandatoryGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDESingleFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMultipleFiltersGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup2"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance5.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")

cseMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 6)
)
cseMIBCompliance6.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cse4kVlanGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMandatoryGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDESingleFilterGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMultipleFiltersGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup2"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtExtGroup2"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance6.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")

cseMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 7)
)
cseMIBCompliance7.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cse4kVlanGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMandatoryGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDESingleFilterGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMultipleFiltersGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup2"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtExtGroup2"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastRtrMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup2"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance7.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")

cseMIBCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 97, 3, 1, 8)
)
cseMIBCompliance8.setObjects(
      *(("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseRouterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseVlanStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseUcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseMcastCachePurgeGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtOperStatusGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cse4kVlanGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMandatoryGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDESingleFilterGroupRev1"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseNDEMultipleFiltersGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseProtocolFilterGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsGroup2"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMgmtExtGroup2"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastRtrMgmtGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseFlowMcastMgmtGroup2"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseCacheStatisticsGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseL3SwitchedPktsPerSecGroup"),
        ("CISCO-SWITCH-ENGINE-MIB", "cseStatisticsFlowGroup1"))
)
if mibBuilder.loadTexts:
    cseMIBCompliance8.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseMIBCompliance8.setDescription("The compliance statement for the CISCO-SWITCH-ENGINE-MIB MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SWITCH-ENGINE-MIB",
    **{"CiscoGauge64": CiscoGauge64,
       "ControlStatus": ControlStatus,
       "McastGroupIp": McastGroupIp,
       "FlowAddressComponent": FlowAddressComponent,
       "ciscoSwitchEngineMIB": ciscoSwitchEngineMIB,
       "cseMIBObjects": cseMIBObjects,
       "cseL2Objects": cseL2Objects,
       "cseL2StatsTable": cseL2StatsTable,
       "cseL2StatsEntry": cseL2StatsEntry,
       "cseL2ForwardedLocalPkts": cseL2ForwardedLocalPkts,
       "cseL2ForwardedLocalOctets": cseL2ForwardedLocalOctets,
       "cseL2ForwardedTotalPkts": cseL2ForwardedTotalPkts,
       "cseL2NewAddressLearns": cseL2NewAddressLearns,
       "cseL2AddrLearnFailures": cseL2AddrLearnFailures,
       "cseL2DstAddrLookupMisses": cseL2DstAddrLookupMisses,
       "cseL2IpPkts": cseL2IpPkts,
       "cseL2IpxPkts": cseL2IpxPkts,
       "cseL2AssignedProtoPkts": cseL2AssignedProtoPkts,
       "cseL2OtherProtoPkts": cseL2OtherProtoPkts,
       "cseL2StatsHCTable": cseL2StatsHCTable,
       "cseL2StatsHCEntry": cseL2StatsHCEntry,
       "cseL2HCOverflowForwardedLocalPkts": cseL2HCOverflowForwardedLocalPkts,
       "cseL2HCForwardedLocalPkts": cseL2HCForwardedLocalPkts,
       "cseL2HCOverflowForwardedTotalPkts": cseL2HCOverflowForwardedTotalPkts,
       "cseL2HCForwardedTotalPkts": cseL2HCForwardedTotalPkts,
       "cseL2HCOverflowIpPkts": cseL2HCOverflowIpPkts,
       "cseL2HCIpPkts": cseL2HCIpPkts,
       "cseL2HCOverflowIpxPkts": cseL2HCOverflowIpxPkts,
       "cseL2HCIpxPkts": cseL2HCIpxPkts,
       "cseL2HCOverflowAssignedProtoPkts": cseL2HCOverflowAssignedProtoPkts,
       "cseL2HCAssignedProtoPkts": cseL2HCAssignedProtoPkts,
       "cseL2HCOverflowOtherProtoPkts": cseL2HCOverflowOtherProtoPkts,
       "cseL2HCOtherProtoPkts": cseL2HCOtherProtoPkts,
       "cseFlow": cseFlow,
       "cseFlowEstablishedAgingTime": cseFlowEstablishedAgingTime,
       "cseFlowFastAgingTime": cseFlowFastAgingTime,
       "cseFlowFastAgePktThreshold": cseFlowFastAgePktThreshold,
       "cseRouterTable": cseRouterTable,
       "cseRouterEntry": cseRouterEntry,
       "cseRouterIndex": cseRouterIndex,
       "cseRouterFlowMask": cseRouterFlowMask,
       "cseRouterName": cseRouterName,
       "cseRouterStatic": cseRouterStatic,
       "cseRouterIpxFlowMask": cseRouterIpxFlowMask,
       "cseStaticExtRouterTable": cseStaticExtRouterTable,
       "cseStaticExtRouterEntry": cseStaticExtRouterEntry,
       "cseStaticRouterName": cseStaticRouterName,
       "cseStaticRouterOwner": cseStaticRouterOwner,
       "cseStaticRouterStatus": cseStaticRouterStatus,
       "cseStaticRouterType": cseStaticRouterType,
       "cseRouterVlanTable": cseRouterVlanTable,
       "cseRouterVlanEntry": cseRouterVlanEntry,
       "cseRouterMac": cseRouterMac,
       "cseRouterVlan": cseRouterVlan,
       "cseRouterProtocol": cseRouterProtocol,
       "cseFlowMaxQueries": cseFlowMaxQueries,
       "cseFlowQueryTable": cseFlowQueryTable,
       "cseFlowQueryEntry": cseFlowQueryEntry,
       "cseFlowQueryIndex": cseFlowQueryIndex,
       "cseFlowQueryMask": cseFlowQueryMask,
       "cseFlowQueryTransport": cseFlowQueryTransport,
       "cseFlowQuerySource": cseFlowQuerySource,
       "cseFlowQuerySourceMask": cseFlowQuerySourceMask,
       "cseFlowQueryDestination": cseFlowQueryDestination,
       "cseFlowQueryDestinationMask": cseFlowQueryDestinationMask,
       "cseFlowQueryRouterIndex": cseFlowQueryRouterIndex,
       "cseFlowQueryOwner": cseFlowQueryOwner,
       "cseFlowQueryResultingRows": cseFlowQueryResultingRows,
       "cseFlowQueryResultTotalPkts": cseFlowQueryResultTotalPkts,
       "cseFlowQueryResultTotalOctets": cseFlowQueryResultTotalOctets,
       "cseFlowQueryResultAvgDuration": cseFlowQueryResultAvgDuration,
       "cseFlowQueryResultAvgIdle": cseFlowQueryResultAvgIdle,
       "cseFlowQueryStatus": cseFlowQueryStatus,
       "cseFlowQueryCreateTime": cseFlowQueryCreateTime,
       "cseFlowQueryTotalFlows": cseFlowQueryTotalFlows,
       "cseFlowQuerySkipNFlows": cseFlowQuerySkipNFlows,
       "cseFlowDataTable": cseFlowDataTable,
       "cseFlowDataEntry": cseFlowDataEntry,
       "cseFlowDataIndex": cseFlowDataIndex,
       "cseFlowDataSrcMac": cseFlowDataSrcMac,
       "cseFlowDataDstMac": cseFlowDataDstMac,
       "cseFlowDataStaticFlow": cseFlowDataStaticFlow,
       "cseFlowDataEncapType": cseFlowDataEncapType,
       "cseFlowDataSource": cseFlowDataSource,
       "cseFlowDataDestination": cseFlowDataDestination,
       "cseFlowDataDestVlan": cseFlowDataDestVlan,
       "cseFlowDataIpQOS": cseFlowDataIpQOS,
       "cseFlowDataIpQOSPolicy": cseFlowDataIpQOSPolicy,
       "cseFlowDataWhenCreated": cseFlowDataWhenCreated,
       "cseFlowDataLastUsed": cseFlowDataLastUsed,
       "cseFlowDataPkts": cseFlowDataPkts,
       "cseFlowDataOctets": cseFlowDataOctets,
       "cseFlowSwitchControlTable": cseFlowSwitchControlTable,
       "cseFlowSwitchControlEntry": cseFlowSwitchControlEntry,
       "cseFlowSwitchProtocol": cseFlowSwitchProtocol,
       "cseFlowSwitchStatus": cseFlowSwitchStatus,
       "cseFlowMcastMaxQueries": cseFlowMcastMaxQueries,
       "cseFlowMcastQueryTable": cseFlowMcastQueryTable,
       "cseFlowMcastQueryEntry": cseFlowMcastQueryEntry,
       "cseFlowMcastQueryIndex": cseFlowMcastQueryIndex,
       "cseFlowMcastQueryMask": cseFlowMcastQueryMask,
       "cseFlowMcastQuerySrc": cseFlowMcastQuerySrc,
       "cseFlowMcastQueryGrp": cseFlowMcastQueryGrp,
       "cseFlowMcastQuerySrcVlan": cseFlowMcastQuerySrcVlan,
       "cseFlowMcastQueryRtrIndex": cseFlowMcastQueryRtrIndex,
       "cseFlowMcastQuerySkipNFlows": cseFlowMcastQuerySkipNFlows,
       "cseFlowMcastQueryOwner": cseFlowMcastQueryOwner,
       "cseFlowMcastQueryTotalFlows": cseFlowMcastQueryTotalFlows,
       "cseFlowMcastQueryRows": cseFlowMcastQueryRows,
       "cseFlowMcastQueryStatus": cseFlowMcastQueryStatus,
       "cseFlowMcastQueryCreateTime": cseFlowMcastQueryCreateTime,
       "cseFlowMcastQueryMvrf": cseFlowMcastQueryMvrf,
       "cseFlowMcastQueryAddrType": cseFlowMcastQueryAddrType,
       "cseFlowMcastQuerySource": cseFlowMcastQuerySource,
       "cseFlowMcastQueryGroup": cseFlowMcastQueryGroup,
       "cseFlowMcastResultTable": cseFlowMcastResultTable,
       "cseFlowMcastResultEntry": cseFlowMcastResultEntry,
       "cseFlowMcastResultIndex": cseFlowMcastResultIndex,
       "cseFlowMcastResultGrp": cseFlowMcastResultGrp,
       "cseFlowMcastResultSrc": cseFlowMcastResultSrc,
       "cseFlowMcastResultSrcVlan": cseFlowMcastResultSrcVlan,
       "cseFlowMcastResultRtrIp": cseFlowMcastResultRtrIp,
       "cseFlowMcastResultRtrMac": cseFlowMcastResultRtrMac,
       "cseFlowMcastResultCreatedTS": cseFlowMcastResultCreatedTS,
       "cseFlowMcastResultLastUsedTS": cseFlowMcastResultLastUsedTS,
       "cseFlowMcastResultPkts": cseFlowMcastResultPkts,
       "cseFlowMcastResultOctets": cseFlowMcastResultOctets,
       "cseFlowMcastResultDstVlans": cseFlowMcastResultDstVlans,
       "cseFlowMcastResultDstVlans2k": cseFlowMcastResultDstVlans2k,
       "cseFlowMcastResultDstVlans3k": cseFlowMcastResultDstVlans3k,
       "cseFlowMcastResultDstVlans4k": cseFlowMcastResultDstVlans4k,
       "cseFlowMcastResultMvrf": cseFlowMcastResultMvrf,
       "cseFlowMcastResultAddrType": cseFlowMcastResultAddrType,
       "cseFlowMcastResultGroup": cseFlowMcastResultGroup,
       "cseFlowMcastResultSource": cseFlowMcastResultSource,
       "cseFlowMcastResultFlowType": cseFlowMcastResultFlowType,
       "cseFlowMcastResultHFlag1k2k": cseFlowMcastResultHFlag1k2k,
       "cseFlowMcastResultHFlag3k4k": cseFlowMcastResultHFlag3k4k,
       "cseFlowMcastSwitchStatus": cseFlowMcastSwitchStatus,
       "cseFlowIPXEstablishedAgingTime": cseFlowIPXEstablishedAgingTime,
       "cseStaticIpxExtRouterTable": cseStaticIpxExtRouterTable,
       "cseStaticIpxExtRouterEntry": cseStaticIpxExtRouterEntry,
       "cseStaticIpxRouterName": cseStaticIpxRouterName,
       "cseStaticIpxRouterOwner": cseStaticIpxRouterOwner,
       "cseStaticIpxRouterStatus": cseStaticIpxRouterStatus,
       "cseFlowOperEstablishedAgingTime": cseFlowOperEstablishedAgingTime,
       "cseFlowOperFastAgingTime": cseFlowOperFastAgingTime,
       "cseFlowOperFastAgePktThreshold": cseFlowOperFastAgePktThreshold,
       "cseFlowOperIPXAgingTime": cseFlowOperIPXAgingTime,
       "cseBridgedFlowStatsCtrlTable": cseBridgedFlowStatsCtrlTable,
       "cseBridgedFlowStatsCtrlEntry": cseBridgedFlowStatsCtrlEntry,
       "cseBridgedFlowVlan": cseBridgedFlowVlan,
       "cseFlowBridgedFlowStatsEnable": cseFlowBridgedFlowStatsEnable,
       "cseFlowIPFlowMask": cseFlowIPFlowMask,
       "cseFlowIPXFlowMask": cseFlowIPXFlowMask,
       "cseFlowLongAgingTime": cseFlowLongAgingTime,
       "cseFlowExcludeTable": cseFlowExcludeTable,
       "cseFlowExcludeEntry": cseFlowExcludeEntry,
       "cseFlowExcludePort": cseFlowExcludePort,
       "cseFlowExcludeProtocol": cseFlowExcludeProtocol,
       "cseFlowExcludeStatus": cseFlowExcludeStatus,
       "cseFlowStatsTable": cseFlowStatsTable,
       "cseFlowStatsEntry": cseFlowStatsEntry,
       "cseFlowTotalFlows": cseFlowTotalFlows,
       "cseFlowTotalIpv4Flows": cseFlowTotalIpv4Flows,
       "cseNetflowLS": cseNetflowLS,
       "cseNetflowLSExportStatus": cseNetflowLSExportStatus,
       "cseNetflowLSExportHost": cseNetflowLSExportHost,
       "cseNetflowLSExportTransportNumber": cseNetflowLSExportTransportNumber,
       "cseNetflowLSExportDataSource": cseNetflowLSExportDataSource,
       "cseNetflowLSExportDataSourceMask": cseNetflowLSExportDataSourceMask,
       "cseNetflowLSExportDataDest": cseNetflowLSExportDataDest,
       "cseNetflowLSExportDataDestMask": cseNetflowLSExportDataDestMask,
       "cseNetflowLSExportDataProtocol": cseNetflowLSExportDataProtocol,
       "cseNetflowLSExportDataFilterSelection": cseNetflowLSExportDataFilterSelection,
       "cseNetflowLSExportNDEVersionNumber": cseNetflowLSExportNDEVersionNumber,
       "cseNetflowLSFilterSupport": cseNetflowLSFilterSupport,
       "cseNetflowLSFilterTable": cseNetflowLSFilterTable,
       "cseNetflowLSFilterEntry": cseNetflowLSFilterEntry,
       "cseNetflowLSFilterIndex": cseNetflowLSFilterIndex,
       "cseNetflowLSFilterDataSource": cseNetflowLSFilterDataSource,
       "cseNetflowLSFilterDataSourceMask": cseNetflowLSFilterDataSourceMask,
       "cseNetflowLSFilterDataDest": cseNetflowLSFilterDataDest,
       "cseNetflowLSFilterDataDestMask": cseNetflowLSFilterDataDestMask,
       "cseNetflowLSFilterDataProtocol": cseNetflowLSFilterDataProtocol,
       "cseNetflowLSFilterSelection": cseNetflowLSFilterSelection,
       "cseNetflowLSFilterStatus": cseNetflowLSFilterStatus,
       "cseNetFlowIfIndexEnable": cseNetFlowIfIndexEnable,
       "cseNetflowASInfoExportCtrl": cseNetflowASInfoExportCtrl,
       "cseNetflowPerVlanIfGlobalEnable": cseNetflowPerVlanIfGlobalEnable,
       "cseNetflowPerVlanIfCtrlTable": cseNetflowPerVlanIfCtrlTable,
       "cseNetflowPerVlanIfCtrlEntry": cseNetflowPerVlanIfCtrlEntry,
       "cseNetflowPerVlanIfCtrlVlan": cseNetflowPerVlanIfCtrlVlan,
       "cseNetflowPerVlanIfEnable": cseNetflowPerVlanIfEnable,
       "cseL3Objects": cseL3Objects,
       "cseL3StatsTable": cseL3StatsTable,
       "cseL3StatsEntry": cseL3StatsEntry,
       "cseL3SwitchedTotalPkts": cseL3SwitchedTotalPkts,
       "cseL3SwitchedTotalOctets": cseL3SwitchedTotalOctets,
       "cseL3CandidateFlowHits": cseL3CandidateFlowHits,
       "cseL3EstablishedFlowHits": cseL3EstablishedFlowHits,
       "cseL3ActiveFlows": cseL3ActiveFlows,
       "cseL3FlowLearnFailures": cseL3FlowLearnFailures,
       "cseL3IntFlowInvalids": cseL3IntFlowInvalids,
       "cseL3ExtFlowInvalids": cseL3ExtFlowInvalids,
       "cseL3SwitchedPktsPerSec": cseL3SwitchedPktsPerSec,
       "cseL3VlanStatsTable": cseL3VlanStatsTable,
       "cseL3VlanStatsEntry": cseL3VlanStatsEntry,
       "cseL3VlanIndex": cseL3VlanIndex,
       "cseL3VlanInPkts": cseL3VlanInPkts,
       "cseL3VlanInOctets": cseL3VlanInOctets,
       "cseL3VlanOutPkts": cseL3VlanOutPkts,
       "cseL3VlanOutOctets": cseL3VlanOutOctets,
       "cseL3VlanInUnicastPkts": cseL3VlanInUnicastPkts,
       "cseL3VlanInUnicastOctets": cseL3VlanInUnicastOctets,
       "cseL3VlanOutUnicastPkts": cseL3VlanOutUnicastPkts,
       "cseL3VlanOutUnicastOctets": cseL3VlanOutUnicastOctets,
       "cseStatsFlowTable": cseStatsFlowTable,
       "cseStatsFlowEntry": cseStatsFlowEntry,
       "cseStatsFlowAged": cseStatsFlowAged,
       "cseStatsFlowPurged": cseStatsFlowPurged,
       "cseStatsFlowParityFail": cseStatsFlowParityFail,
       "cseCacheUtilTable": cseCacheUtilTable,
       "cseCacheUtilEntry": cseCacheUtilEntry,
       "cseCacheUtilization": cseCacheUtilization,
       "cseCacheEntriesCreated": cseCacheEntriesCreated,
       "cseCacheEntriesFailed": cseCacheEntriesFailed,
       "cseErrorStatsTable": cseErrorStatsTable,
       "cseErrorStatsEntry": cseErrorStatsEntry,
       "cseIpPlenErrors": cseIpPlenErrors,
       "cseIpTooShortErrors": cseIpTooShortErrors,
       "cseIpCheckSumErrors": cseIpCheckSumErrors,
       "cseIpxPlenErrors": cseIpxPlenErrors,
       "cseIpxTooShortErrors": cseIpxTooShortErrors,
       "cseErrorStatsLCTable": cseErrorStatsLCTable,
       "cseErrorStatsLCEntry": cseErrorStatsLCEntry,
       "cseLCIpPlenErrors": cseLCIpPlenErrors,
       "cseLCIpTooShortErrors": cseLCIpTooShortErrors,
       "cseLCIpCheckSumErrors": cseLCIpCheckSumErrors,
       "cseLCIpxPlenErrors": cseLCIpxPlenErrors,
       "cseLCIpxTooShortErrors": cseLCIpxTooShortErrors,
       "cseL3SwitchedAggrPktsPerSec": cseL3SwitchedAggrPktsPerSec,
       "cseProtocolFilter": cseProtocolFilter,
       "cseProtocolFilterEnable": cseProtocolFilterEnable,
       "cseProtocolFilterPortTable": cseProtocolFilterPortTable,
       "cseProtocolFilterPortEntry": cseProtocolFilterPortEntry,
       "cseProtocolFilterPortProtocol": cseProtocolFilterPortProtocol,
       "cseProtocolFilterPortAdminStatus": cseProtocolFilterPortAdminStatus,
       "cseProtocolFilterPortOperStatus": cseProtocolFilterPortOperStatus,
       "cseUcastCache": cseUcastCache,
       "cseUcastCacheTable": cseUcastCacheTable,
       "cseUcastCacheEntry": cseUcastCacheEntry,
       "cseUcastCacheIndex": cseUcastCacheIndex,
       "cseUcastCacheFlowType": cseUcastCacheFlowType,
       "cseUcastCacheTransport": cseUcastCacheTransport,
       "cseUcastCacheDest": cseUcastCacheDest,
       "cseUcastCacheDestMask": cseUcastCacheDestMask,
       "cseUcastCacheSource": cseUcastCacheSource,
       "cseUcastCacheSrcMask": cseUcastCacheSrcMask,
       "cseUcastCacheRtrIp": cseUcastCacheRtrIp,
       "cseUcastCacheOwner": cseUcastCacheOwner,
       "cseUcastCacheStatus": cseUcastCacheStatus,
       "cseUcastCacheResult": cseUcastCacheResult,
       "cseMcastCache": cseMcastCache,
       "cseMcastCacheTable": cseMcastCacheTable,
       "cseMcastCacheEntry": cseMcastCacheEntry,
       "cseMcastCacheIndex": cseMcastCacheIndex,
       "cseMcastCacheFlowType": cseMcastCacheFlowType,
       "cseMcastCacheGrp": cseMcastCacheGrp,
       "cseMcastCacheSrc": cseMcastCacheSrc,
       "cseMcastCacheRtrIp": cseMcastCacheRtrIp,
       "cseMcastCacheOwner": cseMcastCacheOwner,
       "cseMcastCacheResult": cseMcastCacheResult,
       "cseMcastCacheStatus": cseMcastCacheStatus,
       "cseCef": cseCef,
       "cseCefFibTable": cseCefFibTable,
       "cseCefFibEntry": cseCefFibEntry,
       "cseCefFibIndex": cseCefFibIndex,
       "cseCefFibAddrType": cseCefFibAddrType,
       "cseCefFibDestIp": cseCefFibDestIp,
       "cseCefFibDestIpMask": cseCefFibDestIpMask,
       "cseCefFibType": cseCefFibType,
       "cseCefAdjacencyTable": cseCefAdjacencyTable,
       "cseCefAdjacencyEntry": cseCefAdjacencyEntry,
       "cseCefAdjacencyIndex": cseCefAdjacencyIndex,
       "cseCefAdjacencyAddrType": cseCefAdjacencyAddrType,
       "cseCefAdjacencyNextHopIp": cseCefAdjacencyNextHopIp,
       "cseCefAdjacencyNextHopMac": cseCefAdjacencyNextHopMac,
       "cseCefAdjacencyNextHopIfIndex": cseCefAdjacencyNextHopIfIndex,
       "cseCefAdjacencyType": cseCefAdjacencyType,
       "cseCefAdjacencyPkts": cseCefAdjacencyPkts,
       "cseCefAdjacencyOctets": cseCefAdjacencyOctets,
       "cseCefAdjacencyEncap": cseCefAdjacencyEncap,
       "cseCefAdjacencyMTU": cseCefAdjacencyMTU,
       "cseTcamUsage": cseTcamUsage,
       "cseTcamUsageTable": cseTcamUsageTable,
       "cseTcamUsageEntry": cseTcamUsageEntry,
       "cseTcamResourceType": cseTcamResourceType,
       "cseTcamResourceDescr": cseTcamResourceDescr,
       "cseTcamResourceUsed": cseTcamResourceUsed,
       "cseTcamResourceTotal": cseTcamResourceTotal,
       "cseMet": cseMet,
       "cseMetUsageTable": cseMetUsageTable,
       "cseMetUsageEntry": cseMetUsageEntry,
       "cseMetIndex": cseMetIndex,
       "cseMetTotalEntries": cseMetTotalEntries,
       "cseMetUnallocatedSpcFreeEntries": cseMetUnallocatedSpcFreeEntries,
       "cseMetAllocatedSpcFreeEntries": cseMetAllocatedSpcFreeEntries,
       "cseMIBNotifications": cseMIBNotifications,
       "cseMIBConformance": cseMIBConformance,
       "cseMIBCompliances": cseMIBCompliances,
       "cseMIBCompliance": cseMIBCompliance,
       "cseMIBCompliance2": cseMIBCompliance2,
       "cseMIBCompliance3": cseMIBCompliance3,
       "cseMIBCompliance4": cseMIBCompliance4,
       "cseMIBCompliance5": cseMIBCompliance5,
       "cseMIBCompliance6": cseMIBCompliance6,
       "cseMIBCompliance7": cseMIBCompliance7,
       "cseMIBCompliance8": cseMIBCompliance8,
       "cseMIBGroups": cseMIBGroups,
       "cseStatisticsGroup": cseStatisticsGroup,
       "cseStatisticsGroup2": cseStatisticsGroup2,
       "cseVlanStatisticsGroup": cseVlanStatisticsGroup,
       "cseRouterGroup": cseRouterGroup,
       "cseFlowMgmtGroup": cseFlowMgmtGroup,
       "cseNetflowLSGroup": cseNetflowLSGroup,
       "cseProtocolFilterGroup": cseProtocolFilterGroup,
       "cseFlowMcastMgmtGroup": cseFlowMcastMgmtGroup,
       "cseUcastCachePurgeGroup": cseUcastCachePurgeGroup,
       "cseMcastCachePurgeGroup": cseMcastCachePurgeGroup,
       "cseFlowMgmtOperStatusGroup": cseFlowMgmtOperStatusGroup,
       "cse4kVlanGroup": cse4kVlanGroup,
       "cseNDEMandatoryGroup": cseNDEMandatoryGroup,
       "cseNDESingleFilterGroup": cseNDESingleFilterGroup,
       "cseNDEMultipleFiltersGroup": cseNDEMultipleFiltersGroup,
       "cseFlowMgmtGroupRev1": cseFlowMgmtGroupRev1,
       "cseL3ErrorsGroup": cseL3ErrorsGroup,
       "cseBridgedFlowGroup": cseBridgedFlowGroup,
       "cseVlanStatisticsExtGroup": cseVlanStatisticsExtGroup,
       "cseProtocolFilterExtGroup": cseProtocolFilterExtGroup,
       "cseFlowMgmtExtGroup": cseFlowMgmtExtGroup,
       "cseFlowMgmtExtGroup1": cseFlowMgmtExtGroup1,
       "cseNDEReportGroup": cseNDEReportGroup,
       "cseStatisticsFlowGroup": cseStatisticsFlowGroup,
       "cseFlowMgmtExtGroup2": cseFlowMgmtExtGroup2,
       "cseNDESingleFilterGroupRev1": cseNDESingleFilterGroupRev1,
       "cseCefFibAdjacencyGroup": cseCefFibAdjacencyGroup,
       "cseCefAdjacencyEncapGroup": cseCefAdjacencyEncapGroup,
       "cseCefAdjacencyMTUGroup": cseCefAdjacencyMTUGroup,
       "cseTcamUsageGroup": cseTcamUsageGroup,
       "cseL3ErrorsLCGroup": cseL3ErrorsLCGroup,
       "cseNetflowASInfoExportGroup": cseNetflowASInfoExportGroup,
       "cseNetflowPerVlanIfGroup": cseNetflowPerVlanIfGroup,
       "cseMetUsageGroup": cseMetUsageGroup,
       "cseFlowMcastMgmtGroup1": cseFlowMcastMgmtGroup1,
       "cseFlowMcastRtrMgmtGroup": cseFlowMcastRtrMgmtGroup,
       "cseFlowMcastMgmtGroup2": cseFlowMcastMgmtGroup2,
       "cseCacheStatisticsGroup": cseCacheStatisticsGroup,
       "cseL3SwitchedPktsPerSecGroup": cseL3SwitchedPktsPerSecGroup,
       "cseStatisticsFlowGroup1": cseStatisticsFlowGroup1}
)
