# SNMP MIB module (CISCO-L4L7MODULE-REDUNDANCY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L4L7MODULE-REDUNDANCY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:54 2026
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

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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

ciscoL4L7moduleRedundancyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650)
)
if mibBuilder.loadTexts:
    ciscoL4L7moduleRedundancyMIB.setRevisions(
        ("2008-04-04 00:00",
         "2008-03-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoL4L7moduleRedundancyMIB.setLastUpdated("200804040000Z")
if mibBuilder.loadTexts:
    ciscoL4L7moduleRedundancyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoL4L7moduleRedundancyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l4l7security@cisco.com")
if mibBuilder.loadTexts:
    ciscoL4L7moduleRedundancyMIB.setDescription("The L4-7 SLB devices are used for scaling websites, building web enabled applications, and migrating to web services. The following services ( but not limited to ) can be provided by L4-7 slb devices: SLB ( Server Load Balancing ) FW ( Firewall ) SSL ( Secure Socket Layer ) IDS ( Intrusion Detection System ) . This MIB provides the tables/objects that support redundancy configuration and redundancy statistics. The redundancy model supported by this MIB allows two or more SLB devices to be configured with one or more redundancy group. Each redundancy group is identified by a unique group ID. Two or more devices are redundant to each other if they use the same redundancy Group ID. Acronyms and terms: HB Heart Beat FT Fault Tolerant HA High Availability VLAN Virtual Local Area Network LB Load Balance")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoL4L7RedState(TextualConvention, Integer32):
    status = "current"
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("nonRedundant", 2),
          ("initializing", 3),
          ("negotiation", 4),
          ("active", 5),
          ("standbyCold", 6),
          ("standbyConfig", 7),
          ("standbyBulk", 8),
          ("standbyHot", 9),
          ("standbyWarm", 10))
    )

    if mibBuilder.loadTexts:
        description = "The redundancy state of the device in redundancy configuration. 'other' : other than values defined below. 'nonRedundant' : redundancy has not been configured. 'initializing' : establish necessary system services 'negotiation' : peer unit discovery and negotiation 'active' : device is in active state. It is servicing the requests. 'standbyCold' : standby will take over if synchronization is failed using bulk synch mechanism. 'standbyConfig' : The active device receives a notification to send a snapshot of its running-config to the local standby device. 'standbyBulk' : The active device receives a notification to send a snapshot of the current state information for all applications to the standby device. 'standbyHot' : Incremental data synchronization continues. This unit is ready and is able to instantly take over activity. 'standbyWarm' : When the peer software compatibility is warmCompatible ( a state in clrPeerSoftwareCompatibility ) , the redundant groups on standby goes to standbyWarm instead of standbyHot. Whether the bulk config sync fails/passes the transition to standbyBulk is always made and eventually the standby device goes to standbyWarm. The standbyWarm state is similar to standbyHot state ( config mode will be locked, state replication/ config sync are continued ) , but when config-sync failed, there is no move to standbyCold state."


# MIB Managed Objects in the order of their OIDs

_CiscoLmRedundancyMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLmRedundancyMIBNotifs = _CiscoLmRedundancyMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 0)
)
_CiscoLmRedundancyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLmRedundancyMIBObjects = _CiscoLmRedundancyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1)
)
_ClrConfig_ObjectIdentity = ObjectIdentity
clrConfig = _ClrConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1)
)
_ClrPeerConfigTable_Object = MibTable
clrPeerConfigTable = _ClrPeerConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1)
)
if mibBuilder.loadTexts:
    clrPeerConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerConfigTable.setDescription("This table is for configuring peer groups that are part of redundancy configuration. The peer configuration specifies the information used for exchanging High Availability information related to redundancy groups.")
_ClrPeerConfigEntry_Object = MibTableRow
clrPeerConfigEntry = _ClrPeerConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1)
)
clrPeerConfigEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerId"),
)
if mibBuilder.loadTexts:
    clrPeerConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerConfigEntry.setDescription("An entry in clrPeerConfigTable. Each entry contains information about peer interface, query interface, heart beat count and heart beat time.")


class _ClrPeerId_Type(Unsigned32):
    """Custom type clrPeerId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_ClrPeerId_Type.__name__ = "Unsigned32"
_ClrPeerId_Object = MibTableColumn
clrPeerId = _ClrPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 1),
    _ClrPeerId_Type()
)
clrPeerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clrPeerId.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerId.setDescription("This object identifies unique id for the peer. The peer is used in redundancy configuration.")
_ClrPeerInterface_Type = InterfaceIndex
_ClrPeerInterface_Object = MibTableColumn
clrPeerInterface = _ClrPeerInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 2),
    _ClrPeerInterface_Type()
)
clrPeerInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrPeerInterface.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerInterface.setDescription("This object specifies the interface used by the peers to exchange High Availability ( HA ) protocol information.")


class _ClrPeerBackupInterface_Type(InterfaceIndexOrZero):
    """Custom type clrPeerBackupInterface based on InterfaceIndexOrZero"""
    defaultValue = 0


_ClrPeerBackupInterface_Type.__name__ = "InterfaceIndexOrZero"
_ClrPeerBackupInterface_Object = MibTableColumn
clrPeerBackupInterface = _ClrPeerBackupInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 3),
    _ClrPeerBackupInterface_Type()
)
clrPeerBackupInterface.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrPeerBackupInterface.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerBackupInterface.setDescription("This object specifies the backup interface used by the peer. The backup interface is used in case the heart beat message is not received. This interface is used to send the heart beat message. If the message sent is not successful, then it is assumed peer is down and switchover will be initiated. If the message sent is successful on this interface, the peer transitions to standbyCold and continue to monitor peer.")


class _ClrPeerHeartBeatTime_Type(Unsigned32):
    """Custom type clrPeerHeartBeatTime based on Unsigned32"""
    defaultValue = 1


_ClrPeerHeartBeatTime_Type.__name__ = "Unsigned32"
_ClrPeerHeartBeatTime_Object = MibTableColumn
clrPeerHeartBeatTime = _ClrPeerHeartBeatTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 4),
    _ClrPeerHeartBeatTime_Type()
)
clrPeerHeartBeatTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrPeerHeartBeatTime.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerHeartBeatTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    clrPeerHeartBeatTime.setDescription("The time interval between heartbeat/keep-alive messages exchanged between the peers.")


class _ClrPeerHeartBeatCount_Type(Unsigned32):
    """Custom type clrPeerHeartBeatCount based on Unsigned32"""
    defaultValue = 1


_ClrPeerHeartBeatCount_Type.__name__ = "Unsigned32"
_ClrPeerHeartBeatCount_Object = MibTableColumn
clrPeerHeartBeatCount = _ClrPeerHeartBeatCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 5),
    _ClrPeerHeartBeatCount_Type()
)
clrPeerHeartBeatCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrPeerHeartBeatCount.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerHeartBeatCount.setDescription("This object is used in conjunction with 'clrPeerHeartBeatTime' to switch over the active redundancy unit or not. Switch over occurs if heartbeats are not received from the peer during a specific time period, which is equal to ( clrPeerHeartBeatTime * clrPeerHeartBeatCount ) .")


class _ClrPeerStorageType_Type(StorageType):
    """Custom type clrPeerStorageType based on StorageType"""
    defaultValue = 3


_ClrPeerStorageType_Type.__name__ = "StorageType"
_ClrPeerStorageType_Object = MibTableColumn
clrPeerStorageType = _ClrPeerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 6),
    _ClrPeerStorageType_Type()
)
clrPeerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrPeerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerStorageType.setDescription("The storage type for this conceptual row.")
_ClrPeerRowStatus_Type = RowStatus
_ClrPeerRowStatus_Object = MibTableColumn
clrPeerRowStatus = _ClrPeerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 1, 1, 7),
    _ClrPeerRowStatus_Type()
)
clrPeerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrPeerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerRowStatus.setDescription("This object is used for adding/deleting entries from the table. An entry MUST NOT exist in the active state unless all objects in the entry have an appropriate value, as described in the description clause for each writable object. This object may be modified if the associated instance of this object is equal to active(1), notInService(2), or notReady(3). All other writable objects may be modified if the associated instance of this object is equal to notInService(2) or notReady(3).")
_ClrPeerInfoTable_Object = MibTable
clrPeerInfoTable = _ClrPeerInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2)
)
if mibBuilder.loadTexts:
    clrPeerInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerInfoTable.setDescription("This table contains information of the redundancy peer.")
_ClrPeerInfoEntry_Object = MibTableRow
clrPeerInfoEntry = _ClrPeerInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1)
)
clrPeerInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerId"),
)
if mibBuilder.loadTexts:
    clrPeerInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerInfoEntry.setDescription("An entry in peer information table. An entry will get created whenever an entry is created in clrPeerConfigTable. Each entry contains information such as peer state, peer ip address, software and license compatibility. The entPhysicalIndex specifies an entry in entPhysicalTable with entPhysicalClass representing the value of 'module'.")


class _ClrPeerOperStatus_Type(Integer32):
    """Custom type clrPeerOperStatus based on Integer32"""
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
        *(("init", 1),
          ("localIPaddr", 2),
          ("peerIPAddr", 3),
          ("startHB", 4),
          ("tcpSetup", 5),
          ("srgCheck", 6),
          ("licCheck", 7),
          ("compatible", 8),
          ("peerInterfaceDown", 9),
          ("down", 10),
          ("error", 11))
    )


_ClrPeerOperStatus_Type.__name__ = "Integer32"
_ClrPeerOperStatus_Object = MibTableColumn
clrPeerOperStatus = _ClrPeerOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1, 1),
    _ClrPeerOperStatus_Type()
)
clrPeerOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrPeerOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerOperStatus.setDescription("This object identifies the current status of the peer. The possible values are init(1) : The initial state of the peer. localIPaddr(2) : The local device IP address is missing. Waiting for the local IP address to be configured. peerIPAddr(3) : The peer IP address is missing. Waiting for the peer IP address to be configured. startHB(4) : The peer configuration is complete. Starting the heartbeat to see if there is a peer device. tcpSetUp(5) : The heartbeat has detected the presence of the peer device. Redundancy is in the process of establishing a TCP connection to the peer. srgCheck(6) : Checking for software version compatibility with the peer device. licCheck(7) : Checking for license compatibility with the peer device. compatible(8) : Version and license checks indicate that the peer is compatible for redundancy. peerInterfaceDown(9): The peer interface ( used for transmitting and receiving HB messages ) is down, but, through the query interface, the local device has determined that the peer is still alive. down(10) : The peer device is down. error(11) : Indicates that an error has occurred with the peer. Possible errors are: version mismatch, license mismatch, or failure to establish a TCP connection to the peer. A syslog message appears with more detailed information.")
_ClrPeerIpAddressType_Type = InetAddressType
_ClrPeerIpAddressType_Object = MibTableColumn
clrPeerIpAddressType = _ClrPeerIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1, 2),
    _ClrPeerIpAddressType_Type()
)
clrPeerIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrPeerIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerIpAddressType.setDescription("The type of internet address by which the peer is reachable.")
_ClrPeerIpAddress_Type = InetAddress
_ClrPeerIpAddress_Object = MibTableColumn
clrPeerIpAddress = _ClrPeerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1, 3),
    _ClrPeerIpAddress_Type()
)
clrPeerIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrPeerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerIpAddress.setDescription("This Internet address for the redundant peer. The type of this address is determined by the value of the clrPeerIpAddressType object.")


class _ClrPeerSoftwareCompatibilty_Type(Integer32):
    """Custom type clrPeerSoftwareCompatibilty based on Integer32"""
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
        *(("init", 1),
          ("compatible", 2),
          ("inCompatible", 3),
          ("warmCompatible", 4))
    )


_ClrPeerSoftwareCompatibilty_Type.__name__ = "Integer32"
_ClrPeerSoftwareCompatibilty_Object = MibTableColumn
clrPeerSoftwareCompatibilty = _ClrPeerSoftwareCompatibilty_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1, 4),
    _ClrPeerSoftwareCompatibilty_Type()
)
clrPeerSoftwareCompatibilty.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrPeerSoftwareCompatibilty.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerSoftwareCompatibilty.setDescription("Indicates whether the software version of the local device and the software version of the peer are compatible. The possible values are: init(1) : initialization state. compatible(2) : software version of the local and peer device are compatible. inCompatible(3) : software version of the local and peer device are not compatible. warmCompatible(4) : When the software version check of the local and the peer device returns 'supersedes' or 'superseded_by' then the clrPeerSoftwarecompatibility of the peer device is set to 'warmCompatible'.")


class _ClrPeerLicenseCompatibility_Type(Integer32):
    """Custom type clrPeerLicenseCompatibility based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("init", 1),
          ("compatible", 2),
          ("inCompatible", 3))
    )


_ClrPeerLicenseCompatibility_Type.__name__ = "Integer32"
_ClrPeerLicenseCompatibility_Object = MibTableColumn
clrPeerLicenseCompatibility = _ClrPeerLicenseCompatibility_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1, 5),
    _ClrPeerLicenseCompatibility_Type()
)
clrPeerLicenseCompatibility.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrPeerLicenseCompatibility.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerLicenseCompatibility.setDescription("Indicates whether the license of the local device and the license of the peer device are compatible. The possible values are: init(1) : initialization state. compatible(2) : license version of the local and peer device are compatible. inCompatible(3) : license version of the local and peer device are not compatible.")


class _ClrPeerRedGroups_Type(Unsigned32):
    """Custom type clrPeerRedGroups based on Unsigned32"""
    defaultValue = 0


_ClrPeerRedGroups_Type.__name__ = "Unsigned32"
_ClrPeerRedGroups_Object = MibTableColumn
clrPeerRedGroups = _ClrPeerRedGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 2, 1, 6),
    _ClrPeerRedGroups_Type()
)
clrPeerRedGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrPeerRedGroups.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerRedGroups.setDescription("This object refers to the number of redundancy groups the peer is associated with.")
_ClrRedundancyConfigTable_Object = MibTable
clrRedundancyConfigTable = _ClrRedundancyConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3)
)
if mibBuilder.loadTexts:
    clrRedundancyConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyConfigTable.setDescription("This table is used for configuring redundancy groups. The redundancy group is configured by specifying the same value of 'clrRedGroupId' in multiple devices.")
_ClrRedundancyConfigEntry_Object = MibTableRow
clrRedundancyConfigEntry = _ClrRedundancyConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1)
)
clrRedundancyConfigEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedGroupId"),
)
if mibBuilder.loadTexts:
    clrRedundancyConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyConfigEntry.setDescription("An entry in redundancy table. Each entry contains information such as priority, preempt. Preemption ensures that the group member with high priority always becomes active. The entPhysicalIndex specifies the entry in entPhysicalTable with entPhysicalClass representing the value of 'module'.")


class _ClrRedGroupId_Type(Unsigned32):
    """Custom type clrRedGroupId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_ClrRedGroupId_Type.__name__ = "Unsigned32"
_ClrRedGroupId_Object = MibTableColumn
clrRedGroupId = _ClrRedGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 1),
    _ClrRedGroupId_Type()
)
clrRedGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clrRedGroupId.setStatus("current")
if mibBuilder.loadTexts:
    clrRedGroupId.setDescription("This object specifies the redundancy group identifier. This is the unique id of the redundancy group.")


class _ClrRedPeerId_Type(Unsigned32):
    """Custom type clrRedPeerId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_ClrRedPeerId_Type.__name__ = "Unsigned32"
_ClrRedPeerId_Object = MibTableColumn
clrRedPeerId = _ClrRedPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 2),
    _ClrRedPeerId_Type()
)
clrRedPeerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedPeerId.setStatus("current")
if mibBuilder.loadTexts:
    clrRedPeerId.setDescription("The peer ID to which this group belongs. There must be an entry in clrPeerConfigTable with this value. This object cannot be modified if the associated clrRedRowStatus object is equal to 'active'.")


class _ClrRedPriority_Type(Unsigned32):
    """Custom type clrRedPriority based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ClrRedPriority_Type.__name__ = "Unsigned32"
_ClrRedPriority_Object = MibTableColumn
clrRedPriority = _ClrRedPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 3),
    _ClrRedPriority_Type()
)
clrRedPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedPriority.setStatus("current")
if mibBuilder.loadTexts:
    clrRedPriority.setDescription("The priority value of the redundancy group. This value is used in selecting the active and standby peer. The devices that belong to the same redundancy group must be configured with a different priority. The redundancy group with a highest priority will become active unit during negotiation phase of the redundancy. If two (or more) devices in a group have the same priority, the one with the highest IP address of the interface is the active device. If a redundancy group with high priority value is online after its peer has become active, then the group with high priority will become standby. This behavior can be changed by setting clrRedPreempt object to 'true'.")


class _ClrRedPreempt_Type(TruthValue):
    """Custom type clrRedPreempt based on TruthValue"""
    defaultValue = 1


_ClrRedPreempt_Type.__name__ = "TruthValue"
_ClrRedPreempt_Object = MibTableColumn
clrRedPreempt = _ClrRedPreempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 4),
    _ClrRedPreempt_Type()
)
clrRedPreempt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedPreempt.setStatus("current")
if mibBuilder.loadTexts:
    clrRedPreempt.setDescription("This specifies whether a high priority redundancy device can become active irrespective of the time at which it is online. The value 'true' specifies that the redundancy group with higher priority will always become active. The value 'false' specifies that the redundacy device which becomes active will remain active even if another redundancy device comes online with higher priority.")


class _ClrRedFailOverTime_Type(Unsigned32):
    """Custom type clrRedFailOverTime based on Unsigned32"""
    defaultValue = 3


_ClrRedFailOverTime_Type.__name__ = "Unsigned32"
_ClrRedFailOverTime_Object = MibTableColumn
clrRedFailOverTime = _ClrRedFailOverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 5),
    _ClrRedFailOverTime_Type()
)
clrRedFailOverTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedFailOverTime.setStatus("current")
if mibBuilder.loadTexts:
    clrRedFailOverTime.setDescription("The time to wait before standby redundancy group become active. This represents the amount of time a module need to wait after the last keep-alive message is received before assuming the peer is not operating.")
_ClrRedState_Type = CiscoL4L7RedState
_ClrRedState_Object = MibTableColumn
clrRedState = _ClrRedState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 6),
    _ClrRedState_Type()
)
clrRedState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedState.setStatus("current")
if mibBuilder.loadTexts:
    clrRedState.setDescription("The current redundancy state.")
_ClrRedStateChangeTime_Type = TimeStamp
_ClrRedStateChangeTime_Object = MibTableColumn
clrRedStateChangeTime = _ClrRedStateChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 7),
    _ClrRedStateChangeTime_Type()
)
clrRedStateChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedStateChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    clrRedStateChangeTime.setDescription("The time of the last change in the current redundancy state.")
_ClrRedContext_Type = OctetString
_ClrRedContext_Object = MibTableColumn
clrRedContext = _ClrRedContext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 8),
    _ClrRedContext_Type()
)
clrRedContext.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedContext.setStatus("current")
if mibBuilder.loadTexts:
    clrRedContext.setDescription("This object refers to the context name to which the redundant group is associated with. The context refers to the logical partitioning within a device. The context can be identified by a unique name in a device.")


class _ClrRedStorageType_Type(StorageType):
    """Custom type clrRedStorageType based on StorageType"""
    defaultValue = 3


_ClrRedStorageType_Type.__name__ = "StorageType"
_ClrRedStorageType_Object = MibTableColumn
clrRedStorageType = _ClrRedStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 9),
    _ClrRedStorageType_Type()
)
clrRedStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedStorageType.setStatus("current")
if mibBuilder.loadTexts:
    clrRedStorageType.setDescription("The storage type for this conceptual row.")
_ClrRedRowStatus_Type = RowStatus
_ClrRedRowStatus_Object = MibTableColumn
clrRedRowStatus = _ClrRedRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 3, 1, 10),
    _ClrRedRowStatus_Type()
)
clrRedRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    clrRedRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    clrRedRowStatus.setDescription("This object is used for adding/deleting entries from the table. An entry MUST NOT exist in the active state unless all objects in the entry have an appropriate value, as described in the description clause for each writable object. This object may be modified if the associated instance of this object is equal to active(1), notInService(2), or notReady(3). All other writable objects may be modified if the associated instance of this object is equal to notInService(2) or notReady(3).")
_ClrRedundancyInfoTable_Object = MibTable
clrRedundancyInfoTable = _ClrRedundancyInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4)
)
if mibBuilder.loadTexts:
    clrRedundancyInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyInfoTable.setDescription("This table contains information on the devices that are part of redundancy group.")
_ClrRedundancyInfoEntry_Object = MibTableRow
clrRedundancyInfoEntry = _ClrRedundancyInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4, 1)
)
clrRedundancyInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedGroupId"),
)
if mibBuilder.loadTexts:
    clrRedundancyInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyInfoEntry.setDescription("An entry in redundancy information table. An entry will get created whenever an entry is created in clrRedundancyConfigTable. Each entry contains information such as priority, state and last time when the redundancy state got changed. The entPhysicalIndex specifies an entry in entPhysicalTable with entPhysicalClass representing the value of 'module'.")


class _ClrRedundancyPriority_Type(Unsigned32):
    """Custom type clrRedundancyPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_ClrRedundancyPriority_Type.__name__ = "Unsigned32"
_ClrRedundancyPriority_Object = MibTableColumn
clrRedundancyPriority = _ClrRedundancyPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4, 1, 1),
    _ClrRedundancyPriority_Type()
)
clrRedundancyPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedundancyPriority.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyPriority.setDescription("The priority value of this redundancy entry. This value is same as the value configured in 'clrRedPriority' for a redundancy group.")
_ClrRedundancyState_Type = CiscoL4L7RedState
_ClrRedundancyState_Object = MibTableColumn
clrRedundancyState = _ClrRedundancyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4, 1, 2),
    _ClrRedundancyState_Type()
)
clrRedundancyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedundancyState.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyState.setDescription("The current redundancy state.")
_ClrRedundancyStateChangeTime_Type = TimeStamp
_ClrRedundancyStateChangeTime_Object = MibTableColumn
clrRedundancyStateChangeTime = _ClrRedundancyStateChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4, 1, 3),
    _ClrRedundancyStateChangeTime_Type()
)
clrRedundancyStateChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedundancyStateChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyStateChangeTime.setDescription("The time of the last change in the current redundancy state.")
_ClrRedundancyIpAddressType_Type = InetAddressType
_ClrRedundancyIpAddressType_Object = MibTableColumn
clrRedundancyIpAddressType = _ClrRedundancyIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4, 1, 4),
    _ClrRedundancyIpAddressType_Type()
)
clrRedundancyIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedundancyIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyIpAddressType.setDescription("The type of internet address by which this redundant device reachable.")
_ClrRedundancyIpAddress_Type = InetAddress
_ClrRedundancyIpAddress_Object = MibTableColumn
clrRedundancyIpAddress = _ClrRedundancyIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 1, 4, 1, 5),
    _ClrRedundancyIpAddress_Type()
)
clrRedundancyIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrRedundancyIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyIpAddress.setDescription("This object identifies the Internet address by which this redundant device is reachable. The type of this address is determined by the value of the clrRedundancyIpAddressType object.")
_ClrStats_ObjectIdentity = ObjectIdentity
clrStats = _ClrStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2)
)
_ClrLBStatsTable_Object = MibTable
clrLBStatsTable = _ClrLBStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1)
)
if mibBuilder.loadTexts:
    clrLBStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsTable.setDescription("This table contains the load balance statistics related to a redundancy group.")
_ClrLBStatsEntry_Object = MibTableRow
clrLBStatsEntry = _ClrLBStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1)
)
clrLBStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedGroupId"),
)
if mibBuilder.loadTexts:
    clrLBStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsEntry.setDescription("Each entry represents the load balance statistics applicable for a redundancy group. The entPhysicalIndex specifies the entry in entPhysicalTable. The entries will get created in this table by way of adding entries in clrRedundancyConfigTable. The entries will be deleted from this table by way of removing entries in clrRedundancyConfigTable.")
_ClrLBStatsSharedStickyEntries_Type = Counter64
_ClrLBStatsSharedStickyEntries_Object = MibTableColumn
clrLBStatsSharedStickyEntries = _ClrLBStatsSharedStickyEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1, 1),
    _ClrLBStatsSharedStickyEntries_Type()
)
clrLBStatsSharedStickyEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrLBStatsSharedStickyEntries.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsSharedStickyEntries.setDescription("This object indicates the number of sticky entries that the local device sent to the peer. Sticky entries is a LB configuration which allows multiple connections from the same client to be sent to the same server. Stickiness can be configured based on source IP address, HTTP cookies, SSL session ID ( for SSL traffic only ) , etc.")
_ClrLBStatsSentPackets_Type = Counter64
_ClrLBStatsSentPackets_Object = MibTableColumn
clrLBStatsSentPackets = _ClrLBStatsSentPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1, 2),
    _ClrLBStatsSentPackets_Type()
)
clrLBStatsSentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrLBStatsSentPackets.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsSentPackets.setDescription("This object contains the number of valid packets that the local device sent to the peer.")
_ClrLBStatsSendFailures_Type = Counter64
_ClrLBStatsSendFailures_Object = MibTableColumn
clrLBStatsSendFailures = _ClrLBStatsSendFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1, 3),
    _ClrLBStatsSendFailures_Type()
)
clrLBStatsSendFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrLBStatsSendFailures.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsSendFailures.setDescription("This object contains the number of packets that the local device attempted to send to the peer, but failed.")
_ClrLBStatsDroppedEntries_Type = Counter64
_ClrLBStatsDroppedEntries_Object = MibTableColumn
clrLBStatsDroppedEntries = _ClrLBStatsDroppedEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1, 4),
    _ClrLBStatsDroppedEntries_Type()
)
clrLBStatsDroppedEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrLBStatsDroppedEntries.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsDroppedEntries.setDescription("This object contains the number of sticky entries that the peer sent to the local device, but the local device discarded them.")
_ClrLBStatsReceivedPackets_Type = Counter64
_ClrLBStatsReceivedPackets_Object = MibTableColumn
clrLBStatsReceivedPackets = _ClrLBStatsReceivedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1, 5),
    _ClrLBStatsReceivedPackets_Type()
)
clrLBStatsReceivedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrLBStatsReceivedPackets.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsReceivedPackets.setDescription("This object contains the number of valid packets that the local device received from the peer.")
_ClrLBStatsReceiveFailures_Type = Counter64
_ClrLBStatsReceiveFailures_Object = MibTableColumn
clrLBStatsReceiveFailures = _ClrLBStatsReceiveFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 1, 1, 6),
    _ClrLBStatsReceiveFailures_Type()
)
clrLBStatsReceiveFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrLBStatsReceiveFailures.setStatus("current")
if mibBuilder.loadTexts:
    clrLBStatsReceiveFailures.setDescription("This object contains the number of packets that the peer sent to the local device, but the local device failed to receive them.")
_ClrHAStatsTable_Object = MibTable
clrHAStatsTable = _ClrHAStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2)
)
if mibBuilder.loadTexts:
    clrHAStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsTable.setDescription("This table contains the statistics related to a redundant peer.")
_ClrHAStatsEntry_Object = MibTableRow
clrHAStatsEntry = _ClrHAStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1)
)
clrHAStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerId"),
)
if mibBuilder.loadTexts:
    clrHAStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsEntry.setDescription("Each entry represents the statistics applicable for a redundant peer. The entPhysicalIndex specifies the entry in entPhysicalTable . The entries will get created in this table by way of adding entries in clrPeerConfigTable. The entries will be deleted from this table by way of removing entries in clrPeerConfigTable.")
_ClrHAStatsTxHeartBeatMsgs_Type = Counter64
_ClrHAStatsTxHeartBeatMsgs_Object = MibTableColumn
clrHAStatsTxHeartBeatMsgs = _ClrHAStatsTxHeartBeatMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 1),
    _ClrHAStatsTxHeartBeatMsgs_Type()
)
clrHAStatsTxHeartBeatMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsTxHeartBeatMsgs.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsTxHeartBeatMsgs.setDescription("This object refers to the number of heart beat messages sent to the peer.")
_ClrHAStatsRxHeartBeatMsgs_Type = Counter64
_ClrHAStatsRxHeartBeatMsgs_Object = MibTableColumn
clrHAStatsRxHeartBeatMsgs = _ClrHAStatsRxHeartBeatMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 2),
    _ClrHAStatsRxHeartBeatMsgs_Type()
)
clrHAStatsRxHeartBeatMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsRxHeartBeatMsgs.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsRxHeartBeatMsgs.setDescription("This object refers to the number of heart beat messages received from the peer.")
_ClrHAStatsMissedHeartBeatMsgs_Type = Counter64
_ClrHAStatsMissedHeartBeatMsgs_Object = MibTableColumn
clrHAStatsMissedHeartBeatMsgs = _ClrHAStatsMissedHeartBeatMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 3),
    _ClrHAStatsMissedHeartBeatMsgs_Type()
)
clrHAStatsMissedHeartBeatMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsMissedHeartBeatMsgs.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsMissedHeartBeatMsgs.setDescription("This object refers to the number of missed heart beat messages.")
_ClrHAStatsRxUniDirectionalHeartBeatMsgs_Type = Counter64
_ClrHAStatsRxUniDirectionalHeartBeatMsgs_Object = MibTableColumn
clrHAStatsRxUniDirectionalHeartBeatMsgs = _ClrHAStatsRxUniDirectionalHeartBeatMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 4),
    _ClrHAStatsRxUniDirectionalHeartBeatMsgs_Type()
)
clrHAStatsRxUniDirectionalHeartBeatMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsRxUniDirectionalHeartBeatMsgs.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsRxUniDirectionalHeartBeatMsgs.setDescription("This object indicates that the heartbeat messages from a peer is unidirectional. That is, the peer cannot receive ( only send ) heartbeats.")
_ClrHAStatsHeartBeatTimeoutMismatches_Type = Counter64
_ClrHAStatsHeartBeatTimeoutMismatches_Object = MibTableColumn
clrHAStatsHeartBeatTimeoutMismatches = _ClrHAStatsHeartBeatTimeoutMismatches_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 5),
    _ClrHAStatsHeartBeatTimeoutMismatches_Type()
)
clrHAStatsHeartBeatTimeoutMismatches.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsHeartBeatTimeoutMismatches.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsHeartBeatTimeoutMismatches.setDescription("Each HB packet contains the configured interval in the packet. When a peer receives a HB packet, it checks to see if the interval in the HB packet matches the interval configured locally. This object indicates the number of HB that the local device received from the remote peer with a mismatched HB interval.")
_ClrHAStatsPeerUpEvents_Type = Counter64
_ClrHAStatsPeerUpEvents_Object = MibTableColumn
clrHAStatsPeerUpEvents = _ClrHAStatsPeerUpEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 6),
    _ClrHAStatsPeerUpEvents_Type()
)
clrHAStatsPeerUpEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsPeerUpEvents.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsPeerUpEvents.setDescription("This object contains the number of peer up messages that the local device sent to the remote peer.")
_ClrHAStatsPeerDownEvents_Type = Counter64
_ClrHAStatsPeerDownEvents_Object = MibTableColumn
clrHAStatsPeerDownEvents = _ClrHAStatsPeerDownEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 2, 2, 1, 7),
    _ClrHAStatsPeerDownEvents_Type()
)
clrHAStatsPeerDownEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clrHAStatsPeerDownEvents.setStatus("current")
if mibBuilder.loadTexts:
    clrHAStatsPeerDownEvents.setDescription("This object contains the number of peer down messages that the local device sent to the remote peer.")
_ClrNotifObjects_ObjectIdentity = ObjectIdentity
clrNotifObjects = _ClrNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 3)
)


class _ClrStateChangeNotifEnabled_Type(TruthValue):
    """Custom type clrStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_ClrStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_ClrStateChangeNotifEnabled_Object = MibScalar
clrStateChangeNotifEnabled = _ClrStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 1, 3, 1),
    _ClrStateChangeNotifEnabled_Type()
)
clrStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clrStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clrStateChangeNotifEnabled.setDescription("This object controls the generation of clrRedundancyStateChange notification. 'true' : Indicates that clrRedundancyStateChange notification is to be generated when the state changes. That is, notification generation is enabled. 'false' : Indicates that clrRedundancyStateChange notification generation is disabled.")
_CiscoLmRedundancyMIBConformance_ObjectIdentity = ObjectIdentity
ciscoLmRedundancyMIBConformance = _CiscoLmRedundancyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2)
)
_CiscoLmRedundancyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLmRedundancyMIBCompliances = _CiscoLmRedundancyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 1)
)
_CiscoLmRedundancyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLmRedundancyMIBGroups = _CiscoLmRedundancyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2)
)

# Managed Objects groups

clrPeerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2, 1)
)
clrPeerConfigGroup.setObjects(
      *(("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerInterface"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerBackupInterface"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerHeartBeatTime"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerHeartBeatCount"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerOperStatus"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerIpAddressType"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerIpAddress"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerStorageType"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerRowStatus"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerSoftwareCompatibilty"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerLicenseCompatibility"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerRedGroups"))
)
if mibBuilder.loadTexts:
    clrPeerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clrPeerConfigGroup.setDescription("This group contains the peer configuration objects.")

clrRedConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2, 2)
)
clrRedConfigGroup.setObjects(
      *(("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedPeerId"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedPriority"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedPreempt"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedFailOverTime"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedState"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedStateChangeTime"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedStorageType"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedRowStatus"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedContext"))
)
if mibBuilder.loadTexts:
    clrRedConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    clrRedConfigGroup.setDescription("This group contains the redundancy configuration objects.")

clrRedInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2, 3)
)
clrRedInfoGroup.setObjects(
      *(("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyPriority"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyState"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyStateChangeTime"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyIpAddressType"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyIpAddress"))
)
if mibBuilder.loadTexts:
    clrRedInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    clrRedInfoGroup.setDescription("This group contains the redundancy information objects.")

cslbxNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2, 4)
)
cslbxNotifControlGroup.setObjects(
    ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrStateChangeNotifEnabled")
)
if mibBuilder.loadTexts:
    cslbxNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbxNotifControlGroup.setDescription("The collection of objects to control the notifications for state changed in a L4 redundancy configuration.")

clrRedundancyStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2, 6)
)
clrRedundancyStatsGroup.setObjects(
      *(("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsTxHeartBeatMsgs"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsRxHeartBeatMsgs"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsMissedHeartBeatMsgs"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsRxUniDirectionalHeartBeatMsgs"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsHeartBeatTimeoutMismatches"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsPeerUpEvents"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrHAStatsPeerDownEvents"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrLBStatsSharedStickyEntries"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrLBStatsSentPackets"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrLBStatsSendFailures"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrLBStatsDroppedEntries"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrLBStatsReceivedPackets"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrLBStatsReceiveFailures"))
)
if mibBuilder.loadTexts:
    clrRedundancyStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    clrRedundancyStatsGroup.setDescription("This group contains objects related to redundant peer and load balacing statistics.")


# Notification objects

clrRedundancyStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 0, 1)
)
clrRedundancyStateChange.setObjects(
      *(("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedState"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedStateChangeTime"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedPeerId"))
)
if mibBuilder.loadTexts:
    clrRedundancyStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clrRedundancyStateChange.setDescription("The notification generated when the redundancy state is changed.")


# Notifications groups

cslbxNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 2, 5)
)
cslbxNotifGroup.setObjects(
    ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyStateChange")
)
if mibBuilder.loadTexts:
    cslbxNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cslbxNotifGroup.setDescription("This group contains the notifications related to redundancy.")


# Agent capabilities


# Module compliance

ciscoLmRedundancyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 650, 2, 1, 1)
)
ciscoLmRedundancyMIBCompliance.setObjects(
      *(("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrPeerConfigGroup"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedConfigGroup"),
        ("CISCO-L4L7MODULE-REDUNDANCY-MIB", "clrRedundancyStatsGroup"))
)
if mibBuilder.loadTexts:
    ciscoLmRedundancyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLmRedundancyMIBCompliance.setDescription("The compliance statement for entities which implement the L4L7 Switch Redundancy.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L4L7MODULE-REDUNDANCY-MIB",
    **{"CiscoL4L7RedState": CiscoL4L7RedState,
       "ciscoL4L7moduleRedundancyMIB": ciscoL4L7moduleRedundancyMIB,
       "ciscoLmRedundancyMIBNotifs": ciscoLmRedundancyMIBNotifs,
       "clrRedundancyStateChange": clrRedundancyStateChange,
       "ciscoLmRedundancyMIBObjects": ciscoLmRedundancyMIBObjects,
       "clrConfig": clrConfig,
       "clrPeerConfigTable": clrPeerConfigTable,
       "clrPeerConfigEntry": clrPeerConfigEntry,
       "clrPeerId": clrPeerId,
       "clrPeerInterface": clrPeerInterface,
       "clrPeerBackupInterface": clrPeerBackupInterface,
       "clrPeerHeartBeatTime": clrPeerHeartBeatTime,
       "clrPeerHeartBeatCount": clrPeerHeartBeatCount,
       "clrPeerStorageType": clrPeerStorageType,
       "clrPeerRowStatus": clrPeerRowStatus,
       "clrPeerInfoTable": clrPeerInfoTable,
       "clrPeerInfoEntry": clrPeerInfoEntry,
       "clrPeerOperStatus": clrPeerOperStatus,
       "clrPeerIpAddressType": clrPeerIpAddressType,
       "clrPeerIpAddress": clrPeerIpAddress,
       "clrPeerSoftwareCompatibilty": clrPeerSoftwareCompatibilty,
       "clrPeerLicenseCompatibility": clrPeerLicenseCompatibility,
       "clrPeerRedGroups": clrPeerRedGroups,
       "clrRedundancyConfigTable": clrRedundancyConfigTable,
       "clrRedundancyConfigEntry": clrRedundancyConfigEntry,
       "clrRedGroupId": clrRedGroupId,
       "clrRedPeerId": clrRedPeerId,
       "clrRedPriority": clrRedPriority,
       "clrRedPreempt": clrRedPreempt,
       "clrRedFailOverTime": clrRedFailOverTime,
       "clrRedState": clrRedState,
       "clrRedStateChangeTime": clrRedStateChangeTime,
       "clrRedContext": clrRedContext,
       "clrRedStorageType": clrRedStorageType,
       "clrRedRowStatus": clrRedRowStatus,
       "clrRedundancyInfoTable": clrRedundancyInfoTable,
       "clrRedundancyInfoEntry": clrRedundancyInfoEntry,
       "clrRedundancyPriority": clrRedundancyPriority,
       "clrRedundancyState": clrRedundancyState,
       "clrRedundancyStateChangeTime": clrRedundancyStateChangeTime,
       "clrRedundancyIpAddressType": clrRedundancyIpAddressType,
       "clrRedundancyIpAddress": clrRedundancyIpAddress,
       "clrStats": clrStats,
       "clrLBStatsTable": clrLBStatsTable,
       "clrLBStatsEntry": clrLBStatsEntry,
       "clrLBStatsSharedStickyEntries": clrLBStatsSharedStickyEntries,
       "clrLBStatsSentPackets": clrLBStatsSentPackets,
       "clrLBStatsSendFailures": clrLBStatsSendFailures,
       "clrLBStatsDroppedEntries": clrLBStatsDroppedEntries,
       "clrLBStatsReceivedPackets": clrLBStatsReceivedPackets,
       "clrLBStatsReceiveFailures": clrLBStatsReceiveFailures,
       "clrHAStatsTable": clrHAStatsTable,
       "clrHAStatsEntry": clrHAStatsEntry,
       "clrHAStatsTxHeartBeatMsgs": clrHAStatsTxHeartBeatMsgs,
       "clrHAStatsRxHeartBeatMsgs": clrHAStatsRxHeartBeatMsgs,
       "clrHAStatsMissedHeartBeatMsgs": clrHAStatsMissedHeartBeatMsgs,
       "clrHAStatsRxUniDirectionalHeartBeatMsgs": clrHAStatsRxUniDirectionalHeartBeatMsgs,
       "clrHAStatsHeartBeatTimeoutMismatches": clrHAStatsHeartBeatTimeoutMismatches,
       "clrHAStatsPeerUpEvents": clrHAStatsPeerUpEvents,
       "clrHAStatsPeerDownEvents": clrHAStatsPeerDownEvents,
       "clrNotifObjects": clrNotifObjects,
       "clrStateChangeNotifEnabled": clrStateChangeNotifEnabled,
       "ciscoLmRedundancyMIBConformance": ciscoLmRedundancyMIBConformance,
       "ciscoLmRedundancyMIBCompliances": ciscoLmRedundancyMIBCompliances,
       "ciscoLmRedundancyMIBCompliance": ciscoLmRedundancyMIBCompliance,
       "ciscoLmRedundancyMIBGroups": ciscoLmRedundancyMIBGroups,
       "clrPeerConfigGroup": clrPeerConfigGroup,
       "clrRedConfigGroup": clrRedConfigGroup,
       "clrRedInfoGroup": clrRedInfoGroup,
       "cslbxNotifControlGroup": cslbxNotifControlGroup,
       "cslbxNotifGroup": cslbxNotifGroup,
       "clrRedundancyStatsGroup": clrRedundancyStatsGroup}
)
