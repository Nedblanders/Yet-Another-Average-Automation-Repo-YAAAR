# SNMP MIB module (CISCO-IF-MONITOR-NOTIF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IF-MONITOR-NOTIF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:00 2026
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
 PhysAddress,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoIfMonitorNotifMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999)
)
if mibBuilder.loadTexts:
    ciscoIfMonitorNotifMIB.setRevisions(
        ("2002-10-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIfMonitorNotifMIB.setLastUpdated("200210110000Z")
if mibBuilder.loadTexts:
    ciscoIfMonitorNotifMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIfMonitorNotifMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIfMonitorNotifMIB.setDescription("Interface Monitor Notification MIB This MIB module defines the objects for sending notifications when certain errors over an interval have reached/exceeded a threshold, causing a severe condition.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CIfMonNotifMIBNotifications_ObjectIdentity = ObjectIdentity
cIfMonNotifMIBNotifications = _CIfMonNotifMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0)
)
_CIfMonNotifMIBObjects_ObjectIdentity = ObjectIdentity
cIfMonNotifMIBObjects = _CIfMonNotifMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1)
)


class _CIfMonNotifCount_Type(Unsigned32):
    """Custom type cIfMonNotifCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CIfMonNotifCount_Type.__name__ = "Unsigned32"
_CIfMonNotifCount_Object = MibScalar
cIfMonNotifCount = _CIfMonNotifCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 1),
    _CIfMonNotifCount_Type()
)
cIfMonNotifCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifCount.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifCount.setDescription("This object will be incremented and included in the varbind list of the cIfMonNotifEvent notification. This object is guaranteed to increase once per notification originated from the MIB. NMSes should track the value of this object received in each notification. If the difference in the value of this object across two consecutive notifications is more than one, a notification has been delayed, dropped, lost or routed out of sequence. The only reliable way to recover such notifications is via the NOTIFICATION-LOG-MIB. The NMS should preferably configure/create a log in the NOTIFICATION-LOG-MIB to capture cIfMonNotifEvent notifications. If possible, a named log should be created. When a notification loss is detected, the NMS can then poll the log to determine which notification was lost. The reader can look up RFC 3014 for more information on the NOTIFICATION-LOG-MIB. In addition to tracking the value of this object in each notification, the NMS should periodically poll this object. If the polled value of this object is two or more counts greater than the value from the last received notification, a notification has likely been dropped, and the NMS must use the NOTIFICATION-LOG-MIB to poll for the dropped notification.")
_CIfMonNotifTable_Object = MibTable
cIfMonNotifTable = _CIfMonNotifTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2)
)
if mibBuilder.loadTexts:
    cIfMonNotifTable.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifTable.setDescription("This table contains information about the last notification that was sent for a particular interface.")
_CIfMonNotifEntry_Object = MibTableRow
cIfMonNotifEntry = _CIfMonNotifEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1)
)
cIfMonNotifEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cIfMonNotifEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifEntry.setDescription("Each entry contains information about the last notification sent for this interface.")
_CIfMonNotifLastChange_Type = TimeStamp
_CIfMonNotifLastChange_Object = MibTableColumn
cIfMonNotifLastChange = _CIfMonNotifLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1, 1),
    _CIfMonNotifLastChange_Type()
)
cIfMonNotifLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifLastChange.setDescription("This object specifies the value of sysUpTime at the last time a notification was sent for this interface.")


class _CIfMonNotifSeverity_Type(Integer32):
    """Custom type cIfMonNotifSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("red", 1),
          ("yellow", 2))
    )


_CIfMonNotifSeverity_Type.__name__ = "Integer32"
_CIfMonNotifSeverity_Object = MibTableColumn
cIfMonNotifSeverity = _CIfMonNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1, 2),
    _CIfMonNotifSeverity_Type()
)
cIfMonNotifSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifSeverity.setDescription("The severity of the condition on the link when the notification is sent. A smaller enumerated integer value indicates that the exceeded condition is more severe. When a red severity notification is sent, it signifies that a severe event has occured, in which certain errors over an interval have reached/exceeded a high threshold . When a yellow severity notification is sent it signifies that an event has occured, in which certain errors over an interval have reached/exceeded a low threshold.")


class _CIfMonNotifCause_Type(Integer32):
    """Custom type cIfMonNotifCause based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("aborts", 1),
          ("crc", 2),
          ("drops", 3),
          ("flaps", 4),
          ("frame-reject", 5),
          ("runts", 6),
          ("sabm", 7),
          ("frmr", 8),
          ("disc", 9))
    )


_CIfMonNotifCause_Type.__name__ = "Integer32"
_CIfMonNotifCause_Object = MibTableColumn
cIfMonNotifCause = _CIfMonNotifCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1, 3),
    _CIfMonNotifCause_Type()
)
cIfMonNotifCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifCause.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifCause.setDescription("The link errors over an interval which caused the severe condition on the link. aborts number of packet aborted crc number of crc errors in packets received drops number of input packet dropped flaps number of link flaps frame-reject number of HDLC frames rejected runts number of frame runts dropped (X.25 Parameters) sabm number of SABMS commands received frmr number of Frame Rejects disc number of disconnect command received.")


class _CIfMonNotifValue_Type(Unsigned32):
    """Custom type cIfMonNotifValue based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CIfMonNotifValue_Type.__name__ = "Unsigned32"
_CIfMonNotifValue_Object = MibTableColumn
cIfMonNotifValue = _CIfMonNotifValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1, 4),
    _CIfMonNotifValue_Type()
)
cIfMonNotifValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifValue.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifValue.setDescription("The value of the link errors over an interval that reached/exceeded the threshold, causing a severe condition.")


class _CIfMonNotifThreshold_Type(Unsigned32):
    """Custom type cIfMonNotifThreshold based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100000),
    )


_CIfMonNotifThreshold_Type.__name__ = "Unsigned32"
_CIfMonNotifThreshold_Object = MibTableColumn
cIfMonNotifThreshold = _CIfMonNotifThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1, 5),
    _CIfMonNotifThreshold_Type()
)
cIfMonNotifThreshold.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifThreshold.setDescription("The threshold which was reached/exceeded by the link errors over an interval, causing a severe condition.")


class _CIfMonNotifInterval_Type(Unsigned32):
    """Custom type cIfMonNotifInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 600),
    )


_CIfMonNotifInterval_Type.__name__ = "Unsigned32"
_CIfMonNotifInterval_Object = MibTableColumn
cIfMonNotifInterval = _CIfMonNotifInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 1, 2, 1, 6),
    _CIfMonNotifInterval_Type()
)
cIfMonNotifInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIfMonNotifInterval.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cIfMonNotifInterval.setDescription("The interval over which the link errors reached/exceeded the threshold, causing a severe condition.")
_CIfMonNotifMIBConformance_ObjectIdentity = ObjectIdentity
cIfMonNotifMIBConformance = _CIfMonNotifMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2)
)
_CIfMonNotifMIBCompliances_ObjectIdentity = ObjectIdentity
cIfMonNotifMIBCompliances = _CIfMonNotifMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1)
)
_CIfMonNotifMIBGroups_ObjectIdentity = ObjectIdentity
cIfMonNotifMIBGroups = _CIfMonNotifMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 2)
)

# Managed Objects groups

cIfMonNotifObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 2, 1)
)
cIfMonNotifObjectGroup.setObjects(
      *(("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifCount"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifLastChange"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifSeverity"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifCause"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifValue"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifThreshold"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifInterval"))
)
if mibBuilder.loadTexts:
    cIfMonNotifObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIfMonNotifObjectGroup.setDescription("A collection of mandatory managed objects for sending notifications when certain errors over an interval have reached/exceeded a threshold, causing a severe condition.")


# Notification objects

cIfMonNotifEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 0, 1)
)
cIfMonNotifEvent.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifCount"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifSeverity"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifCause"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifValue"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifThreshold"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifInterval"))
)
if mibBuilder.loadTexts:
    cIfMonNotifEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIfMonNotifEvent.setDescription("The agent generates this notification when certain errors over an interval have reached/exceeded a threshold, causing a severe condition. The SNMP Notifications can be logged using the NOTIFICATION-LOG-MIB.")


# Notifications groups

cIfMonNotifEventGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 2, 2)
)
cIfMonNotifEventGroup.setObjects(
    ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifEvent")
)
if mibBuilder.loadTexts:
    cIfMonNotifEventGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIfMonNotifEventGroup.setDescription("A collection of notifications generated on an interface when certain errors over an interval have reached/exceeded a threshold, causing a severe condition.")


# Agent capabilities


# Module compliance

cIfMonNotifMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 999, 2, 1, 1)
)
cIfMonNotifMIBCompliance.setObjects(
      *(("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifObjectGroup"),
        ("CISCO-IF-MONITOR-NOTIF-MIB", "cIfMonNotifEventGroup"))
)
if mibBuilder.loadTexts:
    cIfMonNotifMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIfMonNotifMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Interface Monitor Notification MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IF-MONITOR-NOTIF-MIB",
    **{"ciscoIfMonitorNotifMIB": ciscoIfMonitorNotifMIB,
       "cIfMonNotifMIBNotifications": cIfMonNotifMIBNotifications,
       "cIfMonNotifEvent": cIfMonNotifEvent,
       "cIfMonNotifMIBObjects": cIfMonNotifMIBObjects,
       "cIfMonNotifCount": cIfMonNotifCount,
       "cIfMonNotifTable": cIfMonNotifTable,
       "cIfMonNotifEntry": cIfMonNotifEntry,
       "cIfMonNotifLastChange": cIfMonNotifLastChange,
       "cIfMonNotifSeverity": cIfMonNotifSeverity,
       "cIfMonNotifCause": cIfMonNotifCause,
       "cIfMonNotifValue": cIfMonNotifValue,
       "cIfMonNotifThreshold": cIfMonNotifThreshold,
       "cIfMonNotifInterval": cIfMonNotifInterval,
       "cIfMonNotifMIBConformance": cIfMonNotifMIBConformance,
       "cIfMonNotifMIBCompliances": cIfMonNotifMIBCompliances,
       "cIfMonNotifMIBCompliance": cIfMonNotifMIBCompliance,
       "cIfMonNotifMIBGroups": cIfMonNotifMIBGroups,
       "cIfMonNotifObjectGroup": cIfMonNotifObjectGroup,
       "cIfMonNotifEventGroup": cIfMonNotifEventGroup}
)
