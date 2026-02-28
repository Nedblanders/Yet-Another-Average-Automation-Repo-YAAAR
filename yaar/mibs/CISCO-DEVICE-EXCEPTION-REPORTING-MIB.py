# SNMP MIB module (CISCO-DEVICE-EXCEPTION-REPORTING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DEVICE-EXCEPTION-REPORTING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:28 2026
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoDevExcepReportMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224)
)
if mibBuilder.loadTexts:
    ciscoDevExcepReportMIB.setLastUpdated("200108140000Z")
if mibBuilder.loadTexts:
    ciscoDevExcepReportMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDevExcepReportMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-crm@cisco.com")
if mibBuilder.loadTexts:
    ciscoDevExcepReportMIB.setDescription("This mib defines the SNMP objects to report exceptions to north-bound NMS. The devices implementing this MIB monitor the status of hardware and software services, and report any exceptions regarding these components. These hardware and software services could belong to the monitoring devices or other managed devices. An exception is something abnormal that the system administrators should pay attention to. The criteria for what is an exception could vary by system and should be defined by the system administrators. Certain NM devices or applications may have pre-defined exceptions. This MIB does not try to define exceptions. But rather it defines SNMP objects for devices to use SNMP notification as an exception reporting mechanism. Exceptions may be pre-defined or defined through other device management interface such as CLI, GUI, or HTTP.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDevExcepReportMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDevExcepReportMIBObjects = _CiscoDevExcepReportMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1)
)
_CderExceptionData_ObjectIdentity = ObjectIdentity
cderExceptionData = _CderExceptionData_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1)
)


class _CderMaxExceptionRecords_Type(Unsigned32):
    """Custom type cderMaxExceptionRecords based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1024),
    )


_CderMaxExceptionRecords_Type.__name__ = "Unsigned32"
_CderMaxExceptionRecords_Object = MibScalar
cderMaxExceptionRecords = _CderMaxExceptionRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 1),
    _CderMaxExceptionRecords_Type()
)
cderMaxExceptionRecords.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cderMaxExceptionRecords.setStatus("current")
if mibBuilder.loadTexts:
    cderMaxExceptionRecords.setDescription("The maximun number of records to keep in cderExceptionTable. New records will replace the old records on a first-in-first-out basis. A value of 0 indicates no history will be retained.")


class _CderNotificationEnabled_Type(TruthValue):
    """Custom type cderNotificationEnabled based on TruthValue"""
    defaultValue = 2


_CderNotificationEnabled_Type.__name__ = "TruthValue"
_CderNotificationEnabled_Object = MibScalar
cderNotificationEnabled = _CderNotificationEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 2),
    _CderNotificationEnabled_Type()
)
cderNotificationEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cderNotificationEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cderNotificationEnabled.setDescription("Enable or disable exception notification via SNMP.")
_CderNotificationsSent_Type = Counter32
_CderNotificationsSent_Object = MibScalar
cderNotificationsSent = _CderNotificationsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 3),
    _CderNotificationsSent_Type()
)
cderNotificationsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderNotificationsSent.setStatus("current")
if mibBuilder.loadTexts:
    cderNotificationsSent.setDescription("The number of cderMonitoredExceptionEvent events. If a NMS is receiving notifications, it can periodically poll this object to find out if any notifications were missed. In that case it could poll cderExceptionTable to find out missing exceptions.")
_CderNotificationsDropped_Type = Counter32
_CderNotificationsDropped_Object = MibScalar
cderNotificationsDropped = _CderNotificationsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 4),
    _CderNotificationsDropped_Type()
)
cderNotificationsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderNotificationsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cderNotificationsDropped.setDescription("The number of notifications dropped from the cderExceptionTable table. If the difference between two consecutive polls of this object is greater than cderMaxExceptionRecords, then it indicates the NMS will not be able to find missing exceptions. The solution is to either poll the cderExceptionTable more frequently or increase the size of the cderExceptionTable by setting cderMaxExceptionRecords.")
_CderExceptionTable_Object = MibTable
cderExceptionTable = _CderExceptionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cderExceptionTable.setStatus("current")
if mibBuilder.loadTexts:
    cderExceptionTable.setDescription("This table keeps an history of exceptions found.")
_CderExceptionEntry_Object = MibTableRow
cderExceptionEntry = _CderExceptionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1)
)
cderExceptionEntry.setIndexNames(
    (0, "CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepTableIndex"),
)
if mibBuilder.loadTexts:
    cderExceptionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cderExceptionEntry.setDescription("An entry containing information about an exception.")


class _CderExcepTableIndex_Type(Unsigned32):
    """Custom type cderExcepTableIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CderExcepTableIndex_Type.__name__ = "Unsigned32"
_CderExcepTableIndex_Object = MibTableColumn
cderExcepTableIndex = _CderExcepTableIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 1),
    _CderExcepTableIndex_Type()
)
cderExcepTableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cderExcepTableIndex.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepTableIndex.setDescription("An monotonically increasing number for the sole purpose of indexing entries. When it reaches maximum value, the agent sets it back to 1.")


class _CderExcepId_Type(SnmpAdminString):
    """Custom type cderExcepId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CderExcepId_Type.__name__ = "SnmpAdminString"
_CderExcepId_Object = MibTableColumn
cderExcepId = _CderExcepId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 2),
    _CderExcepId_Type()
)
cderExcepId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepId.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepId.setDescription("Identification for this exception. This object should uniquely identify the exception.")
_CderExcepHostAddressType_Type = InetAddressType
_CderExcepHostAddressType_Object = MibTableColumn
cderExcepHostAddressType = _CderExcepHostAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 3),
    _CderExcepHostAddressType_Type()
)
cderExcepHostAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepHostAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepHostAddressType.setDescription("Represents the type of address stored in cderExcepHostAddress.")
_CderExcepHostAddress_Type = InetAddress
_CderExcepHostAddress_Object = MibTableColumn
cderExcepHostAddress = _CderExcepHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 4),
    _CderExcepHostAddress_Type()
)
cderExcepHostAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepHostAddress.setDescription("Host device address where the exception happened.")


class _CderExcepPriorityDescription_Type(SnmpAdminString):
    """Custom type cderExcepPriorityDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CderExcepPriorityDescription_Type.__name__ = "SnmpAdminString"
_CderExcepPriorityDescription_Object = MibTableColumn
cderExcepPriorityDescription = _CderExcepPriorityDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 5),
    _CderExcepPriorityDescription_Type()
)
cderExcepPriorityDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepPriorityDescription.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepPriorityDescription.setDescription("A string that tells the system administrator about the priority of this exception. This string is provided to the snmp agent by the reporting service(s) which could be any services or applications on the device. The receiving NMS of this object should understand the string in order to utilize this object.")
_CderExcepTime_Type = TimeStamp
_CderExcepTime_Object = MibTableColumn
cderExcepTime = _CderExcepTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 6),
    _CderExcepTime_Type()
)
cderExcepTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepTime.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepTime.setDescription("Timestamp when the exception happened.")


class _CderExcepData_Type(OctetString):
    """Custom type cderExcepData based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 1024),
    )


_CderExcepData_Type.__name__ = "OctetString"
_CderExcepData_Object = MibTableColumn
cderExcepData = _CderExcepData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 7),
    _CderExcepData_Type()
)
cderExcepData.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepData.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepData.setDescription("More information about the exception that the reporting service(s) want to convey to the NMS. The receiving NMS should understand the meaning of this object value in order to use it.")
_CderExcepReportedBy_Type = SnmpAdminString
_CderExcepReportedBy_Object = MibTableColumn
cderExcepReportedBy = _CderExcepReportedBy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 1, 1, 5, 1, 8),
    _CderExcepReportedBy_Type()
)
cderExcepReportedBy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cderExcepReportedBy.setStatus("current")
if mibBuilder.loadTexts:
    cderExcepReportedBy.setDescription("Name of the reporting service, or process, or other component of the device that reports this exception.")
_CderMIBNotifPrefix_ObjectIdentity = ObjectIdentity
cderMIBNotifPrefix = _CderMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 2)
)
_CderMIBNotifications_ObjectIdentity = ObjectIdentity
cderMIBNotifications = _CderMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 2, 0)
)
_CiscoDEReportMIBConformance_ObjectIdentity = ObjectIdentity
ciscoDEReportMIBConformance = _CiscoDEReportMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 3)
)
_CiscoDEReportMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDEReportMIBCompliances = _CiscoDEReportMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 3, 1)
)
_CiscoDEReportMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDEReportMIBGroups = _CiscoDEReportMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 3, 2)
)

# Managed Objects groups

ciscoDERExceptionDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 3, 2, 1)
)
ciscoDERExceptionDataGroup.setObjects(
      *(("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderMaxExceptionRecords"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderNotificationEnabled"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderNotificationsSent"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderNotificationsDropped"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepId"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepHostAddressType"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepHostAddress"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepPriorityDescription"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepTime"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepData"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepReportedBy"))
)
if mibBuilder.loadTexts:
    ciscoDERExceptionDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDERExceptionDataGroup.setDescription("A collection of objects that enable the exception notification for monitored exceptions of network elements.")


# Notification objects

cderMonitoredExceptionEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 2, 0, 1)
)
cderMonitoredExceptionEvent.setObjects(
      *(("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepId"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepHostAddressType"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepHostAddress"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepPriorityDescription"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepTime"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepData"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderExcepReportedBy"))
)
if mibBuilder.loadTexts:
    cderMonitoredExceptionEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cderMonitoredExceptionEvent.setDescription("This notification is sent when an exception is detected on the managed device. This notification can be enabled or disabled via cderNotificationEnable.")


# Notifications groups

ciscoDERExceptionGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 3, 2, 2)
)
ciscoDERExceptionGroup.setObjects(
    ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "cderMonitoredExceptionEvent")
)
if mibBuilder.loadTexts:
    ciscoDERExceptionGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDERExceptionGroup.setDescription("A collection of the monitored exception events.")


# Agent capabilities


# Module compliance

ciscoDEReportMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 224, 3, 1, 1)
)
ciscoDEReportMIBCompliance.setObjects(
      *(("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "ciscoDERExceptionDataGroup"),
        ("CISCO-DEVICE-EXCEPTION-REPORTING-MIB", "ciscoDERExceptionGroup"))
)
if mibBuilder.loadTexts:
    ciscoDEReportMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDEReportMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-DEVICE-EXCEPTION-REPORTING-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DEVICE-EXCEPTION-REPORTING-MIB",
    **{"ciscoDevExcepReportMIB": ciscoDevExcepReportMIB,
       "ciscoDevExcepReportMIBObjects": ciscoDevExcepReportMIBObjects,
       "cderExceptionData": cderExceptionData,
       "cderMaxExceptionRecords": cderMaxExceptionRecords,
       "cderNotificationEnabled": cderNotificationEnabled,
       "cderNotificationsSent": cderNotificationsSent,
       "cderNotificationsDropped": cderNotificationsDropped,
       "cderExceptionTable": cderExceptionTable,
       "cderExceptionEntry": cderExceptionEntry,
       "cderExcepTableIndex": cderExcepTableIndex,
       "cderExcepId": cderExcepId,
       "cderExcepHostAddressType": cderExcepHostAddressType,
       "cderExcepHostAddress": cderExcepHostAddress,
       "cderExcepPriorityDescription": cderExcepPriorityDescription,
       "cderExcepTime": cderExcepTime,
       "cderExcepData": cderExcepData,
       "cderExcepReportedBy": cderExcepReportedBy,
       "cderMIBNotifPrefix": cderMIBNotifPrefix,
       "cderMIBNotifications": cderMIBNotifications,
       "cderMonitoredExceptionEvent": cderMonitoredExceptionEvent,
       "ciscoDEReportMIBConformance": ciscoDEReportMIBConformance,
       "ciscoDEReportMIBCompliances": ciscoDEReportMIBCompliances,
       "ciscoDEReportMIBCompliance": ciscoDEReportMIBCompliance,
       "ciscoDEReportMIBGroups": ciscoDEReportMIBGroups,
       "ciscoDERExceptionDataGroup": ciscoDERExceptionDataGroup,
       "ciscoDERExceptionGroup": ciscoDERExceptionGroup}
)
