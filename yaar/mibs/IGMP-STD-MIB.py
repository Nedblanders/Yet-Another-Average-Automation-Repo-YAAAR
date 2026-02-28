# SNMP MIB module (IGMP-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IGMP-STD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:31:54 2026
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

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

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
 mib_2) = mibBuilder.importSymbols(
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
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

igmpStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 85)
)
if mibBuilder.loadTexts:
    igmpStdMIB.setRevisions(
        ("2000-09-28 00:00",)
    )
if mibBuilder.loadTexts:
    igmpStdMIB.setLastUpdated("200009280000Z")
if mibBuilder.loadTexts:
    igmpStdMIB.setOrganization("IETF IDMR Working Group.")
if mibBuilder.loadTexts:
    igmpStdMIB.setContactInfo(" Dave Thaler Microsoft Corporation One Microsoft Way Redmond, WA 98052-6399 US Phone: +1 425 703 8835 EMail: dthaler@microsoft.com")
if mibBuilder.loadTexts:
    igmpStdMIB.setDescription("The MIB module for IGMP Management.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_IgmpMIBObjects_ObjectIdentity = ObjectIdentity
igmpMIBObjects = _IgmpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 85, 1)
)
_IgmpInterfaceTable_Object = MibTable
igmpInterfaceTable = _IgmpInterfaceTable_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1)
)
if mibBuilder.loadTexts:
    igmpInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceTable.setDescription("The (conceptual) table listing the interfaces on which IGMP is enabled.")
_IgmpInterfaceEntry_Object = MibTableRow
igmpInterfaceEntry = _IgmpInterfaceEntry_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1)
)
igmpInterfaceEntry.setIndexNames(
    (0, "IGMP-STD-MIB", "igmpInterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    igmpInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceEntry.setDescription("An entry (conceptual row) representing an interface on which IGMP is enabled.")
_IgmpInterfaceIfIndex_Type = InterfaceIndex
_IgmpInterfaceIfIndex_Object = MibTableColumn
igmpInterfaceIfIndex = _IgmpInterfaceIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 1),
    _IgmpInterfaceIfIndex_Type()
)
igmpInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    igmpInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceIfIndex.setDescription("The ifIndex value of the interface for which IGMP is enabled.")


class _IgmpInterfaceQueryInterval_Type(Unsigned32):
    """Custom type igmpInterfaceQueryInterval based on Unsigned32"""
    defaultValue = 125


_IgmpInterfaceQueryInterval_Type.__name__ = "Unsigned32"
_IgmpInterfaceQueryInterval_Object = MibTableColumn
igmpInterfaceQueryInterval = _IgmpInterfaceQueryInterval_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 2),
    _IgmpInterfaceQueryInterval_Type()
)
igmpInterfaceQueryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    igmpInterfaceQueryInterval.setDescription("The frequency at which IGMP Host-Query packets are transmitted on this interface.")
_IgmpInterfaceStatus_Type = RowStatus
_IgmpInterfaceStatus_Object = MibTableColumn
igmpInterfaceStatus = _IgmpInterfaceStatus_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 3),
    _IgmpInterfaceStatus_Type()
)
igmpInterfaceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceStatus.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceStatus.setDescription("The activation of a row enables IGMP on the interface. The destruction of a row disables IGMP on the interface.")


class _IgmpInterfaceVersion_Type(Unsigned32):
    """Custom type igmpInterfaceVersion based on Unsigned32"""
    defaultValue = 2


_IgmpInterfaceVersion_Type.__name__ = "Unsigned32"
_IgmpInterfaceVersion_Object = MibTableColumn
igmpInterfaceVersion = _IgmpInterfaceVersion_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 4),
    _IgmpInterfaceVersion_Type()
)
igmpInterfaceVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceVersion.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceVersion.setDescription("The version of IGMP which is running on this interface. This object can be used to configure a router capable of running either value. For IGMP to function correctly, all routers on a LAN must be configured to run the same version of IGMP on that LAN.")
_IgmpInterfaceQuerier_Type = IpAddress
_IgmpInterfaceQuerier_Object = MibTableColumn
igmpInterfaceQuerier = _IgmpInterfaceQuerier_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 5),
    _IgmpInterfaceQuerier_Type()
)
igmpInterfaceQuerier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceQuerier.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceQuerier.setDescription("The address of the IGMP Querier on the IP subnet to which this interface is attached.")


class _IgmpInterfaceQueryMaxResponseTime_Type(Unsigned32):
    """Custom type igmpInterfaceQueryMaxResponseTime based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_IgmpInterfaceQueryMaxResponseTime_Type.__name__ = "Unsigned32"
_IgmpInterfaceQueryMaxResponseTime_Object = MibTableColumn
igmpInterfaceQueryMaxResponseTime = _IgmpInterfaceQueryMaxResponseTime_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 6),
    _IgmpInterfaceQueryMaxResponseTime_Type()
)
igmpInterfaceQueryMaxResponseTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceQueryMaxResponseTime.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceQueryMaxResponseTime.setUnits("tenths of seconds")
if mibBuilder.loadTexts:
    igmpInterfaceQueryMaxResponseTime.setDescription("The maximum query response time advertised in IGMPv2 queries on this interface.")
_IgmpInterfaceQuerierUpTime_Type = TimeTicks
_IgmpInterfaceQuerierUpTime_Object = MibTableColumn
igmpInterfaceQuerierUpTime = _IgmpInterfaceQuerierUpTime_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 7),
    _IgmpInterfaceQuerierUpTime_Type()
)
igmpInterfaceQuerierUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceQuerierUpTime.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceQuerierUpTime.setDescription("The time since igmpInterfaceQuerier was last changed.")
_IgmpInterfaceQuerierExpiryTime_Type = TimeTicks
_IgmpInterfaceQuerierExpiryTime_Object = MibTableColumn
igmpInterfaceQuerierExpiryTime = _IgmpInterfaceQuerierExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 8),
    _IgmpInterfaceQuerierExpiryTime_Type()
)
igmpInterfaceQuerierExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceQuerierExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceQuerierExpiryTime.setDescription("The amount of time remaining before the Other Querier Present Timer expires. If the local system is the querier, the value of this object is zero.")
_IgmpInterfaceVersion1QuerierTimer_Type = TimeTicks
_IgmpInterfaceVersion1QuerierTimer_Object = MibTableColumn
igmpInterfaceVersion1QuerierTimer = _IgmpInterfaceVersion1QuerierTimer_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 9),
    _IgmpInterfaceVersion1QuerierTimer_Type()
)
igmpInterfaceVersion1QuerierTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceVersion1QuerierTimer.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceVersion1QuerierTimer.setDescription("The time remaining until the host assumes that there are no IGMPv1 routers present on the interface. While this is non- zero, the host will reply to all queries with version 1 membership reports.")
_IgmpInterfaceWrongVersionQueries_Type = Counter32
_IgmpInterfaceWrongVersionQueries_Object = MibTableColumn
igmpInterfaceWrongVersionQueries = _IgmpInterfaceWrongVersionQueries_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 10),
    _IgmpInterfaceWrongVersionQueries_Type()
)
igmpInterfaceWrongVersionQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceWrongVersionQueries.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceWrongVersionQueries.setDescription("The number of queries received whose IGMP version does not match igmpInterfaceVersion, over the lifetime of the row entry. IGMP requires that all routers on a LAN be configured to run the same version of IGMP. Thus, if any queries are received with the wrong version, this indicates a configuration error.")
_IgmpInterfaceJoins_Type = Counter32
_IgmpInterfaceJoins_Object = MibTableColumn
igmpInterfaceJoins = _IgmpInterfaceJoins_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 11),
    _IgmpInterfaceJoins_Type()
)
igmpInterfaceJoins.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceJoins.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceJoins.setDescription("The number of times a group membership has been added on this interface; that is, the number of times an entry for this interface has been added to the Cache Table. This object gives an indication of the amount of IGMP activity over the lifetime of the row entry.")


class _IgmpInterfaceProxyIfIndex_Type(InterfaceIndexOrZero):
    """Custom type igmpInterfaceProxyIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_IgmpInterfaceProxyIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_IgmpInterfaceProxyIfIndex_Object = MibTableColumn
igmpInterfaceProxyIfIndex = _IgmpInterfaceProxyIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 12),
    _IgmpInterfaceProxyIfIndex_Type()
)
igmpInterfaceProxyIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceProxyIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceProxyIfIndex.setDescription("Some devices implement a form of IGMP proxying whereby memberships learned on the interface represented by this row, cause IGMP Host Membership Reports to be sent on the interface whose ifIndex value is given by this object. Such a device would implement the igmpV2RouterMIBGroup only on its router interfaces (those interfaces with non-zero igmpInterfaceProxyIfIndex). Typically, the value of this object is 0, indicating that no proxying is being done.")
_IgmpInterfaceGroups_Type = Gauge32
_IgmpInterfaceGroups_Object = MibTableColumn
igmpInterfaceGroups = _IgmpInterfaceGroups_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 13),
    _IgmpInterfaceGroups_Type()
)
igmpInterfaceGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpInterfaceGroups.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceGroups.setDescription("The current number of entries for this interface in the Cache Table.")


class _IgmpInterfaceRobustness_Type(Unsigned32):
    """Custom type igmpInterfaceRobustness based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_IgmpInterfaceRobustness_Type.__name__ = "Unsigned32"
_IgmpInterfaceRobustness_Object = MibTableColumn
igmpInterfaceRobustness = _IgmpInterfaceRobustness_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 14),
    _IgmpInterfaceRobustness_Type()
)
igmpInterfaceRobustness.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceRobustness.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceRobustness.setDescription("The Robustness Variable allows tuning for the expected packet loss on a subnet. If a subnet is expected to be lossy, the Robustness Variable may be increased. IGMP is robust to (Robustness Variable-1) packet losses.")


class _IgmpInterfaceLastMembQueryIntvl_Type(Unsigned32):
    """Custom type igmpInterfaceLastMembQueryIntvl based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_IgmpInterfaceLastMembQueryIntvl_Type.__name__ = "Unsigned32"
_IgmpInterfaceLastMembQueryIntvl_Object = MibTableColumn
igmpInterfaceLastMembQueryIntvl = _IgmpInterfaceLastMembQueryIntvl_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 1, 1, 15),
    _IgmpInterfaceLastMembQueryIntvl_Type()
)
igmpInterfaceLastMembQueryIntvl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpInterfaceLastMembQueryIntvl.setStatus("current")
if mibBuilder.loadTexts:
    igmpInterfaceLastMembQueryIntvl.setUnits("tenths of seconds")
if mibBuilder.loadTexts:
    igmpInterfaceLastMembQueryIntvl.setDescription("The Last Member Query Interval is the Max Response Time inserted into Group-Specific Queries sent in response to Leave Group messages, and is also the amount of time between Group-Specific Query messages. This value may be tuned to modify the leave latency of the network. A reduced value results in reduced time to detect the loss of the last member of a group. The value of this object is irrelevant if igmpInterfaceVersion is 1.")
_IgmpCacheTable_Object = MibTable
igmpCacheTable = _IgmpCacheTable_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2)
)
if mibBuilder.loadTexts:
    igmpCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheTable.setDescription("The (conceptual) table listing the IP multicast groups for which there are members on a particular interface.")
_IgmpCacheEntry_Object = MibTableRow
igmpCacheEntry = _IgmpCacheEntry_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1)
)
igmpCacheEntry.setIndexNames(
    (0, "IGMP-STD-MIB", "igmpCacheAddress"),
    (0, "IGMP-STD-MIB", "igmpCacheIfIndex"),
)
if mibBuilder.loadTexts:
    igmpCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheEntry.setDescription("An entry (conceptual row) in the igmpCacheTable.")
_IgmpCacheAddress_Type = IpAddress
_IgmpCacheAddress_Object = MibTableColumn
igmpCacheAddress = _IgmpCacheAddress_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 1),
    _IgmpCacheAddress_Type()
)
igmpCacheAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    igmpCacheAddress.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheAddress.setDescription("The IP multicast group address for which this entry contains information.")
_IgmpCacheIfIndex_Type = InterfaceIndex
_IgmpCacheIfIndex_Object = MibTableColumn
igmpCacheIfIndex = _IgmpCacheIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 2),
    _IgmpCacheIfIndex_Type()
)
igmpCacheIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    igmpCacheIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheIfIndex.setDescription("The interface for which this entry contains information for an IP multicast group address.")


class _IgmpCacheSelf_Type(TruthValue):
    """Custom type igmpCacheSelf based on TruthValue"""
    defaultValue = 1


_IgmpCacheSelf_Type.__name__ = "TruthValue"
_IgmpCacheSelf_Object = MibTableColumn
igmpCacheSelf = _IgmpCacheSelf_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 3),
    _IgmpCacheSelf_Type()
)
igmpCacheSelf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpCacheSelf.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheSelf.setDescription("An indication of whether the local system is a member of this group address on this interface.")
_IgmpCacheLastReporter_Type = IpAddress
_IgmpCacheLastReporter_Object = MibTableColumn
igmpCacheLastReporter = _IgmpCacheLastReporter_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 4),
    _IgmpCacheLastReporter_Type()
)
igmpCacheLastReporter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpCacheLastReporter.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheLastReporter.setDescription("The IP address of the source of the last membership report received for this IP Multicast group address on this interface. If no membership report has been received, this object has the value 0.0.0.0.")
_IgmpCacheUpTime_Type = TimeTicks
_IgmpCacheUpTime_Object = MibTableColumn
igmpCacheUpTime = _IgmpCacheUpTime_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 5),
    _IgmpCacheUpTime_Type()
)
igmpCacheUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpCacheUpTime.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheUpTime.setDescription("The time elapsed since this entry was created.")
_IgmpCacheExpiryTime_Type = TimeTicks
_IgmpCacheExpiryTime_Object = MibTableColumn
igmpCacheExpiryTime = _IgmpCacheExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 6),
    _IgmpCacheExpiryTime_Type()
)
igmpCacheExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpCacheExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. A value of 0 indicates that the entry is only present because igmpCacheSelf is true and that if the router left the group, this entry would be aged out immediately. Note that some implementations may process membership reports from the local system in the same way as reports from other hosts, so a value of 0 is not required.")
_IgmpCacheStatus_Type = RowStatus
_IgmpCacheStatus_Object = MibTableColumn
igmpCacheStatus = _IgmpCacheStatus_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 7),
    _IgmpCacheStatus_Type()
)
igmpCacheStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    igmpCacheStatus.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheStatus.setDescription("The status of this entry.")
_IgmpCacheVersion1HostTimer_Type = TimeTicks
_IgmpCacheVersion1HostTimer_Object = MibTableColumn
igmpCacheVersion1HostTimer = _IgmpCacheVersion1HostTimer_Object(
    (1, 3, 6, 1, 2, 1, 85, 1, 2, 1, 8),
    _IgmpCacheVersion1HostTimer_Type()
)
igmpCacheVersion1HostTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    igmpCacheVersion1HostTimer.setStatus("current")
if mibBuilder.loadTexts:
    igmpCacheVersion1HostTimer.setDescription("The time remaining until the local router will assume that there are no longer any IGMP version 1 members on the IP subnet attached to this interface. Upon hearing any IGMPv1 Membership Report, this value is reset to the group membership timer. While this time remaining is non-zero, the local router ignores any IGMPv2 Leave messages for this group that it receives on this interface.")
_IgmpMIBConformance_ObjectIdentity = ObjectIdentity
igmpMIBConformance = _IgmpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 85, 2)
)
_IgmpMIBCompliances_ObjectIdentity = ObjectIdentity
igmpMIBCompliances = _IgmpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 85, 2, 1)
)
_IgmpMIBGroups_ObjectIdentity = ObjectIdentity
igmpMIBGroups = _IgmpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 85, 2, 2)
)

# Managed Objects groups

igmpBaseMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 85, 2, 2, 1)
)
igmpBaseMIBGroup.setObjects(
      *(("IGMP-STD-MIB", "igmpCacheSelf"),
        ("IGMP-STD-MIB", "igmpCacheStatus"),
        ("IGMP-STD-MIB", "igmpInterfaceStatus"))
)
if mibBuilder.loadTexts:
    igmpBaseMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    igmpBaseMIBGroup.setDescription("The basic collection of objects providing management of IGMP version 1 or 2.")

igmpRouterMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 85, 2, 2, 2)
)
igmpRouterMIBGroup.setObjects(
      *(("IGMP-STD-MIB", "igmpCacheUpTime"),
        ("IGMP-STD-MIB", "igmpCacheExpiryTime"),
        ("IGMP-STD-MIB", "igmpInterfaceJoins"),
        ("IGMP-STD-MIB", "igmpInterfaceGroups"),
        ("IGMP-STD-MIB", "igmpCacheLastReporter"),
        ("IGMP-STD-MIB", "igmpInterfaceQuerierUpTime"),
        ("IGMP-STD-MIB", "igmpInterfaceQuerierExpiryTime"),
        ("IGMP-STD-MIB", "igmpInterfaceQueryInterval"))
)
if mibBuilder.loadTexts:
    igmpRouterMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    igmpRouterMIBGroup.setDescription("A collection of additional objects for management of IGMP version 1 or 2 in routers.")

igmpV2HostMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 85, 2, 2, 3)
)
igmpV2HostMIBGroup.setObjects(
    ("IGMP-STD-MIB", "igmpInterfaceVersion1QuerierTimer")
)
if mibBuilder.loadTexts:
    igmpV2HostMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    igmpV2HostMIBGroup.setDescription("A collection of additional objects for management of IGMP version 2 in hosts.")

igmpHostOptMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 85, 2, 2, 4)
)
igmpHostOptMIBGroup.setObjects(
      *(("IGMP-STD-MIB", "igmpCacheLastReporter"),
        ("IGMP-STD-MIB", "igmpInterfaceQuerier"))
)
if mibBuilder.loadTexts:
    igmpHostOptMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    igmpHostOptMIBGroup.setDescription("A collection of optional objects for IGMP hosts. Supporting this group can be especially useful in an environment with a router which does not support the IGMP MIB.")

igmpV2RouterMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 85, 2, 2, 5)
)
igmpV2RouterMIBGroup.setObjects(
      *(("IGMP-STD-MIB", "igmpInterfaceVersion"),
        ("IGMP-STD-MIB", "igmpInterfaceQuerier"),
        ("IGMP-STD-MIB", "igmpInterfaceQueryMaxResponseTime"),
        ("IGMP-STD-MIB", "igmpInterfaceRobustness"),
        ("IGMP-STD-MIB", "igmpInterfaceWrongVersionQueries"),
        ("IGMP-STD-MIB", "igmpInterfaceLastMembQueryIntvl"),
        ("IGMP-STD-MIB", "igmpCacheVersion1HostTimer"))
)
if mibBuilder.loadTexts:
    igmpV2RouterMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    igmpV2RouterMIBGroup.setDescription("A collection of additional objects for management of IGMP version 2 in routers.")

igmpV2ProxyMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 85, 2, 2, 6)
)
igmpV2ProxyMIBGroup.setObjects(
    ("IGMP-STD-MIB", "igmpInterfaceProxyIfIndex")
)
if mibBuilder.loadTexts:
    igmpV2ProxyMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    igmpV2ProxyMIBGroup.setDescription("A collection of additional objects for management of IGMP proxy devices.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

igmpV1HostMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 85, 2, 1, 1)
)
igmpV1HostMIBCompliance.setObjects(
    ("IGMP-STD-MIB", "igmpBaseMIBGroup")
)
if mibBuilder.loadTexts:
    igmpV1HostMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    igmpV1HostMIBCompliance.setDescription("The compliance statement for hosts running IGMPv1 and implementing the IGMP MIB.")

igmpV1RouterMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 85, 2, 1, 2)
)
igmpV1RouterMIBCompliance.setObjects(
      *(("IGMP-STD-MIB", "igmpBaseMIBGroup"),
        ("IGMP-STD-MIB", "igmpRouterMIBGroup"))
)
if mibBuilder.loadTexts:
    igmpV1RouterMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    igmpV1RouterMIBCompliance.setDescription("The compliance statement for routers running IGMPv1 and implementing the IGMP MIB.")

igmpV2HostMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 85, 2, 1, 3)
)
igmpV2HostMIBCompliance.setObjects(
      *(("IGMP-STD-MIB", "igmpBaseMIBGroup"),
        ("IGMP-STD-MIB", "igmpV2HostMIBGroup"))
)
if mibBuilder.loadTexts:
    igmpV2HostMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    igmpV2HostMIBCompliance.setDescription("The compliance statement for hosts running IGMPv2 and implementing the IGMP MIB.")

igmpV2RouterMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 85, 2, 1, 4)
)
igmpV2RouterMIBCompliance.setObjects(
      *(("IGMP-STD-MIB", "igmpBaseMIBGroup"),
        ("IGMP-STD-MIB", "igmpRouterMIBGroup"),
        ("IGMP-STD-MIB", "igmpV2RouterMIBGroup"))
)
if mibBuilder.loadTexts:
    igmpV2RouterMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    igmpV2RouterMIBCompliance.setDescription("The compliance statement for routers running IGMPv2 and implementing the IGMP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IGMP-STD-MIB",
    **{"igmpStdMIB": igmpStdMIB,
       "igmpMIBObjects": igmpMIBObjects,
       "igmpInterfaceTable": igmpInterfaceTable,
       "igmpInterfaceEntry": igmpInterfaceEntry,
       "igmpInterfaceIfIndex": igmpInterfaceIfIndex,
       "igmpInterfaceQueryInterval": igmpInterfaceQueryInterval,
       "igmpInterfaceStatus": igmpInterfaceStatus,
       "igmpInterfaceVersion": igmpInterfaceVersion,
       "igmpInterfaceQuerier": igmpInterfaceQuerier,
       "igmpInterfaceQueryMaxResponseTime": igmpInterfaceQueryMaxResponseTime,
       "igmpInterfaceQuerierUpTime": igmpInterfaceQuerierUpTime,
       "igmpInterfaceQuerierExpiryTime": igmpInterfaceQuerierExpiryTime,
       "igmpInterfaceVersion1QuerierTimer": igmpInterfaceVersion1QuerierTimer,
       "igmpInterfaceWrongVersionQueries": igmpInterfaceWrongVersionQueries,
       "igmpInterfaceJoins": igmpInterfaceJoins,
       "igmpInterfaceProxyIfIndex": igmpInterfaceProxyIfIndex,
       "igmpInterfaceGroups": igmpInterfaceGroups,
       "igmpInterfaceRobustness": igmpInterfaceRobustness,
       "igmpInterfaceLastMembQueryIntvl": igmpInterfaceLastMembQueryIntvl,
       "igmpCacheTable": igmpCacheTable,
       "igmpCacheEntry": igmpCacheEntry,
       "igmpCacheAddress": igmpCacheAddress,
       "igmpCacheIfIndex": igmpCacheIfIndex,
       "igmpCacheSelf": igmpCacheSelf,
       "igmpCacheLastReporter": igmpCacheLastReporter,
       "igmpCacheUpTime": igmpCacheUpTime,
       "igmpCacheExpiryTime": igmpCacheExpiryTime,
       "igmpCacheStatus": igmpCacheStatus,
       "igmpCacheVersion1HostTimer": igmpCacheVersion1HostTimer,
       "igmpMIBConformance": igmpMIBConformance,
       "igmpMIBCompliances": igmpMIBCompliances,
       "igmpV1HostMIBCompliance": igmpV1HostMIBCompliance,
       "igmpV1RouterMIBCompliance": igmpV1RouterMIBCompliance,
       "igmpV2HostMIBCompliance": igmpV2HostMIBCompliance,
       "igmpV2RouterMIBCompliance": igmpV2RouterMIBCompliance,
       "igmpMIBGroups": igmpMIBGroups,
       "igmpBaseMIBGroup": igmpBaseMIBGroup,
       "igmpRouterMIBGroup": igmpRouterMIBGroup,
       "igmpV2HostMIBGroup": igmpV2HostMIBGroup,
       "igmpHostOptMIBGroup": igmpHostOptMIBGroup,
       "igmpV2RouterMIBGroup": igmpV2RouterMIBGroup,
       "igmpV2ProxyMIBGroup": igmpV2ProxyMIBGroup}
)
