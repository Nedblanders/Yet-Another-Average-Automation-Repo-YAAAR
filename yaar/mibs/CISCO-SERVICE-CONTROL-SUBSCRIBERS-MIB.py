# SNMP MIB module (CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:52 2026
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

(entPhysicalIndex,
 entPhysicalName) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex",
    "entPhysicalName")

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
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoServiceControlSubscribersMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 628)
)
if mibBuilder.loadTexts:
    ciscoServiceControlSubscribersMIB.setRevisions(
        ("2007-05-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoServiceControlSubscribersMIB.setLastUpdated("200705220000Z")
if mibBuilder.loadTexts:
    ciscoServiceControlSubscribersMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoServiceControlSubscribersMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-excelsior-dev@cisco.com")
if mibBuilder.loadTexts:
    ciscoServiceControlSubscribersMIB.setDescription("This MIB provides global and specific information on subscribers managed by a service control entity, which is a network element that monitors network traffic between network subscribers based on user configured policies. The network subscribers are the end users of the network with a unique network address for each subscriber. A specific subscriber is identified by this MIB by its subscriber name which is assured to be unique, this id is used to retrieve this specific subscriber's information.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoServiceControlSubscribersMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoServiceControlSubscribersMIBNotifs = _CiscoServiceControlSubscribersMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 0)
)
_CiscoServiceControlSubscribersMIBObjects_ObjectIdentity = ObjectIdentity
ciscoServiceControlSubscribersMIBObjects = _CiscoServiceControlSubscribersMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1)
)
_CServiceControlSubscribersTable_Object = MibTable
cServiceControlSubscribersTable = _CServiceControlSubscribersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 1)
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersTable.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersTable.setDescription("This table maintains list of subscribers of the service control entity that has an entry in the entPhysicalTable of the ENTITY-MIB. An entry must be created in this table to monitor the subscriber so that NMS application can query subscriber data from the CISCO-SERVICE-CONTROL-DPI-MIB. If the service control entity is not required to monitor a particular subscriber, the corresponding entry is deleted by setting the cServiceControlSubscribersRowStatus object to 'destroy'. When the service control entity reboots, the entries associated with this entity will be cleared.")
_CServiceControlSubscribersEntry_Object = MibTableRow
cServiceControlSubscribersEntry = _CServiceControlSubscribersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 1, 1)
)
cServiceControlSubscribersEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersIndex"),
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersEntry.setDescription("An entry (conceptual row) in the cServiceControlSubscribersTable. An entry is created to specify which subscriber (cServiceControlSubscribersName) will be monitored by a service control entity, identified by entPhysicalIndex in the entPhysicalTable with its entPhysicalClass of 'module' or 'chassis'.")


class _CServiceControlSubscribersIndex_Type(Unsigned32):
    """Custom type cServiceControlSubscribersIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CServiceControlSubscribersIndex_Type.__name__ = "Unsigned32"
_CServiceControlSubscribersIndex_Object = MibTableColumn
cServiceControlSubscribersIndex = _CServiceControlSubscribersIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 1, 1, 1),
    _CServiceControlSubscribersIndex_Type()
)
cServiceControlSubscribersIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cServiceControlSubscribersIndex.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersIndex.setDescription("A unique subscriber entry index.")
_CServiceControlSubscribersName_Type = SnmpAdminString
_CServiceControlSubscribersName_Object = MibTableColumn
cServiceControlSubscribersName = _CServiceControlSubscribersName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 1, 1, 2),
    _CServiceControlSubscribersName_Type()
)
cServiceControlSubscribersName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cServiceControlSubscribersName.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersName.setDescription("The name of the subscriber to be monitored by this service control entity.")


class _CServiceControlSubscriberStorageType_Type(StorageType):
    """Custom type cServiceControlSubscriberStorageType based on StorageType"""
    defaultValue = 2


_CServiceControlSubscriberStorageType_Type.__name__ = "StorageType"
_CServiceControlSubscriberStorageType_Object = MibTableColumn
cServiceControlSubscriberStorageType = _CServiceControlSubscriberStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 1, 1, 3),
    _CServiceControlSubscriberStorageType_Type()
)
cServiceControlSubscriberStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cServiceControlSubscriberStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscriberStorageType.setDescription("This object specifies the storage type for this conceptual row. The following columnar objects are allowed to be writable when the storageType of this conceptual row is permanent(4): cServiceControlSubscribersName")
_CServiceControlSubscribersRowStatus_Type = RowStatus
_CServiceControlSubscribersRowStatus_Object = MibTableColumn
cServiceControlSubscribersRowStatus = _CServiceControlSubscribersRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 1, 1, 4),
    _CServiceControlSubscribersRowStatus_Type()
)
cServiceControlSubscribersRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cServiceControlSubscribersRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersRowStatus.setDescription("The status of this conceptual row: To create a row in this table, a manager must set this object to either 'createAndGo' or 'createAndWait'. Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of this object is 'notReady'. In particular, a newly created row cannot be made active until the appropriate columns have been set. Default value will be automatically provisioned for those objects not specified during row creation. cServiceControlSubscribersName may not be modified while the value of this object is 'active'. An entry is deleted by setting the value of corresponding instance of this object to 'destroy' or the subscriber is not using the service anymore by disconnecting from the network. The entries will be deleted when the service control entity reboots.")
_CServiceControlSubscribersInfoTable_Object = MibTable
cServiceControlSubscribersInfoTable = _CServiceControlSubscribersInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2)
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersInfoTable.setDescription("This table provides listing of subscribers data for a service control entity that has an entry in the entPhysicalTable of the ENTITY-MIB. A subscriber of a service on the network is uniquely identified by the cServiceControlSubscribersName. The subscriber may either be mapped to a network address known by the service control entity, or may be anonymous. This table maintains statistical data for subscribers known by the service control entity.")
_CServiceControlSubscribersInfoEntry_Object = MibTableRow
cServiceControlSubscribersInfoEntry = _CServiceControlSubscribersInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1)
)
cServiceControlSubscribersInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersInfoEntry.setDescription("An entry (conceptual row) in the cServiceControlSubscribersInfoTable. This entry lists information about the data regarding subscribers management operations performed, and the current status of the subscribers database on a service control entity that has an entry in the entPhysicalTable. entPhysicalIndex is index for this table which represents entities of 'module' or 'chassis' entPhysicalClass.")
_CServiceControlSubscribersNumIntroduced_Type = Gauge32
_CServiceControlSubscribersNumIntroduced_Object = MibTableColumn
cServiceControlSubscribersNumIntroduced = _CServiceControlSubscribersNumIntroduced_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 1),
    _CServiceControlSubscribersNumIntroduced_Type()
)
cServiceControlSubscribersNumIntroduced.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIntroduced.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIntroduced.setDescription("This object indicates the current number of subscribers that have been introduced to the system. These subscribers may or may not have IP address or VLAN mappings.")
_CServiceControlSubscribersNumFree_Type = Gauge32
_CServiceControlSubscribersNumFree_Object = MibTableColumn
cServiceControlSubscribersNumFree = _CServiceControlSubscribersNumFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 2),
    _CServiceControlSubscribersNumFree_Type()
)
cServiceControlSubscribersNumFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumFree.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumFree.setDescription("This object indicates the free subscriber space available in the system. This is the number of subscribers that can be introduced to the system in addition to the subscribers that are already introduced to the system as maintained by cServiceControlSubscribersNumIntroduced.")
_CServiceControlSubscribersNumIpAddrMappings_Type = Gauge32
_CServiceControlSubscribersNumIpAddrMappings_Object = MibTableColumn
cServiceControlSubscribersNumIpAddrMappings = _CServiceControlSubscribersNumIpAddrMappings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 3),
    _CServiceControlSubscribersNumIpAddrMappings_Type()
)
cServiceControlSubscribersNumIpAddrMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpAddrMappings.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpAddrMappings.setDescription("This object indicates the current number of subscriber mappings to a single network address or to different network addresses. Each address mapped to a subscriber constitutes a subscriber mapping.")
_CServiceControlSubscribersNumIpAddrMappingsFree_Type = Gauge32
_CServiceControlSubscribersNumIpAddrMappingsFree_Object = MibTableColumn
cServiceControlSubscribersNumIpAddrMappingsFree = _CServiceControlSubscribersNumIpAddrMappingsFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 4),
    _CServiceControlSubscribersNumIpAddrMappingsFree_Type()
)
cServiceControlSubscribersNumIpAddrMappingsFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpAddrMappingsFree.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpAddrMappingsFree.setDescription("This object indicates the number of free 'IP address to subscriber' mappings that may be used for defining new mappings.")
_CServiceControlSubscribersNumIpRangeMappings_Type = Gauge32
_CServiceControlSubscribersNumIpRangeMappings_Object = MibTableColumn
cServiceControlSubscribersNumIpRangeMappings = _CServiceControlSubscribersNumIpRangeMappings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 5),
    _CServiceControlSubscribersNumIpRangeMappings_Type()
)
cServiceControlSubscribersNumIpRangeMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpRangeMappings.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpRangeMappings.setDescription("This object indicates the current number of 'IP-range to subscriber' mappings. Each mapping instance corresponds to a subscriber mapped to a range of IP addresses.")
_CServiceControlSubscribersNumIpRangeMappingsFree_Type = Gauge32
_CServiceControlSubscribersNumIpRangeMappingsFree_Object = MibTableColumn
cServiceControlSubscribersNumIpRangeMappingsFree = _CServiceControlSubscribersNumIpRangeMappingsFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 6),
    _CServiceControlSubscribersNumIpRangeMappingsFree_Type()
)
cServiceControlSubscribersNumIpRangeMappingsFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpRangeMappingsFree.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumIpRangeMappingsFree.setDescription("This object indicates the number of free 'IP-range to subscriber' mappings that may be used for defining new mappings.")
_CServiceControlSubscribersNumVlanMappings_Type = Gauge32
_CServiceControlSubscribersNumVlanMappings_Object = MibTableColumn
cServiceControlSubscribersNumVlanMappings = _CServiceControlSubscribersNumVlanMappings_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 7),
    _CServiceControlSubscribersNumVlanMappings_Type()
)
cServiceControlSubscribersNumVlanMappings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumVlanMappings.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumVlanMappings.setDescription("This object indicates the current number of subscriber mappings to a single VLAN ID or to different VLAN IDs. Each VLAN ID mapped to a subscriber constitutes a subscriber mapping.")
_CServiceControlSubscribersNumVlanMappingsFree_Type = Gauge32
_CServiceControlSubscribersNumVlanMappingsFree_Object = MibTableColumn
cServiceControlSubscribersNumVlanMappingsFree = _CServiceControlSubscribersNumVlanMappingsFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 8),
    _CServiceControlSubscribersNumVlanMappingsFree_Type()
)
cServiceControlSubscribersNumVlanMappingsFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumVlanMappingsFree.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumVlanMappingsFree.setDescription("This object indicates the number of free 'VLAN to subscriber' mappings that may be used for defining new mappings.")
_CServiceControlSubscribersNumActive_Type = Gauge32
_CServiceControlSubscribersNumActive_Object = MibTableColumn
cServiceControlSubscribersNumActive = _CServiceControlSubscribersNumActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 9),
    _CServiceControlSubscribersNumActive_Type()
)
cServiceControlSubscribersNumActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumActive.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumActive.setDescription("This object indicates the current number of active subscribers. These subscribers necessarily have an IP address or VLAN mappings that define the traffic that should be associated and served according to the subscriber service agreement.")
_CServiceControlSubscribersNumUpdates_Type = Counter32
_CServiceControlSubscribersNumUpdates_Object = MibTableColumn
cServiceControlSubscribersNumUpdates = _CServiceControlSubscribersNumUpdates_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 10),
    _CServiceControlSubscribersNumUpdates_Type()
)
cServiceControlSubscribersNumUpdates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumUpdates.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumUpdates.setDescription("This object indicates the accumulated number of subscribers database updates received by the system.")
_CServiceControlSubscribersNumTpIpRanges_Type = Gauge32
_CServiceControlSubscribersNumTpIpRanges_Object = MibTableColumn
cServiceControlSubscribersNumTpIpRanges = _CServiceControlSubscribersNumTpIpRanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 11),
    _CServiceControlSubscribersNumTpIpRanges_Type()
)
cServiceControlSubscribersNumTpIpRanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumTpIpRanges.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumTpIpRanges.setDescription("This object indicates the current number of 'Traffic Processor IP address ranges' used. This object is equal to the total number of network address ranges used to map to all the subscribers in the system. For multiple traffic processor systems, the address ranges are distributed between traffic processors for dedicated processing of data belonging to the mapped address space.")
_CServiceControlSubscribersNumTpIpRangesFree_Type = Gauge32
_CServiceControlSubscribersNumTpIpRangesFree_Object = MibTableColumn
cServiceControlSubscribersNumTpIpRangesFree = _CServiceControlSubscribersNumTpIpRangesFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 12),
    _CServiceControlSubscribersNumTpIpRangesFree_Type()
)
cServiceControlSubscribersNumTpIpRangesFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumTpIpRangesFree.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumTpIpRangesFree.setDescription("This object indicates the number of free 'Traffic Processor IP ranges'.")
_CServiceControlSubscribersNumAnonymous_Type = Gauge32
_CServiceControlSubscribersNumAnonymous_Object = MibTableColumn
cServiceControlSubscribersNumAnonymous = _CServiceControlSubscribersNumAnonymous_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 13),
    _CServiceControlSubscribersNumAnonymous_Type()
)
cServiceControlSubscribersNumAnonymous.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumAnonymous.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumAnonymous.setDescription("This object indicates the current number of anonymous subscribers.")
_CServiceControlSubscribersNumWithSessions_Type = Gauge32
_CServiceControlSubscribersNumWithSessions_Object = MibTableColumn
cServiceControlSubscribersNumWithSessions = _CServiceControlSubscribersNumWithSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 14),
    _CServiceControlSubscribersNumWithSessions_Type()
)
cServiceControlSubscribersNumWithSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumWithSessions.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNumWithSessions.setDescription("This object indicates the current number of subscribers with open flows.")
_CServiceControlSubscriberMappingFailedReason_Type = SnmpAdminString
_CServiceControlSubscriberMappingFailedReason_Object = MibTableColumn
cServiceControlSubscriberMappingFailedReason = _CServiceControlSubscriberMappingFailedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 15),
    _CServiceControlSubscriberMappingFailedReason_Type()
)
cServiceControlSubscriberMappingFailedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubscriberMappingFailedReason.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscriberMappingFailedReason.setDescription("This contains user readable description of the problem when some external entity attempts to create illegal or inconsistent subscriber mappings. For example, an attempt to map a subscriber to incorrect address will culminate in the subscriber name and the address to which mapping attempt is made and the reason why the mapping attempt failed.")
_CServiceControlSubsribersMaxSupported_Type = Unsigned32
_CServiceControlSubsribersMaxSupported_Object = MibTableColumn
cServiceControlSubsribersMaxSupported = _CServiceControlSubsribersMaxSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 2, 1, 16),
    _CServiceControlSubsribersMaxSupported_Type()
)
cServiceControlSubsribersMaxSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cServiceControlSubsribersMaxSupported.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubsribersMaxSupported.setDescription("This object indicates the max number of subscribers that can be monitored by this service control entity.")
_CServiceControlSubscribersNotifsEnable_Type = TruthValue
_CServiceControlSubscribersNotifsEnable_Object = MibScalar
cServiceControlSubscribersNotifsEnable = _CServiceControlSubscribersNotifsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 1, 3),
    _CServiceControlSubscribersNotifsEnable_Type()
)
cServiceControlSubscribersNotifsEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNotifsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNotifsEnable.setDescription("This object controls whether the system produces cServiceControlSubscriberMapping notifications. A 'false' value will prevent cServiceControlSubscriberMapping notifications from being generated by this system.")
_CiscoServiceControlSubscribersMIBConform_ObjectIdentity = ObjectIdentity
ciscoServiceControlSubscribersMIBConform = _CiscoServiceControlSubscribersMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2)
)
_CServiceControlSubscribersCompliances_ObjectIdentity = ObjectIdentity
cServiceControlSubscribersCompliances = _CServiceControlSubscribersCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 1)
)
_CServiceControlSubscribersGroups_ObjectIdentity = ObjectIdentity
cServiceControlSubscribersGroups = _CServiceControlSubscribersGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 2)
)

# Managed Objects groups

cServiceControlSubscribersObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 2, 1)
)
cServiceControlSubscribersObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersName"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersRowStatus"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscriberStorageType"))
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersObjectGroup.setDescription("Group of objects for subscribers.")

cServiceControlSubscribersInfoObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 2, 3)
)
cServiceControlSubscribersInfoObjectGroup.setObjects(
      *(("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumIntroduced"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumFree"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumIpAddrMappings"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumIpAddrMappingsFree"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumIpRangeMappings"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumIpRangeMappingsFree"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumVlanMappings"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumVlanMappingsFree"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumActive"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumUpdates"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumTpIpRanges"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumTpIpRangesFree"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumAnonymous"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNumWithSessions"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscriberMappingFailedReason"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubsribersMaxSupported"))
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersInfoObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersInfoObjectGroup.setDescription("Group of objects for subscriber mappings subscriber statistics.")

cServiceControlSubscribersNotifsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 2, 4)
)
cServiceControlSubscribersNotifsGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNotifsEnable")
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersNotifsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cServiceControlSubscribersNotifsGroup.setDescription("A collection of objects providing configuration information applicable to all subscriber mapping notifications.")


# Notification objects

cServiceControlSubscriberMapping = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 0, 1)
)
cServiceControlSubscriberMapping.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscriberMappingFailedReason"))
)
if mibBuilder.loadTexts:
    cServiceControlSubscriberMapping.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cServiceControlSubscriberMapping.setDescription("This notification is sent by the service control entity when some external entity attempts to create illegal or inconsistent subscriber mappings. The cServiceControlSubscriberMappingFailedReason contains a message describing the problem and entPhysicalName contains the name of the service control entity generating the notification.")


# Notifications groups

cServiceControlSubscribersNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 2, 2)
)
cServiceControlSubscribersNotificationGroup.setObjects(
    ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscriberMapping")
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cServiceControlSubscribersNotificationGroup.setDescription("Group of notifications for this MIB.")


# Agent capabilities


# Module compliance

cServiceControlSubscribersCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 628, 2, 1, 1)
)
cServiceControlSubscribersCompliance.setObjects(
      *(("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersObjectGroup"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNotificationGroup"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersInfoObjectGroup"),
        ("CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB", "cServiceControlSubscribersNotifsGroup"))
)
if mibBuilder.loadTexts:
    cServiceControlSubscribersCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cServiceControlSubscribersCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SERVICE-CONTROL-SUBSCRIBERS-MIB",
    **{"ciscoServiceControlSubscribersMIB": ciscoServiceControlSubscribersMIB,
       "ciscoServiceControlSubscribersMIBNotifs": ciscoServiceControlSubscribersMIBNotifs,
       "cServiceControlSubscriberMapping": cServiceControlSubscriberMapping,
       "ciscoServiceControlSubscribersMIBObjects": ciscoServiceControlSubscribersMIBObjects,
       "cServiceControlSubscribersTable": cServiceControlSubscribersTable,
       "cServiceControlSubscribersEntry": cServiceControlSubscribersEntry,
       "cServiceControlSubscribersIndex": cServiceControlSubscribersIndex,
       "cServiceControlSubscribersName": cServiceControlSubscribersName,
       "cServiceControlSubscriberStorageType": cServiceControlSubscriberStorageType,
       "cServiceControlSubscribersRowStatus": cServiceControlSubscribersRowStatus,
       "cServiceControlSubscribersInfoTable": cServiceControlSubscribersInfoTable,
       "cServiceControlSubscribersInfoEntry": cServiceControlSubscribersInfoEntry,
       "cServiceControlSubscribersNumIntroduced": cServiceControlSubscribersNumIntroduced,
       "cServiceControlSubscribersNumFree": cServiceControlSubscribersNumFree,
       "cServiceControlSubscribersNumIpAddrMappings": cServiceControlSubscribersNumIpAddrMappings,
       "cServiceControlSubscribersNumIpAddrMappingsFree": cServiceControlSubscribersNumIpAddrMappingsFree,
       "cServiceControlSubscribersNumIpRangeMappings": cServiceControlSubscribersNumIpRangeMappings,
       "cServiceControlSubscribersNumIpRangeMappingsFree": cServiceControlSubscribersNumIpRangeMappingsFree,
       "cServiceControlSubscribersNumVlanMappings": cServiceControlSubscribersNumVlanMappings,
       "cServiceControlSubscribersNumVlanMappingsFree": cServiceControlSubscribersNumVlanMappingsFree,
       "cServiceControlSubscribersNumActive": cServiceControlSubscribersNumActive,
       "cServiceControlSubscribersNumUpdates": cServiceControlSubscribersNumUpdates,
       "cServiceControlSubscribersNumTpIpRanges": cServiceControlSubscribersNumTpIpRanges,
       "cServiceControlSubscribersNumTpIpRangesFree": cServiceControlSubscribersNumTpIpRangesFree,
       "cServiceControlSubscribersNumAnonymous": cServiceControlSubscribersNumAnonymous,
       "cServiceControlSubscribersNumWithSessions": cServiceControlSubscribersNumWithSessions,
       "cServiceControlSubscriberMappingFailedReason": cServiceControlSubscriberMappingFailedReason,
       "cServiceControlSubsribersMaxSupported": cServiceControlSubsribersMaxSupported,
       "cServiceControlSubscribersNotifsEnable": cServiceControlSubscribersNotifsEnable,
       "ciscoServiceControlSubscribersMIBConform": ciscoServiceControlSubscribersMIBConform,
       "cServiceControlSubscribersCompliances": cServiceControlSubscribersCompliances,
       "cServiceControlSubscribersCompliance": cServiceControlSubscribersCompliance,
       "cServiceControlSubscribersGroups": cServiceControlSubscribersGroups,
       "cServiceControlSubscribersObjectGroup": cServiceControlSubscribersObjectGroup,
       "cServiceControlSubscribersNotificationGroup": cServiceControlSubscribersNotificationGroup,
       "cServiceControlSubscribersInfoObjectGroup": cServiceControlSubscribersInfoObjectGroup,
       "cServiceControlSubscribersNotifsGroup": cServiceControlSubscribersNotifsGroup}
)
