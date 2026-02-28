# SNMP MIB module (CISCO-IP-LOCAL-POOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-LOCAL-POOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:50 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpLocalPoolMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326)
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIB.setRevisions(
        ("2007-11-12 00:00",
         "2005-01-11 00:00",
         "2003-04-03 20:00")
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIB.setLastUpdated("200711120000Z")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIB.setDescription("This MIB defines the configuration and monitoring capabilities relating to local IP pools. Local IP pools have the following characteristics: - An IP local pool consists of one or more IP address ranges. - An IP pool group consists of one or more IP local pools. - An IP local pool can only belong to one IP pool group. - IP local pools that belong to different groups can have overlapping addresses. - IP local pool names are unique even when they belong to different groups. - Addresses within an IP pool group can not overlap. - IP local pools without an explicit group name are considered members of the base system group. In this MIB, the base system group is represented by a null IP pool group name. This MIB defines objects that expose the relationship between IP pool groups and IP local pools. There exist other objects that maintain statistics about the address usage of IP local pools.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CIpLocalPoolName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )

    if mibBuilder.loadTexts:
        description = "A non-empty string that uniquely identifies an IP local pool."


class CIpLocalPoolGroupNameOrNull(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 48),
    )

    if mibBuilder.loadTexts:
        description = "A string that uniquely identifies an IP pool group. The value of null is object-specific and must therefore be defined as part of the description of any object which uses this syntax."


class CIpLocalPoolPercentage(TextualConvention, Gauge32):
    status = "current"
    displayHint = "d-2"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage associated with the addresses used in a IP local pool."


# MIB Managed Objects in the order of their OIDs

_CiscoIpLocalPoolMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpLocalPoolMIBNotifs = _CiscoIpLocalPoolMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 0)
)
_CiscoIpLocalPoolMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpLocalPoolMIBObjects = _CiscoIpLocalPoolMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1)
)
_CIpLocalPoolConfig_ObjectIdentity = ObjectIdentity
cIpLocalPoolConfig = _CIpLocalPoolConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1)
)
_CIpLocalPoolNotificationsEnable_Type = TruthValue
_CIpLocalPoolNotificationsEnable_Object = MibScalar
cIpLocalPoolNotificationsEnable = _CIpLocalPoolNotificationsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 1),
    _CIpLocalPoolNotificationsEnable_Type()
)
cIpLocalPoolNotificationsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpLocalPoolNotificationsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolNotificationsEnable.setDescription("An indication of whether the notifications defined by the ciscoIpLocalPoolNotifGroup are enabled.")
_CIpLocalPoolConfigTable_Object = MibTable
cIpLocalPoolConfigTable = _CIpLocalPoolConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cIpLocalPoolConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolConfigTable.setDescription("This table manages the creation, modification, and deletion of IP local pools using the RowStatus textual convention. An entry in this table defines an IP address range that is associated with an IP local pool. A conceptual row in this table can not be modified while cIpLocalPoolRowStatus is set to 'active'. Since IP local pool names are unique even when they belong to different groups, and addresses within a group can not overlap, a row in this table is uniquely indexed by the pool name, and by the low address of the IP local pool together with its address type.")
_CIpLocalPoolConfigEntry_Object = MibTableRow
cIpLocalPoolConfigEntry = _CIpLocalPoolConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1)
)
cIpLocalPoolConfigEntry.setIndexNames(
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolName"),
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAddrType"),
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAddressLo"),
)
if mibBuilder.loadTexts:
    cIpLocalPoolConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolConfigEntry.setDescription("Each entry provides information about a particular IP local pool, including the number of free and used addresses and its priority.")
_CIpLocalPoolName_Type = CIpLocalPoolName
_CIpLocalPoolName_Object = MibTableColumn
cIpLocalPoolName = _CIpLocalPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 1),
    _CIpLocalPoolName_Type()
)
cIpLocalPoolName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpLocalPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolName.setDescription("An arbitrary non-empty string that uniquely identifies the IP local pool. This name must be unique among all the local IP pools even when they belong to different pool groups.")
_CIpLocalPoolAddrType_Type = InetAddressType
_CIpLocalPoolAddrType_Object = MibTableColumn
cIpLocalPoolAddrType = _CIpLocalPoolAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 2),
    _CIpLocalPoolAddrType_Type()
)
cIpLocalPoolAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpLocalPoolAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAddrType.setDescription("This object specifies the address type of cIpLocalPoolAddressLo and cIpLocalPoolAddressHi.")
_CIpLocalPoolAddressLo_Type = InetAddress
_CIpLocalPoolAddressLo_Object = MibTableColumn
cIpLocalPoolAddressLo = _CIpLocalPoolAddressLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 3),
    _CIpLocalPoolAddressLo_Type()
)
cIpLocalPoolAddressLo.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpLocalPoolAddressLo.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAddressLo.setDescription("This object specifies the first IP address of the range of IP addresses contained by this pool entry. The address type of this object is described by cIpLocalPoolAddrType. This address must be less than or equal to the address in cIpLocalPoolAddressHi.")
_CIpLocalPoolAddressHi_Type = InetAddress
_CIpLocalPoolAddressHi_Object = MibTableColumn
cIpLocalPoolAddressHi = _CIpLocalPoolAddressHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 4),
    _CIpLocalPoolAddressHi_Type()
)
cIpLocalPoolAddressHi.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpLocalPoolAddressHi.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAddressHi.setDescription("This object specifies the last IP address of the range of IP addresses mapped by this pool entry. The address type of this object is described by cIpLocalPoolAddrType. If only a single address is being mapped, the value of this object is equal to the value of cIpLocalPoolAddressLo.")
_CIpLocalPoolFreeAddrs_Type = Gauge32
_CIpLocalPoolFreeAddrs_Object = MibTableColumn
cIpLocalPoolFreeAddrs = _CIpLocalPoolFreeAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 5),
    _CIpLocalPoolFreeAddrs_Type()
)
cIpLocalPoolFreeAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolFreeAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolFreeAddrs.setDescription("The number of IP addresses available for use in the range of IP addresses.")
_CIpLocalPoolInUseAddrs_Type = Gauge32
_CIpLocalPoolInUseAddrs_Object = MibTableColumn
cIpLocalPoolInUseAddrs = _CIpLocalPoolInUseAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 6),
    _CIpLocalPoolInUseAddrs_Type()
)
cIpLocalPoolInUseAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolInUseAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolInUseAddrs.setDescription("The number of IP addresses being used in the range of IP addresses.")


class _CIpLocalPoolGroupContainedIn_Type(CIpLocalPoolGroupNameOrNull):
    """Custom type cIpLocalPoolGroupContainedIn based on CIpLocalPoolGroupNameOrNull"""
    defaultValue = OctetString("")


_CIpLocalPoolGroupContainedIn_Type.__name__ = "CIpLocalPoolGroupNameOrNull"
_CIpLocalPoolGroupContainedIn_Object = MibTableColumn
cIpLocalPoolGroupContainedIn = _CIpLocalPoolGroupContainedIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 7),
    _CIpLocalPoolGroupContainedIn_Type()
)
cIpLocalPoolGroupContainedIn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupContainedIn.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupContainedIn.setDescription("This object relates an IP local pool to its IP pool group. A null string indicates this IP local pool is not contained in a named IP pool group, but that it is contained in the base IP pool group. An IP local pool can only belong to one IP pool group.")
_CIpLocalPoolRowStatus_Type = RowStatus
_CIpLocalPoolRowStatus_Object = MibTableColumn
cIpLocalPoolRowStatus = _CIpLocalPoolRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 8),
    _CIpLocalPoolRowStatus_Type()
)
cIpLocalPoolRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpLocalPoolRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolRowStatus.setDescription("This object facilitates the creation, or deletion of a conceptual row in this table.")


class _CIpLocalPoolPriority_Type(Unsigned32):
    """Custom type cIpLocalPoolPriority based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CIpLocalPoolPriority_Type.__name__ = "Unsigned32"
_CIpLocalPoolPriority_Object = MibTableColumn
cIpLocalPoolPriority = _CIpLocalPoolPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 1, 2, 1, 9),
    _CIpLocalPoolPriority_Type()
)
cIpLocalPoolPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpLocalPoolPriority.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolPriority.setDescription("This object specifies priority of the IP local pool, where smaller value indicates the lower priority. The priority value is used in assigning IP Address from local pools.")
_CIpLocalPoolGroup_ObjectIdentity = ObjectIdentity
cIpLocalPoolGroup = _CIpLocalPoolGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2)
)
_CIpLocalPoolGroupContainsTable_Object = MibTable
cIpLocalPoolGroupContainsTable = _CIpLocalPoolGroupContainsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cIpLocalPoolGroupContainsTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupContainsTable.setDescription("A table which exposes the container/'containee' relationships between local IP pools and IP pool groups. Entries in this table are created or deleted as a by-product of creating or deleting entries in the cIpLocalPoolConfigTable. When an entry is created and activated in the cIpLocalPoolConfigTable table, an entry in this table will come into existence if it does not already exist. When an entry is deleted in the cIpLocalPoolConfigTable table, if there is no other entry existing in that table with the same cIpLocalPoolGroupContainedIn and cIpLocalPoolName, the entry in this table with the respective cIpLocalPoolGroupName and cIpLocalPoolName indices will be removed.")
_CIpLocalPoolGroupContainsEntry_Object = MibTableRow
cIpLocalPoolGroupContainsEntry = _CIpLocalPoolGroupContainsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 1, 1)
)
cIpLocalPoolGroupContainsEntry.setIndexNames(
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolGroupName"),
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolChildIndex"),
)
if mibBuilder.loadTexts:
    cIpLocalPoolGroupContainsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupContainsEntry.setDescription("Each entry describes single container/'containee' relationship. Pool names can only be associated with one group. Pools carry implicit group identifiers because pool names can only be associated with one group. An entry in this table describes such an association.")
_CIpLocalPoolGroupName_Type = CIpLocalPoolGroupNameOrNull
_CIpLocalPoolGroupName_Object = MibTableColumn
cIpLocalPoolGroupName = _CIpLocalPoolGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 1, 1, 1),
    _CIpLocalPoolGroupName_Type()
)
cIpLocalPoolGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupName.setDescription("A unique group name that identifies the IP pool group. The null string represents the base IP pool group.")
_CIpLocalPoolChildIndex_Type = CIpLocalPoolName
_CIpLocalPoolChildIndex_Object = MibTableColumn
cIpLocalPoolChildIndex = _CIpLocalPoolChildIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 1, 1, 2),
    _CIpLocalPoolChildIndex_Type()
)
cIpLocalPoolChildIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolChildIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolChildIndex.setDescription("The value of cIpLocalPoolName for the contained IP local pool.")
_CIpLocalPoolGroupTable_Object = MibTable
cIpLocalPoolGroupTable = _CIpLocalPoolGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cIpLocalPoolGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupTable.setDescription("This table provides statistics for configured IP pool groups. Entries in this table are created as the result of adding a new IP pool group to the cIpLocalPoolConfigTable. Entries in this table are deleted as the result of removing all IP local pools that are contained in an IP pool group in the cIpLocalPoolConfigTable. An entry in this table is uniquely indexed by IP pool group name.")
_CIpLocalPoolGroupEntry_Object = MibTableRow
cIpLocalPoolGroupEntry = _CIpLocalPoolGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 2, 1)
)
cIpLocalPoolGroupEntry.setIndexNames(
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolGroupName"),
)
if mibBuilder.loadTexts:
    cIpLocalPoolGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupEntry.setDescription("Each entry provides information about a particular IP pool group and the number of free and used addresses in an IP pool group.")
_CIpLocalPoolGroupFreeAddrs_Type = Gauge32
_CIpLocalPoolGroupFreeAddrs_Object = MibTableColumn
cIpLocalPoolGroupFreeAddrs = _CIpLocalPoolGroupFreeAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 2, 1, 1),
    _CIpLocalPoolGroupFreeAddrs_Type()
)
cIpLocalPoolGroupFreeAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupFreeAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupFreeAddrs.setDescription("The number of IP addresses available for use in the IP pool group.")
_CIpLocalPoolGroupInUseAddrs_Type = Gauge32
_CIpLocalPoolGroupInUseAddrs_Object = MibTableColumn
cIpLocalPoolGroupInUseAddrs = _CIpLocalPoolGroupInUseAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 2, 2, 1, 2),
    _CIpLocalPoolGroupInUseAddrs_Type()
)
cIpLocalPoolGroupInUseAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupInUseAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolGroupInUseAddrs.setDescription("The number of IP addresses that have been allocated from the IP pool group.")
_CIpLocalPoolStats_ObjectIdentity = ObjectIdentity
cIpLocalPoolStats = _CIpLocalPoolStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3)
)
_CIpLocalPoolStatsTable_Object = MibTable
cIpLocalPoolStatsTable = _CIpLocalPoolStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cIpLocalPoolStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatsTable.setDescription("A table providing statistics for each IP local pool. Entries in this table are created as the result of adding a new IP local pool to the cIpLocalPoolConfigTable. Entries in this table are deleted as the result of removing all the address ranges that are contained in an IP local pool in the cIpLocalPoolConfigTable. Entries in this table are uniquely indexed by the name of the IP local pool.")
_CIpLocalPoolStatsEntry_Object = MibTableRow
cIpLocalPoolStatsEntry = _CIpLocalPoolStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1)
)
cIpLocalPoolStatsEntry.setIndexNames(
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolName"),
)
if mibBuilder.loadTexts:
    cIpLocalPoolStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatsEntry.setDescription("Each entry provides statistical information about a particular IP local pool, and the total number of free and used addresses of all the ranges in an IP local pool.")
_CIpLocalPoolStatFreeAddrs_Type = Gauge32
_CIpLocalPoolStatFreeAddrs_Object = MibTableColumn
cIpLocalPoolStatFreeAddrs = _CIpLocalPoolStatFreeAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 1),
    _CIpLocalPoolStatFreeAddrs_Type()
)
cIpLocalPoolStatFreeAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolStatFreeAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatFreeAddrs.setDescription("The number of IP addresses available for use in this IP local pool.")
_CIpLocalPoolStatInUseAddrs_Type = Gauge32
_CIpLocalPoolStatInUseAddrs_Object = MibTableColumn
cIpLocalPoolStatInUseAddrs = _CIpLocalPoolStatInUseAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 2),
    _CIpLocalPoolStatInUseAddrs_Type()
)
cIpLocalPoolStatInUseAddrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolStatInUseAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatInUseAddrs.setDescription("The number of IP addresses being used in this IP local pool.")
_CIpLocalPoolStatHiWaterUsedAddrs_Type = Unsigned32
_CIpLocalPoolStatHiWaterUsedAddrs_Object = MibTableColumn
cIpLocalPoolStatHiWaterUsedAddrs = _CIpLocalPoolStatHiWaterUsedAddrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 3),
    _CIpLocalPoolStatHiWaterUsedAddrs_Type()
)
cIpLocalPoolStatHiWaterUsedAddrs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpLocalPoolStatHiWaterUsedAddrs.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatHiWaterUsedAddrs.setDescription("This object contains the high water mark of used addresses in an IP local pool since pool creation, since the system was restarted, or since this object was reset, whichever occurred last. This object can only be set to zero, and by doing so, it is reset to the value of cIpLocalPoolStatInUseAddrs. Since the number of addresses in a pool can be reduced (e.g. by deleting one of its ranges), the value of this object may be greater than the sum of cIpLocalPoolStatFreeAddrs and cIpLocalPoolStatInUseAddrs.")


class _CIpLocalPoolStatInUseAddrThldLo_Type(Unsigned32):
    """Custom type cIpLocalPoolStatInUseAddrThldLo based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CIpLocalPoolStatInUseAddrThldLo_Type.__name__ = "Unsigned32"
_CIpLocalPoolStatInUseAddrThldLo_Object = MibTableColumn
cIpLocalPoolStatInUseAddrThldLo = _CIpLocalPoolStatInUseAddrThldLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 4),
    _CIpLocalPoolStatInUseAddrThldLo_Type()
)
cIpLocalPoolStatInUseAddrThldLo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpLocalPoolStatInUseAddrThldLo.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatInUseAddrThldLo.setDescription("When the number of used addresses in an IP local pool falls below this threshold value, the ciscoIpLocalPoolInUseAddrNoti notification will be rearmed. The value of this object should never be greater than the value of cIpLocalPoolStatInUseAddrThldHi.")


class _CIpLocalPoolStatInUseAddrThldHi_Type(Unsigned32):
    """Custom type cIpLocalPoolStatInUseAddrThldHi based on Unsigned32"""
    defaultValue = 4294967295

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CIpLocalPoolStatInUseAddrThldHi_Type.__name__ = "Unsigned32"
_CIpLocalPoolStatInUseAddrThldHi_Object = MibTableColumn
cIpLocalPoolStatInUseAddrThldHi = _CIpLocalPoolStatInUseAddrThldHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 5),
    _CIpLocalPoolStatInUseAddrThldHi_Type()
)
cIpLocalPoolStatInUseAddrThldHi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpLocalPoolStatInUseAddrThldHi.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolStatInUseAddrThldHi.setDescription("When the number of used addresses in an IP local pool is equal or exceeds this threshold value, a ciscoIpLocalPoolInUseAddrNoti notification will be generated. Once this notification is generated, it will be disarmed and it will not be generated again until the number of used address falls below the value indicated by cIpLocalPoolStatInUseAddrThldLo. The value of this object should never be smaller than the value of cIpLocalPoolStatInUseAddrThldLo.")


class _CIpLocalPoolPercentAddrThldLo_Type(CIpLocalPoolPercentage):
    """Custom type cIpLocalPoolPercentAddrThldLo based on CIpLocalPoolPercentage"""
    defaultValue = 0


_CIpLocalPoolPercentAddrThldLo_Type.__name__ = "CIpLocalPoolPercentage"
_CIpLocalPoolPercentAddrThldLo_Object = MibTableColumn
cIpLocalPoolPercentAddrThldLo = _CIpLocalPoolPercentAddrThldLo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 6),
    _CIpLocalPoolPercentAddrThldLo_Type()
)
cIpLocalPoolPercentAddrThldLo.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpLocalPoolPercentAddrThldLo.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolPercentAddrThldLo.setDescription("When the percentage of used addresses in an IP local pool falls below this threshold value, a cilpPercentAddrUsedLoNotif notification will be generated. Once the notification is generated, it will be disarmed and it will not be generated again until the number of used addresses equals or exceeds the value indicated by cIpLocalPoolPercentAddrThldHi. The value of this object should never be greater than the value of cIpLocalPoolPercentAddrThldHi.")


class _CIpLocalPoolPercentAddrThldHi_Type(CIpLocalPoolPercentage):
    """Custom type cIpLocalPoolPercentAddrThldHi based on CIpLocalPoolPercentage"""
    defaultValue = 100


_CIpLocalPoolPercentAddrThldHi_Type.__name__ = "CIpLocalPoolPercentage"
_CIpLocalPoolPercentAddrThldHi_Object = MibTableColumn
cIpLocalPoolPercentAddrThldHi = _CIpLocalPoolPercentAddrThldHi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 1, 1, 7),
    _CIpLocalPoolPercentAddrThldHi_Type()
)
cIpLocalPoolPercentAddrThldHi.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpLocalPoolPercentAddrThldHi.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolPercentAddrThldHi.setDescription("When the percentage of used addresses in an IP local pool is equal or exceeds this threshold value, a cilpPercentAddrUsedHiNotif notification will be generated. Once the notification is generated, it will be disarmed and it will not be generated again until the number of used addresses falls below the value indicated by cIpLocalPoolPercentAddrThldLo. The value of this object should never be smaller than the value of cIpLocalPoolPercentAddrThldLo.")
_CIpLocalPoolAllocTable_Object = MibTable
cIpLocalPoolAllocTable = _CIpLocalPoolAllocTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cIpLocalPoolAllocTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocTable.setDescription("This table lists all addresses that have been allocated out of an IP local pool. Entries in this table are created when a remote peer allocates an address from one of the IP local pools in the cIpLocalPoolConfigTable. Entries in this table are deleted when a remote peer deallocates an address from one of the IP local pool in the cIpLocalPoolConfigTable. Entries in this table are uniquely indexed by the name of the IP local pool, and the allocated address, together with its address type.")
_CIpLocalPoolAllocEntry_Object = MibTableRow
cIpLocalPoolAllocEntry = _CIpLocalPoolAllocEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 2, 1)
)
cIpLocalPoolAllocEntry.setIndexNames(
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolName"),
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAllocAddrType"),
    (0, "CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAllocAddr"),
)
if mibBuilder.loadTexts:
    cIpLocalPoolAllocEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocEntry.setDescription("Each entry refers to conceptual row that associates an IP addresses with the interface where the request was received, and the user that requested the address.")
_CIpLocalPoolAllocAddrType_Type = InetAddressType
_CIpLocalPoolAllocAddrType_Object = MibTableColumn
cIpLocalPoolAllocAddrType = _CIpLocalPoolAllocAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 2, 1, 1),
    _CIpLocalPoolAllocAddrType_Type()
)
cIpLocalPoolAllocAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocAddrType.setDescription("This object specifies the address type of cIpLocalPoolAllocAddr.")
_CIpLocalPoolAllocAddr_Type = InetAddress
_CIpLocalPoolAllocAddr_Object = MibTableColumn
cIpLocalPoolAllocAddr = _CIpLocalPoolAllocAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 2, 1, 2),
    _CIpLocalPoolAllocAddr_Type()
)
cIpLocalPoolAllocAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocAddr.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocAddr.setDescription("This object specifies the allocated IP address. The address type of this object is described by cIpLocalPoolAllocAddrType.")
_CIpLocalPoolAllocIfIndex_Type = InterfaceIndexOrZero
_CIpLocalPoolAllocIfIndex_Object = MibTableColumn
cIpLocalPoolAllocIfIndex = _CIpLocalPoolAllocIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 2, 1, 3),
    _CIpLocalPoolAllocIfIndex_Type()
)
cIpLocalPoolAllocIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocIfIndex.setDescription("This object indicates the interface from which the allocation message was sent. In the case that the interface can not be determined, the value of this object will be zero.")
_CIpLocalPoolAllocUser_Type = SnmpAdminString
_CIpLocalPoolAllocUser_Object = MibTableColumn
cIpLocalPoolAllocUser = _CIpLocalPoolAllocUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 1, 3, 2, 1, 4),
    _CIpLocalPoolAllocUser_Type()
)
cIpLocalPoolAllocUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocUser.setStatus("current")
if mibBuilder.loadTexts:
    cIpLocalPoolAllocUser.setDescription("This object indicates the user name of the person from whom the allocation message was sent. In the case that the user name can not be determined, the value of this object will the null string.")
_CiscoIpLocalPoolMIBConform_ObjectIdentity = ObjectIdentity
ciscoIpLocalPoolMIBConform = _CiscoIpLocalPoolMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2)
)
_CiscoIpLocalPoolMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpLocalPoolMIBCompliances = _CiscoIpLocalPoolMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 1)
)
_CiscoIpLocalPoolMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpLocalPoolMIBGroups = _CiscoIpLocalPoolMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2)
)

# Managed Objects groups

ciscoIpLocalPoolConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 1)
)
ciscoIpLocalPoolConfigGroup.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolNotificationsEnable"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAddressHi"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolFreeAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolInUseAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolGroupContainedIn"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolConfigGroup.setDescription("Objects for providing configuration for IP local pools.")

ciscoIpLocalPoolGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 2)
)
ciscoIpLocalPoolGroupGroup.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolChildIndex"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolGroupFreeAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolGroupInUseAddrs"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolGroupGroup.setDescription("Objects for providing configuration for IP local pools.")

ciscoIpLocalPoolStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 3)
)
ciscoIpLocalPoolStatsGroup.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatFreeAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatInUseAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatHiWaterUsedAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatInUseAddrThldLo"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatInUseAddrThldHi"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAllocIfIndex"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolAllocUser"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolStatsGroup.setDescription("Objects for providing IP local pool statistics and status.")

ciscoIpLocalPoolStatsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 5)
)
ciscoIpLocalPoolStatsGroupSup1.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolPercentAddrThldLo"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolPercentAddrThldHi"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolStatsGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolStatsGroupSup1.setDescription("Supplemental objects for providing IP local pool statistics and status.")

ciscoIpLocalPoolPriorityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 7)
)
ciscoIpLocalPoolPriorityGroup.setObjects(
    ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolPriority")
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolPriorityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpLocalPoolPriorityGroup.setDescription("A collection of object which provides priority configuration of IP local pools.")


# Notification objects

ciscoIpLocalPoolInUseAddrNoti = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 0, 1)
)
ciscoIpLocalPoolInUseAddrNoti.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatFreeAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatInUseAddrs"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolInUseAddrNoti.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolInUseAddrNoti.setDescription("A notification indicating that number of used addresses of an IP local pool exceeded the threshold value indicated by cIpLocalPoolStatInUseAddrThldHi.")

cilpPercentAddrUsedLoNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 0, 2)
)
cilpPercentAddrUsedLoNotif.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatFreeAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatInUseAddrs"))
)
if mibBuilder.loadTexts:
    cilpPercentAddrUsedLoNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cilpPercentAddrUsedLoNotif.setDescription("A notification indicating that the percentage of used addresses of an IP local pool went below the threshold value indicated by cIpLocalPoolPercentAddrThldLo.")

cilpPercentAddrUsedHiNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 0, 3)
)
cilpPercentAddrUsedHiNotif.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatFreeAddrs"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cIpLocalPoolStatInUseAddrs"))
)
if mibBuilder.loadTexts:
    cilpPercentAddrUsedHiNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cilpPercentAddrUsedHiNotif.setDescription("A notification indicating that the percentage of used addresses of an IP local pool is equal to or exceeds the threshold value indicated by cIpLocalPoolPercentAddrThldHi.")


# Notifications groups

ciscoIpLocalPoolNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 4)
)
ciscoIpLocalPoolNotifGroup.setObjects(
    ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolInUseAddrNoti")
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolNotifGroup.setDescription("The collection of notifications used for monitoring IP local pool utilization.")

ciscoIpLocalPoolNotifGroupSup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 2, 6)
)
ciscoIpLocalPoolNotifGroupSup1.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "cilpPercentAddrUsedLoNotif"),
        ("CISCO-IP-LOCAL-POOL-MIB", "cilpPercentAddrUsedHiNotif"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolNotifGroupSup1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolNotifGroupSup1.setDescription("The collection of suplemantal notifications used for monitoring IP local pool utilization.")


# Agent capabilities


# Module compliance

ciscoIpLocalPoolMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 1, 1)
)
ciscoIpLocalPoolMIBCompliance.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolConfigGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolStatsGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolGroupGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco IP Local Pool MIB.")

ciscoIpLocalPoolMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 1, 2)
)
ciscoIpLocalPoolMIBCompliance1.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolConfigGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolStatsGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolNotifGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolGroupGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolStatsGroupSup1"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolNotifGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIBCompliance1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIBCompliance1.setDescription("The compliance statement for entities which implement the Cisco IP Local Pool MIB.")

ciscoIpLocalPoolMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 326, 2, 1, 3)
)
ciscoIpLocalPoolMIBCompliance2.setObjects(
      *(("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolConfigGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolStatsGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolNotifGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolPriorityGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolGroupGroup"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolStatsGroupSup1"),
        ("CISCO-IP-LOCAL-POOL-MIB", "ciscoIpLocalPoolNotifGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIBCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpLocalPoolMIBCompliance2.setDescription("The compliance statement for entities which implement the Cisco IP Local Pool MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-LOCAL-POOL-MIB",
    **{"CIpLocalPoolName": CIpLocalPoolName,
       "CIpLocalPoolGroupNameOrNull": CIpLocalPoolGroupNameOrNull,
       "CIpLocalPoolPercentage": CIpLocalPoolPercentage,
       "ciscoIpLocalPoolMIB": ciscoIpLocalPoolMIB,
       "ciscoIpLocalPoolMIBNotifs": ciscoIpLocalPoolMIBNotifs,
       "ciscoIpLocalPoolInUseAddrNoti": ciscoIpLocalPoolInUseAddrNoti,
       "cilpPercentAddrUsedLoNotif": cilpPercentAddrUsedLoNotif,
       "cilpPercentAddrUsedHiNotif": cilpPercentAddrUsedHiNotif,
       "ciscoIpLocalPoolMIBObjects": ciscoIpLocalPoolMIBObjects,
       "cIpLocalPoolConfig": cIpLocalPoolConfig,
       "cIpLocalPoolNotificationsEnable": cIpLocalPoolNotificationsEnable,
       "cIpLocalPoolConfigTable": cIpLocalPoolConfigTable,
       "cIpLocalPoolConfigEntry": cIpLocalPoolConfigEntry,
       "cIpLocalPoolName": cIpLocalPoolName,
       "cIpLocalPoolAddrType": cIpLocalPoolAddrType,
       "cIpLocalPoolAddressLo": cIpLocalPoolAddressLo,
       "cIpLocalPoolAddressHi": cIpLocalPoolAddressHi,
       "cIpLocalPoolFreeAddrs": cIpLocalPoolFreeAddrs,
       "cIpLocalPoolInUseAddrs": cIpLocalPoolInUseAddrs,
       "cIpLocalPoolGroupContainedIn": cIpLocalPoolGroupContainedIn,
       "cIpLocalPoolRowStatus": cIpLocalPoolRowStatus,
       "cIpLocalPoolPriority": cIpLocalPoolPriority,
       "cIpLocalPoolGroup": cIpLocalPoolGroup,
       "cIpLocalPoolGroupContainsTable": cIpLocalPoolGroupContainsTable,
       "cIpLocalPoolGroupContainsEntry": cIpLocalPoolGroupContainsEntry,
       "cIpLocalPoolGroupName": cIpLocalPoolGroupName,
       "cIpLocalPoolChildIndex": cIpLocalPoolChildIndex,
       "cIpLocalPoolGroupTable": cIpLocalPoolGroupTable,
       "cIpLocalPoolGroupEntry": cIpLocalPoolGroupEntry,
       "cIpLocalPoolGroupFreeAddrs": cIpLocalPoolGroupFreeAddrs,
       "cIpLocalPoolGroupInUseAddrs": cIpLocalPoolGroupInUseAddrs,
       "cIpLocalPoolStats": cIpLocalPoolStats,
       "cIpLocalPoolStatsTable": cIpLocalPoolStatsTable,
       "cIpLocalPoolStatsEntry": cIpLocalPoolStatsEntry,
       "cIpLocalPoolStatFreeAddrs": cIpLocalPoolStatFreeAddrs,
       "cIpLocalPoolStatInUseAddrs": cIpLocalPoolStatInUseAddrs,
       "cIpLocalPoolStatHiWaterUsedAddrs": cIpLocalPoolStatHiWaterUsedAddrs,
       "cIpLocalPoolStatInUseAddrThldLo": cIpLocalPoolStatInUseAddrThldLo,
       "cIpLocalPoolStatInUseAddrThldHi": cIpLocalPoolStatInUseAddrThldHi,
       "cIpLocalPoolPercentAddrThldLo": cIpLocalPoolPercentAddrThldLo,
       "cIpLocalPoolPercentAddrThldHi": cIpLocalPoolPercentAddrThldHi,
       "cIpLocalPoolAllocTable": cIpLocalPoolAllocTable,
       "cIpLocalPoolAllocEntry": cIpLocalPoolAllocEntry,
       "cIpLocalPoolAllocAddrType": cIpLocalPoolAllocAddrType,
       "cIpLocalPoolAllocAddr": cIpLocalPoolAllocAddr,
       "cIpLocalPoolAllocIfIndex": cIpLocalPoolAllocIfIndex,
       "cIpLocalPoolAllocUser": cIpLocalPoolAllocUser,
       "ciscoIpLocalPoolMIBConform": ciscoIpLocalPoolMIBConform,
       "ciscoIpLocalPoolMIBCompliances": ciscoIpLocalPoolMIBCompliances,
       "ciscoIpLocalPoolMIBCompliance": ciscoIpLocalPoolMIBCompliance,
       "ciscoIpLocalPoolMIBCompliance1": ciscoIpLocalPoolMIBCompliance1,
       "ciscoIpLocalPoolMIBCompliance2": ciscoIpLocalPoolMIBCompliance2,
       "ciscoIpLocalPoolMIBGroups": ciscoIpLocalPoolMIBGroups,
       "ciscoIpLocalPoolConfigGroup": ciscoIpLocalPoolConfigGroup,
       "ciscoIpLocalPoolGroupGroup": ciscoIpLocalPoolGroupGroup,
       "ciscoIpLocalPoolStatsGroup": ciscoIpLocalPoolStatsGroup,
       "ciscoIpLocalPoolNotifGroup": ciscoIpLocalPoolNotifGroup,
       "ciscoIpLocalPoolStatsGroupSup1": ciscoIpLocalPoolStatsGroupSup1,
       "ciscoIpLocalPoolNotifGroupSup1": ciscoIpLocalPoolNotifGroupSup1,
       "ciscoIpLocalPoolPriorityGroup": ciscoIpLocalPoolPriorityGroup}
)
