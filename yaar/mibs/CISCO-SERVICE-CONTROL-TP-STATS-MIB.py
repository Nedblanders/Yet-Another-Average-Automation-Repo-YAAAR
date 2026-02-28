# SNMP MIB module (CISCO-SERVICE-CONTROL-TP-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SERVICE-CONTROL-TP-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:55 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoServiceControlTpStatsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 634)
)
if mibBuilder.loadTexts:
    ciscoServiceControlTpStatsMIB.setRevisions(
        ("2007-07-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoServiceControlTpStatsMIB.setLastUpdated("200707220000Z")
if mibBuilder.loadTexts:
    ciscoServiceControlTpStatsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoServiceControlTpStatsMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-excelsior-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoServiceControlTpStatsMIB.setDescription("This MIB provides information and statistics on the traffic processor(s) of a service control entity, which is a network element that monitors network traffic between network subscribers based on user configured policies. A service control entity uses traffic processor(s) for packet processing and flow handling in the host network. The traffic processor(s) data obtained from this MIB may also reflect the general load in the system.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSCTpStatsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSCTpStatsMIBNotifs = _CiscoSCTpStatsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 0)
)
_CiscoSCTpStatsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSCTpStatsMIBObjects = _CiscoSCTpStatsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1)
)
_CscTpTable_Object = MibTable
cscTpTable = _CscTpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1)
)
if mibBuilder.loadTexts:
    cscTpTable.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTable.setDescription("This table contains the traffic processor statistics.")
_CscTpEntry_Object = MibTableRow
cscTpEntry = _CscTpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1)
)
cscTpEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cscTpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscTpEntry.setDescription("This entry lists traffic data for packets and flows handled by the traffic processor, identified by the entPhysicalIndex for an entity with its entPhysicalClass equal to 'cpu' in ENTITY-MIB.")
_CscTpTotalHandledPackets_Type = Counter64
_CscTpTotalHandledPackets_Object = MibTableColumn
cscTpTotalHandledPackets = _CscTpTotalHandledPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 1),
    _CscTpTotalHandledPackets_Type()
)
cscTpTotalHandledPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalHandledPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalHandledPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalHandledPackets.setDescription("This object indicates the number of packets handled by this traffic processor since last restart. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalHandledFlows_Type = Counter64
_CscTpTotalHandledFlows_Object = MibTableColumn
cscTpTotalHandledFlows = _CscTpTotalHandledFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 2),
    _CscTpTotalHandledFlows_Type()
)
cscTpTotalHandledFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalHandledFlows.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalHandledFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cscTpTotalHandledFlows.setDescription("This object indicates the number of flows handled by this traffic processor since last restart. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpActiveFlows_Type = Gauge32
_CscTpActiveFlows_Object = MibTableColumn
cscTpActiveFlows = _CscTpActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 3),
    _CscTpActiveFlows_Type()
)
cscTpActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    cscTpActiveFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cscTpActiveFlows.setDescription("This object indicates the number of flows currently being handled by this traffic processor.")
_CscTpTcpActiveFlows_Type = Gauge32
_CscTpTcpActiveFlows_Object = MibTableColumn
cscTpTcpActiveFlows = _CscTpTcpActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 4),
    _CscTpTcpActiveFlows_Type()
)
cscTpTcpActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTcpActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTcpActiveFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cscTpTcpActiveFlows.setDescription("This object indicates the number of TCP flows currently being handled by this traffic processor.")
_CscTpUdpActiveFlows_Type = Gauge32
_CscTpUdpActiveFlows_Object = MibTableColumn
cscTpUdpActiveFlows = _CscTpUdpActiveFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 5),
    _CscTpUdpActiveFlows_Type()
)
cscTpUdpActiveFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpUdpActiveFlows.setStatus("current")
if mibBuilder.loadTexts:
    cscTpUdpActiveFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cscTpUdpActiveFlows.setDescription("This object indicates the number of UDP flows currently being handled by this traffic processor.")
_CscTpTotalBlockedPackets_Type = Counter32
_CscTpTotalBlockedPackets_Object = MibTableColumn
cscTpTotalBlockedPackets = _CscTpTotalBlockedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 6),
    _CscTpTotalBlockedPackets_Type()
)
cscTpTotalBlockedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalBlockedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalBlockedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalBlockedPackets.setDescription("This object indicates the number of packets discarded by this traffic processor due to application blocking rules. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalBlockedFlows_Type = Counter32
_CscTpTotalBlockedFlows_Object = MibTableColumn
cscTpTotalBlockedFlows = _CscTpTotalBlockedFlows_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 7),
    _CscTpTotalBlockedFlows_Type()
)
cscTpTotalBlockedFlows.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalBlockedFlows.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalBlockedFlows.setUnits("flows")
if mibBuilder.loadTexts:
    cscTpTotalBlockedFlows.setDescription("This object indicates the number of flows discarded by this traffic processor due to application blocking rules. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalBandwidthDiscardedPackets_Type = Counter32
_CscTpTotalBandwidthDiscardedPackets_Object = MibTableColumn
cscTpTotalBandwidthDiscardedPackets = _CscTpTotalBandwidthDiscardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 8),
    _CscTpTotalBandwidthDiscardedPackets_Type()
)
cscTpTotalBandwidthDiscardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalBandwidthDiscardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalBandwidthDiscardedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalBandwidthDiscardedPackets.setDescription("This object indicates the number of packets discarded by this traffic processor due to subscriber bandwidth limitations. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalWredDiscardedPackets_Type = Counter32
_CscTpTotalWredDiscardedPackets_Object = MibTableColumn
cscTpTotalWredDiscardedPackets = _CscTpTotalWredDiscardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 9),
    _CscTpTotalWredDiscardedPackets_Type()
)
cscTpTotalWredDiscardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalWredDiscardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalWredDiscardedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalWredDiscardedPackets.setDescription("This object indicates the number of packets discarded by this traffic processor due to congestion in the queues. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalFragments_Type = Counter64
_CscTpTotalFragments_Object = MibTableColumn
cscTpTotalFragments = _CscTpTotalFragments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 10),
    _CscTpTotalFragments_Type()
)
cscTpTotalFragments.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalFragments.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalFragments.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalFragments.setDescription("This object indicates the number of fragmented packets handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalNonIpPackets_Type = Counter64
_CscTpTotalNonIpPackets_Object = MibTableColumn
cscTpTotalNonIpPackets = _CscTpTotalNonIpPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 11),
    _CscTpTotalNonIpPackets_Type()
)
cscTpTotalNonIpPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalNonIpPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalNonIpPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalNonIpPackets.setDescription("This object indicates the number of non IP packets handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalIpChecksumErrPackets_Type = Counter32
_CscTpTotalIpChecksumErrPackets_Object = MibTableColumn
cscTpTotalIpChecksumErrPackets = _CscTpTotalIpChecksumErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 12),
    _CscTpTotalIpChecksumErrPackets_Type()
)
cscTpTotalIpChecksumErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalIpChecksumErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalIpChecksumErrPackets.setUnits("num-of-packets")
if mibBuilder.loadTexts:
    cscTpTotalIpChecksumErrPackets.setDescription("This object indicates the number of packets with IP checksum error handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalIpLengthErrPackets_Type = Counter32
_CscTpTotalIpLengthErrPackets_Object = MibTableColumn
cscTpTotalIpLengthErrPackets = _CscTpTotalIpLengthErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 13),
    _CscTpTotalIpLengthErrPackets_Type()
)
cscTpTotalIpLengthErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalIpLengthErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalIpLengthErrPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalIpLengthErrPackets.setDescription("This object indicates the number of packets with IP length error handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalIpBroadcastPackets_Type = Counter64
_CscTpTotalIpBroadcastPackets_Object = MibTableColumn
cscTpTotalIpBroadcastPackets = _CscTpTotalIpBroadcastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 14),
    _CscTpTotalIpBroadcastPackets_Type()
)
cscTpTotalIpBroadcastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalIpBroadcastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalIpBroadcastPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalIpBroadcastPackets.setDescription("This object indicates the number of IP broadcast packets handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalTTLErrPackets_Type = Counter32
_CscTpTotalTTLErrPackets_Object = MibTableColumn
cscTpTotalTTLErrPackets = _CscTpTotalTTLErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 15),
    _CscTpTotalTTLErrPackets_Type()
)
cscTpTotalTTLErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalTTLErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalTTLErrPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalTTLErrPackets.setDescription("This object indicates the number of packets with TTL error handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpTotalTcpUdpChksumErrPackets_Type = Counter32
_CscTpTotalTcpUdpChksumErrPackets_Object = MibTableColumn
cscTpTotalTcpUdpChksumErrPackets = _CscTpTotalTcpUdpChksumErrPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 16),
    _CscTpTotalTcpUdpChksumErrPackets_Type()
)
cscTpTotalTcpUdpChksumErrPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpTotalTcpUdpChksumErrPackets.setStatus("current")
if mibBuilder.loadTexts:
    cscTpTotalTcpUdpChksumErrPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cscTpTotalTcpUdpChksumErrPackets.setDescription("This object indicates the number of TCP/UDP packets with checksum error handled by this traffic processor. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")
_CscTpHandledPacketsRate_Type = Gauge32
_CscTpHandledPacketsRate_Object = MibTableColumn
cscTpHandledPacketsRate = _CscTpHandledPacketsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 17),
    _CscTpHandledPacketsRate_Type()
)
cscTpHandledPacketsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpHandledPacketsRate.setStatus("current")
if mibBuilder.loadTexts:
    cscTpHandledPacketsRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    cscTpHandledPacketsRate.setDescription("This object indicates the number of packets handled by this traffic processor per second.")
_CscTpHandledFlowsRate_Type = Gauge32
_CscTpHandledFlowsRate_Object = MibTableColumn
cscTpHandledFlowsRate = _CscTpHandledFlowsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 18),
    _CscTpHandledFlowsRate_Type()
)
cscTpHandledFlowsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpHandledFlowsRate.setStatus("current")
if mibBuilder.loadTexts:
    cscTpHandledFlowsRate.setUnits("flows per second")
if mibBuilder.loadTexts:
    cscTpHandledFlowsRate.setDescription("This object indicates the number of flow initiations per second on this traffic processor.")


class _CscTpFlowsCapacityUtilization_Type(Unsigned32):
    """Custom type cscTpFlowsCapacityUtilization based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CscTpFlowsCapacityUtilization_Type.__name__ = "Unsigned32"
_CscTpFlowsCapacityUtilization_Object = MibTableColumn
cscTpFlowsCapacityUtilization = _CscTpFlowsCapacityUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 19),
    _CscTpFlowsCapacityUtilization_Type()
)
cscTpFlowsCapacityUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpFlowsCapacityUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cscTpFlowsCapacityUtilization.setUnits("percent")
if mibBuilder.loadTexts:
    cscTpFlowsCapacityUtilization.setDescription("This object indicates the percentage of open flows on this traffic processor out of the maximum supported number of flows per traffic processor.")


class _CscTpServiceLoss_Type(Unsigned32):
    """Custom type cscTpServiceLoss based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_CscTpServiceLoss_Type.__name__ = "Unsigned32"
_CscTpServiceLoss_Object = MibTableColumn
cscTpServiceLoss = _CscTpServiceLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 1, 1, 20),
    _CscTpServiceLoss_Type()
)
cscTpServiceLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpServiceLoss.setStatus("current")
if mibBuilder.loadTexts:
    cscTpServiceLoss.setUnits("0.001 percent")
if mibBuilder.loadTexts:
    cscTpServiceLoss.setDescription("This object indicates the relative amount of service loss in this traffic processor, in units of 0.001%, since last restart.")
_CscTpStatsTrafficCountersTable_Object = MibTable
cscTpStatsTrafficCountersTable = _CscTpStatsTrafficCountersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 2)
)
if mibBuilder.loadTexts:
    cscTpStatsTrafficCountersTable.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCountersTable.setDescription("This table contains various traffic counters pertaining to traffic processing by the service control entity. These counters are defined, maintained and uniquely named by the service control entity hosted by traffic processor(s) at run time.")
_CscTpStatsTrafficCountersEntry_Object = MibTableRow
cscTpStatsTrafficCountersEntry = _CscTpStatsTrafficCountersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 2, 1)
)
cscTpStatsTrafficCountersEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpStatsTrafficCounterIndex"),
)
if mibBuilder.loadTexts:
    cscTpStatsTrafficCountersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCountersEntry.setDescription("This entry contains the traffic counter data for a specific traffic counter defined by the service control entity at run time. The service control entity is indicated by entPhysicalIndex in the ENTITY-MIB with entPhysicalClass of either 'module' or 'chassis'.")


class _CscTpStatsTrafficCounterIndex_Type(Unsigned32):
    """Custom type cscTpStatsTrafficCounterIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CscTpStatsTrafficCounterIndex_Type.__name__ = "Unsigned32"
_CscTpStatsTrafficCounterIndex_Object = MibTableColumn
cscTpStatsTrafficCounterIndex = _CscTpStatsTrafficCounterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 2, 1, 1),
    _CscTpStatsTrafficCounterIndex_Type()
)
cscTpStatsTrafficCounterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterIndex.setDescription("An index value that uniquely identifies the counter.")
_CscTpStatsTrafficCounterName_Type = SnmpAdminString
_CscTpStatsTrafficCounterName_Object = MibTableColumn
cscTpStatsTrafficCounterName = _CscTpStatsTrafficCounterName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 2, 1, 2),
    _CscTpStatsTrafficCounterName_Type()
)
cscTpStatsTrafficCounterName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterName.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterName.setDescription("This object indicates the human-readable name of this counter. The name is assigned by the service control entity when this counter is created at run time.")
_CscTpStatsTrafficCounterValue_Type = Counter64
_CscTpStatsTrafficCounterValue_Object = MibTableColumn
cscTpStatsTrafficCounterValue = _CscTpStatsTrafficCounterValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 2, 1, 3),
    _CscTpStatsTrafficCounterValue_Type()
)
cscTpStatsTrafficCounterValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterValue.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterValue.setDescription("This object indicates a 64 bit counter value. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of cscTpCounterDiscontinuityTime.")


class _CscTpStatsTrafficCounterType_Type(Integer32):
    """Custom type cscTpStatsTrafficCounterType based on Integer32"""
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
          ("bytes", 2),
          ("packets", 3))
    )


_CscTpStatsTrafficCounterType_Type.__name__ = "Integer32"
_CscTpStatsTrafficCounterType_Object = MibTableColumn
cscTpStatsTrafficCounterType = _CscTpStatsTrafficCounterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 2, 1, 4),
    _CscTpStatsTrafficCounterType_Type()
)
cscTpStatsTrafficCounterType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterType.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsTrafficCounterType.setDescription("Specifies the measurement unit of the traffic counters measured by cscTpStatsTrafficCounterValue and described by cscTpStatsTrafficCounterName. 'packets' : counts by packets 'bytes' : counts by bytes 'other' : none of the above.")
_CscTpCounterDiscontinuityTime_Type = TimeStamp
_CscTpCounterDiscontinuityTime_Object = MibScalar
cscTpCounterDiscontinuityTime = _CscTpCounterDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 1, 3),
    _CscTpCounterDiscontinuityTime_Type()
)
cscTpCounterDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cscTpCounterDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cscTpCounterDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of the traffic processors's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CiscoSCTpStatsMIBConform_ObjectIdentity = ObjectIdentity
ciscoSCTpStatsMIBConform = _CiscoSCTpStatsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2)
)
_CscTpStatsMIBCompliances_ObjectIdentity = ObjectIdentity
cscTpStatsMIBCompliances = _CscTpStatsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2, 1)
)
_CscTpStatsMIBGroups_ObjectIdentity = ObjectIdentity
cscTpStatsMIBGroups = _CscTpStatsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2, 2)
)

# Managed Objects groups

cscTpStatsMIBObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2, 2, 1)
)
cscTpStatsMIBObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalHandledPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalHandledFlows"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpActiveFlows"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTcpActiveFlows"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpUdpActiveFlows"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalBlockedPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalBlockedFlows"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalBandwidthDiscardedPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalWredDiscardedPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalFragments"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalNonIpPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalIpChecksumErrPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalIpLengthErrPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalIpBroadcastPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalTTLErrPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpTotalTcpUdpChksumErrPackets"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpHandledPacketsRate"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpHandledFlowsRate"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpFlowsCapacityUtilization"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpServiceLoss"))
)
if mibBuilder.loadTexts:
    cscTpStatsMIBObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsMIBObjectGroup.setDescription("This group is a collection of objects for traffic processor counters related to handling data.")

cscTpStatsMIBTrafficCntrsObjGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2, 2, 2)
)
cscTpStatsMIBTrafficCntrsObjGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpStatsTrafficCounterValue"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpStatsTrafficCounterName"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpStatsTrafficCounterType"))
)
if mibBuilder.loadTexts:
    cscTpStatsMIBTrafficCntrsObjGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscTpStatsMIBTrafficCntrsObjGroup.setDescription("This group is a collection of objects for general traffic processor counters.")

cscTpCounterDiscontinuityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2, 2, 3)
)
cscTpCounterDiscontinuityGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpCounterDiscontinuityTime")
)
if mibBuilder.loadTexts:
    cscTpCounterDiscontinuityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cscTpCounterDiscontinuityGroup.setDescription("A collection of objects providing information specific to traffic processor counter discontinuities.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cscTpStatsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 634, 2, 1, 1)
)
cscTpStatsMIBCompliance.setObjects(
      *(("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpStatsMIBObjectGroup"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpStatsMIBTrafficCntrsObjGroup"),
        ("CISCO-SERVICE-CONTROL-TP-STATS-MIB", "cscTpCounterDiscontinuityGroup"))
)
if mibBuilder.loadTexts:
    cscTpStatsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscTpStatsMIBCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SERVICE-CONTROL-TP-STATS-MIB",
    **{"ciscoServiceControlTpStatsMIB": ciscoServiceControlTpStatsMIB,
       "ciscoSCTpStatsMIBNotifs": ciscoSCTpStatsMIBNotifs,
       "ciscoSCTpStatsMIBObjects": ciscoSCTpStatsMIBObjects,
       "cscTpTable": cscTpTable,
       "cscTpEntry": cscTpEntry,
       "cscTpTotalHandledPackets": cscTpTotalHandledPackets,
       "cscTpTotalHandledFlows": cscTpTotalHandledFlows,
       "cscTpActiveFlows": cscTpActiveFlows,
       "cscTpTcpActiveFlows": cscTpTcpActiveFlows,
       "cscTpUdpActiveFlows": cscTpUdpActiveFlows,
       "cscTpTotalBlockedPackets": cscTpTotalBlockedPackets,
       "cscTpTotalBlockedFlows": cscTpTotalBlockedFlows,
       "cscTpTotalBandwidthDiscardedPackets": cscTpTotalBandwidthDiscardedPackets,
       "cscTpTotalWredDiscardedPackets": cscTpTotalWredDiscardedPackets,
       "cscTpTotalFragments": cscTpTotalFragments,
       "cscTpTotalNonIpPackets": cscTpTotalNonIpPackets,
       "cscTpTotalIpChecksumErrPackets": cscTpTotalIpChecksumErrPackets,
       "cscTpTotalIpLengthErrPackets": cscTpTotalIpLengthErrPackets,
       "cscTpTotalIpBroadcastPackets": cscTpTotalIpBroadcastPackets,
       "cscTpTotalTTLErrPackets": cscTpTotalTTLErrPackets,
       "cscTpTotalTcpUdpChksumErrPackets": cscTpTotalTcpUdpChksumErrPackets,
       "cscTpHandledPacketsRate": cscTpHandledPacketsRate,
       "cscTpHandledFlowsRate": cscTpHandledFlowsRate,
       "cscTpFlowsCapacityUtilization": cscTpFlowsCapacityUtilization,
       "cscTpServiceLoss": cscTpServiceLoss,
       "cscTpStatsTrafficCountersTable": cscTpStatsTrafficCountersTable,
       "cscTpStatsTrafficCountersEntry": cscTpStatsTrafficCountersEntry,
       "cscTpStatsTrafficCounterIndex": cscTpStatsTrafficCounterIndex,
       "cscTpStatsTrafficCounterName": cscTpStatsTrafficCounterName,
       "cscTpStatsTrafficCounterValue": cscTpStatsTrafficCounterValue,
       "cscTpStatsTrafficCounterType": cscTpStatsTrafficCounterType,
       "cscTpCounterDiscontinuityTime": cscTpCounterDiscontinuityTime,
       "ciscoSCTpStatsMIBConform": ciscoSCTpStatsMIBConform,
       "cscTpStatsMIBCompliances": cscTpStatsMIBCompliances,
       "cscTpStatsMIBCompliance": cscTpStatsMIBCompliance,
       "cscTpStatsMIBGroups": cscTpStatsMIBGroups,
       "cscTpStatsMIBObjectGroup": cscTpStatsMIBObjectGroup,
       "cscTpStatsMIBTrafficCntrsObjGroup": cscTpStatsMIBTrafficCntrsObjGroup,
       "cscTpCounterDiscontinuityGroup": cscTpCounterDiscontinuityGroup}
)
