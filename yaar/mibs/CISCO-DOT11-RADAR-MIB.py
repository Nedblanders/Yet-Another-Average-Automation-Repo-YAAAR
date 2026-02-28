# SNMP MIB module (CISCO-DOT11-RADAR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-RADAR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:08 2026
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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoDot11RadarMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627)
)
if mibBuilder.loadTexts:
    ciscoDot11RadarMIB.setRevisions(
        ("2007-05-07 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDot11RadarMIB.setLastUpdated("200705070000Z")
if mibBuilder.loadTexts:
    ciscoDot11RadarMIB.setOrganization("Cisco System Inc.")
if mibBuilder.loadTexts:
    ciscoDot11RadarMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive, San Jose CA 95134-1706. USA Tel: +1 800 553-NETS E-mail: cs-dot11@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11RadarMIB.setDescription("This MIB module is for IEEE 802.11a/h Root device, i.e. Access Point (AP) or Root Bridge. This MIB allows dynamic frequency selection features related to DOT11 device. ACRONYMS AP Access point RADAR RAdio Detection And Range GLOSSARY Access point Transmitter/receiver (transceiver) device that commonly connects and transports data between a wireless network and a wired network. Non-Root Bridge This wireless bridge does not connect to the main wired LAN segment. It connects to a remote wired LAN segment and can associate with root bridges and other non-root bridges that accept client associations. It also can accept associations from other non-root bridges, repeater access points, and client devices. Radar Radar is a system that uses electromagnetic waves to identify the range, altitude, direction, or speed of both moving and fixed objects such as aircraft, ships, motor vehicles, weather formations, and terrain. Repeater or Non-root Access Point The repeater access point is not connected to the wired LAN. The Repeater is a wireless LAN transceiver that transfers data between a client and another access point, another repeater, or between two bridges. The repeater is placed within radio range of an access point connected to the wired LAN, another repeater, or an non-root bridge to extend the range of the infrastructure. Root (Wireless) Bridge This wireless bridge connects to the main wired LAN. It can communicate with non-root wireless bridges, repeater access points, and client devices but not with another wireless root bridge. Only one wireless bridge in a wireless LAN can be set as the wireless root bridge. Work-group Bridge It is a client to APs or wireless root bridges. The radio port of a WGB serves as the uplink to the main network and the Ethernet port provides network access for devices like PC or IP phone.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDot11RadarMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDot11RadarMIBNotifs = _CiscoDot11RadarMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 0)
)
_CiscoDot11RadarMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDot11RadarMIBObjects = _CiscoDot11RadarMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1)
)
_CdrDot11RadarNotifConfig_ObjectIdentity = ObjectIdentity
cdrDot11RadarNotifConfig = _CdrDot11RadarNotifConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 1)
)


class _CdrChannelSwitchNotifEnabled_Type(TruthValue):
    """Custom type cdrChannelSwitchNotifEnabled based on TruthValue"""
    defaultValue = 2


_CdrChannelSwitchNotifEnabled_Type.__name__ = "TruthValue"
_CdrChannelSwitchNotifEnabled_Object = MibScalar
cdrChannelSwitchNotifEnabled = _CdrChannelSwitchNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 1, 1),
    _CdrChannelSwitchNotifEnabled_Type()
)
cdrChannelSwitchNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdrChannelSwitchNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdrChannelSwitchNotifEnabled.setDescription("Indicates whether the ciscoDot11RadarChannelSwitch notification will or will not be sent by the agent when a radar is detected. If it is 'true', the notification will be sent. If it is 'false', the notification will not be sent.")


class _CdrChannelReturnNotifEnabled_Type(TruthValue):
    """Custom type cdrChannelReturnNotifEnabled based on TruthValue"""
    defaultValue = 2


_CdrChannelReturnNotifEnabled_Type.__name__ = "TruthValue"
_CdrChannelReturnNotifEnabled_Object = MibScalar
cdrChannelReturnNotifEnabled = _CdrChannelReturnNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 1, 2),
    _CdrChannelReturnNotifEnabled_Type()
)
cdrChannelReturnNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdrChannelReturnNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdrChannelReturnNotifEnabled.setDescription("Indicates whether the ciscoDot11RadarChannelReturn notification will or will not be sent by the agent when AP moves back to the prefer channel. If it is 'true', the notification will be sent. If it is 'false', the notification will not be sent.")
_CdrDot11RadarDetectInfo_ObjectIdentity = ObjectIdentity
cdrDot11RadarDetectInfo = _CdrDot11RadarDetectInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 2)
)


class _CdrDot11NewFrequency_Type(Unsigned32):
    """Custom type cdrDot11NewFrequency based on Unsigned32"""
    defaultValue = 0


_CdrDot11NewFrequency_Type.__name__ = "Unsigned32"
_CdrDot11NewFrequency_Object = MibScalar
cdrDot11NewFrequency = _CdrDot11NewFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 2, 1),
    _CdrDot11NewFrequency_Type()
)
cdrDot11NewFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDot11NewFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cdrDot11NewFrequency.setUnits("MHz")
if mibBuilder.loadTexts:
    cdrDot11NewFrequency.setDescription("This is the IEEE 802.11a/h channel frequency that specify the new channel that the AP has switched to after (1) it has detected radar, or (2) received report from a client indicating that it has detected radar. The value of zero indicates that dynamic frequency selection has not completed after reset.")


class _CdrDot11PreferFrequency_Type(Unsigned32):
    """Custom type cdrDot11PreferFrequency based on Unsigned32"""
    defaultValue = 0


_CdrDot11PreferFrequency_Type.__name__ = "Unsigned32"
_CdrDot11PreferFrequency_Object = MibScalar
cdrDot11PreferFrequency = _CdrDot11PreferFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 2, 2),
    _CdrDot11PreferFrequency_Type()
)
cdrDot11PreferFrequency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrDot11PreferFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cdrDot11PreferFrequency.setUnits("MHz")
if mibBuilder.loadTexts:
    cdrDot11PreferFrequency.setDescription("This is the IEEE 802.11a/h channel frequency that specify the prefer channel that the AP has moved back to. The value of zero indicates that prefer frequency is not selected.")
_CdrChannelSwitchLastTime_Type = TimeTicks
_CdrChannelSwitchLastTime_Object = MibScalar
cdrChannelSwitchLastTime = _CdrChannelSwitchLastTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 2, 3),
    _CdrChannelSwitchLastTime_Type()
)
cdrChannelSwitchLastTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrChannelSwitchLastTime.setStatus("current")
if mibBuilder.loadTexts:
    cdrChannelSwitchLastTime.setDescription("The value of sysUpTime when cdrDot11NewFrequency was last changed.")
_CdrChannelReturnLastTime_Type = TimeTicks
_CdrChannelReturnLastTime_Object = MibScalar
cdrChannelReturnLastTime = _CdrChannelReturnLastTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 1, 2, 4),
    _CdrChannelReturnLastTime_Type()
)
cdrChannelReturnLastTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdrChannelReturnLastTime.setStatus("current")
if mibBuilder.loadTexts:
    cdrChannelReturnLastTime.setDescription("The value of sysUpTime when cdrDot11PreferFrequency was last changed.")
_CiscoDot11RadarMIBConform_ObjectIdentity = ObjectIdentity
ciscoDot11RadarMIBConform = _CiscoDot11RadarMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2)
)
_CiscoDot11RadarMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDot11RadarMIBCompliances = _CiscoDot11RadarMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2, 1)
)
_CiscoDot11RadarMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDot11RadarMIBGroups = _CiscoDot11RadarMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2, 2)
)

# Managed Objects groups

cdrDot11RadarNotifObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2, 2, 1)
)
cdrDot11RadarNotifObjectGroup.setObjects(
      *(("CISCO-DOT11-RADAR-MIB", "cdrChannelSwitchNotifEnabled"),
        ("CISCO-DOT11-RADAR-MIB", "cdrChannelReturnNotifEnabled"))
)
if mibBuilder.loadTexts:
    cdrDot11RadarNotifObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdrDot11RadarNotifObjectGroup.setDescription("This group is for enabling/disabling notifications of changing frequency.")

ciscoDot11RadarDetectInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2, 2, 2)
)
ciscoDot11RadarDetectInfoGroup.setObjects(
      *(("CISCO-DOT11-RADAR-MIB", "cdrDot11NewFrequency"),
        ("CISCO-DOT11-RADAR-MIB", "cdrDot11PreferFrequency"),
        ("CISCO-DOT11-RADAR-MIB", "cdrChannelSwitchLastTime"),
        ("CISCO-DOT11-RADAR-MIB", "cdrChannelReturnLastTime"))
)
if mibBuilder.loadTexts:
    ciscoDot11RadarDetectInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11RadarDetectInfoGroup.setDescription("This group provides frequency-change information from the operation of the Radar detection.")


# Notification objects

ciscoDot11RadarChannelSwitch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 0, 1)
)
ciscoDot11RadarChannelSwitch.setObjects(
      *(("CISCO-DOT11-RADAR-MIB", "cdrDot11NewFrequency"),
        ("CISCO-DOT11-RADAR-MIB", "cdrChannelSwitchLastTime"))
)
if mibBuilder.loadTexts:
    ciscoDot11RadarChannelSwitch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11RadarChannelSwitch.setDescription("This notification will be sent when a radar is detected either by AP itself or by a report from a client indicating that it has detected radar. The cdrDot11NewFrequency specify the channel that AP has switched to. This notification can be enabled or disabled via the cdrChannelSwitchNotifEnabled object.")

ciscoDot11RadarChannelReturn = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 0, 2)
)
ciscoDot11RadarChannelReturn.setObjects(
      *(("CISCO-DOT11-RADAR-MIB", "cdrDot11PreferFrequency"),
        ("CISCO-DOT11-RADAR-MIB", "cdrChannelReturnLastTime"))
)
if mibBuilder.loadTexts:
    ciscoDot11RadarChannelReturn.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11RadarChannelReturn.setDescription("This notification will be sent when a AP has returned to the prefer channel. The cdrDot11PreferFrequency specify the channel that AP returns to. This notification can be enabled disabled via the cdrChannelReturnNotifEnabled object.")


# Notifications groups

ciscoDot11RadarNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2, 2, 3)
)
ciscoDot11RadarNotificationGroup.setObjects(
      *(("CISCO-DOT11-RADAR-MIB", "ciscoDot11RadarChannelSwitch"),
        ("CISCO-DOT11-RADAR-MIB", "ciscoDot11RadarChannelReturn"))
)
if mibBuilder.loadTexts:
    ciscoDot11RadarNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11RadarNotificationGroup.setDescription("This group provides notifications related to Radar Channel.")


# Agent capabilities


# Module compliance

ciscoDot11RadarCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 627, 2, 1, 1)
)
ciscoDot11RadarCompliance.setObjects(
      *(("CISCO-DOT11-RADAR-MIB", "cdrDot11RadarNotifObjectGroup"),
        ("CISCO-DOT11-RADAR-MIB", "ciscoDot11RadarDetectInfoGroup"),
        ("CISCO-DOT11-RADAR-MIB", "ciscoDot11RadarNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoDot11RadarCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDot11RadarCompliance.setDescription("The compliance statement for entities implementing the CISCO-DOT11-RADAR-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-RADAR-MIB",
    **{"ciscoDot11RadarMIB": ciscoDot11RadarMIB,
       "ciscoDot11RadarMIBNotifs": ciscoDot11RadarMIBNotifs,
       "ciscoDot11RadarChannelSwitch": ciscoDot11RadarChannelSwitch,
       "ciscoDot11RadarChannelReturn": ciscoDot11RadarChannelReturn,
       "ciscoDot11RadarMIBObjects": ciscoDot11RadarMIBObjects,
       "cdrDot11RadarNotifConfig": cdrDot11RadarNotifConfig,
       "cdrChannelSwitchNotifEnabled": cdrChannelSwitchNotifEnabled,
       "cdrChannelReturnNotifEnabled": cdrChannelReturnNotifEnabled,
       "cdrDot11RadarDetectInfo": cdrDot11RadarDetectInfo,
       "cdrDot11NewFrequency": cdrDot11NewFrequency,
       "cdrDot11PreferFrequency": cdrDot11PreferFrequency,
       "cdrChannelSwitchLastTime": cdrChannelSwitchLastTime,
       "cdrChannelReturnLastTime": cdrChannelReturnLastTime,
       "ciscoDot11RadarMIBConform": ciscoDot11RadarMIBConform,
       "ciscoDot11RadarMIBCompliances": ciscoDot11RadarMIBCompliances,
       "ciscoDot11RadarCompliance": ciscoDot11RadarCompliance,
       "ciscoDot11RadarMIBGroups": ciscoDot11RadarMIBGroups,
       "cdrDot11RadarNotifObjectGroup": cdrDot11RadarNotifObjectGroup,
       "ciscoDot11RadarDetectInfoGroup": ciscoDot11RadarDetectInfoGroup,
       "ciscoDot11RadarNotificationGroup": ciscoDot11RadarNotificationGroup}
)
