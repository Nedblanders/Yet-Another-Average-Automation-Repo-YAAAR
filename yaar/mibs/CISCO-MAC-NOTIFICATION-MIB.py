# SNMP MIB module (CISCO-MAC-NOTIFICATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MAC-NOTIFICATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:49:01 2026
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

(Percent,) = mibBuilder.importSymbols(
    "CISCO-QOS-PIB-MIB",
    "Percent")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoMacNotificationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215)
)
if mibBuilder.loadTexts:
    ciscoMacNotificationMIB.setRevisions(
        ("2007-06-11 00:00",
         "2003-03-21 00:00",
         "2001-10-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMacNotificationMIB.setLastUpdated("200706110000Z")
if mibBuilder.loadTexts:
    ciscoMacNotificationMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMacNotificationMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoMacNotificationMIB.setDescription("This MIB module is for configuration of the MAC notification feature. MAC notification is a mechanism to inform monitoring devices when there are MAC addresses learnt or removed from the forwarding database of the monitored devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoMacNotificationMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMacNotificationMIBObjects = _CiscoMacNotificationMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1)
)
_CmnGlobalObjects_ObjectIdentity = ObjectIdentity
cmnGlobalObjects = _CmnGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1)
)
_CmnGlobalFeatureEnabled_Type = TruthValue
_CmnGlobalFeatureEnabled_Object = MibScalar
cmnGlobalFeatureEnabled = _CmnGlobalFeatureEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 1),
    _CmnGlobalFeatureEnabled_Type()
)
cmnGlobalFeatureEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnGlobalFeatureEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmnGlobalFeatureEnabled.setDescription("Indicates whether the MAC notification feature is currently running in the device. Setting this object to false(2) disables the MAC notification feature globally thus disabling the feature at each interface. Setting this object to true(1) will start the MAC notification feature running in the device. If the feature is already running, setting to true(1) has no effect. Once the MAC notification is enabled, whether the feature is running at each interface is controlled by the cmnIfConfigTable.")


class _CmnNotificationInterval_Type(Unsigned32):
    """Custom type cmnNotificationInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CmnNotificationInterval_Type.__name__ = "Unsigned32"
_CmnNotificationInterval_Object = MibScalar
cmnNotificationInterval = _CmnNotificationInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 2),
    _CmnNotificationInterval_Type()
)
cmnNotificationInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnNotificationInterval.setStatus("current")
if mibBuilder.loadTexts:
    cmnNotificationInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cmnNotificationInterval.setDescription("This object specifies the maximum interval of time between cmnMacChangedNotifications being generated by the device. If the value of cmnNotificationsEnabled is true(1), the device will send out the generated cmnMacChangedNotifications and archive the MAC change notification events in the cmnHistoryTable. If the value of cmnNotificationEnabled is false(2), the device will not send out the generated cmnMacChangedNotifications but it will archive these events in the cmnHistoryTable. If the value of this object is equal to 0, the device will generate cmnMacChangedNotifications and archive the MAC change notification events in the cmnHistoryTable as soon as there is MAC address learnt or removed by the device. If the value of this object is greater than 0, the device will wait for a period of time equal to the value of this object before generate the cmnMacChangedNotifications and archive the MAC change notification events in the cmnHistoryTable.")
_CmnMacAddressesLearnt_Type = Counter32
_CmnMacAddressesLearnt_Object = MibScalar
cmnMacAddressesLearnt = _CmnMacAddressesLearnt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 3),
    _CmnMacAddressesLearnt_Type()
)
cmnMacAddressesLearnt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMacAddressesLearnt.setStatus("current")
if mibBuilder.loadTexts:
    cmnMacAddressesLearnt.setDescription("Indicates the number of MAC addresses learnt by the device.")
_CmnMacAddressesRemoved_Type = Counter32
_CmnMacAddressesRemoved_Object = MibScalar
cmnMacAddressesRemoved = _CmnMacAddressesRemoved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 4),
    _CmnMacAddressesRemoved_Type()
)
cmnMacAddressesRemoved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMacAddressesRemoved.setStatus("current")
if mibBuilder.loadTexts:
    cmnMacAddressesRemoved.setDescription("Indicates the number of MAC addresses removed from the forwarding database.")


class _CmnNotificationsEnabled_Type(TruthValue):
    """Custom type cmnNotificationsEnabled based on TruthValue"""
    defaultValue = 2


_CmnNotificationsEnabled_Type.__name__ = "TruthValue"
_CmnNotificationsEnabled_Object = MibScalar
cmnNotificationsEnabled = _CmnNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 5),
    _CmnNotificationsEnabled_Type()
)
cmnNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmnNotificationsEnabled.setDescription("Indicates whether cmnMacChangedNotification notifications will or will not be sent when there are MAC addresses learnt or removed from the device's forwarding database. Disabling notifications does not prevent the MAC address info from being added to the cmnHistoryTable.")
_CmnNotificationsSent_Type = Counter32
_CmnNotificationsSent_Object = MibScalar
cmnNotificationsSent = _CmnNotificationsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 6),
    _CmnNotificationsSent_Type()
)
cmnNotificationsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnNotificationsSent.setStatus("current")
if mibBuilder.loadTexts:
    cmnNotificationsSent.setDescription("Indicates the number of cmnMacChangedNotifications sent out by the device.")


class _CmnHistTableMaxLength_Type(Unsigned32):
    """Custom type cmnHistTableMaxLength based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CmnHistTableMaxLength_Type.__name__ = "Unsigned32"
_CmnHistTableMaxLength_Object = MibScalar
cmnHistTableMaxLength = _CmnHistTableMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 7),
    _CmnHistTableMaxLength_Type()
)
cmnHistTableMaxLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnHistTableMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    cmnHistTableMaxLength.setUnits("entries")
if mibBuilder.loadTexts:
    cmnHistTableMaxLength.setDescription("The upper limit on the number of entries that the cmnHistoryTable may contain. A value of 0 will prevent any history from being retained. When this table is full, the oldest entry will be deleted and a new one will be created.")
_CmnHistoryTable_Object = MibTable
cmnHistoryTable = _CmnHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cmnHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cmnHistoryTable.setDescription("This table will archive the MAC change notification events generated by this device. The MAC change notification events are archived here even if cmnMacChangesNotifications are not actually sent.")
_CmnHistoryEntry_Object = MibTableRow
cmnHistoryEntry = _CmnHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 8, 1)
)
cmnHistoryEntry.setIndexNames(
    (0, "CISCO-MAC-NOTIFICATION-MIB", "cmnHistIndex"),
)
if mibBuilder.loadTexts:
    cmnHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmnHistoryEntry.setDescription("A MAC change notification message that was previously generated by this device. Each entry is indexed by a message index.")


class _CmnHistIndex_Type(Unsigned32):
    """Custom type cmnHistIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CmnHistIndex_Type.__name__ = "Unsigned32"
_CmnHistIndex_Object = MibTableColumn
cmnHistIndex = _CmnHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 8, 1, 1),
    _CmnHistIndex_Type()
)
cmnHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmnHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmnHistIndex.setDescription("An index that uniquely identifies a MAC change notification event previously generated by the device. This index starts at 1 and increases by one when a MAC change notification is generated. When it reaches the maximum value, the agent wraps the value back to 1.")


class _CmnHistMacChangedMsg_Type(OctetString):
    """Custom type cmnHistMacChangedMsg based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 254),
    )


_CmnHistMacChangedMsg_Type.__name__ = "OctetString"
_CmnHistMacChangedMsg_Object = MibTableColumn
cmnHistMacChangedMsg = _CmnHistMacChangedMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 8, 1, 2),
    _CmnHistMacChangedMsg_Type()
)
cmnHistMacChangedMsg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnHistMacChangedMsg.setStatus("current")
if mibBuilder.loadTexts:
    cmnHistMacChangedMsg.setDescription("This object contains the information of a MAC change notification event. It consists of several tuples packed together in the format of '<tuple1><tuple2>...'. Each tuple consist of 11 octets in the format of '<operation><VLAN><MAC><dot1dBasePort>' where <operation> is of size 1 octet and supports the following values 0 - End of MIB object. 1 - MAC learnt. 2 - MAC removed. <VLAN> is VLAN number of the VLAN which the MAC address is belonged to and has size of 2 octet. <MAC> is the Layer2 Mac Address and has size of 6 octets. <dot1dBasePort> is the value of dot1dBasePort for the interface from which the MAC address is learnt and has size of 2 octets.")
_CmnHistTimestamp_Type = TimeStamp
_CmnHistTimestamp_Object = MibTableColumn
cmnHistTimestamp = _CmnHistTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 1, 8, 1, 3),
    _CmnHistTimestamp_Type()
)
cmnHistTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnHistTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cmnHistTimestamp.setDescription("The value of sysUpTime when the cmnMacChangedNotification containing the information denoted by the cmnHistMacChangedMsg object in this entry was generated.")
_CmnInterfaceObjects_ObjectIdentity = ObjectIdentity
cmnInterfaceObjects = _CmnInterfaceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 2)
)
_CmnIfConfigTable_Object = MibTable
cmnIfConfigTable = _CmnIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cmnIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmnIfConfigTable.setDescription("This table enables or disables the generation of notification at each interface when MAC address is learnt or removed.")
_CmnIfConfigEntry_Object = MibTableRow
cmnIfConfigEntry = _CmnIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 2, 1, 1)
)
cmnIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cmnIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmnIfConfigEntry.setDescription("Each entry contains the configuration for enabling the MAC notification at each interface that supports this feature.")


class _CmnMacAddrLearntEnable_Type(TruthValue):
    """Custom type cmnMacAddrLearntEnable based on TruthValue"""
    defaultValue = 2


_CmnMacAddrLearntEnable_Type.__name__ = "TruthValue"
_CmnMacAddrLearntEnable_Object = MibTableColumn
cmnMacAddrLearntEnable = _CmnMacAddrLearntEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 2, 1, 1, 1),
    _CmnMacAddrLearntEnable_Type()
)
cmnMacAddrLearntEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMacAddrLearntEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmnMacAddrLearntEnable.setDescription("Indicates whether this interface is enabled to send cmnMacChangedNotification when it learns a new MAC address. This variable has no effect when the value of cmnGlobalFeatureEnabled object is false(2). Setting this object to true(1) enables the sending of cmnMacChangedNotification when this interface learns a new MAC address. Setting this object to false(2) disables the sending of cmnMacChangedNotification when this interface learns a new MAC address.")


class _CmnMacAddrRemovedEnable_Type(TruthValue):
    """Custom type cmnMacAddrRemovedEnable based on TruthValue"""
    defaultValue = 2


_CmnMacAddrRemovedEnable_Type.__name__ = "TruthValue"
_CmnMacAddrRemovedEnable_Object = MibTableColumn
cmnMacAddrRemovedEnable = _CmnMacAddrRemovedEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 2, 1, 1, 2),
    _CmnMacAddrRemovedEnable_Type()
)
cmnMacAddrRemovedEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMacAddrRemovedEnable.setStatus("current")
if mibBuilder.loadTexts:
    cmnMacAddrRemovedEnable.setDescription("Indicates whether this interface is enabled to send cmnMacChangedNotification when a MAC address which it learnt previously is removed from the forwarding table. This variable has no effect when the value of cmnGlobalFeatureEnabled object is false(2). Setting this object to true(1) enables the sending of cmnMacChangedNotification when a MAC address which this interface learnt previously is removed from the forwarding table. Setting this object to false(2) disables the sending of cmnMacChangedNotification when a MAC address which this interface learnt previously is removed from the forwarding table.")
_CmnMACMoveObjects_ObjectIdentity = ObjectIdentity
cmnMACMoveObjects = _CmnMACMoveObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3)
)
_CmnMACMoveFeatureEnabled_Type = TruthValue
_CmnMACMoveFeatureEnabled_Object = MibScalar
cmnMACMoveFeatureEnabled = _CmnMACMoveFeatureEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 1),
    _CmnMACMoveFeatureEnabled_Type()
)
cmnMACMoveFeatureEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMACMoveFeatureEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveFeatureEnabled.setDescription("Specifies whether the MAC Move notification feature is currently running in the device. Setting this object to false(2) disables the MAC Move notification feature globally. Setting this object to true(1) will start the MAC Move notification feature running in the device.")
_CmnMACMoveNotificationsEnabled_Type = TruthValue
_CmnMACMoveNotificationsEnabled_Object = MibScalar
cmnMACMoveNotificationsEnabled = _CmnMACMoveNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 2),
    _CmnMACMoveNotificationsEnabled_Type()
)
cmnMACMoveNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMACMoveNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveNotificationsEnabled.setDescription("Specifies whether cmnMacMoveNotification notifications will or will not be sent when a MAC move is detected by the MAC move notification feature. Setting this object to false(2) will not send the cmnMacMoveNotification notifications. Setting this object to true(1) will send the cmnMacMoveNotification notifications.")
_CmnMACMoveAddress_Type = MacAddress
_CmnMACMoveAddress_Object = MibScalar
cmnMACMoveAddress = _CmnMACMoveAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 3),
    _CmnMACMoveAddress_Type()
)
cmnMACMoveAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMACMoveAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveAddress.setDescription("Indicates the MAC address that is moved between cmnMACMoveFromPortId and cmnMACMoveToPortId on cmnMACMoveVlanNumber. This object is instantiated only when cmnMACMoveFeatureEnabled value is set to true(1) and a MAC move is detected by the MAC move notification feature.")
_CmnMACMoveVlanNumber_Type = VlanIndex
_CmnMACMoveVlanNumber_Object = MibScalar
cmnMACMoveVlanNumber = _CmnMACMoveVlanNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 4),
    _CmnMACMoveVlanNumber_Type()
)
cmnMACMoveVlanNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMACMoveVlanNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveVlanNumber.setDescription("Indicates the VLAN on which the cmnMACMoveAddress is moved from cmnMACMoveFromPortId to cmnMACMoveToPortId. This object is instantiated only when cmnMACMoveFeatureEnabled value is set to true(1) and a MAC move is detected by the MAC move notification feature.")


class _CmnMACMoveFromPortId_Type(Integer32):
    """Custom type cmnMACMoveFromPortId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CmnMACMoveFromPortId_Type.__name__ = "Integer32"
_CmnMACMoveFromPortId_Object = MibScalar
cmnMACMoveFromPortId = _CmnMACMoveFromPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 5),
    _CmnMACMoveFromPortId_Type()
)
cmnMACMoveFromPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMACMoveFromPortId.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveFromPortId.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    cmnMACMoveFromPortId.setDescription("The value of dot1dBasePort for the bridge port from which the cmnMACMoveAddress is moved to cmnMACMoveToPortId on cmnMACMoveVlanNumber. This object is instantiated only when cmnMACMoveFeatureEnabled value is set to true(1) and a MAC move is detected by the MAC move notification feature.")


class _CmnMACMoveToPortId_Type(Integer32):
    """Custom type cmnMACMoveToPortId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CmnMACMoveToPortId_Type.__name__ = "Integer32"
_CmnMACMoveToPortId_Object = MibScalar
cmnMACMoveToPortId = _CmnMACMoveToPortId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 6),
    _CmnMACMoveToPortId_Type()
)
cmnMACMoveToPortId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMACMoveToPortId.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveToPortId.setReference("dot1dBasePort is defined in RFC1493.")
if mibBuilder.loadTexts:
    cmnMACMoveToPortId.setDescription("The value of dot1dBasePort for the bridge port to which the cmnMACMoveAddress is moved from cmnMACMoveFromPortId on cmnMACMoveVlanNumber. This object is instantiated only when cmnMACMoveFeatureEnabled value is set to true(1) and a MAC move is detected by the MAC move notification feature.")
_CmnMACMoveTime_Type = TimeStamp
_CmnMACMoveTime_Object = MibScalar
cmnMACMoveTime = _CmnMACMoveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 3, 7),
    _CmnMACMoveTime_Type()
)
cmnMACMoveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnMACMoveTime.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveTime.setDescription("The value of sysUpTime when a cmnMACMoveAddress is moved between cmnMACMoveFromPortId and cmnMACMACMoveToPortId. This object is instantiated only when cmnMACMoveFeatureEnabled value is set to true(1) and a MAC move is detected by the MAC move notification feature.")
_CmnMACThresholdObjects_ObjectIdentity = ObjectIdentity
cmnMACThresholdObjects = _CmnMACThresholdObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4)
)
_CmnMACThresholdFeatureEnabled_Type = TruthValue
_CmnMACThresholdFeatureEnabled_Object = MibScalar
cmnMACThresholdFeatureEnabled = _CmnMACThresholdFeatureEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 1),
    _CmnMACThresholdFeatureEnabled_Type()
)
cmnMACThresholdFeatureEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMACThresholdFeatureEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACThresholdFeatureEnabled.setDescription("Specifies whether the MAC Threshold notification feature is currently running in the device. Setting this object to false(2) disables the MAC Threshold notification feature globally. Setting this object to true(1) will start the MAC Threshold notification feature running in the device.")
_CmnMACThresholdLimit_Type = Percent
_CmnMACThresholdLimit_Object = MibScalar
cmnMACThresholdLimit = _CmnMACThresholdLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 2),
    _CmnMACThresholdLimit_Type()
)
cmnMACThresholdLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMACThresholdLimit.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACThresholdLimit.setDescription("Indicate the threshold limit of the forwarding table utilization.")
_CmnMACThresholdInterval_Type = Unsigned32
_CmnMACThresholdInterval_Object = MibScalar
cmnMACThresholdInterval = _CmnMACThresholdInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 3),
    _CmnMACThresholdInterval_Type()
)
cmnMACThresholdInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMACThresholdInterval.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACThresholdInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cmnMACThresholdInterval.setDescription("Interval at which forwarding table utilization is compared against cmnMACThresholdLimit.")
_CmnMACThresholdNotifEnabled_Type = TruthValue
_CmnMACThresholdNotifEnabled_Object = MibScalar
cmnMACThresholdNotifEnabled = _CmnMACThresholdNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 4),
    _CmnMACThresholdNotifEnabled_Type()
)
cmnMACThresholdNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmnMACThresholdNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACThresholdNotifEnabled.setDescription("Specifies whether cmnMacThresholdExceedNotif notifications will or will not be sent when the forwarding table utilization exceeds or equals to cmnMACThresholdLimit value. cmnMacThresholdExceedNotif notification is not sent when cmnMACThresholdLimit is set to zero.")
_CmnUtilizationTable_Object = MibTable
cmnUtilizationTable = _CmnUtilizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 5)
)
if mibBuilder.loadTexts:
    cmnUtilizationTable.setStatus("current")
if mibBuilder.loadTexts:
    cmnUtilizationTable.setDescription("cmnUtilizationTable specifies the forwarding table utilization information. This table is instantiated only when cmnMACThresholdFeatureEnabled value is set to true(1). Entries in this table are updated at the end of every cmnMACThresholdInterval.")
_CmnUtilizationEntry_Object = MibTableRow
cmnUtilizationEntry = _CmnUtilizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 5, 1)
)
cmnUtilizationEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cmnUtilizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmnUtilizationEntry.setDescription("A conceptual row containing forwarding table utilization maintained by switching engine (identified by entPhysicalIndex). Each switching engine managed by this MIB module can have at least one entry in this table.")
_CmnUtilizationEntries_Type = Unsigned32
_CmnUtilizationEntries_Object = MibTableColumn
cmnUtilizationEntries = _CmnUtilizationEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 5, 1, 1),
    _CmnUtilizationEntries_Type()
)
cmnUtilizationEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnUtilizationEntries.setStatus("current")
if mibBuilder.loadTexts:
    cmnUtilizationEntries.setDescription("Indicates the number of entries present in the forwarding table for the given entPhysicalIndex calculated at the end of cmnMACThresholdInterval.")
_CmnUtilizationUtilization_Type = Percent
_CmnUtilizationUtilization_Object = MibTableColumn
cmnUtilizationUtilization = _CmnUtilizationUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 5, 1, 2),
    _CmnUtilizationUtilization_Type()
)
cmnUtilizationUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnUtilizationUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cmnUtilizationUtilization.setDescription("Indicates the utilization of the forwarding table for the given entPhysicalIndex calculated at the end of cmnMACThresholdInterval.")
_CmnUtilizationTimeStamp_Type = TimeStamp
_CmnUtilizationTimeStamp_Object = MibTableColumn
cmnUtilizationTimeStamp = _CmnUtilizationTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 1, 4, 5, 1, 3),
    _CmnUtilizationTimeStamp_Type()
)
cmnUtilizationTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmnUtilizationTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cmnUtilizationTimeStamp.setDescription("Indicates the sysUptime at which the cmnUtilizationUtilization is updated.")
_CmnMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cmnMIBNotificationPrefix = _CmnMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 2)
)
_CmnMIBNotifications_ObjectIdentity = ObjectIdentity
cmnMIBNotifications = _CmnMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 2, 0)
)
_CmnMIBConformance_ObjectIdentity = ObjectIdentity
cmnMIBConformance = _CmnMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3)
)
_CmnMIBCompliances_ObjectIdentity = ObjectIdentity
cmnMIBCompliances = _CmnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 1)
)
_CmnMIBGroups_ObjectIdentity = ObjectIdentity
cmnMIBGroups = _CmnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2)
)

# Managed Objects groups

cmnGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 1)
)
cmnGlobalGroup.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnGlobalFeatureEnabled"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnNotificationInterval"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMacAddressesLearnt"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMacAddressesRemoved"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnNotificationsEnabled"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnHistTableMaxLength"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnHistMacChangedMsg"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnHistTimestamp"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnNotificationsSent"))
)
if mibBuilder.loadTexts:
    cmnGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmnGlobalGroup.setDescription("A collection of objects providing the global configuration and information for MAC notification.")

cmnInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 2)
)
cmnInterfaceGroup.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnMacAddrLearntEnable"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMacAddrRemovedEnable"))
)
if mibBuilder.loadTexts:
    cmnInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmnInterfaceGroup.setDescription("A collection of objects providing the configuration information for MAC notification at each interface.")

cmnMACMoveGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 5)
)
cmnMACMoveGroup.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveFeatureEnabled"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveNotificationsEnabled"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveAddress"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveVlanNumber"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveFromPortId"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveToPortId"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveTime"))
)
if mibBuilder.loadTexts:
    cmnMACMoveGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACMoveGroup.setDescription("A collection of objects providing the global configuration and information for MAC Move notification feature.")

cmnMACThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 6)
)
cmnMACThresholdGroup.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdFeatureEnabled"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdLimit"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdInterval"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdNotifEnabled"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnUtilizationEntries"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnUtilizationUtilization"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnUtilizationTimeStamp"))
)
if mibBuilder.loadTexts:
    cmnMACThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmnMACThresholdGroup.setDescription("A collection of objects providing the global configuration and information for MAC Threshold notification feature.")


# Notification objects

cmnMacChangedNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 2, 0, 1)
)
cmnMacChangedNotification.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnHistMacChangedMsg"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnHistTimestamp"))
)
if mibBuilder.loadTexts:
    cmnMacChangedNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnMacChangedNotification.setDescription("This notification is generated when there is enough MAC address information to fully occupy a maximum size SNMP trap message. This notification is also generated when there is at least one MAC address changed or removed and the amount of time elapsed from the previous notification is greater than the maximum wait time denoted by cmnNotificationInterval object. If there are more MAC addresses information than can fit into one cmmHistTrapContent object, then multiple notifications will be generated.")

cmnMacMoveNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 2, 0, 2)
)
cmnMacMoveNotification.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveAddress"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveVlanNumber"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveFromPortId"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveToPortId"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveTime"))
)
if mibBuilder.loadTexts:
    cmnMacMoveNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnMacMoveNotification.setDescription("cmnMacMoveNotification is generated when a MAC address is moved between two interfaces.")

cmnMacThresholdExceedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 2, 0, 3)
)
cmnMacThresholdExceedNotif.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnUtilizationUtilization"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdLimit"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnUtilizationTimeStamp"))
)
if mibBuilder.loadTexts:
    cmnMacThresholdExceedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnMacThresholdExceedNotif.setDescription("cmnMacThresholdExceedNotif is sent when cmnUtilizationUtilization exceeds or equals to the cmnMACThresholdLimit for a given entPhysicalIndex. cmnMacThresholdExceedNotif is not sent when cmnMACThresholdLimit is set to zero")


# Notifications groups

cmnNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 3)
)
cmnNotificationGroup.setObjects(
    ("CISCO-MAC-NOTIFICATION-MIB", "cmnMacChangedNotification")
)
if mibBuilder.loadTexts:
    cmnNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnNotificationGroup.setDescription("The notification generated by the CISCO-MAC-NOTIFICATION-MIB.")

cmnMACMoveNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 7)
)
cmnMACMoveNotifGroup.setObjects(
    ("CISCO-MAC-NOTIFICATION-MIB", "cmnMacMoveNotification")
)
if mibBuilder.loadTexts:
    cmnMACMoveNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnMACMoveNotifGroup.setDescription("A collection of objects providing the notification information for MAC Move notification feature.")

cmnMACThresholdNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 2, 8)
)
cmnMACThresholdNotifGroup.setObjects(
    ("CISCO-MAC-NOTIFICATION-MIB", "cmnMacThresholdExceedNotif")
)
if mibBuilder.loadTexts:
    cmnMACThresholdNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnMACThresholdNotifGroup.setDescription("A collection of objects providing the notification information for MAC Threshold notification feature.")


# Agent capabilities


# Module compliance

cmnMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 1, 1)
)
cmnMIBCompliance.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnGlobalGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnInterfaceGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnNotificationGroup"))
)
if mibBuilder.loadTexts:
    cmnMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmnMIBCompliance.setDescription("The compliance statement for the CISCO-MAC-NOTIFICATION-MIB.")

cmnMIBComplianceVer1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 215, 3, 1, 2)
)
cmnMIBComplianceVer1.setObjects(
      *(("CISCO-MAC-NOTIFICATION-MIB", "cmnGlobalGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnInterfaceGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnNotificationGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACMoveNotifGroup"),
        ("CISCO-MAC-NOTIFICATION-MIB", "cmnMACThresholdNotifGroup"))
)
if mibBuilder.loadTexts:
    cmnMIBComplianceVer1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnMIBComplianceVer1.setDescription("The compliance statement for the CISCO-MAC-NOTIFICATION-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MAC-NOTIFICATION-MIB",
    **{"ciscoMacNotificationMIB": ciscoMacNotificationMIB,
       "ciscoMacNotificationMIBObjects": ciscoMacNotificationMIBObjects,
       "cmnGlobalObjects": cmnGlobalObjects,
       "cmnGlobalFeatureEnabled": cmnGlobalFeatureEnabled,
       "cmnNotificationInterval": cmnNotificationInterval,
       "cmnMacAddressesLearnt": cmnMacAddressesLearnt,
       "cmnMacAddressesRemoved": cmnMacAddressesRemoved,
       "cmnNotificationsEnabled": cmnNotificationsEnabled,
       "cmnNotificationsSent": cmnNotificationsSent,
       "cmnHistTableMaxLength": cmnHistTableMaxLength,
       "cmnHistoryTable": cmnHistoryTable,
       "cmnHistoryEntry": cmnHistoryEntry,
       "cmnHistIndex": cmnHistIndex,
       "cmnHistMacChangedMsg": cmnHistMacChangedMsg,
       "cmnHistTimestamp": cmnHistTimestamp,
       "cmnInterfaceObjects": cmnInterfaceObjects,
       "cmnIfConfigTable": cmnIfConfigTable,
       "cmnIfConfigEntry": cmnIfConfigEntry,
       "cmnMacAddrLearntEnable": cmnMacAddrLearntEnable,
       "cmnMacAddrRemovedEnable": cmnMacAddrRemovedEnable,
       "cmnMACMoveObjects": cmnMACMoveObjects,
       "cmnMACMoveFeatureEnabled": cmnMACMoveFeatureEnabled,
       "cmnMACMoveNotificationsEnabled": cmnMACMoveNotificationsEnabled,
       "cmnMACMoveAddress": cmnMACMoveAddress,
       "cmnMACMoveVlanNumber": cmnMACMoveVlanNumber,
       "cmnMACMoveFromPortId": cmnMACMoveFromPortId,
       "cmnMACMoveToPortId": cmnMACMoveToPortId,
       "cmnMACMoveTime": cmnMACMoveTime,
       "cmnMACThresholdObjects": cmnMACThresholdObjects,
       "cmnMACThresholdFeatureEnabled": cmnMACThresholdFeatureEnabled,
       "cmnMACThresholdLimit": cmnMACThresholdLimit,
       "cmnMACThresholdInterval": cmnMACThresholdInterval,
       "cmnMACThresholdNotifEnabled": cmnMACThresholdNotifEnabled,
       "cmnUtilizationTable": cmnUtilizationTable,
       "cmnUtilizationEntry": cmnUtilizationEntry,
       "cmnUtilizationEntries": cmnUtilizationEntries,
       "cmnUtilizationUtilization": cmnUtilizationUtilization,
       "cmnUtilizationTimeStamp": cmnUtilizationTimeStamp,
       "cmnMIBNotificationPrefix": cmnMIBNotificationPrefix,
       "cmnMIBNotifications": cmnMIBNotifications,
       "cmnMacChangedNotification": cmnMacChangedNotification,
       "cmnMacMoveNotification": cmnMacMoveNotification,
       "cmnMacThresholdExceedNotif": cmnMacThresholdExceedNotif,
       "cmnMIBConformance": cmnMIBConformance,
       "cmnMIBCompliances": cmnMIBCompliances,
       "cmnMIBCompliance": cmnMIBCompliance,
       "cmnMIBComplianceVer1": cmnMIBComplianceVer1,
       "cmnMIBGroups": cmnMIBGroups,
       "cmnGlobalGroup": cmnGlobalGroup,
       "cmnInterfaceGroup": cmnInterfaceGroup,
       "cmnNotificationGroup": cmnNotificationGroup,
       "cmnMACMoveGroup": cmnMACMoveGroup,
       "cmnMACThresholdGroup": cmnMACThresholdGroup,
       "cmnMACMoveNotifGroup": cmnMACMoveNotifGroup,
       "cmnMACThresholdNotifGroup": cmnMACThresholdNotifGroup}
)
