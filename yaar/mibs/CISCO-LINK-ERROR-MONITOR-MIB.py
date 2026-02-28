# SNMP MIB module (CISCO-LINK-ERROR-MONITOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LINK-ERROR-MONITOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:42:53 2026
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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoLinkErrorMonitorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426)
)
if mibBuilder.loadTexts:
    ciscoLinkErrorMonitorMIB.setRevisions(
        ("2004-11-19 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoLinkErrorMonitorMIB.setLastUpdated("200411190000Z")
if mibBuilder.loadTexts:
    ciscoLinkErrorMonitorMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLinkErrorMonitorMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLinkErrorMonitorMIB.setDescription("The MIB module for managing Link Error Monitoring Feature on devices. Link Error Monitoring Feature provides a mechanism to monitor a certain set of link error counters on an interface and take certain actions when the increase in the error counters between two consecutive samplings exceeds the configurable thresholds consecutively for a certain number of times.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ClemCounterType(TextualConvention, Integer32):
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
        *(("rxcrc", 1),
          ("txcrc", 2),
          ("inerrors", 3))
    )

    if mibBuilder.loadTexts:
        description = "The link error counters on interfaces to be monitored by the Link Error Monitor feature. rxcrc - the counter on the number of received packets with CRC and alignment errors. txcrc - the counter on the number of transmitted packets with CRC errors. inerrors - the ifInErrors counter as defined in IF-MIB. "


# MIB Managed Objects in the order of their OIDs

_CiscoLinkErrMonMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLinkErrMonMIBNotifs = _CiscoLinkErrMonMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 0)
)
_CiscoLinkErrMonMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLinkErrMonMIBObjects = _CiscoLinkErrMonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1)
)
_ClemGlobalObjects_ObjectIdentity = ObjectIdentity
clemGlobalObjects = _ClemGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1)
)
_ClemEnabled_Type = TruthValue
_ClemEnabled_Object = MibScalar
clemEnabled = _ClemEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 1),
    _ClemEnabled_Type()
)
clemEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemEnabled.setStatus("current")
if mibBuilder.loadTexts:
    clemEnabled.setDescription("Specifies whether the Link Error Monitor Feature is enabled on the device or not.")
_ClemSamplingInterval_Type = Unsigned32
_ClemSamplingInterval_Object = MibScalar
clemSamplingInterval = _ClemSamplingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 2),
    _ClemSamplingInterval_Type()
)
clemSamplingInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemSamplingInterval.setStatus("current")
if mibBuilder.loadTexts:
    clemSamplingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    clemSamplingInterval.setDescription("Specifies the sampling interval to sample the interfaces' monitored link error counters.")
_ClemSamplingTimes_Type = Unsigned32
_ClemSamplingTimes_Object = MibScalar
clemSamplingTimes = _ClemSamplingTimes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 3),
    _ClemSamplingTimes_Type()
)
clemSamplingTimes.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemSamplingTimes.setStatus("current")
if mibBuilder.loadTexts:
    clemSamplingTimes.setDescription("Specifies the consecutive number of times with error counter increase over thresholds between two consecutive samplings before corresponding notifications can be sent and actions can be taken on an interface.")


class _ClemAction_Type(Integer32):
    """Custom type clemAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("errdisable", 1),
          ("failover", 2))
    )


_ClemAction_Type.__name__ = "Integer32"
_ClemAction_Object = MibScalar
clemAction = _ClemAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 4),
    _ClemAction_Type()
)
clemAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemAction.setStatus("current")
if mibBuilder.loadTexts:
    clemAction.setDescription("Specifies the action to be taken on an interface when the increase in an error counter on that interface between two consecutive sampling exceeds the corresponding clemThresholdHigh for consecutive number of times as specified by clemSamplingTimes. errdisable -- the interface is disabled by forcing its link down. failover -- when the interface is a member of a channel and it is the only operational member in the channel, then no operation will be taken. Otherwise, disable the interface by forcing its link down, i.e., errdisable the interface. ")
_ClemThresholdTable_Object = MibTable
clemThresholdTable = _ClemThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 5)
)
if mibBuilder.loadTexts:
    clemThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    clemThresholdTable.setDescription("A table containing threshold configuration for the monitored link error counters.")
_ClemThresholdEntry_Object = MibTableRow
clemThresholdEntry = _ClemThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 5, 1)
)
clemThresholdEntry.setIndexNames(
    (0, "CISCO-LINK-ERROR-MONITOR-MIB", "clemThresholdCounterType"),
)
if mibBuilder.loadTexts:
    clemThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    clemThresholdEntry.setDescription("An entry containing threshold configuration for each type of link error counter that can be monitored by this feature on the device.")
_ClemThresholdCounterType_Type = ClemCounterType
_ClemThresholdCounterType_Object = MibTableColumn
clemThresholdCounterType = _ClemThresholdCounterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 5, 1, 1),
    _ClemThresholdCounterType_Type()
)
clemThresholdCounterType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clemThresholdCounterType.setStatus("current")
if mibBuilder.loadTexts:
    clemThresholdCounterType.setDescription("Indicates the type of link error counter to be monitored.")
_ClemThresholdLow_Type = Unsigned32
_ClemThresholdLow_Object = MibTableColumn
clemThresholdLow = _ClemThresholdLow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 5, 1, 2),
    _ClemThresholdLow_Type()
)
clemThresholdLow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemThresholdLow.setStatus("current")
if mibBuilder.loadTexts:
    clemThresholdLow.setDescription("Specifies the low threshold for an error counter type. When the increase in this error counter type on an interface between two consecutive sampling exceeds the instance value of clemThresholdLow for this error counter type consecutively for clemSamplingTimes number of times, a clemLowThresholdExceeded notification on that interface will be sent.")
_ClemThresholdHigh_Type = Unsigned32
_ClemThresholdHigh_Object = MibTableColumn
clemThresholdHigh = _ClemThresholdHigh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 5, 1, 3),
    _ClemThresholdHigh_Type()
)
clemThresholdHigh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemThresholdHigh.setStatus("current")
if mibBuilder.loadTexts:
    clemThresholdHigh.setDescription("Specifies the high threshold for an error counter type. When the increase in this error counter type on an interface between two consecutive sampling exceeds the instance value of clemThresholdHigh for this error counter type consecutively for clemSamplingTimes number of times, a clemHighThresholdExceeded notification on that interface will be sent. And, the action specified by clemAction will be taken on that interface. The instance value of this clemThresholdHigh must be greater than the instance value of the clemThresholdLow of the same row.")


class _ClemNotifEnable_Type(Bits):
    """Custom type clemNotifEnable based on Bits"""
    namedValues = NamedValues(
        *(("lowThresholdExceeded", 0),
          ("highThresholdExceeded", 1))
    )

_ClemNotifEnable_Type.__name__ = "Bits"
_ClemNotifEnable_Object = MibScalar
clemNotifEnable = _ClemNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 1, 6),
    _ClemNotifEnable_Type()
)
clemNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    clemNotifEnable.setDescription("Indicates whether the generation of a specified notification is enabled or not. If a bit corresponding to a notification is set to 1, then that notification can be generated. lowThresholdExcd -- the clemLowThresholdExceeded notification. highThresholdExcd -- the clemHighThresholdExceeded notification. ")
_ClemInterfaceObjects_ObjectIdentity = ObjectIdentity
clemInterfaceObjects = _ClemInterfaceObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 2)
)
_ClemIfCounterTable_Object = MibTable
clemIfCounterTable = _ClemIfCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 2, 1)
)
if mibBuilder.loadTexts:
    clemIfCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    clemIfCounterTable.setDescription("A table containing interface-specific link error monitoring information for each error counter type monitored by the feature.")
_ClemIfCounterEntry_Object = MibTableRow
clemIfCounterEntry = _ClemIfCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 2, 1, 1)
)
clemIfCounterEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-LINK-ERROR-MONITOR-MIB", "clemIfCounterType"),
)
if mibBuilder.loadTexts:
    clemIfCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    clemIfCounterEntry.setDescription("An entry containing link error monitoring information on each capable interface for each error counter type monitored by the feature.")
_ClemIfCounterType_Type = ClemCounterType
_ClemIfCounterType_Object = MibTableColumn
clemIfCounterType = _ClemIfCounterType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 2, 1, 1, 1),
    _ClemIfCounterType_Type()
)
clemIfCounterType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    clemIfCounterType.setStatus("current")
if mibBuilder.loadTexts:
    clemIfCounterType.setDescription("Indicates the type of link error counter to be monitored on an interface.")
_ClemIfCounterEnable_Type = TruthValue
_ClemIfCounterEnable_Object = MibTableColumn
clemIfCounterEnable = _ClemIfCounterEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 1, 2, 1, 1, 2),
    _ClemIfCounterEnable_Type()
)
clemIfCounterEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    clemIfCounterEnable.setStatus("current")
if mibBuilder.loadTexts:
    clemIfCounterEnable.setDescription("Specifies whether the sampling on the corresponding error counter type is enabled on an interface or not.")
_CiscoLinkErrMonMIBConform_ObjectIdentity = ObjectIdentity
ciscoLinkErrMonMIBConform = _CiscoLinkErrMonMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2)
)
_CiscoLinkErrMonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLinkErrMonMIBCompliances = _CiscoLinkErrMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 1)
)
_CiscoLinkErrMonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLinkErrMonMIBGroups = _CiscoLinkErrMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 2)
)

# Managed Objects groups

clemGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 2, 1)
)
clemGlobalGroup.setObjects(
      *(("CISCO-LINK-ERROR-MONITOR-MIB", "clemEnabled"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemSamplingInterval"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemSamplingTimes"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemAction"))
)
if mibBuilder.loadTexts:
    clemGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    clemGlobalGroup.setDescription("A collection of objects to configure link error monitoring functionality globally for all interfaces on the device.")

clemThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 2, 2)
)
clemThresholdGroup.setObjects(
      *(("CISCO-LINK-ERROR-MONITOR-MIB", "clemThresholdLow"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemThresholdHigh"))
)
if mibBuilder.loadTexts:
    clemThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    clemThresholdGroup.setDescription("A collection of objects to configure the threshold for the monitored error counters by this feature.")

clemIfCounterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 2, 3)
)
clemIfCounterGroup.setObjects(
    ("CISCO-LINK-ERROR-MONITOR-MIB", "clemIfCounterEnable")
)
if mibBuilder.loadTexts:
    clemIfCounterGroup.setStatus("current")
if mibBuilder.loadTexts:
    clemIfCounterGroup.setDescription("A collection of objects to configure link error monitoring functionality at interface level on each error counter type.")

clemNotificationControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 2, 5)
)
clemNotificationControlGroup.setObjects(
    ("CISCO-LINK-ERROR-MONITOR-MIB", "clemNotifEnable")
)
if mibBuilder.loadTexts:
    clemNotificationControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    clemNotificationControlGroup.setDescription("A collection of objects to control the notification generation for link error monitoring feature.")


# Notification objects

clemLowThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 0, 1)
)
clemLowThresholdExceeded.setObjects(
      *(("CISCO-LINK-ERROR-MONITOR-MIB", "clemThresholdLow"),
        ("IF-MIB", "ifIndex"))
)
if mibBuilder.loadTexts:
    clemLowThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clemLowThresholdExceeded.setDescription("This notification will be sent when the increase in an error counter type on an interface between two consecutive sampling exceeds the error counter's clemThresholdLow consecutively for clemSamplingTimes number of times.")

clemHighThresholdExceeded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 0, 2)
)
clemHighThresholdExceeded.setObjects(
      *(("CISCO-LINK-ERROR-MONITOR-MIB", "clemThresholdHigh"),
        ("IF-MIB", "ifIndex"))
)
if mibBuilder.loadTexts:
    clemHighThresholdExceeded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clemHighThresholdExceeded.setDescription("This notification will be sent when the increase in an error counter type on an interface between two consecutive sampling exceeds the error counter's clemThresholdHigh consecutively for clemSamplingTimes number of times.")


# Notifications groups

clemNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 2, 4)
)
clemNotificationGroup.setObjects(
      *(("CISCO-LINK-ERROR-MONITOR-MIB", "clemLowThresholdExceeded"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemHighThresholdExceeded"))
)
if mibBuilder.loadTexts:
    clemNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    clemNotificationGroup.setDescription("A collection of notifications for link error monitoring feature.")


# Agent capabilities


# Module compliance

ciscoLinkErrMonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 426, 2, 1, 1)
)
ciscoLinkErrMonMIBCompliance.setObjects(
      *(("CISCO-LINK-ERROR-MONITOR-MIB", "clemGlobalGroup"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemThresholdGroup"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemIfCounterGroup"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemNotificationGroup"),
        ("CISCO-LINK-ERROR-MONITOR-MIB", "clemNotificationControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoLinkErrMonMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLinkErrMonMIBCompliance.setDescription("The compliance statement for CISCO-LINK-ERROR-MONITOR-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LINK-ERROR-MONITOR-MIB",
    **{"ClemCounterType": ClemCounterType,
       "ciscoLinkErrorMonitorMIB": ciscoLinkErrorMonitorMIB,
       "ciscoLinkErrMonMIBNotifs": ciscoLinkErrMonMIBNotifs,
       "clemLowThresholdExceeded": clemLowThresholdExceeded,
       "clemHighThresholdExceeded": clemHighThresholdExceeded,
       "ciscoLinkErrMonMIBObjects": ciscoLinkErrMonMIBObjects,
       "clemGlobalObjects": clemGlobalObjects,
       "clemEnabled": clemEnabled,
       "clemSamplingInterval": clemSamplingInterval,
       "clemSamplingTimes": clemSamplingTimes,
       "clemAction": clemAction,
       "clemThresholdTable": clemThresholdTable,
       "clemThresholdEntry": clemThresholdEntry,
       "clemThresholdCounterType": clemThresholdCounterType,
       "clemThresholdLow": clemThresholdLow,
       "clemThresholdHigh": clemThresholdHigh,
       "clemNotifEnable": clemNotifEnable,
       "clemInterfaceObjects": clemInterfaceObjects,
       "clemIfCounterTable": clemIfCounterTable,
       "clemIfCounterEntry": clemIfCounterEntry,
       "clemIfCounterType": clemIfCounterType,
       "clemIfCounterEnable": clemIfCounterEnable,
       "ciscoLinkErrMonMIBConform": ciscoLinkErrMonMIBConform,
       "ciscoLinkErrMonMIBCompliances": ciscoLinkErrMonMIBCompliances,
       "ciscoLinkErrMonMIBCompliance": ciscoLinkErrMonMIBCompliance,
       "ciscoLinkErrMonMIBGroups": ciscoLinkErrMonMIBGroups,
       "clemGlobalGroup": clemGlobalGroup,
       "clemThresholdGroup": clemThresholdGroup,
       "clemIfCounterGroup": clemIfCounterGroup,
       "clemNotificationGroup": clemNotificationGroup,
       "clemNotificationControlGroup": clemNotificationControlGroup}
)
