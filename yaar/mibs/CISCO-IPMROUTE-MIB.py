# SNMP MIB module (CISCO-IPMROUTE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPMROUTE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:27 2026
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

(CounterBasedGauge64,) = mibBuilder.importSymbols(
    "HCNUM-TC",
    "CounterBasedGauge64")

(ipMRouteEntry,
 ipMRouteInterfaceEntry,
 ipMRouteNextHopEntry) = mibBuilder.importSymbols(
    "IPMROUTE-STD-MIB",
    "ipMRouteEntry",
    "ipMRouteInterfaceEntry",
    "ipMRouteNextHopEntry")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpMRouteMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIB.setRevisions(
        ("2005-03-07 00:00",
         "2000-12-22 00:00",
         "2000-05-15 00:00",
         "1999-02-08 00:00",
         "1996-10-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMIB.setLastUpdated("200503070000Z")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIB.setOrganization("ciscoSytems")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIB.setContactInfo(" cisco Systems, Inc. 170 Tasman Drive San Jose, CA EMail: cs-ipmulticast@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIB.setDescription("The MIB module for management of IP Multicast routing, but independent of the specific multicast routing protocol in use.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpMRouteMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpMRouteMIBObjects = _CiscoIpMRouteMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1)
)
_CiscoIpMRoute_ObjectIdentity = ObjectIdentity
ciscoIpMRoute = _CiscoIpMRoute_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1)
)
_CiscoIpMRouteNumberOfEntries_Type = Gauge32
_CiscoIpMRouteNumberOfEntries_Object = MibScalar
ciscoIpMRouteNumberOfEntries = _CiscoIpMRouteNumberOfEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 1),
    _CiscoIpMRouteNumberOfEntries_Type()
)
ciscoIpMRouteNumberOfEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteNumberOfEntries.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteNumberOfEntries.setDescription("Maintains a count of the number of entries in the ipMRouteTable.")
_CiscoIpMRouteTable_Object = MibTable
ciscoIpMRouteTable = _CiscoIpMRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteTable.setDescription("The (conceptual) table containing multicast routing information for IP datagrams sent by particular sources to the IP multicast groups known to this router. This table is augmented to the ipMRouteTable.")
_CiscoIpMRouteEntry_Object = MibTableRow
ciscoIpMRouteEntry = _CiscoIpMRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteEntry.setDescription("An entry (conceptual row) containing the multicast routing information for IP datagrams from a particular source and addressed to a particular IP multicast group address.")
_CiscoIpMRoutePruneFlag_Type = TruthValue
_CiscoIpMRoutePruneFlag_Object = MibTableColumn
ciscoIpMRoutePruneFlag = _CiscoIpMRoutePruneFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 12),
    _CiscoIpMRoutePruneFlag_Type()
)
ciscoIpMRoutePruneFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRoutePruneFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRoutePruneFlag.setDescription("Boolean, indicates whether this route is pruned. A pruned route is one that has an empty outgoing interface list or all interfaces are in Pruned state. A multicast packet that matches a pruned route doesn't get forwarded.")
_CiscoIpMRouteSparseFlag_Type = TruthValue
_CiscoIpMRouteSparseFlag_Object = MibTableColumn
ciscoIpMRouteSparseFlag = _CiscoIpMRouteSparseFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 13),
    _CiscoIpMRouteSparseFlag_Type()
)
ciscoIpMRouteSparseFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteSparseFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteSparseFlag.setDescription("Boolean, indicating PIM multicast routing protocol sparse-mode (versus dense-mode). In sparse-mode, packets are forwarded only out interfaces that have been joined. In dense-mode, they are forwarded out all interfaces that have not been pruned.")
_CiscoIpMRouteConnectedFlag_Type = TruthValue
_CiscoIpMRouteConnectedFlag_Object = MibTableColumn
ciscoIpMRouteConnectedFlag = _CiscoIpMRouteConnectedFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 14),
    _CiscoIpMRouteConnectedFlag_Type()
)
ciscoIpMRouteConnectedFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteConnectedFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteConnectedFlag.setDescription("Boolean, indicating whether there is a directly connected member for a group attached to the router.")
_CiscoIpMRouteLocalFlag_Type = TruthValue
_CiscoIpMRouteLocalFlag_Object = MibTableColumn
ciscoIpMRouteLocalFlag = _CiscoIpMRouteLocalFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 15),
    _CiscoIpMRouteLocalFlag_Type()
)
ciscoIpMRouteLocalFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteLocalFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteLocalFlag.setDescription("Boolean, indicating whether local system is a member of a group on any interface.")
_CiscoIpMRouteRegisterFlag_Type = TruthValue
_CiscoIpMRouteRegisterFlag_Object = MibTableColumn
ciscoIpMRouteRegisterFlag = _CiscoIpMRouteRegisterFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 16),
    _CiscoIpMRouteRegisterFlag_Type()
)
ciscoIpMRouteRegisterFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteRegisterFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteRegisterFlag.setDescription("Boolean, indicates whether to send registers for the entry. A first hop router directly connected to a multicast source host, as well as a border router on the boundary of two domains running different multicast routing protocols, encapsulates packets to be sent on the shared tree. This is done until the RP sends Joins back to this router.")
_CiscoIpMRouteRpFlag_Type = TruthValue
_CiscoIpMRouteRpFlag_Object = MibTableColumn
ciscoIpMRouteRpFlag = _CiscoIpMRouteRpFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 17),
    _CiscoIpMRouteRpFlag_Type()
)
ciscoIpMRouteRpFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteRpFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteRpFlag.setDescription("Boolean, indicating whether there is a Prune state for this source along the shared tree.")
_CiscoIpMRouteSptFlag_Type = TruthValue
_CiscoIpMRouteSptFlag_Object = MibTableColumn
ciscoIpMRouteSptFlag = _CiscoIpMRouteSptFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 18),
    _CiscoIpMRouteSptFlag_Type()
)
ciscoIpMRouteSptFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteSptFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteSptFlag.setDescription("Boolean, indicating whether data is being received on the SPT tree, ie the Shortest Path Tree.")
_CiscoIpMRouteBps_Type = Gauge32
_CiscoIpMRouteBps_Object = MibTableColumn
ciscoIpMRouteBps = _CiscoIpMRouteBps_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 19),
    _CiscoIpMRouteBps_Type()
)
ciscoIpMRouteBps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteBps.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIpMRouteBps.setDescription("Bits per second forwarded by this router. This is the sum of all forwarded bits during a 1 second interval. At the end of each second the field is cleared. This object has been superseded by ciscoIpMRouteBps2 (which is the 64-bit version of this object).")


class _CiscoIpMRouteMetric_Type(Integer32):
    """Custom type ciscoIpMRouteMetric based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoIpMRouteMetric_Type.__name__ = "Integer32"
_CiscoIpMRouteMetric_Object = MibTableColumn
ciscoIpMRouteMetric = _CiscoIpMRouteMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 20),
    _CiscoIpMRouteMetric_Type()
)
ciscoIpMRouteMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteMetric.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIpMRouteMetric.setDescription("Metric - The best metric heard from Assert messages. This object has been replaced by ciscoIpMRouteMetric2 in order to correctly represent a 32-bit unsigned metric value.")


class _CiscoIpMRouteMetricPreference_Type(Integer32):
    """Custom type ciscoIpMRouteMetricPreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoIpMRouteMetricPreference_Type.__name__ = "Integer32"
_CiscoIpMRouteMetricPreference_Object = MibTableColumn
ciscoIpMRouteMetricPreference = _CiscoIpMRouteMetricPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 21),
    _CiscoIpMRouteMetricPreference_Type()
)
ciscoIpMRouteMetricPreference.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteMetricPreference.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteMetricPreference.setDescription("Metric Preference - The best metric preference heard from Assert messages.")


class _CiscoIpMRouteInLimit_Type(Integer32):
    """Custom type ciscoIpMRouteInLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoIpMRouteInLimit_Type.__name__ = "Integer32"
_CiscoIpMRouteInLimit_Object = MibTableColumn
ciscoIpMRouteInLimit = _CiscoIpMRouteInLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 22),
    _CiscoIpMRouteInLimit_Type()
)
ciscoIpMRouteInLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteInLimit.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoIpMRouteInLimit.setUnits("Kbits/second")
if mibBuilder.loadTexts:
    ciscoIpMRouteInLimit.setDescription("Incoming interface's limit for rate limiting data traffic, in Kbps. Replaced by ciscoIpMRouteInLimit2.")
_CiscoIpMRouteLastUsed_Type = TimeTicks
_CiscoIpMRouteLastUsed_Object = MibTableColumn
ciscoIpMRouteLastUsed = _CiscoIpMRouteLastUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 23),
    _CiscoIpMRouteLastUsed_Type()
)
ciscoIpMRouteLastUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteLastUsed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteLastUsed.setDescription("How long has it been since the last multicast packet was fastswitched.")
_CiscoIpMRouteInLimit2_Type = Gauge32
_CiscoIpMRouteInLimit2_Object = MibTableColumn
ciscoIpMRouteInLimit2 = _CiscoIpMRouteInLimit2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 24),
    _CiscoIpMRouteInLimit2_Type()
)
ciscoIpMRouteInLimit2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteInLimit2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteInLimit2.setUnits("Kbits/second")
if mibBuilder.loadTexts:
    ciscoIpMRouteInLimit2.setDescription("Incoming interface's limit for rate limiting data traffic, in Kbps.")
_CiscoIpMRouteJoinFlag_Type = TruthValue
_CiscoIpMRouteJoinFlag_Object = MibTableColumn
ciscoIpMRouteJoinFlag = _CiscoIpMRouteJoinFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 25),
    _CiscoIpMRouteJoinFlag_Type()
)
ciscoIpMRouteJoinFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteJoinFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteJoinFlag.setDescription("Boolean, indicates whether this route is created due to SPT threshold.")
_CiscoIpMRouteMsdpFlag_Type = TruthValue
_CiscoIpMRouteMsdpFlag_Object = MibTableColumn
ciscoIpMRouteMsdpFlag = _CiscoIpMRouteMsdpFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 26),
    _CiscoIpMRouteMsdpFlag_Type()
)
ciscoIpMRouteMsdpFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteMsdpFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteMsdpFlag.setDescription("Boolean, indicates whether this route is learned via MSDP.")
_CiscoIpMRouteProxyJoinFlag_Type = TruthValue
_CiscoIpMRouteProxyJoinFlag_Object = MibTableColumn
ciscoIpMRouteProxyJoinFlag = _CiscoIpMRouteProxyJoinFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 27),
    _CiscoIpMRouteProxyJoinFlag_Type()
)
ciscoIpMRouteProxyJoinFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteProxyJoinFlag.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteProxyJoinFlag.setDescription("Boolean, indicates whether to send join for this entry.")
_CiscoIpMRoutePkts_Type = Counter64
_CiscoIpMRoutePkts_Object = MibTableColumn
ciscoIpMRoutePkts = _CiscoIpMRoutePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 28),
    _CiscoIpMRoutePkts_Type()
)
ciscoIpMRoutePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRoutePkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRoutePkts.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address. This object is a 64-bit version of ipMRoutePkts.")
_CiscoIpMRouteDifferentInIfPkts_Type = Counter64
_CiscoIpMRouteDifferentInIfPkts_Object = MibTableColumn
ciscoIpMRouteDifferentInIfPkts = _CiscoIpMRouteDifferentInIfPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 29),
    _CiscoIpMRouteDifferentInIfPkts_Type()
)
ciscoIpMRouteDifferentInIfPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteDifferentInIfPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteDifferentInIfPkts.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address, which were not received from the interface indicated by ipMRouteInIfIndex. This object is a 64-bit version of ipMRouteDifferentInIfPackets.")
_CiscoIpMRouteOctets_Type = Counter64
_CiscoIpMRouteOctets_Object = MibTableColumn
ciscoIpMRouteOctets = _CiscoIpMRouteOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 30),
    _CiscoIpMRouteOctets_Type()
)
ciscoIpMRouteOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteOctets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteOctets.setDescription("The number of octets contained in IP datagrams which were received from these sources and addressed to this multicast group address, and which were forwarded by this router. This object is a 64-bit version of ipMRouteOctets.")
_CiscoIpMRouteBps2_Type = CounterBasedGauge64
_CiscoIpMRouteBps2_Object = MibTableColumn
ciscoIpMRouteBps2 = _CiscoIpMRouteBps2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 31),
    _CiscoIpMRouteBps2_Type()
)
ciscoIpMRouteBps2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteBps2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteBps2.setDescription("Bits per second forwarded by this router. This is the sum of all forwarded bits during a 1 second interval. At the end of each second the field is cleared.")
_CiscoIpMRouteMetric2_Type = Unsigned32
_CiscoIpMRouteMetric2_Object = MibTableColumn
ciscoIpMRouteMetric2 = _CiscoIpMRouteMetric2_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 2, 1, 32),
    _CiscoIpMRouteMetric2_Type()
)
ciscoIpMRouteMetric2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteMetric2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteMetric2.setDescription("Metric - The best metric heard from Assert messages.")
_CiscoIpMRouteNextHopTable_Object = MibTable
ciscoIpMRouteNextHopTable = _CiscoIpMRouteNextHopTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopTable.setDescription("The (conceptual) table containing information on the next hops on outgoing interfaces for routing IP multicast datagrams. Each entry is one of a list of next hops on outgoing interfaces for particular sources sending to a particular multicast group address.")
_CiscoIpMRouteNextHopEntry_Object = MibTableRow
ciscoIpMRouteNextHopEntry = _CiscoIpMRouteNextHopEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopEntry.setDescription("An entry (conceptual row) in the list of next hops on outgoing interfaces to which IP multicast datagrams from particular sources to a IP multicast group address are routed.")
_CiscoIpMRouteNextHopOutLimit_Type = Gauge32
_CiscoIpMRouteNextHopOutLimit_Object = MibTableColumn
ciscoIpMRouteNextHopOutLimit = _CiscoIpMRouteNextHopOutLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 3, 1, 9),
    _CiscoIpMRouteNextHopOutLimit_Type()
)
ciscoIpMRouteNextHopOutLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopOutLimit.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopOutLimit.setUnits("Kbits/second")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopOutLimit.setDescription("An outgoing interface's limit for rate limiting data traffic, in Kbps.")
_CiscoIpMRouteNextHopMacHdr_Type = OctetString
_CiscoIpMRouteNextHopMacHdr_Object = MibTableColumn
ciscoIpMRouteNextHopMacHdr = _CiscoIpMRouteNextHopMacHdr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 3, 1, 10),
    _CiscoIpMRouteNextHopMacHdr_Type()
)
ciscoIpMRouteNextHopMacHdr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopMacHdr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopMacHdr.setDescription("The data link mac address header for a multicast datagram. Used by IP multicast fastswitching.")
_CiscoIpMRouteNextHopPkts_Type = Counter64
_CiscoIpMRouteNextHopPkts_Object = MibTableColumn
ciscoIpMRouteNextHopPkts = _CiscoIpMRouteNextHopPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 3, 1, 11),
    _CiscoIpMRouteNextHopPkts_Type()
)
ciscoIpMRouteNextHopPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteNextHopPkts.setDescription("The number of packets which have been forwarded using this route. This object is a 64-bit version of ipMRouteNextHopPkts.")
_CiscoIpMRouteHeartBeatTable_Object = MibTable
ciscoIpMRouteHeartBeatTable = _CiscoIpMRouteHeartBeatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatTable.setDescription("The (conceptual) table listing sets of IP Multicast heartbeat parameters. If no IP Multicast heartbeat is configured, this table would be empty.")
_CiscoIpMRouteHeartBeatEntry_Object = MibTableRow
ciscoIpMRouteHeartBeatEntry = _CiscoIpMRouteHeartBeatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1)
)
ciscoIpMRouteHeartBeatEntry.setIndexNames(
    (0, "CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatGroupAddr"),
)
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatEntry.setDescription("An entry (conceptual row) representing a set of IP Multicast heartbeat parameters.")
_CiscoIpMRouteHeartBeatGroupAddr_Type = IpAddress
_CiscoIpMRouteHeartBeatGroupAddr_Object = MibTableColumn
ciscoIpMRouteHeartBeatGroupAddr = _CiscoIpMRouteHeartBeatGroupAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 1),
    _CiscoIpMRouteHeartBeatGroupAddr_Type()
)
ciscoIpMRouteHeartBeatGroupAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatGroupAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatGroupAddr.setDescription("Multicast group address used to receive heartbeat packets.")
_CiscoIpMRouteHeartBeatSourceAddr_Type = IpAddress
_CiscoIpMRouteHeartBeatSourceAddr_Object = MibTableColumn
ciscoIpMRouteHeartBeatSourceAddr = _CiscoIpMRouteHeartBeatSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 2),
    _CiscoIpMRouteHeartBeatSourceAddr_Type()
)
ciscoIpMRouteHeartBeatSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatSourceAddr.setDescription("Source address of the last multicast heartbeat packet received.")


class _CiscoIpMRouteHeartBeatInterval_Type(Integer32):
    """Custom type ciscoIpMRouteHeartBeatInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 3600),
    )


_CiscoIpMRouteHeartBeatInterval_Type.__name__ = "Integer32"
_CiscoIpMRouteHeartBeatInterval_Object = MibTableColumn
ciscoIpMRouteHeartBeatInterval = _CiscoIpMRouteHeartBeatInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 3),
    _CiscoIpMRouteHeartBeatInterval_Type()
)
ciscoIpMRouteHeartBeatInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatInterval.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatInterval.setDescription("Number of seconds in which a Cisco multicast router expects a valid heartBeat packet from a source. This value must be a multiple of 10.")


class _CiscoIpMRouteHeartBeatWindowSize_Type(Integer32):
    """Custom type ciscoIpMRouteHeartBeatWindowSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoIpMRouteHeartBeatWindowSize_Type.__name__ = "Integer32"
_CiscoIpMRouteHeartBeatWindowSize_Object = MibTableColumn
ciscoIpMRouteHeartBeatWindowSize = _CiscoIpMRouteHeartBeatWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 4),
    _CiscoIpMRouteHeartBeatWindowSize_Type()
)
ciscoIpMRouteHeartBeatWindowSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatWindowSize.setDescription("Number of ciscoIpMRouteHeartBeatInterval intervals a Cisco multicast router waits before checking if expected number of heartbeat packets are received or not.")
_CiscoIpMRouteHeartBeatCount_Type = Gauge32
_CiscoIpMRouteHeartBeatCount_Object = MibTableColumn
ciscoIpMRouteHeartBeatCount = _CiscoIpMRouteHeartBeatCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 5),
    _CiscoIpMRouteHeartBeatCount_Type()
)
ciscoIpMRouteHeartBeatCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatCount.setDescription("Number of time intervals where multicast packets were received in the last ciscoIpMRouteHeartBeatWindowSize intervals.")


class _CiscoIpMRouteHeartBeatMinimum_Type(Integer32):
    """Custom type ciscoIpMRouteHeartBeatMinimum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CiscoIpMRouteHeartBeatMinimum_Type.__name__ = "Integer32"
_CiscoIpMRouteHeartBeatMinimum_Object = MibTableColumn
ciscoIpMRouteHeartBeatMinimum = _CiscoIpMRouteHeartBeatMinimum_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 6),
    _CiscoIpMRouteHeartBeatMinimum_Type()
)
ciscoIpMRouteHeartBeatMinimum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatMinimum.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatMinimum.setDescription("The minimal number of heartbeat packets expected in the last ciscoIpMRouteHeartBeatWindowSize intervals. If ciscoIpMRouteHeartBeatCount falls below this value, an SNMP trap/notification, if configured, will be sent to the NMS.")
_CiscoIpMRouteHeartBeatAlertTime_Type = TimeStamp
_CiscoIpMRouteHeartBeatAlertTime_Object = MibTableColumn
ciscoIpMRouteHeartBeatAlertTime = _CiscoIpMRouteHeartBeatAlertTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 7),
    _CiscoIpMRouteHeartBeatAlertTime_Type()
)
ciscoIpMRouteHeartBeatAlertTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatAlertTime.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatAlertTime.setDescription("The value of sysUpTime on the most recent occasion at which a missing IP multicast heartbeat condition occured for the group address specified in this entry. If no such condition have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_CiscoIpMRouteHeartBeatStatus_Type = RowStatus
_CiscoIpMRouteHeartBeatStatus_Object = MibTableColumn
ciscoIpMRouteHeartBeatStatus = _CiscoIpMRouteHeartBeatStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 4, 1, 8),
    _CiscoIpMRouteHeartBeatStatus_Type()
)
ciscoIpMRouteHeartBeatStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteHeartBeatStatus.setDescription("This object is used to create a new row or delete an existing row in this table.")
_CiscoIpMRouteInterfaceTable_Object = MibTable
ciscoIpMRouteInterfaceTable = _CiscoIpMRouteInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteInterfaceTable.setDescription("The (conceptual) table containing multicast routing information specific to interfaces. This table augments the ipMRouteInterfaceTable.")
_CiscoIpMRouteInterfaceEntry_Object = MibTableRow
ciscoIpMRouteInterfaceEntry = _CiscoIpMRouteInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ciscoIpMRouteInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteInterfaceEntry.setDescription("An entry (conceptual row) containing the multicast routing information for a particular interface.")
_CiscoIpMRouteIfInMcastOctets_Type = Counter64
_CiscoIpMRouteIfInMcastOctets_Object = MibTableColumn
ciscoIpMRouteIfInMcastOctets = _CiscoIpMRouteIfInMcastOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1, 1),
    _CiscoIpMRouteIfInMcastOctets_Type()
)
ciscoIpMRouteIfInMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfInMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfInMcastOctets.setDescription("The number of octets of multicast packets that have arrived on the interface. This object is a 64-bit version of ipMRouteInterfaceInMcastOctets.")
_CiscoIpMRouteIfOutMcastOctets_Type = Counter64
_CiscoIpMRouteIfOutMcastOctets_Object = MibTableColumn
ciscoIpMRouteIfOutMcastOctets = _CiscoIpMRouteIfOutMcastOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1, 2),
    _CiscoIpMRouteIfOutMcastOctets_Type()
)
ciscoIpMRouteIfOutMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfOutMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfOutMcastOctets.setDescription("The number of octets of multicast packets that have been sent on the interface. This object is a 64-bit version of ipMRouteInterfaceOutMcastOctets.")
_CiscoIpMRouteIfInMcastPkts_Type = Counter32
_CiscoIpMRouteIfInMcastPkts_Object = MibTableColumn
ciscoIpMRouteIfInMcastPkts = _CiscoIpMRouteIfInMcastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1, 3),
    _CiscoIpMRouteIfInMcastPkts_Type()
)
ciscoIpMRouteIfInMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfInMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfInMcastPkts.setDescription("The number of multicast packets that have arrived on the interface.")
_CiscoIpMRouteIfHCInMcastPkts_Type = Counter64
_CiscoIpMRouteIfHCInMcastPkts_Object = MibTableColumn
ciscoIpMRouteIfHCInMcastPkts = _CiscoIpMRouteIfHCInMcastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1, 4),
    _CiscoIpMRouteIfHCInMcastPkts_Type()
)
ciscoIpMRouteIfHCInMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfHCInMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfHCInMcastPkts.setDescription("The number of multicast packets that have arrived on the interface. This object is a 64-bit version of ciscoIpMRouteIfInMcastPkts")
_CiscoIpMRouteIfOutMcastPkts_Type = Counter32
_CiscoIpMRouteIfOutMcastPkts_Object = MibTableColumn
ciscoIpMRouteIfOutMcastPkts = _CiscoIpMRouteIfOutMcastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1, 5),
    _CiscoIpMRouteIfOutMcastPkts_Type()
)
ciscoIpMRouteIfOutMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfOutMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfOutMcastPkts.setDescription("The number of multicast packets that have been sent on the interface.")
_CiscoIpMRouteIfHCOutMcastPkts_Type = Counter64
_CiscoIpMRouteIfHCOutMcastPkts_Object = MibTableColumn
ciscoIpMRouteIfHCOutMcastPkts = _CiscoIpMRouteIfHCOutMcastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 1, 1, 5, 1, 6),
    _CiscoIpMRouteIfHCOutMcastPkts_Type()
)
ciscoIpMRouteIfHCOutMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfHCOutMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteIfHCOutMcastPkts.setDescription("The number of multicast packets that have been sent on the interface. This object is a 64-bit version of ciscoIpMRouteIfOutMcastPkts")
_CiscoIpMRouteMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIpMRouteMIBConformance = _CiscoIpMRouteMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2)
)
_CiscoIpMRouteMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpMRouteMIBCompliances = _CiscoIpMRouteMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 1)
)
_CiscoIpMRouteMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpMRouteMIBGroups = _CiscoIpMRouteMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2)
)
_CiscoIpMRouteNotifications_ObjectIdentity = ObjectIdentity
ciscoIpMRouteNotifications = _CiscoIpMRouteNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 3)
)
_CiscoIpMRouteMissingHeartBeatsNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoIpMRouteMissingHeartBeatsNotificationPrefix = _CiscoIpMRouteMissingHeartBeatsNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 3, 1)
)
_CiscoIpMRouteMissingHeartBeatsNotifications_ObjectIdentity = ObjectIdentity
ciscoIpMRouteMissingHeartBeatsNotifications = _CiscoIpMRouteMissingHeartBeatsNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 3, 1, 0)
)
ipMRouteEntry.registerAugmentions(
    ("CISCO-IPMROUTE-MIB",
     "ciscoIpMRouteEntry")
)
ciscoIpMRouteEntry.setIndexNames(*ipMRouteEntry.getIndexNames())
ipMRouteNextHopEntry.registerAugmentions(
    ("CISCO-IPMROUTE-MIB",
     "ciscoIpMRouteNextHopEntry")
)
ciscoIpMRouteNextHopEntry.setIndexNames(*ipMRouteNextHopEntry.getIndexNames())
ipMRouteInterfaceEntry.registerAugmentions(
    ("CISCO-IPMROUTE-MIB",
     "ciscoIpMRouteInterfaceEntry")
)
ciscoIpMRouteInterfaceEntry.setIndexNames(*ipMRouteInterfaceEntry.getIndexNames())

# Managed Objects groups

ciscoIpMRouteMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 1)
)
ciscoIpMRouteMIBGroup.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRoutePruneFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSparseFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteConnectedFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLocalFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRegisterFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSptFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteBps"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetric"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetricPreference"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteInLimit"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLastUsed"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopOutLimit"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopMacHdr"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroup.setDescription("A collection of objects to support management of IP Multicast routing. Superseded by ciscoIpMRouteMIBGroupV11R01.")

ciscoIpMRouteMIBGroupV11R01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 2)
)
ciscoIpMRouteMIBGroupV11R01.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRoutePruneFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSparseFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteConnectedFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLocalFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRegisterFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSptFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteBps"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetric"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetricPreference"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLastUsed"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteInLimit2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteJoinFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMsdpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteProxyJoinFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopOutLimit"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopMacHdr"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroupV11R01.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroupV11R01.setDescription("A collection of objects to support management of IP Multicast routing. Superseded by ciscoIpMRouteMIBGroupV12R00S.")

ciscoIpMRouteMIBHeartBeatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 3)
)
ciscoIpMRouteMIBHeartBeatGroup.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatSourceAddr"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatInterval"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatWindowSize"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatCount"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatMinimum"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatAlertTime"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBHeartBeatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBHeartBeatGroup.setDescription("A collection of unconditionally optional objects to support IP Multicast heartbeat monitoring.")

ciscoIpMRouteMIBGroupV12R00S = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 4)
)
ciscoIpMRouteMIBGroupV12R00S.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNumberOfEntries"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRoutePruneFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSparseFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteConnectedFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLocalFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRegisterFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSptFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetricPreference"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLastUsed"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteInLimit2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteJoinFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMsdpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteProxyJoinFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRoutePkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteDifferentInIfPkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteOctets"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteBps2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetric2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopOutLimit"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopMacHdr"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopPkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfInMcastOctets"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfOutMcastOctets"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroupV12R00S.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroupV12R00S.setDescription("A collection of objects to support management of IP Multicast routing. Superseded by ciscoIpMRouteMIBGroupV12R28S")

ciscoIpMRouteMIBGroupV12R28S = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 6)
)
ciscoIpMRouteMIBGroupV12R28S.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNumberOfEntries"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRoutePruneFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSparseFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteConnectedFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLocalFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRegisterFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteRpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteSptFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetricPreference"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteLastUsed"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteInLimit2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteJoinFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMsdpFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteProxyJoinFlag"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRoutePkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteDifferentInIfPkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteOctets"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteBps2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMetric2"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopOutLimit"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopMacHdr"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteNextHopPkts"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroupV12R28S.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBGroupV12R28S.setDescription("A collection of objects to support management of IP Multicast routing.")

ciscoIpMRouteMIBIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 7)
)
ciscoIpMRouteMIBIfGroup.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfInMcastOctets"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfOutMcastOctets"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfInMcastPkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfHCInMcastPkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfOutMcastPkts"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteIfHCOutMcastPkts"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBIfGroup.setDescription("A collection of objects to support management of IP Multicast routing on an interface.")


# Notification objects

ciscoIpMRouteMissingHeartBeats = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 3, 1, 0, 1)
)
ciscoIpMRouteMissingHeartBeats.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatSourceAddr"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatInterval"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatWindowSize"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteHeartBeatCount"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMissingHeartBeats.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMissingHeartBeats.setDescription("A ciscoIpMRouteMissingHeartBeat is sent if a multicast router with this feature enabled failed to receive configured number of heartbeat packets from heartbeat sources within a configured time interval.")


# Notifications groups

ciscoIpMRouteMIBNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 2, 5)
)
ciscoIpMRouteMIBNotifGroup.setObjects(
    ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMissingHeartBeats")
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBNotifGroup.setDescription("The collection of IPMroute related notifications.")


# Agent capabilities


# Module compliance

ciscoIpMRouteMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 1, 1)
)
ciscoIpMRouteMIBCompliance.setObjects(
    ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBCompliance.setDescription("The compliance statement for the cisco IP Multicast MIB. Superseded by ciscoIpMRouteComplianceV11R01.")

ciscoIpMRouteMIBComplianceV11R01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 1, 2)
)
ciscoIpMRouteMIBComplianceV11R01.setObjects(
    ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMIBGroupV11R01")
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBComplianceV11R01.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBComplianceV11R01.setDescription("The compliance statement for the cisco IP Multicast MIB. Superseded by ciscoIpMRouteComplianceV12R00S.")

ciscoIpMRouteMIBComplianceV12R00S = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 1, 3)
)
ciscoIpMRouteMIBComplianceV12R00S.setObjects(
    ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMIBGroupV12R00S")
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBComplianceV12R00S.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBComplianceV12R00S.setDescription("The compliance statement for the cisco IP Multicast MIB. Superseded by ciscoIpMRouteMIBComplianceV12R28S")

ciscoIpMRouteMIBComplianceV12R28S = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 2, 2, 1, 4)
)
ciscoIpMRouteMIBComplianceV12R28S.setObjects(
      *(("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMIBGroupV12R28S"),
        ("CISCO-IPMROUTE-MIB", "ciscoIpMRouteMIBIfGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBComplianceV12R28S.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpMRouteMIBComplianceV12R28S.setDescription("The compliance statement for the cisco IP Multicast MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPMROUTE-MIB",
    **{"ciscoIpMRouteMIB": ciscoIpMRouteMIB,
       "ciscoIpMRouteMIBObjects": ciscoIpMRouteMIBObjects,
       "ciscoIpMRoute": ciscoIpMRoute,
       "ciscoIpMRouteNumberOfEntries": ciscoIpMRouteNumberOfEntries,
       "ciscoIpMRouteTable": ciscoIpMRouteTable,
       "ciscoIpMRouteEntry": ciscoIpMRouteEntry,
       "ciscoIpMRoutePruneFlag": ciscoIpMRoutePruneFlag,
       "ciscoIpMRouteSparseFlag": ciscoIpMRouteSparseFlag,
       "ciscoIpMRouteConnectedFlag": ciscoIpMRouteConnectedFlag,
       "ciscoIpMRouteLocalFlag": ciscoIpMRouteLocalFlag,
       "ciscoIpMRouteRegisterFlag": ciscoIpMRouteRegisterFlag,
       "ciscoIpMRouteRpFlag": ciscoIpMRouteRpFlag,
       "ciscoIpMRouteSptFlag": ciscoIpMRouteSptFlag,
       "ciscoIpMRouteBps": ciscoIpMRouteBps,
       "ciscoIpMRouteMetric": ciscoIpMRouteMetric,
       "ciscoIpMRouteMetricPreference": ciscoIpMRouteMetricPreference,
       "ciscoIpMRouteInLimit": ciscoIpMRouteInLimit,
       "ciscoIpMRouteLastUsed": ciscoIpMRouteLastUsed,
       "ciscoIpMRouteInLimit2": ciscoIpMRouteInLimit2,
       "ciscoIpMRouteJoinFlag": ciscoIpMRouteJoinFlag,
       "ciscoIpMRouteMsdpFlag": ciscoIpMRouteMsdpFlag,
       "ciscoIpMRouteProxyJoinFlag": ciscoIpMRouteProxyJoinFlag,
       "ciscoIpMRoutePkts": ciscoIpMRoutePkts,
       "ciscoIpMRouteDifferentInIfPkts": ciscoIpMRouteDifferentInIfPkts,
       "ciscoIpMRouteOctets": ciscoIpMRouteOctets,
       "ciscoIpMRouteBps2": ciscoIpMRouteBps2,
       "ciscoIpMRouteMetric2": ciscoIpMRouteMetric2,
       "ciscoIpMRouteNextHopTable": ciscoIpMRouteNextHopTable,
       "ciscoIpMRouteNextHopEntry": ciscoIpMRouteNextHopEntry,
       "ciscoIpMRouteNextHopOutLimit": ciscoIpMRouteNextHopOutLimit,
       "ciscoIpMRouteNextHopMacHdr": ciscoIpMRouteNextHopMacHdr,
       "ciscoIpMRouteNextHopPkts": ciscoIpMRouteNextHopPkts,
       "ciscoIpMRouteHeartBeatTable": ciscoIpMRouteHeartBeatTable,
       "ciscoIpMRouteHeartBeatEntry": ciscoIpMRouteHeartBeatEntry,
       "ciscoIpMRouteHeartBeatGroupAddr": ciscoIpMRouteHeartBeatGroupAddr,
       "ciscoIpMRouteHeartBeatSourceAddr": ciscoIpMRouteHeartBeatSourceAddr,
       "ciscoIpMRouteHeartBeatInterval": ciscoIpMRouteHeartBeatInterval,
       "ciscoIpMRouteHeartBeatWindowSize": ciscoIpMRouteHeartBeatWindowSize,
       "ciscoIpMRouteHeartBeatCount": ciscoIpMRouteHeartBeatCount,
       "ciscoIpMRouteHeartBeatMinimum": ciscoIpMRouteHeartBeatMinimum,
       "ciscoIpMRouteHeartBeatAlertTime": ciscoIpMRouteHeartBeatAlertTime,
       "ciscoIpMRouteHeartBeatStatus": ciscoIpMRouteHeartBeatStatus,
       "ciscoIpMRouteInterfaceTable": ciscoIpMRouteInterfaceTable,
       "ciscoIpMRouteInterfaceEntry": ciscoIpMRouteInterfaceEntry,
       "ciscoIpMRouteIfInMcastOctets": ciscoIpMRouteIfInMcastOctets,
       "ciscoIpMRouteIfOutMcastOctets": ciscoIpMRouteIfOutMcastOctets,
       "ciscoIpMRouteIfInMcastPkts": ciscoIpMRouteIfInMcastPkts,
       "ciscoIpMRouteIfHCInMcastPkts": ciscoIpMRouteIfHCInMcastPkts,
       "ciscoIpMRouteIfOutMcastPkts": ciscoIpMRouteIfOutMcastPkts,
       "ciscoIpMRouteIfHCOutMcastPkts": ciscoIpMRouteIfHCOutMcastPkts,
       "ciscoIpMRouteMIBConformance": ciscoIpMRouteMIBConformance,
       "ciscoIpMRouteMIBCompliances": ciscoIpMRouteMIBCompliances,
       "ciscoIpMRouteMIBCompliance": ciscoIpMRouteMIBCompliance,
       "ciscoIpMRouteMIBComplianceV11R01": ciscoIpMRouteMIBComplianceV11R01,
       "ciscoIpMRouteMIBComplianceV12R00S": ciscoIpMRouteMIBComplianceV12R00S,
       "ciscoIpMRouteMIBComplianceV12R28S": ciscoIpMRouteMIBComplianceV12R28S,
       "ciscoIpMRouteMIBGroups": ciscoIpMRouteMIBGroups,
       "ciscoIpMRouteMIBGroup": ciscoIpMRouteMIBGroup,
       "ciscoIpMRouteMIBGroupV11R01": ciscoIpMRouteMIBGroupV11R01,
       "ciscoIpMRouteMIBHeartBeatGroup": ciscoIpMRouteMIBHeartBeatGroup,
       "ciscoIpMRouteMIBGroupV12R00S": ciscoIpMRouteMIBGroupV12R00S,
       "ciscoIpMRouteMIBNotifGroup": ciscoIpMRouteMIBNotifGroup,
       "ciscoIpMRouteMIBGroupV12R28S": ciscoIpMRouteMIBGroupV12R28S,
       "ciscoIpMRouteMIBIfGroup": ciscoIpMRouteMIBIfGroup,
       "ciscoIpMRouteNotifications": ciscoIpMRouteNotifications,
       "ciscoIpMRouteMissingHeartBeatsNotificationPrefix": ciscoIpMRouteMissingHeartBeatsNotificationPrefix,
       "ciscoIpMRouteMissingHeartBeatsNotifications": ciscoIpMRouteMissingHeartBeatsNotifications,
       "ciscoIpMRouteMissingHeartBeats": ciscoIpMRouteMissingHeartBeats}
)
