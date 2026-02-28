# SNMP MIB module (IPV6-MLD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IPV6-MLD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:32:47 2026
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

(InetAddressIPv6,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv6")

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

mldMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 91)
)
if mibBuilder.loadTexts:
    mldMIB.setRevisions(
        ("2001-01-25 00:00",)
    )
if mibBuilder.loadTexts:
    mldMIB.setLastUpdated("200101250000Z")
if mibBuilder.loadTexts:
    mldMIB.setOrganization("IETF IPNGWG Working Group.")
if mibBuilder.loadTexts:
    mldMIB.setContactInfo(" Brian Haberman Nortel Networks 4309 Emperor Blvd. Durham, NC 27703 USA Phone: +1 919 992 4439 e-mail: haberman@nortelnetworks.com")
if mibBuilder.loadTexts:
    mldMIB.setDescription("The MIB module for MLD Management.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MldMIBObjects_ObjectIdentity = ObjectIdentity
mldMIBObjects = _MldMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 91, 1)
)
_MldInterfaceTable_Object = MibTable
mldInterfaceTable = _MldInterfaceTable_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1)
)
if mibBuilder.loadTexts:
    mldInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceTable.setDescription("The (conceptual) table listing the interfaces on which MLD is enabled.")
_MldInterfaceEntry_Object = MibTableRow
mldInterfaceEntry = _MldInterfaceEntry_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1)
)
mldInterfaceEntry.setIndexNames(
    (0, "IPV6-MLD-MIB", "mldInterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    mldInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceEntry.setDescription("An entry (conceptual row) representing an interface on which MLD is enabled.")
_MldInterfaceIfIndex_Type = InterfaceIndex
_MldInterfaceIfIndex_Object = MibTableColumn
mldInterfaceIfIndex = _MldInterfaceIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 1),
    _MldInterfaceIfIndex_Type()
)
mldInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mldInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceIfIndex.setDescription("The internetwork-layer interface value of the interface for which MLD is enabled.")


class _MldInterfaceQueryInterval_Type(Unsigned32):
    """Custom type mldInterfaceQueryInterval based on Unsigned32"""
    defaultValue = 125


_MldInterfaceQueryInterval_Type.__name__ = "Unsigned32"
_MldInterfaceQueryInterval_Object = MibTableColumn
mldInterfaceQueryInterval = _MldInterfaceQueryInterval_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 2),
    _MldInterfaceQueryInterval_Type()
)
mldInterfaceQueryInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceQueryInterval.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceQueryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    mldInterfaceQueryInterval.setDescription("The frequency at which MLD Host-Query packets are transmitted on this interface.")
_MldInterfaceStatus_Type = RowStatus
_MldInterfaceStatus_Object = MibTableColumn
mldInterfaceStatus = _MldInterfaceStatus_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 3),
    _MldInterfaceStatus_Type()
)
mldInterfaceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceStatus.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceStatus.setDescription("The activation of a row enables MLD on the interface. The destruction of a row disables MLD on the interface.")


class _MldInterfaceVersion_Type(Unsigned32):
    """Custom type mldInterfaceVersion based on Unsigned32"""
    defaultValue = 1


_MldInterfaceVersion_Type.__name__ = "Unsigned32"
_MldInterfaceVersion_Object = MibTableColumn
mldInterfaceVersion = _MldInterfaceVersion_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 4),
    _MldInterfaceVersion_Type()
)
mldInterfaceVersion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceVersion.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceVersion.setDescription("The version of MLD which is running on this interface. This object is a place holder to allow for new versions of MLD to be introduced. Version 1 of MLD is defined in RFC 2710.")


class _MldInterfaceQuerier_Type(InetAddressIPv6):
    """Custom type mldInterfaceQuerier based on InetAddressIPv6"""
    subtypeSpec = InetAddressIPv6.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_MldInterfaceQuerier_Type.__name__ = "InetAddressIPv6"
_MldInterfaceQuerier_Object = MibTableColumn
mldInterfaceQuerier = _MldInterfaceQuerier_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 5),
    _MldInterfaceQuerier_Type()
)
mldInterfaceQuerier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldInterfaceQuerier.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceQuerier.setDescription("The address of the MLD Querier on the IPv6 subnet to which this interface is attached.")


class _MldInterfaceQueryMaxRespDelay_Type(Unsigned32):
    """Custom type mldInterfaceQueryMaxRespDelay based on Unsigned32"""
    defaultValue = 10


_MldInterfaceQueryMaxRespDelay_Type.__name__ = "Unsigned32"
_MldInterfaceQueryMaxRespDelay_Object = MibTableColumn
mldInterfaceQueryMaxRespDelay = _MldInterfaceQueryMaxRespDelay_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 6),
    _MldInterfaceQueryMaxRespDelay_Type()
)
mldInterfaceQueryMaxRespDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceQueryMaxRespDelay.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceQueryMaxRespDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    mldInterfaceQueryMaxRespDelay.setDescription("The maximum query response time advertised in MLD queries on this interface.")
_MldInterfaceJoins_Type = Counter32
_MldInterfaceJoins_Object = MibTableColumn
mldInterfaceJoins = _MldInterfaceJoins_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 7),
    _MldInterfaceJoins_Type()
)
mldInterfaceJoins.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldInterfaceJoins.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceJoins.setDescription("The number of times a group membership has been added on this interface; that is, the number of times an entry for this interface has been added to the Cache Table. This object gives an indication of the amount of MLD activity over time.")
_MldInterfaceGroups_Type = Gauge32
_MldInterfaceGroups_Object = MibTableColumn
mldInterfaceGroups = _MldInterfaceGroups_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 8),
    _MldInterfaceGroups_Type()
)
mldInterfaceGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldInterfaceGroups.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceGroups.setDescription("The current number of entries for this interface in the Cache Table.")


class _MldInterfaceRobustness_Type(Unsigned32):
    """Custom type mldInterfaceRobustness based on Unsigned32"""
    defaultValue = 2


_MldInterfaceRobustness_Type.__name__ = "Unsigned32"
_MldInterfaceRobustness_Object = MibTableColumn
mldInterfaceRobustness = _MldInterfaceRobustness_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 9),
    _MldInterfaceRobustness_Type()
)
mldInterfaceRobustness.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceRobustness.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceRobustness.setDescription("The Robustness Variable allows tuning for the expected packet loss on a subnet. If a subnet is expected to be lossy, the Robustness Variable may be increased. MLD is robust to (Robustness Variable-1) packet losses. The discussion of the Robustness Variable is in Section 7.1 of RFC 2710.")


class _MldInterfaceLastListenQueryIntvl_Type(Unsigned32):
    """Custom type mldInterfaceLastListenQueryIntvl based on Unsigned32"""
    defaultValue = 1


_MldInterfaceLastListenQueryIntvl_Type.__name__ = "Unsigned32"
_MldInterfaceLastListenQueryIntvl_Object = MibTableColumn
mldInterfaceLastListenQueryIntvl = _MldInterfaceLastListenQueryIntvl_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 10),
    _MldInterfaceLastListenQueryIntvl_Type()
)
mldInterfaceLastListenQueryIntvl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceLastListenQueryIntvl.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceLastListenQueryIntvl.setUnits("seconds")
if mibBuilder.loadTexts:
    mldInterfaceLastListenQueryIntvl.setDescription("The Last Member Query Interval is the Max Response Delay inserted into Group-Specific Queries sent in response to Leave Group messages, and is also the amount of time between Group-Specific Query messages. This value may be tuned to modify the leave latency of the network. A reduced value results in reduced time to detect the loss of the last member of a group.")


class _MldInterfaceProxyIfIndex_Type(InterfaceIndexOrZero):
    """Custom type mldInterfaceProxyIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_MldInterfaceProxyIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_MldInterfaceProxyIfIndex_Object = MibTableColumn
mldInterfaceProxyIfIndex = _MldInterfaceProxyIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 11),
    _MldInterfaceProxyIfIndex_Type()
)
mldInterfaceProxyIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldInterfaceProxyIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceProxyIfIndex.setDescription("Some devices implement a form of MLD proxying whereby memberships learned on the interface represented by this row, cause MLD Multicast Listener Reports to be sent on the internetwork-layer interface identified by this object. Such a device would implement mldRouterMIBGroup only on its router interfaces (those interfaces with non-zero mldInterfaceProxyIfIndex). Typically, the value of this object is 0, indicating that no proxying is being done.")
_MldInterfaceQuerierUpTime_Type = TimeTicks
_MldInterfaceQuerierUpTime_Object = MibTableColumn
mldInterfaceQuerierUpTime = _MldInterfaceQuerierUpTime_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 12),
    _MldInterfaceQuerierUpTime_Type()
)
mldInterfaceQuerierUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldInterfaceQuerierUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceQuerierUpTime.setDescription("The time since mldInterfaceQuerier was last changed.")
_MldInterfaceQuerierExpiryTime_Type = TimeTicks
_MldInterfaceQuerierExpiryTime_Object = MibTableColumn
mldInterfaceQuerierExpiryTime = _MldInterfaceQuerierExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 1, 1, 13),
    _MldInterfaceQuerierExpiryTime_Type()
)
mldInterfaceQuerierExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldInterfaceQuerierExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    mldInterfaceQuerierExpiryTime.setDescription("The time remaining before the Other Querier Present Timer expires. If the local system is the querier, the value of this object is zero.")
_MldCacheTable_Object = MibTable
mldCacheTable = _MldCacheTable_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2)
)
if mibBuilder.loadTexts:
    mldCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheTable.setDescription("The (conceptual) table listing the IPv6 multicast groups for which there are members on a particular interface.")
_MldCacheEntry_Object = MibTableRow
mldCacheEntry = _MldCacheEntry_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1)
)
mldCacheEntry.setIndexNames(
    (0, "IPV6-MLD-MIB", "mldCacheAddress"),
    (0, "IPV6-MLD-MIB", "mldCacheIfIndex"),
)
if mibBuilder.loadTexts:
    mldCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheEntry.setDescription("An entry (conceptual row) in the mldCacheTable.")


class _MldCacheAddress_Type(InetAddressIPv6):
    """Custom type mldCacheAddress based on InetAddressIPv6"""
    subtypeSpec = InetAddressIPv6.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_MldCacheAddress_Type.__name__ = "InetAddressIPv6"
_MldCacheAddress_Object = MibTableColumn
mldCacheAddress = _MldCacheAddress_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 1),
    _MldCacheAddress_Type()
)
mldCacheAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mldCacheAddress.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheAddress.setDescription("The IPv6 multicast group address for which this entry contains information.")
_MldCacheIfIndex_Type = InterfaceIndex
_MldCacheIfIndex_Object = MibTableColumn
mldCacheIfIndex = _MldCacheIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 2),
    _MldCacheIfIndex_Type()
)
mldCacheIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mldCacheIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheIfIndex.setDescription("The internetwork-layer interface for which this entry contains information for an IPv6 multicast group address.")


class _MldCacheSelf_Type(TruthValue):
    """Custom type mldCacheSelf based on TruthValue"""
    defaultValue = 1


_MldCacheSelf_Type.__name__ = "TruthValue"
_MldCacheSelf_Object = MibTableColumn
mldCacheSelf = _MldCacheSelf_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 3),
    _MldCacheSelf_Type()
)
mldCacheSelf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldCacheSelf.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheSelf.setDescription("An indication of whether the local system is a member of this group address on this interface.")


class _MldCacheLastReporter_Type(InetAddressIPv6):
    """Custom type mldCacheLastReporter based on InetAddressIPv6"""
    subtypeSpec = InetAddressIPv6.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16


_MldCacheLastReporter_Type.__name__ = "InetAddressIPv6"
_MldCacheLastReporter_Object = MibTableColumn
mldCacheLastReporter = _MldCacheLastReporter_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 4),
    _MldCacheLastReporter_Type()
)
mldCacheLastReporter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldCacheLastReporter.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheLastReporter.setDescription("The IPv6 address of the source of the last membership report received for this IPv6 Multicast group address on this interface. If no membership report has been received, this object has the value 0::0.")
_MldCacheUpTime_Type = TimeTicks
_MldCacheUpTime_Object = MibTableColumn
mldCacheUpTime = _MldCacheUpTime_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 5),
    _MldCacheUpTime_Type()
)
mldCacheUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldCacheUpTime.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheUpTime.setDescription("The time elapsed since this entry was created.")
_MldCacheExpiryTime_Type = TimeTicks
_MldCacheExpiryTime_Object = MibTableColumn
mldCacheExpiryTime = _MldCacheExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 6),
    _MldCacheExpiryTime_Type()
)
mldCacheExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mldCacheExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. A value of 0 indicates that the entry is only present because mldCacheSelf is true and that if the router left the group, this entry would be aged out immediately. Note that some implementations may process Membership Reports from the local system in the same way as reports from other hosts, so a value of 0 is not required.")
_MldCacheStatus_Type = RowStatus
_MldCacheStatus_Object = MibTableColumn
mldCacheStatus = _MldCacheStatus_Object(
    (1, 3, 6, 1, 2, 1, 91, 1, 2, 1, 7),
    _MldCacheStatus_Type()
)
mldCacheStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mldCacheStatus.setStatus("current")
if mibBuilder.loadTexts:
    mldCacheStatus.setDescription("The status of this row, by which new entries may be created, or existing entries deleted from this table.")
_MldMIBConformance_ObjectIdentity = ObjectIdentity
mldMIBConformance = _MldMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 91, 2)
)
_MldMIBCompliances_ObjectIdentity = ObjectIdentity
mldMIBCompliances = _MldMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 91, 2, 1)
)
_MldMIBGroups_ObjectIdentity = ObjectIdentity
mldMIBGroups = _MldMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 91, 2, 2)
)

# Managed Objects groups

mldBaseMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 91, 2, 2, 1)
)
mldBaseMIBGroup.setObjects(
      *(("IPV6-MLD-MIB", "mldCacheSelf"),
        ("IPV6-MLD-MIB", "mldCacheStatus"),
        ("IPV6-MLD-MIB", "mldInterfaceStatus"))
)
if mibBuilder.loadTexts:
    mldBaseMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    mldBaseMIBGroup.setDescription("The basic collection of objects providing management of MLD. The mldBaseMIBGroup is designed to allow for the manager creation and deletion of MLD cache entries.")

mldRouterMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 91, 2, 2, 2)
)
mldRouterMIBGroup.setObjects(
      *(("IPV6-MLD-MIB", "mldCacheUpTime"),
        ("IPV6-MLD-MIB", "mldCacheExpiryTime"),
        ("IPV6-MLD-MIB", "mldInterfaceQueryInterval"),
        ("IPV6-MLD-MIB", "mldInterfaceJoins"),
        ("IPV6-MLD-MIB", "mldInterfaceGroups"),
        ("IPV6-MLD-MIB", "mldCacheLastReporter"),
        ("IPV6-MLD-MIB", "mldInterfaceQuerierUpTime"),
        ("IPV6-MLD-MIB", "mldInterfaceQuerierExpiryTime"),
        ("IPV6-MLD-MIB", "mldInterfaceQuerier"),
        ("IPV6-MLD-MIB", "mldInterfaceVersion"),
        ("IPV6-MLD-MIB", "mldInterfaceQueryMaxRespDelay"),
        ("IPV6-MLD-MIB", "mldInterfaceRobustness"),
        ("IPV6-MLD-MIB", "mldInterfaceLastListenQueryIntvl"))
)
if mibBuilder.loadTexts:
    mldRouterMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    mldRouterMIBGroup.setDescription("A collection of additional objects for management of MLD in routers.")

mldHostMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 91, 2, 2, 3)
)
mldHostMIBGroup.setObjects(
    ("IPV6-MLD-MIB", "mldInterfaceQuerier")
)
if mibBuilder.loadTexts:
    mldHostMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    mldHostMIBGroup.setDescription("A collection of additional objects for management of MLD in hosts.")

mldProxyMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 91, 2, 2, 4)
)
mldProxyMIBGroup.setObjects(
    ("IPV6-MLD-MIB", "mldInterfaceProxyIfIndex")
)
if mibBuilder.loadTexts:
    mldProxyMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    mldProxyMIBGroup.setDescription("A collection of additional objects for management of MLD proxy devices.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

mldHostMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 91, 2, 1, 1)
)
mldHostMIBCompliance.setObjects(
      *(("IPV6-MLD-MIB", "mldBaseMIBGroup"),
        ("IPV6-MLD-MIB", "mldHostMIBGroup"))
)
if mibBuilder.loadTexts:
    mldHostMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mldHostMIBCompliance.setDescription("The compliance statement for hosts running MLD and implementing the MLD MIB.")

mldRouterMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 91, 2, 1, 2)
)
mldRouterMIBCompliance.setObjects(
      *(("IPV6-MLD-MIB", "mldBaseMIBGroup"),
        ("IPV6-MLD-MIB", "mldRouterMIBGroup"))
)
if mibBuilder.loadTexts:
    mldRouterMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mldRouterMIBCompliance.setDescription("The compliance statement for routers running MLD and implementing the MLD MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IPV6-MLD-MIB",
    **{"mldMIB": mldMIB,
       "mldMIBObjects": mldMIBObjects,
       "mldInterfaceTable": mldInterfaceTable,
       "mldInterfaceEntry": mldInterfaceEntry,
       "mldInterfaceIfIndex": mldInterfaceIfIndex,
       "mldInterfaceQueryInterval": mldInterfaceQueryInterval,
       "mldInterfaceStatus": mldInterfaceStatus,
       "mldInterfaceVersion": mldInterfaceVersion,
       "mldInterfaceQuerier": mldInterfaceQuerier,
       "mldInterfaceQueryMaxRespDelay": mldInterfaceQueryMaxRespDelay,
       "mldInterfaceJoins": mldInterfaceJoins,
       "mldInterfaceGroups": mldInterfaceGroups,
       "mldInterfaceRobustness": mldInterfaceRobustness,
       "mldInterfaceLastListenQueryIntvl": mldInterfaceLastListenQueryIntvl,
       "mldInterfaceProxyIfIndex": mldInterfaceProxyIfIndex,
       "mldInterfaceQuerierUpTime": mldInterfaceQuerierUpTime,
       "mldInterfaceQuerierExpiryTime": mldInterfaceQuerierExpiryTime,
       "mldCacheTable": mldCacheTable,
       "mldCacheEntry": mldCacheEntry,
       "mldCacheAddress": mldCacheAddress,
       "mldCacheIfIndex": mldCacheIfIndex,
       "mldCacheSelf": mldCacheSelf,
       "mldCacheLastReporter": mldCacheLastReporter,
       "mldCacheUpTime": mldCacheUpTime,
       "mldCacheExpiryTime": mldCacheExpiryTime,
       "mldCacheStatus": mldCacheStatus,
       "mldMIBConformance": mldMIBConformance,
       "mldMIBCompliances": mldMIBCompliances,
       "mldHostMIBCompliance": mldHostMIBCompliance,
       "mldRouterMIBCompliance": mldRouterMIBCompliance,
       "mldMIBGroups": mldMIBGroups,
       "mldBaseMIBGroup": mldBaseMIBGroup,
       "mldRouterMIBGroup": mldRouterMIBGroup,
       "mldHostMIBGroup": mldHostMIBGroup,
       "mldProxyMIBGroup": mldProxyMIBGroup}
)
