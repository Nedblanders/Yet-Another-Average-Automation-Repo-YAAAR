# SNMP MIB module (CISCO-APPLIANCE-REDUNDANCY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-APPLIANCE-REDUNDANCY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:34 2026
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoApplianceRedundancyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458)
)
if mibBuilder.loadTexts:
    ciscoApplianceRedundancyMIB.setLastUpdated("200412230000Z")
if mibBuilder.loadTexts:
    ciscoApplianceRedundancyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoApplianceRedundancyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wlse@cisco.com")
if mibBuilder.loadTexts:
    ciscoApplianceRedundancyMIB.setDescription("This mib defines the SNMP objects to report the status of High Availability (HA) functionality in Cisco network management appliance devices. The HA functinality is achieved via the redundancy of network management appliance devices. An network management appliance is a device which combines hardware and software to provide specific network management services. Cisco WLSE, Wireless Service Engine (WLSE) is such an appliance. The High Availability is achieved via redundancy of appliances. This redundancy scheme is designed to support hardware or software failure of the appliances in a non- disruptive manner. Redundancy is achieved by configuring a cluster of two appliances with one common virtual IP address. The data is mirrored from the active appliance to the standby appliance at regular intervals. One of the appliances is in active mode, performing all normal functions. The other appliance is in warm standby mode; that is, the appliance is up but no application services are running. Both the active and standby appliances have their own IP addresses. The active appliance also owns the virtual IP address to which all the service requests are made. The active appliance and standby appliance periodically poll each other. If the standby appliance cannot reach the active appliance, it will become the active appliance. This is called a switchover event. The switchover can be caused by other causes, for example, via user commands. Both the active and standby appliances should implement this MIB and report any exceptions caused by switchover events.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CarRedundancyState(TextualConvention, Integer32):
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("notConfigured", 1),
          ("starting", 2),
          ("active", 3),
          ("preStandby", 4),
          ("standby", 5),
          ("activeLostStandby", 6),
          ("activeLostNetwork", 7),
          ("standbyLostNetwork", 8))
    )

    if mibBuilder.loadTexts:
        description = "States of the HA redundancy: notConfigured - The appliance is not configured for redundancy. starting - The appliance is configured for redundancy and is initializing. This state could apply to both active and standby appliances. active - The appliance is the active appliance. preStandby - The appliance is configured to be standby and is attempting to restore data from the active appliance and is not yet in the standby mode. standby - The appliance is warm standby mode. activeLostStandby - The active appliance is not getting any response from the standby appliance. activeLostNetwork - The active appliance is not getting any response from the standby appliance or from the default gateway. There is possibly network issue. standbyLostNetwork - The standby appliance is not getting any response from the active appliance or from the default gateway. There is possibly network issue."


class CarSwitchOverReason(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("lossConnWithActive", 1),
          ("forcedSwitchOver", 2),
          ("unknown", 3))
    )

    if mibBuilder.loadTexts:
        description = "Cause of HA switchover event. lossConnWithActive - Switchover is caused by loss of connectivity to active appliance. forcedSwitchOver - Switchover is caused by user command. unknown - Unknown reason."


# MIB Managed Objects in the order of their OIDs

_CiscoApplRedundancyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoApplRedundancyMIBObjects = _CiscoApplRedundancyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1)
)
_CarConfigObjects_ObjectIdentity = ObjectIdentity
carConfigObjects = _CarConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1)
)
_CarRedundancySyncInterval_Type = TimeInterval
_CarRedundancySyncInterval_Object = MibScalar
carRedundancySyncInterval = _CarRedundancySyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 1),
    _CarRedundancySyncInterval_Type()
)
carRedundancySyncInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carRedundancySyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    carRedundancySyncInterval.setDescription("Time interval at which the active and standby appliances are synchronized. Synchronization consists of incrementally backing up the data on the active appliance and restoring on the standby appliance.")
_CarRedundancyCheckInterval_Type = TimeInterval
_CarRedundancyCheckInterval_Object = MibScalar
carRedundancyCheckInterval = _CarRedundancyCheckInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 2),
    _CarRedundancyCheckInterval_Type()
)
carRedundancyCheckInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carRedundancyCheckInterval.setStatus("current")
if mibBuilder.loadTexts:
    carRedundancyCheckInterval.setDescription("Time interval to check the availability status of each appliance. Both the active and standby appliances will check the status of each other in this time interval. If the standby appliance is not able to connect to the active appliance during this check, it will become the active appliance.")


class _CarRedundancyState_Type(CarRedundancyState):
    """Custom type carRedundancyState based on CarRedundancyState"""
    defaultValue = 1


_CarRedundancyState_Type.__name__ = "CarRedundancyState"
_CarRedundancyState_Object = MibScalar
carRedundancyState = _CarRedundancyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 3),
    _CarRedundancyState_Type()
)
carRedundancyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carRedundancyState.setStatus("current")
if mibBuilder.loadTexts:
    carRedundancyState.setDescription("The HA redundancy state of this appliance device.")


class _CarNotificationEnabled_Type(TruthValue):
    """Custom type carNotificationEnabled based on TruthValue"""
    defaultValue = 2


_CarNotificationEnabled_Type.__name__ = "TruthValue"
_CarNotificationEnabled_Object = MibScalar
carNotificationEnabled = _CarNotificationEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 4),
    _CarNotificationEnabled_Type()
)
carNotificationEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carNotificationEnabled.setStatus("current")
if mibBuilder.loadTexts:
    carNotificationEnabled.setDescription("Enable or disable HA switchover event notifications via SNMP.")
_CarHAAddressTable_Object = MibTable
carHAAddressTable = _CarHAAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5)
)
if mibBuilder.loadTexts:
    carHAAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    carHAAddressTable.setDescription("This table keeps the current configuration of the address information of the active and standby appliances. There is an entry in this table corresponding to each network interface that is configured for redundancy. Thus, the number of entries in this table corresponds to the number of interfaces configured for redundancy.")
_CarHAAddressEntry_Object = MibTableRow
carHAAddressEntry = _CarHAAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1)
)
carHAAddressEntry.setIndexNames(
    (0, "CISCO-APPLIANCE-REDUNDANCY-MIB", "carHAAddrTableIndex"),
)
if mibBuilder.loadTexts:
    carHAAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    carHAAddressEntry.setDescription("An entry containing address information for HA configuration on a network interface.")
_CarHAAddrTableIndex_Type = InterfaceIndexOrZero
_CarHAAddrTableIndex_Object = MibTableColumn
carHAAddrTableIndex = _CarHAAddrTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 1),
    _CarHAAddrTableIndex_Type()
)
carHAAddrTableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    carHAAddrTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    carHAAddrTableIndex.setDescription("This index matches the interface number for which the Virtual IP configuration is maintained. For example, the Virtual IP configured on interface eth0 will be index 0. Entry for eth1 will be index 1,... and so on.")
_CarVirtualAddressType_Type = InetAddressType
_CarVirtualAddressType_Object = MibTableColumn
carVirtualAddressType = _CarVirtualAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 2),
    _CarVirtualAddressType_Type()
)
carVirtualAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carVirtualAddressType.setStatus("current")
if mibBuilder.loadTexts:
    carVirtualAddressType.setDescription("The type of address stored in carVirtualAddress.")
_CarVirtualAddress_Type = InetAddress
_CarVirtualAddress_Object = MibTableColumn
carVirtualAddress = _CarVirtualAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 3),
    _CarVirtualAddress_Type()
)
carVirtualAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carVirtualAddress.setStatus("current")
if mibBuilder.loadTexts:
    carVirtualAddress.setDescription("The virtual IP address configured for this interface. The type of this mib variable is defined in carVirtualAddressType. This address binds to the active appliance at all times. All the management requests should be made to this address.")
_CarMyAddressType_Type = InetAddressType
_CarMyAddressType_Object = MibTableColumn
carMyAddressType = _CarMyAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 4),
    _CarMyAddressType_Type()
)
carMyAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carMyAddressType.setStatus("current")
if mibBuilder.loadTexts:
    carMyAddressType.setDescription("The type of address stored in carMyAddress")
_CarMyAddress_Type = InetAddress
_CarMyAddress_Object = MibTableColumn
carMyAddress = _CarMyAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 5),
    _CarMyAddress_Type()
)
carMyAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carMyAddress.setStatus("current")
if mibBuilder.loadTexts:
    carMyAddress.setDescription("The IP address of the interface configured for this HA configuration in this appliance. The type of this mib variable is defined in carMyAddressType. Note this value will not be affected by switchover events.")
_CarPeerAddressType_Type = InetAddressType
_CarPeerAddressType_Object = MibTableColumn
carPeerAddressType = _CarPeerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 6),
    _CarPeerAddressType_Type()
)
carPeerAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carPeerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    carPeerAddressType.setDescription("The type of address stored in carPeerAddress")
_CarPeerAddress_Type = InetAddress
_CarPeerAddress_Object = MibTableColumn
carPeerAddress = _CarPeerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 1, 5, 1, 7),
    _CarPeerAddress_Type()
)
carPeerAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carPeerAddress.setStatus("current")
if mibBuilder.loadTexts:
    carPeerAddress.setDescription("The IP address of the interface configured for this HA configuration in the peer appliance. The type of this mib variable is defined in carPeerAddressType. Note this value will not be affected by switchover events.")
_CarSwitchOverObjects_ObjectIdentity = ObjectIdentity
carSwitchOverObjects = _CarSwitchOverObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2)
)
_CarLastSwitchOverReason_Type = CarSwitchOverReason
_CarLastSwitchOverReason_Object = MibScalar
carLastSwitchOverReason = _CarLastSwitchOverReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 1),
    _CarLastSwitchOverReason_Type()
)
carLastSwitchOverReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carLastSwitchOverReason.setStatus("current")
if mibBuilder.loadTexts:
    carLastSwitchOverReason.setDescription("Cause for the most recent switchover.")
_CarLastSwitchOverTime_Type = DateAndTime
_CarLastSwitchOverTime_Object = MibScalar
carLastSwitchOverTime = _CarLastSwitchOverTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 2),
    _CarLastSwitchOverTime_Type()
)
carLastSwitchOverTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carLastSwitchOverTime.setStatus("current")
if mibBuilder.loadTexts:
    carLastSwitchOverTime.setDescription("The local date and time when the last switchover event occurred and was logged to the system.")
_CarTotalSwitchOvers_Type = Counter32
_CarTotalSwitchOvers_Object = MibScalar
carTotalSwitchOvers = _CarTotalSwitchOvers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 3),
    _CarTotalSwitchOvers_Type()
)
carTotalSwitchOvers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carTotalSwitchOvers.setStatus("current")
if mibBuilder.loadTexts:
    carTotalSwitchOvers.setDescription("The number of all HA switchover events.")


class _CarMaxSwitchOverHistoryRecords_Type(Unsigned32):
    """Custom type carMaxSwitchOverHistoryRecords based on Unsigned32"""
    defaultValue = 20

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CarMaxSwitchOverHistoryRecords_Type.__name__ = "Unsigned32"
_CarMaxSwitchOverHistoryRecords_Object = MibScalar
carMaxSwitchOverHistoryRecords = _CarMaxSwitchOverHistoryRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 4),
    _CarMaxSwitchOverHistoryRecords_Type()
)
carMaxSwitchOverHistoryRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carMaxSwitchOverHistoryRecords.setStatus("current")
if mibBuilder.loadTexts:
    carMaxSwitchOverHistoryRecords.setDescription("The maximun number of records to keep in carSwitchOverHistoryTable. New records will replace the old records on a first-in-first-out basis. A value of 0 indicates no history will be retained.")
_CarSwitchOverHistoryTable_Object = MibTable
carSwitchOverHistoryTable = _CarSwitchOverHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5)
)
if mibBuilder.loadTexts:
    carSwitchOverHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    carSwitchOverHistoryTable.setDescription("This table keeps an history of HA switchover events. The maximum number of records is equal or less than carMaxSwitchOverRecords.")
_CarSwitchOverHistEntry_Object = MibTableRow
carSwitchOverHistEntry = _CarSwitchOverHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1)
)
carSwitchOverHistEntry.setIndexNames(
    (0, "CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistTableIndex"),
)
if mibBuilder.loadTexts:
    carSwitchOverHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    carSwitchOverHistEntry.setDescription("An entry containing information about a HA switchover event.")


class _CarSWHistTableIndex_Type(Unsigned32):
    """Custom type carSWHistTableIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CarSWHistTableIndex_Type.__name__ = "Unsigned32"
_CarSWHistTableIndex_Object = MibTableColumn
carSWHistTableIndex = _CarSWHistTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 1),
    _CarSWHistTableIndex_Type()
)
carSWHistTableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    carSWHistTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistTableIndex.setDescription("An monotonically increasing number for the sole purpose of indexing entries. When it reaches maximum value, the agent sets it back to 1.")
_CarSWHistActiveNodeAddressType_Type = InetAddressType
_CarSWHistActiveNodeAddressType_Object = MibTableColumn
carSWHistActiveNodeAddressType = _CarSWHistActiveNodeAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 2),
    _CarSWHistActiveNodeAddressType_Type()
)
carSWHistActiveNodeAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carSWHistActiveNodeAddressType.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistActiveNodeAddressType.setDescription("Represents the type of address stored in carSWHistActiveNodeAddress.")
_CarSWHistActiveNodeAddress_Type = InetAddress
_CarSWHistActiveNodeAddress_Object = MibTableColumn
carSWHistActiveNodeAddress = _CarSWHistActiveNodeAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 3),
    _CarSWHistActiveNodeAddress_Type()
)
carSWHistActiveNodeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carSWHistActiveNodeAddress.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistActiveNodeAddress.setDescription("The address of the active appliance after the switchover event. carSWHistActiveNodeAddressType specifies the type of this mib variable.")
_CarSWHistStandbyNodeAddressType_Type = InetAddressType
_CarSWHistStandbyNodeAddressType_Object = MibTableColumn
carSWHistStandbyNodeAddressType = _CarSWHistStandbyNodeAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 4),
    _CarSWHistStandbyNodeAddressType_Type()
)
carSWHistStandbyNodeAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carSWHistStandbyNodeAddressType.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistStandbyNodeAddressType.setDescription("Represents the type of address stored in carSWHistStandbyNodeAddress.")
_CarSWHistStandbyNodeAddress_Type = InetAddress
_CarSWHistStandbyNodeAddress_Object = MibTableColumn
carSWHistStandbyNodeAddress = _CarSWHistStandbyNodeAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 5),
    _CarSWHistStandbyNodeAddress_Type()
)
carSWHistStandbyNodeAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carSWHistStandbyNodeAddress.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistStandbyNodeAddress.setDescription("The address of the standby appliance after the switchover event. carSWHistStandbyNodeAddressType specifies the type of this mib variable.")
_CarSWHistEventTime_Type = DateAndTime
_CarSWHistEventTime_Object = MibTableColumn
carSWHistEventTime = _CarSWHistEventTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 6),
    _CarSWHistEventTime_Type()
)
carSWHistEventTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carSWHistEventTime.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistEventTime.setDescription("The local date and time when the switchover event occurred and was logged to the system.")
_CarSWHistEventReason_Type = CarSwitchOverReason
_CarSWHistEventReason_Object = MibTableColumn
carSWHistEventReason = _CarSWHistEventReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 1, 2, 5, 1, 7),
    _CarSWHistEventReason_Type()
)
carSWHistEventReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    carSWHistEventReason.setStatus("current")
if mibBuilder.loadTexts:
    carSWHistEventReason.setDescription("Cause of the switchover event.")
_CarHAMIBNotifPrefix_ObjectIdentity = ObjectIdentity
carHAMIBNotifPrefix = _CarHAMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 2)
)
_CarHAMIBNotifications_ObjectIdentity = ObjectIdentity
carHAMIBNotifications = _CarHAMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 2, 0)
)
_CiscoHAMIBConformance_ObjectIdentity = ObjectIdentity
ciscoHAMIBConformance = _CiscoHAMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3)
)
_CiscoHAMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoHAMIBCompliances = _CiscoHAMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3, 1)
)
_CiscoHAMIBGroups_ObjectIdentity = ObjectIdentity
ciscoHAMIBGroups = _CiscoHAMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3, 2)
)

# Managed Objects groups

ciscoHAConfigDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3, 2, 1)
)
ciscoHAConfigDataGroup.setObjects(
      *(("CISCO-APPLIANCE-REDUNDANCY-MIB", "carVirtualAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carVirtualAddress"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carMyAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carMyAddress"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carPeerAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carPeerAddress"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carRedundancySyncInterval"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carRedundancyCheckInterval"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carRedundancyState"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carNotificationEnabled"))
)
if mibBuilder.loadTexts:
    ciscoHAConfigDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHAConfigDataGroup.setDescription("A collection of objects that enable the switchover event notification for the HA network elements.")

ciscoHASwitchOverDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3, 2, 2)
)
ciscoHASwitchOverDataGroup.setObjects(
      *(("CISCO-APPLIANCE-REDUNDANCY-MIB", "carLastSwitchOverReason"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carLastSwitchOverTime"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carTotalSwitchOvers"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carMaxSwitchOverHistoryRecords"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistActiveNodeAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistActiveNodeAddress"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistStandbyNodeAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistStandbyNodeAddress"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistEventTime"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistEventReason"))
)
if mibBuilder.loadTexts:
    ciscoHASwitchOverDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHASwitchOverDataGroup.setDescription("A collection of objects that record the switchover events for HA network elements.")


# Notification objects

carSwitchOverNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 2, 0, 1)
)
carSwitchOverNotification.setObjects(
      *(("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistEventTime"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistEventReason"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistActiveNodeAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistActiveNodeAddress"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistStandbyNodeAddressType"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSWHistStandbyNodeAddress"))
)
if mibBuilder.loadTexts:
    carSwitchOverNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    carSwitchOverNotification.setDescription("This notification is sent when a switchover event happened. This notification can be enabled or disabled via carNotificationEnabled.")


# Notifications groups

ciscoHAExceptionNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3, 2, 3)
)
ciscoHAExceptionNotifGroup.setObjects(
    ("CISCO-APPLIANCE-REDUNDANCY-MIB", "carSwitchOverNotification")
)
if mibBuilder.loadTexts:
    ciscoHAExceptionNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHAExceptionNotifGroup.setDescription("A collection of the monitored exception events.")


# Agent capabilities


# Module compliance

ciscoHAMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 458, 3, 1, 1)
)
ciscoHAMIBCompliance.setObjects(
      *(("CISCO-APPLIANCE-REDUNDANCY-MIB", "ciscoHAConfigDataGroup"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "ciscoHASwitchOverDataGroup"),
        ("CISCO-APPLIANCE-REDUNDANCY-MIB", "ciscoHAExceptionNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoHAMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHAMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-APPLIANCE-HIGH-AVAILABILITY-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-APPLIANCE-REDUNDANCY-MIB",
    **{"CarRedundancyState": CarRedundancyState,
       "CarSwitchOverReason": CarSwitchOverReason,
       "ciscoApplianceRedundancyMIB": ciscoApplianceRedundancyMIB,
       "ciscoApplRedundancyMIBObjects": ciscoApplRedundancyMIBObjects,
       "carConfigObjects": carConfigObjects,
       "carRedundancySyncInterval": carRedundancySyncInterval,
       "carRedundancyCheckInterval": carRedundancyCheckInterval,
       "carRedundancyState": carRedundancyState,
       "carNotificationEnabled": carNotificationEnabled,
       "carHAAddressTable": carHAAddressTable,
       "carHAAddressEntry": carHAAddressEntry,
       "carHAAddrTableIndex": carHAAddrTableIndex,
       "carVirtualAddressType": carVirtualAddressType,
       "carVirtualAddress": carVirtualAddress,
       "carMyAddressType": carMyAddressType,
       "carMyAddress": carMyAddress,
       "carPeerAddressType": carPeerAddressType,
       "carPeerAddress": carPeerAddress,
       "carSwitchOverObjects": carSwitchOverObjects,
       "carLastSwitchOverReason": carLastSwitchOverReason,
       "carLastSwitchOverTime": carLastSwitchOverTime,
       "carTotalSwitchOvers": carTotalSwitchOvers,
       "carMaxSwitchOverHistoryRecords": carMaxSwitchOverHistoryRecords,
       "carSwitchOverHistoryTable": carSwitchOverHistoryTable,
       "carSwitchOverHistEntry": carSwitchOverHistEntry,
       "carSWHistTableIndex": carSWHistTableIndex,
       "carSWHistActiveNodeAddressType": carSWHistActiveNodeAddressType,
       "carSWHistActiveNodeAddress": carSWHistActiveNodeAddress,
       "carSWHistStandbyNodeAddressType": carSWHistStandbyNodeAddressType,
       "carSWHistStandbyNodeAddress": carSWHistStandbyNodeAddress,
       "carSWHistEventTime": carSWHistEventTime,
       "carSWHistEventReason": carSWHistEventReason,
       "carHAMIBNotifPrefix": carHAMIBNotifPrefix,
       "carHAMIBNotifications": carHAMIBNotifications,
       "carSwitchOverNotification": carSwitchOverNotification,
       "ciscoHAMIBConformance": ciscoHAMIBConformance,
       "ciscoHAMIBCompliances": ciscoHAMIBCompliances,
       "ciscoHAMIBCompliance": ciscoHAMIBCompliance,
       "ciscoHAMIBGroups": ciscoHAMIBGroups,
       "ciscoHAConfigDataGroup": ciscoHAConfigDataGroup,
       "ciscoHASwitchOverDataGroup": ciscoHASwitchOverDataGroup,
       "ciscoHAExceptionNotifGroup": ciscoHAExceptionNotifGroup}
)
