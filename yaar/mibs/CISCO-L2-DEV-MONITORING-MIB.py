# SNMP MIB module (CISCO-L2-DEV-MONITORING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L2-DEV-MONITORING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:32 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoL2DevMonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271)
)
if mibBuilder.loadTexts:
    ciscoL2DevMonMIB.setRevisions(
        ("2003-07-22 00:00",
         "2001-09-27 00:00")
    )
if mibBuilder.loadTexts:
    ciscoL2DevMonMIB.setLastUpdated("200307220000Z")
if mibBuilder.loadTexts:
    ciscoL2DevMonMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoL2DevMonMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoL2DevMonMIB.setDescription("This MIB module is for monitoring of active layer 2 devices by hot standby layer 2 devices and the configuration of hot standby switch-over parameters.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoL2DevMonMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoL2DevMonMIBNotifications = _CiscoL2DevMonMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 0)
)
_CiscoL2DevMonMIBObjects_ObjectIdentity = ObjectIdentity
ciscoL2DevMonMIBObjects = _CiscoL2DevMonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1)
)
_Cl2DevMonConfig_ObjectIdentity = ObjectIdentity
cl2DevMonConfig = _Cl2DevMonConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1)
)


class _Cl2DevMonInStandbyMode_Type(TruthValue):
    """Custom type cl2DevMonInStandbyMode based on TruthValue"""
    defaultValue = 2


_Cl2DevMonInStandbyMode_Type.__name__ = "TruthValue"
_Cl2DevMonInStandbyMode_Object = MibScalar
cl2DevMonInStandbyMode = _Cl2DevMonInStandbyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 1),
    _Cl2DevMonInStandbyMode_Type()
)
cl2DevMonInStandbyMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cl2DevMonInStandbyMode.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonInStandbyMode.setDescription("If the value of this variable is TRUE, this device is in monitoring or standby mode and it will poll for the health of the devices on the cl2DevMonActiveTable. If the value of cl2DevMonInStandbyMode is FALSE, it only can be set back to TRUE using command line interface or SNMP request. The value can be set to FALSE only by the device itself because force switch over from standby mode to active mode is not allowed.")


class _Cl2DevMonNotifEnabled_Type(TruthValue):
    """Custom type cl2DevMonNotifEnabled based on TruthValue"""
    defaultValue = 2


_Cl2DevMonNotifEnabled_Type.__name__ = "TruthValue"
_Cl2DevMonNotifEnabled_Object = MibScalar
cl2DevMonNotifEnabled = _Cl2DevMonNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 2),
    _Cl2DevMonNotifEnabled_Type()
)
cl2DevMonNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cl2DevMonNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonNotifEnabled.setDescription("Indicates whether cl2DevMonSwitchover notifications will or will not be sent by the device when it changes its cl2DevMonInStandbyMode to FALSE and becomes an active unit.")
_Cl2DevMonActiveTable_Object = MibTable
cl2DevMonActiveTable = _Cl2DevMonActiveTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cl2DevMonActiveTable.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActiveTable.setDescription("The table for active devices on the network being monitored by the hot standby monitoring unit. This table is on the hot standby monitoring unit. All entries on this table will only be added, deleted, modified using command user interface or SNMP request.")
_Cl2DevMonActiveEntry_Object = MibTableRow
cl2DevMonActiveEntry = _Cl2DevMonActiveEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1)
)
cl2DevMonActiveEntry.setIndexNames(
    (0, "CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActiveMacAddress"),
)
if mibBuilder.loadTexts:
    cl2DevMonActiveEntry.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActiveEntry.setDescription("An entry in the cl2DevMonActiveTable table.")
_Cl2DevMonActiveMacAddress_Type = MacAddress
_Cl2DevMonActiveMacAddress_Object = MibTableColumn
cl2DevMonActiveMacAddress = _Cl2DevMonActiveMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1, 1),
    _Cl2DevMonActiveMacAddress_Type()
)
cl2DevMonActiveMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cl2DevMonActiveMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActiveMacAddress.setDescription("Mac address of the active unit to be monitored by this hot standby monitoring unit.")


class _Cl2DevMonActivePollingFrequency_Type(Unsigned32):
    """Custom type cl2DevMonActivePollingFrequency based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_Cl2DevMonActivePollingFrequency_Type.__name__ = "Unsigned32"
_Cl2DevMonActivePollingFrequency_Object = MibTableColumn
cl2DevMonActivePollingFrequency = _Cl2DevMonActivePollingFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1, 2),
    _Cl2DevMonActivePollingFrequency_Type()
)
cl2DevMonActivePollingFrequency.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cl2DevMonActivePollingFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActivePollingFrequency.setUnits("seconds")
if mibBuilder.loadTexts:
    cl2DevMonActivePollingFrequency.setDescription("The frequency, in seconds, the active unit specified by cl2DevMonActiveMacAddress is polled for its health.")


class _Cl2DevMonActivePollingTimeOut_Type(Unsigned32):
    """Custom type cl2DevMonActivePollingTimeOut based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_Cl2DevMonActivePollingTimeOut_Type.__name__ = "Unsigned32"
_Cl2DevMonActivePollingTimeOut_Object = MibTableColumn
cl2DevMonActivePollingTimeOut = _Cl2DevMonActivePollingTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1, 3),
    _Cl2DevMonActivePollingTimeOut_Type()
)
cl2DevMonActivePollingTimeOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cl2DevMonActivePollingTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActivePollingTimeOut.setUnits("seconds")
if mibBuilder.loadTexts:
    cl2DevMonActivePollingTimeOut.setDescription("The total time, in seconds, the standby monitoring unit can tolerate the failure of polling of the active unit. After this duration, one more failure of the polling will trigger this hot standby monitoring unit to take over and become an active unit. It then will stop monitoring other active units and set value of cl2DevMonInStandbyMode to FALSE.")
_Cl2DevMonActiveRowStatus_Type = RowStatus
_Cl2DevMonActiveRowStatus_Object = MibTableColumn
cl2DevMonActiveRowStatus = _Cl2DevMonActiveRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1, 4),
    _Cl2DevMonActiveRowStatus_Type()
)
cl2DevMonActiveRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cl2DevMonActiveRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActiveRowStatus.setDescription("The status column used for creating, modifying, and deleting instances of the columnar objects in the cl2DevMonActiveTable table. Creation of rows must be done via 'createAndGo' and all columns are mandatory. This object will become 'active' if the NMS performs a multivarbind set including this object. Any object in a row can be modified any time when the row is in the 'active' state. Removal of a row can be done via setting this object to 'destroy'.")


class _Cl2DevMonActiveRadioMacType_Type(Integer32):
    """Custom type cl2DevMonActiveRadioMacType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("ieee802dot11a", 1),
          ("ieee802dot11b", 2),
          ("ieee802dot11g", 3))
    )


_Cl2DevMonActiveRadioMacType_Type.__name__ = "Integer32"
_Cl2DevMonActiveRadioMacType_Object = MibTableColumn
cl2DevMonActiveRadioMacType = _Cl2DevMonActiveRadioMacType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1, 5),
    _Cl2DevMonActiveRadioMacType_Type()
)
cl2DevMonActiveRadioMacType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cl2DevMonActiveRadioMacType.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActiveRadioMacType.setReference("IEEE P802.11g (expected June 2003), Wireless LAN Medium Access Control (MAC) and Physical Layer (PHY) Specifications: Higher Speed Physical Layer (PHY) Extension to IEEE 802.11b.")
if mibBuilder.loadTexts:
    cl2DevMonActiveRadioMacType.setDescription("If the device being monitored is a IEEE 802.11 Wireless device, cl2DevMonActiveMacAddress is the remote device radio MAC address and this is the type of IEEE 802.11 Standard applies that radio: ieee802dot11a(1) - IEEE 802.11a Standard, ieee802dot11b(2) - IEEE 802.11b Standard, ieee802dot11g(3) - IEEE 802.11g Standard. If the device being monitored is not a IEEE 802.11 Wireless device, the default value for this object is '0'.")
_Cl2DevMonActiveLocalRadioIndex_Type = InterfaceIndex
_Cl2DevMonActiveLocalRadioIndex_Object = MibTableColumn
cl2DevMonActiveLocalRadioIndex = _Cl2DevMonActiveLocalRadioIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 1, 1, 3, 1, 6),
    _Cl2DevMonActiveLocalRadioIndex_Type()
)
cl2DevMonActiveLocalRadioIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cl2DevMonActiveLocalRadioIndex.setStatus("current")
if mibBuilder.loadTexts:
    cl2DevMonActiveLocalRadioIndex.setDescription("If the device being monitored is a IEEE 802.11 Wireless LAN device, this is the ifIndex of a local radio of ifType ieee80211(71) used for the monitoring. If the local radio only supports to monitor only one remote radio, adding or updating multiple rows to the same ifIndex is not allowed.")
_CiscoL2DevMonMIBConformance_ObjectIdentity = ObjectIdentity
ciscoL2DevMonMIBConformance = _CiscoL2DevMonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2)
)
_CiscoL2DevMonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoL2DevMonMIBCompliances = _CiscoL2DevMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 1)
)
_CiscoL2DevMonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoL2DevMonMIBGroups = _CiscoL2DevMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 2)
)

# Managed Objects groups

ciscoL2DevMonConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 2, 1)
)
ciscoL2DevMonConfigGroup.setObjects(
      *(("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonInStandbyMode"),
        ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonNotifEnabled"),
        ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActivePollingFrequency"),
        ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActivePollingTimeOut"),
        ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActiveRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoL2DevMonConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL2DevMonConfigGroup.setDescription("Management information to support operation of L2 monitoring and hot standby.")

ciscoL2DevMonRadioConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 2, 3)
)
ciscoL2DevMonRadioConfigGroup.setObjects(
      *(("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActiveRadioMacType"),
        ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActiveLocalRadioIndex"))
)
if mibBuilder.loadTexts:
    ciscoL2DevMonRadioConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL2DevMonRadioConfigGroup.setDescription("Management information to identify the MAC type of a IEEE 802.11 Wireless LAN device and local radio ifIndex.")


# Notification objects

cl2DevMonSwitchover = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 0, 1)
)
cl2DevMonSwitchover.setObjects(
      *(("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActivePollingFrequency"),
        ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonActivePollingTimeOut"))
)
if mibBuilder.loadTexts:
    cl2DevMonSwitchover.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cl2DevMonSwitchover.setDescription("This cl2DevMonSwitchover notification will only be sent when this device changes its cl2DevMonInStandbyMode to FALSE and becomes an active unit. The sending of these notifications can be enabled/disabled via the cl2DevMonNotifEnabled object.")


# Notifications groups

ciscoL2DevMonNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 2, 2)
)
ciscoL2DevMonNotificationGroup.setObjects(
    ("CISCO-L2-DEV-MONITORING-MIB", "cl2DevMonSwitchover")
)
if mibBuilder.loadTexts:
    ciscoL2DevMonNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoL2DevMonNotificationGroup.setDescription("The notifications for the CISCO-L2-DEV-MONITORING-MIB")


# Agent capabilities


# Module compliance

ciscoL2DevMonCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 1, 1)
)
ciscoL2DevMonCompliance.setObjects(
      *(("CISCO-L2-DEV-MONITORING-MIB", "ciscoL2DevMonConfigGroup"),
        ("CISCO-L2-DEV-MONITORING-MIB", "ciscoL2DevMonNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoL2DevMonCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoL2DevMonCompliance.setDescription("The compliance statement for the ciscoL2DevMonConfig group.")

ciscoL2DevMonComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 271, 2, 1, 2)
)
ciscoL2DevMonComplianceRev1.setObjects(
      *(("CISCO-L2-DEV-MONITORING-MIB", "ciscoL2DevMonConfigGroup"),
        ("CISCO-L2-DEV-MONITORING-MIB", "ciscoL2DevMonNotificationGroup"),
        ("CISCO-L2-DEV-MONITORING-MIB", "ciscoL2DevMonRadioConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoL2DevMonComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoL2DevMonComplianceRev1.setDescription("The compliance statement for the ciscoL2DevMonConfig group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L2-DEV-MONITORING-MIB",
    **{"ciscoL2DevMonMIB": ciscoL2DevMonMIB,
       "ciscoL2DevMonMIBNotifications": ciscoL2DevMonMIBNotifications,
       "cl2DevMonSwitchover": cl2DevMonSwitchover,
       "ciscoL2DevMonMIBObjects": ciscoL2DevMonMIBObjects,
       "cl2DevMonConfig": cl2DevMonConfig,
       "cl2DevMonInStandbyMode": cl2DevMonInStandbyMode,
       "cl2DevMonNotifEnabled": cl2DevMonNotifEnabled,
       "cl2DevMonActiveTable": cl2DevMonActiveTable,
       "cl2DevMonActiveEntry": cl2DevMonActiveEntry,
       "cl2DevMonActiveMacAddress": cl2DevMonActiveMacAddress,
       "cl2DevMonActivePollingFrequency": cl2DevMonActivePollingFrequency,
       "cl2DevMonActivePollingTimeOut": cl2DevMonActivePollingTimeOut,
       "cl2DevMonActiveRowStatus": cl2DevMonActiveRowStatus,
       "cl2DevMonActiveRadioMacType": cl2DevMonActiveRadioMacType,
       "cl2DevMonActiveLocalRadioIndex": cl2DevMonActiveLocalRadioIndex,
       "ciscoL2DevMonMIBConformance": ciscoL2DevMonMIBConformance,
       "ciscoL2DevMonMIBCompliances": ciscoL2DevMonMIBCompliances,
       "ciscoL2DevMonCompliance": ciscoL2DevMonCompliance,
       "ciscoL2DevMonComplianceRev1": ciscoL2DevMonComplianceRev1,
       "ciscoL2DevMonMIBGroups": ciscoL2DevMonMIBGroups,
       "ciscoL2DevMonConfigGroup": ciscoL2DevMonConfigGroup,
       "ciscoL2DevMonNotificationGroup": ciscoL2DevMonNotificationGroup,
       "ciscoL2DevMonRadioConfigGroup": ciscoL2DevMonRadioConfigGroup}
)
